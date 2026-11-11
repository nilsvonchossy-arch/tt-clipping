"""Metadaten einer Mediendatei über ffprobe.

Zeiten werden als ganzzahlige Millisekunden ausgegeben. Fehlende Werte
sind None (JSON: null), nie 0.
"""

from __future__ import annotations

import json
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path
from typing import Any

from ttclip.tools import run_tool, tail

SCHEMA = "ttclip.probe/1"
VFR_TOLERANCE = Fraction(1, 100)  # 1 % Abweichung zwischen r_frame_rate und avg_frame_rate


class ProbeError(Exception):
    """Datei fehlt, ist beschädigt oder kein lesbares Medium."""


def seconds_to_ms(value: Any) -> int | None:
    """'2.023000' -> 2023. Fehlende oder ungültige Werte -> None."""
    if value is None:
        return None
    try:
        seconds = Decimal(str(value))
    except InvalidOperation:
        return None
    if not seconds.is_finite():
        return None
    return int((seconds * 1000).to_integral_value(rounding=ROUND_HALF_UP))


def parse_rate(value: Any) -> Fraction | None:
    """'30000/1001' -> Fraction. '0/0' oder Unsinn -> None."""
    if not value or not isinstance(value, str):
        return None
    try:
        num, _, den = value.partition("/")
        rate = Fraction(int(num), int(den or 1))
    except (ValueError, ZeroDivisionError):
        return None
    return rate if rate > 0 else None


def _int_or_none(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _video_stream(s: dict) -> dict:
    r_rate = parse_rate(s.get("r_frame_rate"))
    avg_rate = parse_rate(s.get("avg_frame_rate"))
    vfr = bool(r_rate and avg_rate and abs(r_rate - avg_rate) / r_rate > VFR_TOLERANCE)
    best = avg_rate or r_rate
    return {
        "index": s.get("index"),
        "codec": s.get("codec_name"),
        "width": _int_or_none(s.get("width")),
        "height": _int_or_none(s.get("height")),
        "pix_fmt": s.get("pix_fmt"),
        "r_frame_rate": s.get("r_frame_rate"),
        "avg_frame_rate": s.get("avg_frame_rate"),
        "fps": round(float(best), 3) if best else None,
        "vfr_suspected": vfr,
        "duration_ms": seconds_to_ms(s.get("duration")),
    }


def _audio_stream(s: dict) -> dict:
    tags = s.get("tags") or {}
    return {
        "index": s.get("index"),
        "codec": s.get("codec_name"),
        "channels": _int_or_none(s.get("channels")),
        "channel_layout": s.get("channel_layout"),
        "sample_rate": _int_or_none(s.get("sample_rate")),
        "language": tags.get("language") or tags.get("LANGUAGE"),
        "title": tags.get("title") or tags.get("TITLE"),
        "duration_ms": seconds_to_ms(s.get("duration")),
    }


def probe_file(path: Path, ffprobe: str) -> dict:
    path = Path(path)
    if not path.exists():
        raise ProbeError(f"Datei nicht gefunden: {path}")
    if not path.is_file():
        raise ProbeError(f"Kein Dateipfad (Ordner?): {path}")

    proc = run_tool(
        ffprobe,
        ["-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
    )
    if proc.returncode != 0:
        raise ProbeError(
            "ffprobe konnte die Datei nicht lesen (beschädigt, unvollständig oder kein Video):\n"
            + tail(proc.stderr)
        )
    try:
        data = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError as exc:
        raise ProbeError(f"ffprobe lieferte kein gültiges JSON: {exc}") from exc

    fmt = data.get("format") or {}
    streams = data.get("streams") or []
    video = [_video_stream(s) for s in streams if s.get("codec_type") == "video"]
    audio = [_audio_stream(s) for s in streams if s.get("codec_type") == "audio"]

    duration_ms = seconds_to_ms(fmt.get("duration"))
    start_ms = seconds_to_ms(fmt.get("start_time"))

    warnings: list[str] = []
    if not video:
        warnings.append("Keine Videospur gefunden.")
    if not audio:
        warnings.append("Keine Tonspur gefunden. Ein Export mit Ton ist so nicht möglich.")
    if duration_ms is None:
        warnings.append("Dauer unbekannt. Die Datei ist möglicherweise unvollständig.")
    if start_ms:
        warnings.append(
            f"Container beginnt bei {start_ms} ms statt 0. Beim Import auf 0 normalisieren."
        )
    for v in video:
        if v["vfr_suspected"]:
            warnings.append(
                f"Videospur {v['index']}: Bildrate schwankt vermutlich "
                f"(r_frame_rate {v['r_frame_rate']} gegen avg_frame_rate {v['avg_frame_rate']}). "
                "Zeiten nie aus Framenummern berechnen."
            )

    size = _int_or_none(fmt.get("size"))
    return {
        "schema": SCHEMA,
        "path": str(path.resolve()),
        "size_bytes": size if size is not None else path.stat().st_size,
        "container": fmt.get("format_name"),
        "duration_ms": duration_ms,
        "start_ms": start_ms,
        "video": video,
        "audio": audio,
        "warnings": warnings,
    }
