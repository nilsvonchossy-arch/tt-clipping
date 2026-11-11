import json

import pytest
from conftest import requires_ffmpeg

from ttclip import __version__
from ttclip.cli import main


@pytest.fixture
def cfg_file(tmp_path):
    path = tmp_path / "ttclip.toml"
    path.write_text(
        f"[pfade]\ndaten = '{tmp_path / 'Daten ä'}'\n[pruefung]\nmin_frei_gb = 0\n",
        encoding="utf-8",
    )
    return path


def test_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


@requires_ffmpeg
def test_doctor_text(cfg_file, capsys):
    assert main(["--config", str(cfg_file), "doctor"]) == 0
    out = capsys.readouterr().out
    assert "Systemcheck" in out and "[OK]" in out and "0 Fehler" in out


@requires_ffmpeg
def test_doctor_json(cfg_file, capsys):
    assert main(["--config", str(cfg_file), "doctor", "--json"]) == 0
    checks = json.loads(capsys.readouterr().out)
    assert {c["name"] for c in checks} >= {"Python", "ffmpeg", "ffprobe", "Datenordner"}


def test_doctor_findet_ttclip_toml_im_aktuellen_ordner(cfg_file, capsys):
    main(["doctor", "--nur-pruefen"])
    assert str(cfg_file) in capsys.readouterr().out


def test_kaputte_konfiguration(tmp_path, capsys):
    bad = tmp_path / "kaputt.toml"
    bad.write_text("[pfade\n", encoding="utf-8")
    assert main(["--config", str(bad), "doctor"]) == 2
    assert "Konfiguration" in capsys.readouterr().err


def test_probe_json(clip_mit_ton, capsys):
    assert main(["probe", str(clip_mit_ton)]) == 0
    data = json.loads(capsys.readouterr().out)
    assert isinstance(data["duration_ms"], int)
    assert data["video"][0]["width"] == 320


@requires_ffmpeg
def test_probe_fehlende_datei(tmp_path, capsys):
    assert main(["probe", str(tmp_path / "fehlt.mp4")]) == 1
    assert "nicht gefunden" in capsys.readouterr().err


def test_ohne_befehl_zeigt_nutzung(capsys):
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2
