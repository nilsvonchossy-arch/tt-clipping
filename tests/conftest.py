"""Synthetische Testmedien – erzeugt mit ffmpeg, nie echte VODs.

Die Ordner- und Dateinamen enthalten absichtlich Leerzeichen und Umlaute,
um Windows-Pfade realistisch zu prüfen.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")
HAS_FFMPEG = bool(FFMPEG and FFPROBE)

requires_ffmpeg = pytest.mark.skipif(not HAS_FFMPEG, reason="ffmpeg/ffprobe nicht im PATH")


def ffmpeg(*args: str) -> None:
    assert FFMPEG
    subprocess.run(
        [FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *args],
        check=True,
        capture_output=True,
    )


@pytest.fixture(autouse=True)
def _isolate_config(monkeypatch, tmp_path):
    """Kein Test liest die echte ttclip.toml oder legt Ordner im Benutzerordner an."""
    monkeypatch.delenv("TTCLIP_CONFIG", raising=False)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path / "home"))
    monkeypatch.chdir(tmp_path)


@pytest.fixture(scope="session")
def media_dir(tmp_path_factory) -> Path:
    if not HAS_FFMPEG:
        pytest.skip("ffmpeg/ffprobe nicht im PATH")
    d = tmp_path_factory.mktemp("medien") / "Test Ordner äöü"
    d.mkdir()
    return d


@pytest.fixture(scope="session")
def ffprobe_exe() -> str:
    if not FFPROBE:
        pytest.skip("ffprobe nicht im PATH")
    return FFPROBE


@pytest.fixture(scope="session")
def clip_mit_ton(media_dir) -> Path:
    """2 s, 320x240, 30 fps konstant, 440-Hz-Ton, 48 kHz."""
    out = media_dir / "Probe Clip ö.mp4"
    ffmpeg(
        "-f", "lavfi", "-i", "testsrc2=size=320x240:rate=30:duration=2",
        "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=2",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
        str(out),
    )
    return out


@pytest.fixture(scope="session")
def clip_ohne_ton(media_dir) -> Path:
    out = media_dir / "ohne Ton.mp4"
    ffmpeg(
        "-f", "lavfi", "-i", "testsrc2=size=320x240:rate=30:duration=2",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an",
        str(out),
    )
    return out


@pytest.fixture(scope="session")
def mkv_zwei_spuren(media_dir) -> Path:
    """Wie eine OBS-Aufnahme mit getrennten Spuren für Mikrofon und Spiel."""
    out = media_dir / "Zwei Spuren.mkv"
    ffmpeg(
        "-f", "lavfi", "-i", "testsrc2=size=320x240:rate=30:duration=2",
        "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
        "-f", "lavfi", "-i", "sine=frequency=880:duration=2",
        "-map", "0:v", "-map", "1:a", "-map", "2:a",
        "-metadata:s:a:0", "title=Mikrofon", "-metadata:s:a:1", "title=Spiel",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
        str(out),
    )
    return out


@pytest.fixture(scope="session")
def clip_vfr(media_dir) -> Path:
    """Variable Bildrate: Frames 20–50 fehlen, Zeitstempel bleiben erhalten."""
    out = media_dir / "variable Bildrate.mp4"
    ffmpeg(
        "-f", "lavfi", "-i", "testsrc2=size=320x240:rate=30:duration=3",
        "-vf", "select='not(between(n,20,50))'", "-fps_mode", "vfr",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        str(out),
    )
    return out


@pytest.fixture(scope="session")
def clip_kaputt(media_dir, clip_mit_ton) -> Path:
    """Abgeschnittene MP4 ohne moov-Atom, wie ein abgebrochener Download."""
    out = media_dir / "abgebrochen.mp4"
    out.write_bytes(clip_mit_ton.read_bytes()[:3000])
    return out
