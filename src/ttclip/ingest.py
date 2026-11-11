"""Original unverändert registrieren und Ton auf die Quellzeitachse legen."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import time
import wave
from pathlib import Path

from ttclip.pipeline import PipelineError, discard_staging, read_json, sha256_file, source_dir, write_json
from ttclip.probe import probe_file, seconds_to_ms
from ttclip.tools import run_tool, tail


def inspect_timestamps(path: Path, ffprobe: str) -> dict:
    """Dekodierte PTS lesen, ohne den ganzen VOD-Frameindex im RAM zu halten."""
    count, missing, non_monotonic = 0, 0, 0
    first = previous = last = None
    min_delta = max_delta = None
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as errors:
        with subprocess.Popen(
            [ffprobe, "-v", "error", "-select_streams", "v:0", "-show_frames",
             "-show_entries", "frame=best_effort_timestamp_time", "-of", "csv=p=0", str(path)],
            stdout=subprocess.PIPE, stderr=errors, text=True, encoding="utf-8", errors="replace",
        ) as process:
            for line in process.stdout:
                value = line.strip().split(",")[0]
                if not value:
                    continue  # z. B. leere H.264-SEI-Zeilen
                stamp = seconds_to_ms(value)
                count += 1
                if stamp is None:
                    missing += 1
                    continue
                if first is None:
                    first = stamp
                if previous is not None:
                    delta = stamp - previous
                    if delta <= 0:
                        non_monotonic += 1
                    min_delta = delta if min_delta is None else min(min_delta, delta)
                    max_delta = delta if max_delta is None else max(max_delta, delta)
                previous = last = stamp
            returncode = process.wait()
        errors.seek(0)
        diagnostic = errors.read()
    if returncode or diagnostic.strip() or not count or missing or non_monotonic:
        raise PipelineError("Videoleiste hat unlesbare/nicht aufsteigende Zeitstempel: " + tail(diagnostic)
                            + f" (Frames={count}, fehlend={missing}, nicht monoton={non_monotonic})")
    return {"method": "decoded_best_effort_pts", "frame_count": count, "missing": missing,
            "non_monotonic": non_monotonic, "first_pts_ms": first, "last_pts_ms": last,
            "min_delta_ms": min_delta, "max_delta_ms": max_delta,
            "vfr_detected": max_delta - min_delta > 1 if min_delta is not None else None}


def playback_duration(path: Path, ffprobe: str, metadata: dict) -> int:
    """Paketende minus Containerstart: MKV duration kann das absolute Ende sein."""
    stream_indexes = {s["index"] for s in metadata["video"] + metadata["audio"]}
    end = None
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as errors:
        with subprocess.Popen(
            [ffprobe, "-v", "error", "-show_packets", "-show_entries",
             "packet=stream_index,pts_time,duration_time", "-of", "compact=p=0:nk=0", str(path)],
            stdout=subprocess.PIPE, stderr=errors, text=True, encoding="utf-8", errors="replace",
        ) as process:
            for line in process.stdout:
                fields = dict(part.split("=", 1) for part in line.strip().split("|") if "=" in part)
                if int(fields.get("stream_index", -1)) not in stream_indexes:
                    continue
                pts, length = seconds_to_ms(fields.get("pts_time")), seconds_to_ms(fields.get("duration_time"))
                if pts is not None and length is not None:
                    end = pts + length if end is None else max(end, pts + length)
            returncode = process.wait()
        errors.seek(0)
        diagnostic = errors.read()
    origin = metadata["start_ms"]
    if returncode or diagnostic.strip() or end is None or origin is None or end <= origin:
        raise PipelineError("Spieldauer nicht belastbar aus Paketzeitstempeln bestimmbar: " + tail(diagnostic))
    return end - origin


def ingest(path: Path, data_root: Path, ffmpeg: str, ffprobe: str, *, audio_track: int = 0,
           creator: str | None = None, origin_url: str | None = None) -> dict:
    started = time.perf_counter()
    metadata = probe_file(path, ffprobe)
    duration = metadata["duration_ms"]
    if not metadata["video"] or duration is None or duration <= 0:
        raise PipelineError("Ein lesbares Video mit bekannter positiver Dauer wird benötigt.")
    if not 0 <= audio_track < len(metadata["audio"]):
        raise PipelineError(f"Tonspur {audio_track} fehlt (Auswahl zählt ab 0).")
    digest = sha256_file(path)
    source_id = f"{digest}-a{audio_track}"
    target = source_dir(data_root, source_id)
    if target.exists():
        source = read_json(target / "source.json")
        if (source["sha256"] != digest or sha256_file(target / source["original_file"]) != digest
                or sha256_file(target / source["audio_file"]) != source["audio_sha256"]):
            raise PipelineError("Registrierte Quelldaten wurden verändert; Import abgebrochen.")
        if source["creator"] != creator or source["origin_url"] != origin_url:
            raise PipelineError("Quelle bereits mit anderen Herkunftsangaben registriert.")
        return {"source_id": source_id, "path": str(target), "cache_hit": True}
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".ingest-", dir=target.parent))
    try:
        original = staging / ("original" + path.suffix.lower())
        shutil.copyfile(path, original)
        if sha256_file(original) != digest:
            raise PipelineError("Original hat sich während des Imports verändert.")
        timestamps = inspect_timestamps(original, ffprobe)
        duration = playback_duration(original, ffprobe, metadata)
        audio = staging / "audio.wav"
        result = run_tool(ffmpeg, [
            "-hide_banner", "-loglevel", "error", "-nostdin", "-n", "-copyts", "-start_at_zero",
            "-i", str(original), "-map", f"0:a:{audio_track}", "-vn",
            "-af", "aresample=16000:async=1:first_pts=0,apad", "-ac", "1", "-ar", "16000",
            "-c:a", "pcm_s16le", "-t", f"{duration / 1000:.3f}", str(audio),
        ], timeout=None)
        if result.returncode or result.stderr.strip():
            raise PipelineError("Audio-Extraktion fehlgeschlagen: " + tail(result.stderr))
        with wave.open(str(audio), "rb") as wav:
            audio_duration = round(wav.getnframes() * 1000 / wav.getframerate())
            if (wav.getnchannels(), wav.getframerate(), wav.getsampwidth()) != (1, 16000, 2):
                raise PipelineError("Extrahiertes Audio hat ein falsches Format.")
        if abs(audio_duration - duration) > 1:
            raise PipelineError("Audio deckt die Quellzeitachse nicht vollständig ab.")
        source = {"schema": "ttclip.source/1", "source_id": source_id, "sha256": digest,
                  "original_path": str(path.resolve()), "original_file": original.name,
                  "creator": creator, "origin_url": origin_url, "publish_allowed": False,
                  "permission_reference": None, "probe": metadata, "timestamps": timestamps,
                  "duration_ms": duration, "timeline_origin_pts_ms": metadata["start_ms"],
                  "duration_method": "max_av_packet_end_minus_container_start",
                  "audio_track": audio_track, "audio_stream_index": metadata["audio"][audio_track]["index"],
                  "audio_file": audio.name, "audio_sha256": sha256_file(audio),
                  "audio_duration_ms": audio_duration,
                  "timeline": "source_playback_ms; 0 = container start; [start_ms, end_ms)",
                  "elapsed_seconds": round(time.perf_counter() - started, 3)}
        write_json(staging / "source.json", source)
        staging.rename(target)
    finally:
        discard_staging(staging, target.parent, ".ingest-")
    return {"source_id": source_id, "path": str(target), "cache_hit": False,
            "elapsed_seconds": source["elapsed_seconds"]}
