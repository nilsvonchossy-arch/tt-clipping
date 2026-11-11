from dataclasses import replace

from conftest import requires_ffmpeg

from ttclip.config import load_config
from ttclip.doctor import FAIL, OK, WARN, format_report, has_failures, run_doctor


def _cfg(tmp_path, **changes):
    base = replace(load_config(), data_root=tmp_path / "Daten mit Leerzeichen ä")
    return replace(base, **changes)


def _by_name(checks):
    return {c.name: c for c in checks}


@requires_ffmpeg
def test_doctor_gruen_und_legt_ordner_an(tmp_path):
    cfg = _cfg(tmp_path, min_free_gb=0)
    checks = run_doctor(cfg, cwd=tmp_path)
    assert not has_failures(checks), format_report(checks, "test")
    for sub in ("inbox", "quellen", "laeufe", "exporte", "referenz"):
        assert (cfg.data_root / sub).is_dir()
    named = _by_name(checks)
    assert named["Inbox"].status == OK
    assert named["ffmpeg"].status == OK
    assert named["Encoder"].status == OK
    assert named["Filter"].status == OK
    assert "angelegt" in named["Datenordner"].detail
    # zweiter Lauf: nichts mehr anzulegen
    assert "vorhanden" in _by_name(run_doctor(cfg, cwd=tmp_path))["Datenordner"].detail


def test_nur_pruefen_legt_nichts_an(tmp_path):
    cfg = _cfg(tmp_path)
    checks = run_doctor(cfg, create_dirs=False, cwd=tmp_path)
    assert not cfg.data_root.exists()
    assert _by_name(checks)["Datenordner"].status == WARN


def test_warnt_bei_wenig_speicher(tmp_path):
    checks = run_doctor(_cfg(tmp_path, min_free_gb=10**9), cwd=tmp_path)
    assert _by_name(checks)["Speicher"].status == WARN


def test_warnt_bei_sync_ordner(tmp_path):
    cfg = _cfg(tmp_path, data_root=tmp_path / "Dropbox" / "Daten")
    assert _by_name(run_doctor(cfg, cwd=tmp_path))["Datenordner-Ort"].status == WARN


def test_fehler_wenn_datenordner_im_repo(tmp_path):
    (tmp_path / ".git").mkdir()
    cfg = _cfg(tmp_path, data_root=tmp_path / "daten")
    checks = run_doctor(cfg, cwd=tmp_path)
    assert _by_name(checks)["Datenordner"].status == FAIL
    assert not (tmp_path / "daten").exists()


def test_fehler_bei_fehlendem_ffmpeg(tmp_path):
    missing = str(tmp_path / "gibt-es-nicht" / "ffmpeg.exe")
    cfg = _cfg(tmp_path, ffmpeg=missing, ffprobe=missing)
    named = _by_name(run_doctor(cfg, cwd=tmp_path))
    assert named["ffmpeg"].status == FAIL
    assert named["ffprobe"].status == FAIL
    assert "Encoder" not in named


def test_inbox_standard_ist_lokal_im_datenordner(tmp_path):
    cfg = _cfg(tmp_path)
    assert cfg.inbox == cfg.data_root / "inbox"  # folgt dem Datenordner
    named = _by_name(run_doctor(cfg, cwd=tmp_path))
    assert named["Inbox"].status == OK
    assert named["Exports"].status == "info"


def test_eigene_inbox_und_fehlender_exports_ordner(tmp_path):
    inbox = tmp_path / "Aufnahmen"
    inbox.mkdir()
    cfg = _cfg(tmp_path, inbox_path=inbox, exports=tmp_path / "fehlt")
    named = _by_name(run_doctor(cfg, cwd=tmp_path))
    assert named["Inbox"].status == OK
    assert named["Exports"].status == WARN


def test_warnt_bei_inbox_in_dropbox(tmp_path):
    inbox = tmp_path / "Dropbox" / "inbox"
    inbox.mkdir(parents=True)
    named = _by_name(run_doctor(_cfg(tmp_path, inbox_path=inbox), cwd=tmp_path))
    assert named["Inbox"].status == WARN
    assert "Sync-Ordner" in named["Inbox"].detail


def test_bericht_ist_cp1252_tauglich(tmp_path):
    report = format_report(run_doctor(_cfg(tmp_path), cwd=tmp_path), "test")
    report.encode("cp1252")  # Windows-Konsole bei Umleitung
    assert report.startswith("TT Clipping")
