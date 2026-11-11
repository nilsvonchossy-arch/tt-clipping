"""Gemeinsame Ablage für die lokale Phase-2a-Pipeline (ein Worker)."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


class PipelineError(Exception):
    """Verständlicher Fehler einer Pipeline-Stufe."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> dict:
    try:
        result = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(result, dict):
            raise ValueError("JSON-Objekt erwartet")
        return result
    except (OSError, ValueError) as exc:
        raise PipelineError(f"Artefakt nicht lesbar: {path}: {exc}") from exc


def write_json(path: Path, value: dict) -> None:
    # Exklusiv schreiben: existierende Versionen niemals überschreiben.
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")


def new_version() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f") + "-" + uuid4().hex[:12]


def discard_staging(path: Path, parent: Path, prefix: str) -> None:
    """Nur den selbst angelegten temporären Ordner innerhalb seines Elternordners löschen."""
    if not path.exists():
        return
    resolved = path.resolve()
    if resolved.parent != parent.resolve() or not resolved.name.startswith(prefix) or path.is_symlink():
        raise PipelineError(f"Unsicherer temporärer Pfad, Aufräumen verweigert: {path}")
    shutil.rmtree(resolved)


def source_dir(data_root: Path, source_id: str) -> Path:
    if not re.fullmatch(r"[0-9a-f]{64}-a\d+", source_id):
        raise PipelineError("Ungültige Source-ID; die ID aus `ttclip ingest` verwenden.")
    return data_root / "quellen" / source_id


def load_source(data_root: Path, source_id: str) -> tuple[Path, dict]:
    directory = source_dir(data_root, source_id)
    source = read_json(directory / "source.json")
    if source.get("schema") != "ttclip.source/1" or source.get("source_id") != source_id:
        raise PipelineError("Ungültiges source.json.")
    return directory, source


def artifact_dir(directory: Path, kind: str, version: str | None = None) -> Path:
    if version is not None:
        if not re.fullmatch(r"[0-9]{8}T[0-9]{6}(?:[0-9]{6})?-[0-9a-f]{12}", version):
            raise PipelineError("Ungültige Artefakt-Version.")
        path = directory / kind / version
        if not (path / "manifest.json").is_file():
            raise PipelineError(f"Version nicht gefunden: {path}")
        return path
    versions = sorted(p for p in (directory / kind).glob("*") if (p / "manifest.json").is_file())
    if not versions:
        raise PipelineError(f"Zuerst `ttclip {kind}` ausführen: keine fertige Version vorhanden.")
    return versions[-1]
