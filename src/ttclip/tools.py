"""Aufrufe von ffmpeg und ffprobe.

Regel: Werkzeuge werden immer mit einer Argumentliste gestartet, nie über
einen Shell-String. Dateinamen, Metadaten und Transkripte gelangen so nie
in eine Shell.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def find_tool(name: str, override: str | None = None) -> str | None:
    """Pfad zu einem Werkzeug: erst der konfigurierte Pfad, sonst PATH."""
    if override:
        candidate = Path(override).expanduser()
        if candidate.is_file():
            return str(candidate)
        return shutil.which(override)
    return shutil.which(name)


def run_tool(
    exe: str, args: list[str], timeout: float | None = 120
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [exe, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )


def tail(text: str, lines: int = 12) -> str:
    """Letzte Zeilen einer Ausgabe für Fehlermeldungen (begrenzt)."""
    kept = [line for line in text.strip().splitlines() if line.strip()]
    return "\n".join(kept[-lines:])


def version_line(exe: str) -> str | None:
    proc = run_tool(exe, ["-hide_banner", "-version"], timeout=30)
    if proc.returncode != 0 or not proc.stdout:
        return None
    return proc.stdout.splitlines()[0].strip()


def list_capabilities(ffmpeg: str, kind: str) -> set[str]:
    """Namen aus `ffmpeg -encoders` oder `ffmpeg -filters`.

    Jede Listenzeile beginnt mit einem Flag-Block, danach folgt der Name.
    Kopfzeilen erzeugen harmlose Einträge wie "=", die nie abgefragt werden.
    """
    if kind not in ("encoders", "filters"):
        raise ValueError(f"Unbekannte Liste: {kind}")
    proc = run_tool(ffmpeg, ["-hide_banner", f"-{kind}"], timeout=30)
    names: set[str] = set()
    for line in proc.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 2:
            names.add(parts[1])
    return names
