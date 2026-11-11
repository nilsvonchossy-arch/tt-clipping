"""Phase 2a: echte synthetische Medien; Whisper in Tests ohne Modell/Netz."""

import json
import time
import wave
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from conftest import FFMPEG, FFPROBE, ffmpeg, requires_ffmpeg
from ttclip.cli import main
from ttclip.ingest import ingest
from ttclip.pipeline import PipelineError, read_json, sha256_file
from ttclip.signals import parse_signals, signals
from ttclip.transcribe import load_audio, resolve_model, transcribe
from ttclip.windows import build_windows, window_ranges, windows


@pytest.fixture
def imported(tmp_path, clip_mit_ton):
    root = tmp_path / "Daten ä mit Leerzeichen"
    result = ingest(clip_mit_ton, root, FFMPEG, FFPROBE)
    directory = Path(result["path"])
    return root, result["source_id"], directory, read_json(directory / "source.json")


@pytest.fixture
def fake_model(tmp_path):
    path = tmp_path / "Modell ü"
    path.mkdir()
    for name in ("model.bin", "tokenizer.json", "config.json"):
        (path / name).write_text(name, encoding="utf-8")
    return path


class FakeWhisper:
    calls = 0

    def __init__(self, path, **kwargs):
        assert kwargs["local_files_only"] is True
        assert kwargs["device"] == "cpu"
        assert kwargs["compute_type"] == "int8"
        FakeWhisper.calls += 1

    def transcribe(self, audio, **kwargs):
        assert audio.dtype.name == "float32" and audio.ndim == 1
        assert len(audio) >= 32000
        assert kwargs == {"language": "de", "beam_size": 5, "word_timestamps": True, "vad_filter": False}
        def generate():
            time.sleep(0.015)  # Messung muss auch die verzögerte Generatorarbeit enthalten.
            yield NS(start=0.1, end=1.8, text=" Hallo Welt", words=[
                NS(start=0.1, end=0.5, word=" Hallo", probability=0.9),
                NS(start=0.8, end=1.8, word=" Welt", probability=0.8)])
        return generate(), NS(language="de")


def run_fake(root, source_id, fake_model, **kwargs):
    return transcribe(root, source_id, model_factory=FakeWhisper, model_path=fake_model, **kwargs)


def test_ingest_hash_audio_and_idempotency(imported, clip_mit_ton):
    root, source_id, directory, source = imported
    assert source["publish_allowed"] is False
    assert source["creator"] is None and source["origin_url"] is None
    assert source["sha256"] == sha256_file(clip_mit_ton) == sha256_file(directory / "original.mp4")
    assert source["timestamps"]["non_monotonic"] == 0
    assert source["timestamps"]["vfr_detected"] is False
    with wave.open(str(directory / "audio.wav")) as wav:
        assert (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) == (16000, 1, 2)
        assert wav.getnframes() == source["duration_ms"] * 16
    before = (directory / "source.json").read_bytes()
    assert ingest(clip_mit_ton, root, FFMPEG, FFPROBE)["cache_hit"] is True
    assert (directory / "source.json").read_bytes() == before


def test_ingest_selects_second_track(tmp_path, mkv_zwei_spuren):
    root = tmp_path / "Spuren ü"
    first = ingest(mkv_zwei_spuren, root, FFMPEG, FFPROBE, audio_track=0)
    second = ingest(mkv_zwei_spuren, root, FFMPEG, FFPROBE, audio_track=1)
    a, b = (read_json(Path(r["path"]) / "source.json") for r in (first, second))
    assert a["sha256"] == b["sha256"]
    assert a["audio_sha256"] != b["audio_sha256"]
    assert (a["audio_stream_index"], b["audio_stream_index"]) == (1, 2)


