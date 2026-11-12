"""Phase 2c: einfache 9:16-Vorschauen der Top-Kandidaten aus dem unveränderten Original.

Die Vorschau ist bewusst schlicht und für beide Runden identisch: Das ganze Quellbild wird auf die
volle Breite von 480 px eingepasst, das Seitenverhältnis bleibt erhalten, oben und unten wird
schwarz aufgefüllt (Letterbox). So bleiben Gameplay, HUD und Randbereiche sichtbar; eine schon
eingebrannte Facecam erscheint genau einmal. Dynamische Layouts und Untertitel gehören zu Phase 3.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from ttclip.pipeline import (PipelineError, artifact_dir, discard_staging, load_source, new_version,
                             read_json, sha256_file, write_json)
from ttclip.probe import ProbeError, probe_file
from ttclip.ranking import check_candidates
from ttclip.tools import run_tool, tail, version_line

MANIFEST_SCHEMA = "ttclip.preview-manifest/1"
WIDTH, HEIGHT = 480, 854
DEFAULT_TOP = 5
DURATION_TOLERANCE_MS = 150
CONTACT_FRAMES = 12
CONTACT_COLUMNS = 6
VIDEO_ARGS = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p"]
AUDIO_ARGS = ["-c:a", "aac", "-b:a", "128k"]


def fit_geometry(width: int, height: int, out_w: int = WIDTH, out_h: int = HEIGHT) -> dict:
    """Quellbild vollständig einpassen (gerade Maße), Rest symmetrisch auffüllen. Quadratische Pixel."""
    if width <= 0 or height <= 0:
        raise PipelineError("Ungültige Quellmaße.")
    # Ganzzahlig rechnen, damit keine Gleitkommarundung ein Pixel kostet.
    if width * out_h >= height * out_w:          # breiter als das Ziel: volle Breite
        scaled_w, scaled_h = out_w, height * out_w // width
    else:                                        # höher als das Ziel: volle Höhe
        scaled_w, scaled_h = width * out_h // height, out_h
    scaled_w = max(2, scaled_w // 2 * 2)
    scaled_h = max(2, scaled_h // 2 * 2)
    return {"scaled_w": scaled_w, "scaled_h": scaled_h,
            "pad_x": (out_w - scaled_w) // 2, "pad_y": (out_h - scaled_h) // 2,
            "out_w": out_w, "out_h": out_h}


def video_filter(geometry: dict) -> str:
    g = geometry
    return (f"scale={g['scaled_w']}:{g['scaled_h']}:flags=lanczos,"
            f"pad={g['out_w']}:{g['out_h']}:{g['pad_x']}:{g['pad_y']}:color=black,setsar=1")


def ms_to_seconds_arg(ms: int) -> str:
    """Ganzzahlige Millisekunden exakt als Sekunden-Argument, ohne Gleitkommarundung."""
    return f"{ms // 1000}.{ms % 1000:03d}"


def render_args(original: Path, out: Path, *, start_ms: int, end_ms: int, audio_track: int,
                geometry: dict) -> list[str]:
    return ["-hide_banner", "-loglevel", "error", "-nostdin", "-n",
            "-ss", ms_to_seconds_arg(start_ms), "-i", str(original),
            "-t", ms_to_seconds_arg(end_ms - start_ms),
            "-map", "0:v:0", "-map", f"0:a:{audio_track}",
            "-vf", video_filter(geometry), *VIDEO_ARGS, *AUDIO_ARGS,
            "-map_metadata", "-1", "-map_chapters", "-1", "-movflags", "+faststart", str(out)]


def contact_sheet_args(video: Path, out: Path, duration_ms: int) -> list[str]:
    # Gleichmäßig verteilte Bilder; etwas mehr als nötig anfordern, tile nimmt die ersten zwölf.
    rate = (CONTACT_FRAMES + 0.5) * 1000 / duration_ms
    rows = -(-CONTACT_FRAMES // CONTACT_COLUMNS)
    return ["-hide_banner", "-loglevel", "error", "-nostdin", "-n", "-i", str(video),
            "-vf", f"fps={rate:.6f},scale=160:-2,tile={CONTACT_COLUMNS}x{rows}:padding=4:margin=4",
            "-frames:v", "1", "-q:v", "3", str(out)]


def verify_render(path: Path, ffprobe: str, expected_ms: int) -> dict:
    """ffprobe-Prüfung einer gerenderten Vorschau. Wirft PipelineError mit allen Abweichungen."""
    try:
        info = probe_file(path, ffprobe)
    except ProbeError as exc:
        raise PipelineError(f"Vorschau nicht lesbar: {path.name}: {exc}") from exc
    problems = []
    video = info["video"][0] if info["video"] else None
    if video is None:
        problems.append("keine Videospur")
    else:
        if (video["width"], video["height"]) != (WIDTH, HEIGHT):
            problems.append(f"Größe {video['width']}×{video['height']} statt {WIDTH}×{HEIGHT}")
        if video["codec"] != "h264":
            problems.append(f"Videocodec {video['codec']}")
    if not info["audio"]:
        problems.append("keine Tonspur")
    elif info["audio"][0]["codec"] != "aac":
        problems.append(f"Tonspur {info['audio'][0]['codec']}")
    duration = info["duration_ms"]
    if duration is None or abs(duration - expected_ms) > DURATION_TOLERANCE_MS:
        problems.append(f"Dauer {duration} ms statt {expected_ms} ms (±{DURATION_TOLERANCE_MS})")
    if problems:
        raise PipelineError(f"Vorschau {path.name} fehlerhaft: " + "; ".join(problems))
    return {"width": video["width"], "height": video["height"], "duration_ms": duration,
            "video_codec": video["codec"], "audio_codec": info["audio"][0]["codec"],
            "fps": video["fps"]}


def preview(data_root: Path, source_id: str, candidates_version: str, ffmpeg: str, ffprobe: str,
            top: int = DEFAULT_TOP) -> dict:
    """Rendert die Top-`top` einer ausdrücklich genannten Kandidatenversion als neue Vorschauversion."""
    if not candidates_version:
        raise PipelineError("Kandidatenversion ausdrücklich angeben (--candidates); kein „latest“.")
    if not 1 <= top <= 20:
        raise PipelineError("--top muss zwischen 1 und 20 liegen.")
    directory, source = load_source(data_root, source_id)
    check = check_candidates(data_root, source_id, candidates_version)
    if not check["ok"]:
        raise PipelineError("Kandidatenversion besteht die Prüfung nicht:\n- " + "\n- ".join(check["errors"]))
    folder = artifact_dir(directory, "candidates", candidates_version)
    doc = read_json(folder / "candidates.json")
    chosen = (doc.get("candidates") or [])[:top]
    if not chosen:
        raise PipelineError("Kandidatenversion enthält keine Kandidaten.")
    original = directory / source["original_file"]
    if not original.is_file():
        raise PipelineError(f"Original fehlt: {original}")
    video = source["probe"]["video"][0]
    geometry = fit_geometry(video["width"], video["height"])
    test_only = not source.get("publish_allowed", False)
    suffix = "-NUR-TEST" if test_only else ""

    version = new_version()
    parent = directory / "previews"
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".previews-", dir=directory))
    items = []
    try:
        for row in chosen:
            name = f"c{row['rank']:02d}{suffix}.mp4"
            tmp = staging / f".tmp-{name}"
            proc = run_tool(ffmpeg, render_args(original, tmp, start_ms=row["start_ms"], end_ms=row["end_ms"],
                                                audio_track=source.get("audio_track", 0), geometry=geometry),
                            timeout=900)
            if proc.returncode != 0 or not tmp.is_file():
                raise PipelineError(f"Rendern von Rang {row['rank']} fehlgeschlagen: {tail(proc.stderr)}")
            expected = row["end_ms"] - row["start_ms"]
            checked = verify_render(tmp, ffprobe, expected)
            final = staging / name
            tmp.rename(final)
            sheet = staging / f"c{row['rank']:02d}-kontakt.jpg"
            proc = run_tool(ffmpeg, contact_sheet_args(final, sheet, checked["duration_ms"]), timeout=300)
            if proc.returncode != 0 or not sheet.is_file():
                raise PipelineError(f"Kontaktbogen für Rang {row['rank']} fehlgeschlagen: {tail(proc.stderr)}")
            items.append({"candidate_id": row["candidate_id"], "rank": row["rank"], "event_id": row["event_id"],
                          "start_ms": row["start_ms"], "end_ms": row["end_ms"],
                          "peak_ms": row.get("peak_ms"), "file": name, "sha256": sha256_file(final),
                          "probe": checked, "contact_sheet": sheet.name,
                          "contact_sheet_sha256": sha256_file(sheet),
                          "visual_review": None})
        write_json(staging / "manifest.json", {
            "schema": MANIFEST_SCHEMA, "source_id": source_id, "version": version,
            "candidates_version": candidates_version, "round": doc.get("round"),
            "prompt_version": doc.get("prompt_version"), "publish_allowed": not test_only,
            "test_only_label": "NUR-TEST" if test_only else None,
            "original_sha256": source.get("sha256"),
            "params": {"width": WIDTH, "height": HEIGHT, "layout": "letterbox_full_frame_fit_width",
                       "geometry": geometry, "video_filter": video_filter(geometry),
                       "video_args": VIDEO_ARGS, "audio_args": AUDIO_ARGS,
                       "audio_track": source.get("audio_track", 0), "seek": "input_seek_accurate",
                       "contact_sheet_frames": CONTACT_FRAMES},
            "ffmpeg": version_line(ffmpeg), "items": items,
            "note": "visual_review bleibt null, bis ein Mensch oder Agent die Kontaktbögen angesehen hat; "
                    "die Sichtung steht im Laufprotokoll."})
        staging.rename(parent / version)
    finally:
        discard_staging(staging, directory, ".previews-")
    return {"path": str(parent / version), "version": version, "candidates_version": candidates_version,
            "round": doc.get("round"),
            "items": [{"rank": i["rank"], "file": i["file"], "duration_ms": i["probe"]["duration_ms"],
                       "contact_sheet": i["contact_sheet"]} for i in items]}


def load_preview(data_root: Path, source_id: str, version: str) -> tuple[Path, dict]:
    """Vorschauversion laden und Dateien gegen das Manifest prüfen."""
    directory, _ = load_source(data_root, source_id)
    folder = artifact_dir(directory, "previews", version)
    manifest = read_json(folder / "manifest.json")
    if manifest.get("schema") != MANIFEST_SCHEMA:
        raise PipelineError(f"Unbekanntes Vorschau-Manifest: {folder}")
    for item in manifest["items"]:
        path = folder / item["file"]
        if not path.is_file() or sha256_file(path) != item["sha256"]:
            raise PipelineError(f"Vorschau fehlt oder wurde verändert: {path}")
    return folder, manifest
