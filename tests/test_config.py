from pathlib import Path

import pytest

from ttclip.config import DATA_SUBDIRS, ConfigError, load_config


def test_standardwerte_ohne_datei(tmp_path):
    cfg = load_config()
    assert cfg.source is None
    assert cfg.data_root == tmp_path / "home" / "TTClipping-Daten"
    assert cfg.inbox == cfg.data_root / "inbox"
    assert cfg.exports is None
    assert cfg.min_free_gb == 50.0
    assert set(cfg.data_subdirs) == set(DATA_SUBDIRS)


def test_liest_ttclip_toml_im_aktuellen_ordner(tmp_path):
    (tmp_path / "ttclip.toml").write_text(
        "[pfade]\n"
        "daten = 'D:\\Daten mit Leerzeichen\\TT Clipping äö'\n"
        "inbox = 'C:\\Users\\x\\Dropbox\\TT-Clipping\\inbox'\n"
        "[pruefung]\nmin_frei_gb = 10\n",
        encoding="utf-8",
    )
    cfg = load_config()
    assert cfg.source == tmp_path / "ttclip.toml"
    assert cfg.data_root == Path("D:\\Daten mit Leerzeichen\\TT Clipping äö")
    assert cfg.inbox == Path("C:\\Users\\x\\Dropbox\\TT-Clipping\\inbox")
    assert cfg.exports is None
    assert cfg.min_free_gb == 10.0


def test_umgebungsvariable_hat_vorrang(tmp_path, monkeypatch):
    (tmp_path / "ttclip.toml").write_text("[pfade]\ndaten = 'A'\n", encoding="utf-8")
    other = tmp_path / "anders.toml"
    other.write_text("[pfade]\ndaten = 'B'\n", encoding="utf-8")
    monkeypatch.setenv("TTCLIP_CONFIG", str(other))
    assert load_config().data_root == Path("B")


def test_umgebungsvariable_auf_fehlende_datei(tmp_path, monkeypatch):
    monkeypatch.setenv("TTCLIP_CONFIG", str(tmp_path / "fehlt.toml"))
    with pytest.raises(ConfigError, match="fehlende Datei"):
        load_config()


def test_ungueltiges_toml(tmp_path):
    (tmp_path / "ttclip.toml").write_text("[pfade\ndaten = \n", encoding="utf-8")
    with pytest.raises(ConfigError, match="kein gültiges TOML"):
        load_config()


@pytest.mark.parametrize("value", ["-1", "'viel'", "true"])
def test_ungueltiger_speicherwert(tmp_path, value):
    (tmp_path / "ttclip.toml").write_text(f"[pruefung]\nmin_frei_gb = {value}\n", encoding="utf-8")
    with pytest.raises(ConfigError, match="min_frei_gb"):
        load_config()


def test_beispielkonfiguration_ist_gueltig():
    example = Path(__file__).resolve().parents[1] / "ttclip.example.toml"
    cfg = load_config(example)
    assert cfg.data_root.name == "TTClipping-Daten"
    assert cfg.inbox == cfg.data_root / "inbox"  # große Aufnahmen bleiben lokal
    assert cfg.min_free_gb == 50.0
