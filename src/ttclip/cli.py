"""Kommandozeile `ttclip`."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from ttclip import __version__
from ttclip.config import ConfigError, load_config
from ttclip.doctor import format_report, has_failures, run_doctor
from ttclip.pipeline import PipelineError
from ttclip.probe import ProbeError, probe_file
from ttclip.tools import find_tool

EXIT_OK, EXIT_FAIL, EXIT_USAGE = 0, 1, 2


def _configure_output() -> None:
    # Windows-Konsolen und Umleitungen nutzen teils cp1252: nie mit UnicodeError abbrechen.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ttclip",
        description="TT Clipping – lokale Clipping-App (Pilot)",
    )
    parser.add_argument("--version", action="version", version=f"ttclip {__version__}")
    parser.add_argument("--config", type=Path, help="Pfad zu ttclip.toml (Standard: ./ttclip.toml)")
    sub = parser.add_subparsers(dest="command", required=True, metavar="BEFEHL")

    p_doctor = sub.add_parser("doctor", help="Werkzeuge, Datenordner und Konfiguration prüfen")
    p_doctor.add_argument("--json", action="store_true", help="Ergebnis als JSON ausgeben")
    p_doctor.add_argument(
        "--nur-pruefen", action="store_true", help="fehlende Ordner nicht anlegen, nur melden"
    )

    p_probe = sub.add_parser("probe", help="Metadaten einer Video-Datei als JSON ausgeben")
    p_probe.add_argument("datei", type=Path, help="MP4/MKV/MOV-Datei")
    p_ingest = sub.add_parser("ingest", help="Original registrieren und 16-kHz-Mono-Audio extrahieren")
    p_ingest.add_argument("datei", type=Path)
    p_ingest.add_argument("--audio-track", type=int, default=0, help="Tonspur ab 0 (Standard: 0)")
    p_ingest.add_argument("--creator")
    p_ingest.add_argument("--origin-url")
    p_transcribe = sub.add_parser("transcribe", help="Lokal mit faster-whisper transkribieren")
    p_transcribe.add_argument("source_id")
    p_transcribe.add_argument("--model", choices=("small", "medium"), default="small")
    p_transcribe.add_argument("--cpu-threads", type=int, default=4)
    p_transcribe.add_argument("--force", action="store_true", help="Neue Version statt Cache")
    p_signals = sub.add_parser("signals", help="Lautheitsverlauf und akustische Pausen erfassen")
    p_signals.add_argument("source_id")
    p_windows = sub.add_parser("windows", help="90-s-Transkriptfenster mit 15-s-Überlappung schreiben")
    p_windows.add_argument("source_id")
    p_windows.add_argument("--transcript-version")
    p_windows.add_argument("--signals-version")
    p_cand = sub.add_parser("candidates", help="Ranking-Entwurf prüfen und als candidates.json versionieren")
    p_cand.add_argument("source_id")
    p_cand.add_argument("--draft", type=Path, required=True, help="Entwurf nach prompts/ranking_v1.md")
    p_check = sub.add_parser("candidates-check", help="Gespeicherte candidates.json erneut prüfen")
    p_check.add_argument("source_id")
    p_check.add_argument("--version", help="Kandidatenversion (Standard: jüngste)")
    p_prev = sub.add_parser("preview", help="9:16-Vorschauen (480×854, Letterbox) der Top-Kandidaten rendern")
    p_prev.add_argument("source_id")
    p_prev.add_argument("--candidates", required=True, help="Kandidatenversion (ausdrücklich, kein latest)")
    p_prev.add_argument("--top", type=int, default=5, help="Anzahl ab Rang 1 (Standard: 5)")
    p_blind = sub.add_parser("blind", help="Vorschauen mischen, Zufalls-IDs vergeben, Bewertungspaket anlegen")
    p_blind.add_argument("source_id")
    p_blind.add_argument("--preview", action="append", required=True, dest="previews",
                         help="Vorschauversion; mindestens zweimal angeben")
    p_blind.add_argument("--seed", type=int, help="nur für Tests: fester Zufallswert")
    return parser


def cmd_doctor(args, config) -> int:
    checks = run_doctor(config, create_dirs=not args.nur_pruefen)
    if args.json:
        print(json.dumps([c.to_dict() for c in checks], indent=2, ensure_ascii=False))
    else:
        print(format_report(checks, __version__))
    return EXIT_FAIL if has_failures(checks) else EXIT_OK


def cmd_probe(args, config) -> int:
    ffprobe = find_tool("ffprobe", config.ffprobe)
    if ffprobe is None:
        print("Fehler: ffprobe nicht gefunden. Erst `uv run ttclip doctor` ausführen.", file=sys.stderr)
        return EXIT_USAGE
    try:
        result = probe_file(args.datei, ffprobe)
    except ProbeError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return EXIT_FAIL
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return EXIT_OK


def cmd_pipeline(args, config) -> int:
    try:
        if args.command in ("ingest", "signals", "preview"):
            ffmpeg = find_tool("ffmpeg", config.ffmpeg)
            if not ffmpeg:
                raise PipelineError("ffmpeg nicht gefunden; `ttclip doctor` ausführen.")
        if args.command == "preview":
            from ttclip.preview import preview
            ffprobe = find_tool("ffprobe", config.ffprobe)
            if not ffprobe:
                raise PipelineError("ffprobe nicht gefunden; `ttclip doctor` ausführen.")
            result = preview(config.data_root, args.source_id, args.candidates, ffmpeg, ffprobe, top=args.top)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return EXIT_OK
        if args.command == "blind":
            from ttclip.blind import blind
            result = blind(config.data_root, args.source_id, args.previews, seed=args.seed)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return EXIT_OK
        if args.command == "ingest":
            from ttclip.ingest import ingest
            ffprobe = find_tool("ffprobe", config.ffprobe)
            if not ffprobe:
                raise PipelineError("ffprobe nicht gefunden; `ttclip doctor` ausführen.")
            result = ingest(args.datei, config.data_root, ffmpeg, ffprobe,
                            audio_track=args.audio_track, creator=args.creator, origin_url=args.origin_url)
        elif args.command == "transcribe":
            from ttclip.transcribe import transcribe
            if args.cpu_threads < 1:
                raise PipelineError("--cpu-threads muss mindestens 1 sein.")
            last_report = [-1]
            def report(end, duration):
                percent = min(100, end * 100 // duration)
                if percent // 5 > last_report[0]:
                    print(f"Transkription: {percent}% ({end} / {duration} ms)", file=sys.stderr, flush=True)
                    last_report[0] = percent // 5
            result = transcribe(config.data_root, args.source_id, model=args.model, force=args.force,
                                cpu_threads=args.cpu_threads, progress=report)
        elif args.command == "signals":
            from ttclip.signals import signals
            result = signals(config.data_root, args.source_id, ffmpeg)
        elif args.command == "candidates":
            from ttclip.ranking import candidates
            result = candidates(config.data_root, args.source_id, args.draft)
        elif args.command == "candidates-check":
            from ttclip.ranking import check_candidates
            result = check_candidates(config.data_root, args.source_id, args.version)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return EXIT_OK if result["ok"] else EXIT_FAIL
        else:
            from ttclip.windows import windows
            result = windows(config.data_root, args.source_id, transcript_version=args.transcript_version,
                             signals_version=args.signals_version)
    except (PipelineError, ProbeError, OSError, ValueError, RuntimeError, KeyError, TypeError,
            subprocess.SubprocessError) as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return EXIT_FAIL
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    _configure_output()
    args = build_parser().parse_args(argv)
    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"Fehler in der Konfiguration: {exc}", file=sys.stderr)
        return EXIT_USAGE
    commands = {"doctor": cmd_doctor, "probe": cmd_probe,
                **{name: cmd_pipeline for name in ("ingest", "transcribe", "signals", "windows",
                                                 "candidates", "candidates-check", "preview", "blind")}}
    return commands[args.command](args, config)
