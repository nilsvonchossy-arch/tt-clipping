"""EBU-R128-Momentanlautheit und akustische Pausen auf Quellzeitachse."""

from __future__ import annotations

import math
import re
import tempfile
import time
from pathlib import Path

from ttclip.pipeline import PipelineError, discard_staging, load_source, new_version, sha256_file, write_json
from ttclip.probe import seconds_to_ms
from ttclip.tools import run_tool, tail, version_line

SIGNALS_RULE = "ebur128-silence/1"


def parse_signals(log: str, duration_ms: int) -> tuple[list[dict], list[dict]]:
    loudness, pauses = [], []
    stamp = None
    pause_start = None
    for line in log.splitlines():
        match = re.search(r"\bpts_time:([-+\d.eE]+)", line)
        if match:
            stamp = seconds_to_ms(match[1])
        match = re.search(r"lavfi\.r128\.M=([-+\d.eE]+)", line)
        if match and stamp is not None:
            # EBU-M = gleitende 400 ms; die ersten drei 100-ms-Blöcke sind unbekannt.
            end = min(stamp + 100, duration_ms)
            value = float(match[1])
            loudness.append({"start_ms": stamp, "end_ms": end,
                             "momentary_lufs": value if end >= 400 and math.isfinite(value) else None})
        match = re.search(r"silence_start: ([-+\d.eE]+)", line)
        if match:
            pause_start = seconds_to_ms(match[1])
        match = re.search(r"silence_end: ([-+\d.eE]+)", line)
        if match and pause_start is not None:
            end = min(seconds_to_ms(match[1]), duration_ms)
            if end > pause_start:
                pauses.append({"start_ms": max(0, pause_start), "end_ms": end})
            pause_start = None
    if pause_start is not None and pause_start < duration_ms:
        pauses.append({"start_ms": max(0, pause_start), "end_ms": duration_ms})
    if not loudness:
        raise PipelineError("FFmpeg lieferte keine EBU-R128-Metadaten.")
    return loudness, pauses


def signals(data_root: Path, source_id: str, ffmpeg: str) -> dict:
    directory, source = load_source(data_root, source_id)
    audio = directory / source["audio_file"]
    if sha256_file(audio) != source["audio_sha256"]:
        raise PipelineError("Audio wurde verändert; Signale abgebrochen.")
    started = time.perf_counter()
    result = run_tool(ffmpeg, [
        "-hide_banner", "-nostdin", "-nostats", "-i", str(audio), "-vn",
        "-af", "ebur128=metadata=1,ametadata=mode=print,silencedetect=noise=-35dB:d=0.5",
        "-f", "null", "-",
    ], timeout=None)
    if result.returncode:
        raise PipelineError("Signalerkennung fehlgeschlagen: " + tail(result.stderr))
    loudness, pauses = parse_signals(result.stderr, source["duration_ms"])
    version = new_version()
    parent = directory / "signals"
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".signals-", dir=directory))
    try:
        content = {"schema": "ttclip.signals/1", "source_id": source_id, "version": version,
                   "rule": SIGNALS_RULE, "audio_sha256": source["audio_sha256"],
                   "ffmpeg_version": version_line(ffmpeg), "sample_period_ms": 100,
                   "momentary_window_ms": 400, "pause_threshold_db": -35,
                   "pause_min_ms": 500, "pause_kind": "acoustic_silence; no speaker/VAD claim",
                   "loudness": loudness, "pauses": pauses, "chat": None,
                   "elapsed_seconds": round(time.perf_counter() - started, 3)}
        write_json(staging / "signals.json", content)
        write_json(staging / "manifest.json", {k: v for k, v in content.items() if k not in ("loudness", "pauses")}
                   | {"signals_sha256": sha256_file(staging / "signals.json")})
        staging.rename(parent / version)
    finally:
        discard_staging(staging, directory, ".signals-")
    return {"path": str(parent / version), "version": version,
            "loudness_samples": len(loudness), "pauses": len(pauses),
            "elapsed_seconds": content["elapsed_seconds"]}
