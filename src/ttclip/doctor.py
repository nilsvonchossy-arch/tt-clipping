"""Systemcheck: Werkzeuge, Datenordner, Speicher und Konfiguration."""

from __future__ import annotations

import shutil
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path

from ttclip.config import Config
from ttclip.tools import find_tool, list_capabilities, version_line

OK, WARN, FAIL, INFO = "ok", "warn", "fail", "info"
REQUIRED_ENCODERS = ("libx264", "aac")
REQUIRED_FILTERS = ("subtitles", "ass", "ebur128", "loudnorm")
SYNC_FOLDER_NAMES = ("onedrive", "dropbox", "google drive", "icloud")


@dataclass
class Check:
    name: str
    status: str
    detail: str

    def to_dict(self) -> dict:
        return asdict(self)


def _is_in_sync_folder(path: Path) -> bool:
    return any(part.lower().startswith(SYNC_FOLDER_NAMES) for part in path.parts)


def _is_inside(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def check_python() -> Check:
    v = sys.version_info
    text = f"{v.major}.{v.minor}.{v.micro}"
    if (v.major, v.minor) >= (3, 12):
        return Check("Python", OK, text)
    return Check("Python", FAIL, f"{text} – benötigt wird 3.12 oder neuer (uv python install 3.12)")


def check_tools(config: Config) -> list[Check]:
    checks: list[Check] = []
    ffmpeg = find_tool("ffmpeg", config.ffmpeg)
    ffprobe = find_tool("ffprobe", config.ffprobe)
    hint = "nicht gefunden – winget install --id Gyan.FFmpeg -e, oder Pfad in [werkzeuge] setzen"

    for name, exe in (("ffmpeg", ffmpeg), ("ffprobe", ffprobe)):
        if exe is None:
            checks.append(Check(name, FAIL, hint))
            continue
        line = version_line(exe)
        if line is None:
            checks.append(Check(name, FAIL, f"{exe} startet nicht oder liefert keine Version"))
        else:
            checks.append(Check(name, OK, f"{line} ({exe})"))

    if ffmpeg is None:
        return checks

    encoders = list_capabilities(ffmpeg, "encoders")
    filters = list_capabilities(ffmpeg, "filters")
    missing_enc = [e for e in REQUIRED_ENCODERS if e not in encoders]
    missing_flt = [f for f in REQUIRED_FILTERS if f not in filters]
    checks.append(
        Check("Encoder", FAIL, "fehlt: " + ", ".join(missing_enc))
        if missing_enc
        else Check("Encoder", OK, ", ".join(REQUIRED_ENCODERS))
    )
    checks.append(
        Check("Filter", FAIL, "fehlt: " + ", ".join(missing_flt) + " (FFmpeg-Build mit libass nötig)")
        if missing_flt
        else Check("Filter", OK, ", ".join(REQUIRED_FILTERS))
    )
    return checks


def check_config(config: Config) -> Check:
    if config.source is None:
        return Check(
            "Konfiguration",
            INFO,
            "keine ttclip.toml gefunden – Standardwerte (Vorlage: ttclip.example.toml)",
        )
    return Check("Konfiguration", OK, str(config.source))


def check_data_root(config: Config, create: bool = True, cwd: Path | None = None) -> list[Check]:
    checks: list[Check] = []
    root = config.data_root
    cwd = cwd or Path.cwd()

    if (cwd / ".git").exists() and _is_inside(root, cwd):
        checks.append(Check("Datenordner", FAIL, f"{root} liegt im Git-Repo – bitte außerhalb wählen"))
        return checks
    if _is_in_sync_folder(root):
        checks.append(
            Check("Datenordner-Ort", WARN, f"{root} liegt in einem Sync-Ordner – große Dateien besser lokal")
        )

    missing = [p for p in [root, *config.data_subdirs.values()] if not p.is_dir()]
    if missing and not create:
        checks.append(Check("Datenordner", WARN, f"{root} fehlt oder ist unvollständig"))
        return checks
    try:
        for p in missing:
            p.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=root, prefix=".schreibtest-", delete=True):
            pass
    except OSError as exc:
        checks.append(Check("Datenordner", FAIL, f"{root} nicht beschreibbar: {exc}"))
        return checks

    state = "angelegt" if missing else "vorhanden"
    subdirs = ", ".join(config.data_subdirs)
    checks.append(Check("Datenordner", OK, f"{root} ({state}; {subdirs})"))

    free_gb = shutil.disk_usage(root).free / 1024**3
    if free_gb < config.min_free_gb:
        checks.append(
            Check("Speicher", WARN, f"{free_gb:.0f} GB frei, empfohlen mindestens {config.min_free_gb:.0f} GB")
        )
    else:
        checks.append(Check("Speicher", OK, f"{free_gb:.0f} GB frei"))
    return checks


def check_inbox_exports(config: Config) -> list[Check]:
    checks: list[Check] = []

    inbox = config.inbox
    if not inbox.is_dir():
        checks.append(Check("Inbox", WARN, f"{inbox} existiert nicht"))
    elif _is_in_sync_folder(inbox):
        checks.append(
            Check("Inbox", WARN, f"{inbox} liegt in einem Sync-Ordner – große Aufnahmen belegen dort Cloud-Speicher")
        )
    else:
        checks.append(Check("Inbox", OK, f"{inbox} (neue Aufnahmen hier ablegen)"))

    exports = config.exports
    if exports is None:
        checks.append(Check("Exports", INFO, "kein Zusatzordner (optional, z. B. Dropbox fürs Handy)"))
    elif exports.is_dir():
        checks.append(Check("Exports", OK, str(exports)))
    else:
        checks.append(Check("Exports", WARN, f"{exports} existiert nicht"))
    return checks


def run_doctor(config: Config, create_dirs: bool = True, cwd: Path | None = None) -> list[Check]:
    return [
        check_python(),
        check_config(config),
        *check_tools(config),
        *check_data_root(config, create=create_dirs, cwd=cwd),
        *check_inbox_exports(config),
    ]


def has_failures(checks: list[Check]) -> bool:
    return any(c.status == FAIL for c in checks)


def format_report(checks: list[Check], version: str) -> str:
    labels = {OK: "[OK]", WARN: "[WARNUNG]", FAIL: "[FEHLER]", INFO: "[INFO]"}
    lines = [f"TT Clipping – Systemcheck (ttclip {version})", ""]
    for c in checks:
        lines.append(f"{labels[c.status]:<10} {c.name:<16} {c.detail}")
    fails = sum(c.status == FAIL for c in checks)
    warns = sum(c.status == WARN for c in checks)
    lines += ["", f"Ergebnis: {fails} Fehler, {warns} Warnung(en)"]
    return "\n".join(lines)
