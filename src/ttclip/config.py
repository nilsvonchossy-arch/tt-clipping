"""Lokale Konfiguration aus ttclip.toml mit festen Standardwerten.

Suchreihenfolge: Umgebungsvariable TTCLIP_CONFIG, dann ttclip.toml im
aktuellen Ordner. Fehlt beides, gelten die Standardwerte.
"""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

CONFIG_FILENAME = "ttclip.toml"
ENV_CONFIG = "TTCLIP_CONFIG"
DATA_SUBDIRS = ("inbox", "quellen", "laeufe", "exporte", "referenz")
DEFAULT_MIN_FREE_GB = 50.0


class ConfigError(Exception):
    """Konfiguration ist vorhanden, aber ungültig."""


@dataclass(frozen=True)
class Config:
    data_root: Path
    inbox_path: Path | None  # nur gesetzt, wenn [pfade] inbox konfiguriert ist
    exports: Path | None  # optional, z. B. Dropbox-Ordner für fertige Clips
    min_free_gb: float
    ffmpeg: str | None
    ffprobe: str | None
    source: Path | None  # None = Standardwerte, keine Datei gefunden

    @property
    def data_subdirs(self) -> dict[str, Path]:
        return {name: self.data_root / name for name in DATA_SUBDIRS}

    @property
    def inbox(self) -> Path:
        """Eingang für neue Aufnahmen; Standard ist lokal <daten>\\inbox."""
        return self.inbox_path or self.data_root / "inbox"


def default_data_root() -> Path:
    return Path.home() / "TTClipping-Daten"


def find_config_file(cwd: Path | None = None) -> Path | None:
    env = os.environ.get(ENV_CONFIG)
    if env:
        path = Path(env)
        if not path.is_file():
            raise ConfigError(f"{ENV_CONFIG} zeigt auf eine fehlende Datei: {path}")
        return path
    candidate = (cwd or Path.cwd()) / CONFIG_FILENAME
    return candidate if candidate.is_file() else None


def _optional_path(table: dict, key: str) -> Path | None:
    value = table.get(key)
    if value is None or str(value).strip() == "":
        return None
    if not isinstance(value, str):
        raise ConfigError(f"[pfade] {key} muss ein Text sein, nicht {type(value).__name__}")
    return Path(value).expanduser()


def load_config(path: Path | None = None, cwd: Path | None = None) -> Config:
    source = path if path is not None else find_config_file(cwd)
    raw: dict = {}
    if source is not None:
        try:
            with open(source, "rb") as fh:
                raw = tomllib.load(fh)
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(f"{source} ist kein gültiges TOML: {exc}") from exc

    pfade = raw.get("pfade", {})
    pruefung = raw.get("pruefung", {})
    werkzeuge = raw.get("werkzeuge", {})

    data_root = _optional_path(pfade, "daten") or default_data_root()

    min_free = pruefung.get("min_frei_gb", DEFAULT_MIN_FREE_GB)
    if isinstance(min_free, bool) or not isinstance(min_free, (int, float)) or min_free < 0:
        raise ConfigError("[pruefung] min_frei_gb muss eine Zahl >= 0 sein")

    return Config(
        data_root=data_root,
        inbox_path=_optional_path(pfade, "inbox"),
        exports=_optional_path(pfade, "exports"),
        min_free_gb=float(min_free),
        ffmpeg=werkzeuge.get("ffmpeg") or None,
        ffprobe=werkzeuge.get("ffprobe") or None,
        source=source,
    )
