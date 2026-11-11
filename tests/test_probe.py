from fractions import Fraction

import pytest

from ttclip.probe import ProbeError, parse_rate, probe_file, seconds_to_ms


# --- reine Hilfsfunktionen -------------------------------------------------

@pytest.mark.parametrize(
    ("value", "expected"),
    [("2.023000", 2023), ("0.0005", 1), ("0.0004", 0), ("12", 12000), (None, None), ("N/A", None), ("nan", None)],
)
def test_seconds_to_ms(value, expected):
    assert seconds_to_ms(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [("30/1", Fraction(30)), ("30000/1001", Fraction(30000, 1001)), ("0/0", None), ("", None), (None, None), ("x/y", None)],
)
def test_parse_rate(value, expected):
    assert parse_rate(value) == expected


# --- echte Dateien (synthetisch) -------------------------------------------

def test_probe_clip_mit_ton(clip_mit_ton, ffprobe_exe):
    r = probe_file(clip_mit_ton, ffprobe_exe)
    assert r["schema"] == "ttclip.probe/1"
    assert "äöü" in r["path"] and "ö.mp4" in r["path"]
    assert isinstance(r["duration_ms"], int)
    assert 1950 <= r["duration_ms"] <= 2100
    assert r["start_ms"] == 0
    (v,) = r["video"]
    assert (v["codec"], v["width"], v["height"], v["fps"]) == ("h264", 320, 240, 30.0)
    assert v["vfr_suspected"] is False
    (a,) = r["audio"]
    assert a["codec"] == "aac" and a["sample_rate"] == 48000
    assert r["warnings"] == []


def test_probe_ohne_ton_warnt(clip_ohne_ton, ffprobe_exe):
    r = probe_file(clip_ohne_ton, ffprobe_exe)
    assert r["audio"] == []
    assert any("Keine Tonspur" in w for w in r["warnings"])


def test_probe_mkv_zwei_tonspuren(mkv_zwei_spuren, ffprobe_exe):
    r = probe_file(mkv_zwei_spuren, ffprobe_exe)
    assert r["container"].startswith("matroska")
    assert [a["title"] for a in r["audio"]] == ["Mikrofon", "Spiel"]
    assert [a["index"] for a in r["audio"]] == [1, 2]


def test_probe_erkennt_variable_bildrate(clip_vfr, ffprobe_exe):
    r = probe_file(clip_vfr, ffprobe_exe)
    (v,) = r["video"]
    assert v["vfr_suspected"] is True
    assert any("Bildrate schwankt" in w for w in r["warnings"])


def test_probe_fehlende_datei(tmp_path, ffprobe_exe):
    with pytest.raises(ProbeError, match="nicht gefunden"):
        probe_file(tmp_path / "gibt es nicht.mp4", ffprobe_exe)


def test_probe_ordner_statt_datei(tmp_path, ffprobe_exe):
    with pytest.raises(ProbeError, match="Kein Dateipfad"):
        probe_file(tmp_path, ffprobe_exe)


def test_probe_kaputte_datei(clip_kaputt, ffprobe_exe):
    with pytest.raises(ProbeError, match="nicht lesen"):
        probe_file(clip_kaputt, ffprobe_exe)


def test_probe_veraendert_original_nicht(clip_mit_ton, ffprobe_exe):
    before = clip_mit_ton.read_bytes()
    probe_file(clip_mit_ton, ffprobe_exe)
    assert clip_mit_ton.read_bytes() == before