def test_ingest_actual_vfr(tmp_path, clip_vfr):
    # VFR-Fixture hat keinen Ton: ergänzen, ohne Video neu zu takten.
    path = tmp_path / "VFR ä.mkv"
    ffmpeg("-i", str(clip_vfr), "-f", "lavfi", "-i", "sine=duration=3",
           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", str(path))
    result = ingest(path, tmp_path / "data", FFMPEG, FFPROBE)
    source = read_json(Path(result["path"]) / "source.json")
    assert source["timestamps"]["vfr_detected"] is True
    assert source["timestamps"]["max_delta_ms"] > 1000


@requires_ffmpeg
@pytest.mark.parametrize("offset", [0, 5])
def test_ingest_delayed_audio_preserves_playback_timeline(tmp_path, offset):
    path = tmp_path / "Später Ton ü.mkv"
    ffmpeg("-f", "lavfi", "-i", "testsrc2=size=64x64:rate=10:duration=3",
           "-itsoffset", "1", "-f", "lavfi", "-i", "sine=sample_rate=16000:duration=2",
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-c:a", "pcm_s16le",
           "-output_ts_offset", str(offset), str(path))
    result = ingest(path, tmp_path / "data", FFMPEG, FFPROBE)
    directory = Path(result["path"])
    source = read_json(directory / "source.json")
    import array
    with wave.open(str(directory / "audio.wav")) as wav:
        samples = array.array("h", wav.readframes(wav.getnframes()))
    assert max(abs(s) for s in samples[:15000]) == 0
    assert max(abs(s) for s in samples[17000:25000]) > 1000
    assert source["timeline_origin_pts_ms"] == offset * 1000
    assert source["duration_ms"] == 3000  # Container-Dauer kann End-PTS statt Spieldauer sein.


def test_ingest_rejects_missing_audio_and_invalid_track(tmp_path, clip_ohne_ton, clip_mit_ton):
    for path, track in ((clip_ohne_ton, 0), (clip_mit_ton, -1), (clip_mit_ton, 2)):
        with pytest.raises(PipelineError, match="Tonspur"):
            ingest(path, tmp_path / "data", FFMPEG, FFPROBE, audio_track=track)
    assert not (tmp_path / "data" / "quellen").exists()


def test_ingest_detects_changed_registered_audio(imported, clip_mit_ton):
    root, _, directory, _ = imported
    (directory / "audio.wav").write_bytes(b"changed")
    with pytest.raises(PipelineError, match="verändert"):
        ingest(clip_mit_ton, root, FFMPEG, FFPROBE)


def test_transcribe_timing_cache_and_force(imported, fake_model):
    root, source_id, _, source = imported
    FakeWhisper.calls = 0
    first = run_fake(root, source_id, fake_model)
    transcript = read_json(Path(first["path"]) / "transcript.json")
    assert transcript["segments"][0]["words"][1]["start_ms"] == 800
    assert transcript["segments"][0]["speaker"] is None
    assert first["timing"]["elapsed_seconds"] >= 0.015
    assert first["timing"]["seconds_per_source_hour"] == pytest.approx(
        first["timing"]["elapsed_seconds"] * 3_600_000 / source["duration_ms"], abs=1)
    original = (Path(first["path"]) / "transcript.json").read_bytes()
    second = run_fake(root, source_id, fake_model)
    assert second["cache_hit"] and first["path"] == second["path"] and FakeWhisper.calls == 1
    third = run_fake(root, source_id, fake_model, force=True)
    assert third["path"] != first["path"] and FakeWhisper.calls == 2
    assert (Path(first["path"]) / "transcript.json").read_bytes() == original


def test_transcribe_model_and_option_invalidate_cache(imported, fake_model):
    root, source_id, _, _ = imported
    first = run_fake(root, source_id, fake_model)
    (fake_model / "model.bin").write_bytes(b"new model")
    second = run_fake(root, source_id, fake_model)
    third = run_fake(root, source_id, fake_model, cpu_threads=2)
    assert len({r["path"] for r in (first, second, third)}) == 3


def test_transcribe_rejects_modified_cache_and_audio(imported, fake_model):
    root, source_id, directory, _ = imported
    first = run_fake(root, source_id, fake_model)
    (Path(first["path"]) / "transcript.json").write_text("{}")
    with pytest.raises(PipelineError, match="Cache wurde verändert"):
        run_fake(root, source_id, fake_model)
    assert not run_fake(root, source_id, fake_model, force=True)["cache_hit"]
    (directory / "audio.wav").write_bytes(b"changed")
    with pytest.raises(PipelineError, match="Audio wurde verändert"):
        run_fake(root, source_id, fake_model)


def test_pcm_wav_decoder(tmp_path):
    import numpy as np
    path = tmp_path / "PCM ü.wav"
    with wave.open(str(path), "wb") as wav:
        wav.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
        wav.writeframes(np.array([-32768, 0, 16384, 32767], dtype="<i2").tobytes())
    assert load_audio(path).tolist() == [-1.0, 0.0, 0.5, 32767 / 32768]
    with wave.open(str(path), "wb") as wav:
        wav.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        wav.writeframes(b"\0" * 16)
    with pytest.raises(PipelineError, match="16-kHz"):
        load_audio(path)


def test_transcribe_failure_leaves_no_completed_artifact(imported, fake_model):
    root, source_id, directory, _ = imported
    class BrokenWhisper(FakeWhisper):
        def transcribe(self, *args, **kwargs):
            def fail():
                yield NS(start=0, end=1, text="", words=[])
                raise RuntimeError("Abbruch")
            return fail(), NS(language="de")
    with pytest.raises(RuntimeError, match="Abbruch"):
        transcribe(root, source_id, model_path=fake_model, model_factory=BrokenWhisper)
    assert not list(directory.glob("transcribe/*/manifest.json"))
    assert not list(directory.glob(".transcribe-*"))


def test_missing_model_never_downloads(tmp_path, monkeypatch):
    import faster_whisper.utils
    def local_only(*args, **kwargs):
        assert kwargs["local_files_only"] is True
        raise FileNotFoundError("offline")
    monkeypatch.setattr(faster_whisper.utils, "download_model", local_only)
    with pytest.raises(PipelineError, match="Nutzer fragen"):
        resolve_model(tmp_path, "medium")


def test_incomplete_model_never_loads_tokenizer_from_network(tmp_path, monkeypatch):
    import faster_whisper.utils
    monkeypatch.setattr(faster_whisper.utils, "download_model", lambda *a, **kw: str(tmp_path))
    (tmp_path / "model.bin").write_bytes(b"model")
    (tmp_path / "config.json").write_text("{}")
    with pytest.raises(PipelineError, match="tokenizer.json"):
        resolve_model(tmp_path, "small")


@requires_ffmpeg
def test_signals_loudness_and_silence(tmp_path):
    video = tmp_path / "Laut leise ü.mkv"
    ffmpeg("-f", "lavfi", "-i", "testsrc2=size=64x64:rate=10:duration=3",
           "-f", "lavfi", "-i", "sine=sample_rate=16000:duration=3",
           "-af", "volume=enable='between(t,1,2)':volume=0", "-c:v", "libx264",
           "-c:a", "pcm_s16le", str(video))
    result = ingest(video, tmp_path / "data", FFMPEG, FFPROBE)
    output = signals(tmp_path / "data", result["source_id"], FFMPEG)
    data = read_json(Path(output["path"]) / "signals.json")
    assert len(data["loudness"]) == 30
    assert all(s["momentary_lufs"] is None for s in data["loudness"][:3])
    assert data["loudness"][4]["momentary_lufs"] > -30
    assert data["chat"] is None
    assert len(data["pauses"]) == 1
    assert 950 <= data["pauses"][0]["start_ms"] <= 1100
    assert 1950 <= data["pauses"][0]["end_ms"] <= 2100
    again = signals(tmp_path / "data", result["source_id"], FFMPEG)
    assert again["path"] != output["path"]


def test_parse_trailing_silence():
    loudness, pauses = parse_signals("frame:0 pts:0 pts_time:0\nlavfi.r128.M=-120.691\n"
                                    "silence_start: 0\n", 2000)
    assert loudness[0]["momentary_lufs"] is None
    assert pauses == [{"start_ms": 0, "end_ms": 2000}]


@pytest.mark.parametrize("duration,expected", [(1, [(0, 1)]), (90_000, [(0, 90_000)]),
    (100_000, [(0, 90_000), (75_000, 100_000)]),
    (165_000, [(0, 90_000), (75_000, 165_000)])])
def test_window_ranges(duration, expected):
    assert list(window_ranges(duration)) == expected


def test_windows_boundaries_and_source_times():
    transcript = {"segments": [{"start_ms": 74_000, "end_ms": 91_000, "text": "unused",
        "speaker": None, "words": [
            {"start_ms": 74_000, "end_ms": 75_000, "text": " davor"},
            {"start_ms": 75_000, "end_ms": 76_000, "text": " überlappt"},
            {"start_ms": 90_000, "end_ms": 91_000, "text": " danach"}]}]}
    signal_data = {"loudness": [], "pauses": [{"start_ms": 80_000, "end_ms": 95_000}]}
    a, b = build_windows(100_000, transcript, signal_data)
    assert a["segments"][0]["text"] == " davor überlappt"
    assert b["segments"][0]["text"] == " überlappt danach"
    assert b["segments"][0]["start_ms"] == 75_000  # nicht Fenster-lokal 0
    assert a["signals"]["pauses"][0]["end_ms"] == 90_000
    assert a["signals"]["max_momentary_lufs"] is None


def test_pipeline_to_windows_versions_and_tamper_check(imported, fake_model):
    root, source_id, directory, _ = imported
    transcript = run_fake(root, source_id, fake_model)
    signal_result = signals(root, source_id, FFMPEG)
    first = windows(root, source_id, transcript_version=transcript["version"],
                    signals_version=signal_result["version"])
    output = Path(first["path"])
    assert first["window_count"] == 1
    text = (output / "w0001.txt").read_text(encoding="utf-8")
    assert "[100, 1800) ms" in text and "Hallo Welt" in text
    assert source_id in text
    manifest = read_json(output / "manifest.json")
    for name, digest in manifest["files_sha256"].items():
        assert sha256_file(output / name) == digest
    second = windows(root, source_id)
    assert first["path"] != second["path"]
    assert read_json(Path(second["path"]) / "manifest.json")["transcript_version"] == transcript["version"]
    (Path(transcript["path"]) / "transcript.json").write_text("{}")
    with pytest.raises(PipelineError, match="verändert"):
        windows(root, source_id)


def test_invalid_source_id_and_missing_prerequisites(imported):
    root, source_id, _, _ = imported
    with pytest.raises(PipelineError, match="Source-ID"):
        windows(root, "../../outside")
    with pytest.raises(PipelineError, match="Zuerst"):
        windows(root, source_id)
    with pytest.raises(PipelineError, match="Version"):
        windows(root, source_id, transcript_version="../../outside")


def test_latest_version_is_latest_completed_transcript(imported, fake_model):
    root, source_id, _, _ = imported
    first = run_fake(root, source_id, fake_model)
    second = run_fake(root, source_id, fake_model, force=True)
    signals(root, source_id, FFMPEG)
    result = windows(root, source_id)
    assert read_json(Path(result["path"]) / "manifest.json")["transcript_version"] == second["version"]
    result = windows(root, source_id, transcript_version=first["version"])
    assert read_json(Path(result["path"]) / "manifest.json")["transcript_version"] == first["version"]


def test_ingest_failed_extraction_does_not_register_source(tmp_path, clip_mit_ton, monkeypatch):
    import ttclip.ingest as module
    monkeypatch.setattr(module, "run_tool", lambda *a, **kw: NS(returncode=1, stderr="synthetischer Fehler"))
    root = tmp_path / "data"
    with pytest.raises(PipelineError, match="Extraktion fehlgeschlagen"):
        ingest(clip_mit_ton, root, FFMPEG, FFPROBE)
    assert list((root / "quellen").iterdir()) == []


def test_cli_full_pipeline(tmp_path, clip_mit_ton, fake_model, monkeypatch, capsys):
    config = tmp_path / "ttclip.toml"
    config.write_text(f"[pfade]\ndaten = '{tmp_path / 'Daten ü'}'\n", encoding="utf-8")
    prefix = ["--config", str(config)]
    assert main([*prefix, "ingest", str(clip_mit_ton)]) == 0
    source_id = json.loads(capsys.readouterr().out)["source_id"]
    import ttclip.transcribe as module
    original = module.transcribe
    monkeypatch.setattr(module, "transcribe", lambda *a, **kw: original(
        *a, **kw, model_path=fake_model, model_factory=FakeWhisper))
    assert main([*prefix, "transcribe", source_id]) == 0
    json.loads(capsys.readouterr().out)
    assert main([*prefix, "signals", source_id]) == 0
    json.loads(capsys.readouterr().out)
    assert main([*prefix, "windows", source_id]) == 0
    assert json.loads(capsys.readouterr().out)["window_count"] == 1


@requires_ffmpeg
def test_cli_error_is_actionable(tmp_path, clip_ohne_ton, capsys):
    assert main(["ingest", str(clip_ohne_ton)]) == 1
    assert "Tonspur" in capsys.readouterr().err
    assert main(["windows", "../escape"]) == 1
    assert "Source-ID" in capsys.readouterr().err
