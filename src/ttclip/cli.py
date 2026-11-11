"""Kommandozeile `ttclip`."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ttclip import __version__
from ttclip.config import ConfigError, load_config
from ttclip.doctor import format_report, has_failures, run_doctor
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


def main(argv: list[str] | None = None) -> int:
    _configure_output()
    args = build_parser().parse_args(argv)
    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"Fehler in der Konfiguration: {exc}", file=sys.stderr)
        return EXIT_USAGE
    commands = {"doctor": cmd_doctor, "probe": cmd_probe}
    return commands[args.command](args, config)
