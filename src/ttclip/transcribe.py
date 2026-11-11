"""CPU/int8, Deutsch, Wortzeiten. Modellzugriff ausschließlich lokal."""

from __future__ import annotations

import importlib.metadata
import platform
import tempfile
import time
import wave
from pathlib import Path

from ttclip.pipeline import (PipelineError, discard_staging, load_source, new_version, read_json,
                             sha256_file, write_json)
from ttclip.probe import seconds_to_ms

TRANSCRIBE_RULE = "cpu-int8-de-words/1"


def load_audio(path: Path):
    """Eigenes normalisiertes PCM-WAV lesen; keine zweite Decoder-Abhängigkeit."""
    import numpy as np
    with wave.open(str(path), "rb") as wav:
        if (wav.getnchannels(), wav.getframerate(), wav.getsampwidth()) != (1, 16000, 2):
            raise PipelineError("Transkription benötigt 16-kHz-Mono-PCM16 aus `ttclip ingest`.")
        return np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2").astype(np.float32) / 32768.0


def resolve_model(data_root: Path, model: str) -> Path:
    from faster_whisper.utils import download_model

    try:
        path = Path(download_model(model, cache_dir=str(data_root / "modelle"), local_files_only=True))
    except Exception as exc:
        raise PipelineError(f"Modell {model} fehlt im lokalen Cache. Vor einem Download Nutzer fragen.") from exc
    # faster-whisper lädt bei fehlendem Tokenizer sonst ersatzweise einen aus dem Netz.
    for name in ("model.bin", "config.json", "tokenizer.json"):
        if not (path / name).is_file():
            raise PipelineError(f"Lokales Modell unvollständig ({name}); kein automatischer Download.")
    return path


def _interval(start, end, duration: int) -> tuple[int, int]:
    start_ms, end_ms = seconds_to_ms(start), seconds_to_ms(end)
    if start_ms is None or end_ms is None or start_ms < 0 or end_ms < start_ms:
        raise PipelineError("Transkript enthält ungültige Zeiten.")
    # Whisper kann am Audiostrand wenige ms überstehen. Nicht auf stille 0 setzen.
    return min(start_ms, duration), min(end_ms, duration)


def transcribe(data_root: Path, source_id: str, *, model: str = "small", force: bool = False,
               cpu_threads: int = 4, model_factory=None, model_path: Path | None = None,
               progress=None) -> dict:
    directory, source = load_source(data_root, source_id)
    audio = directory / source["audio_file"]
    if sha256_file(audio) != source["audio_sha256"]:
        raise PipelineError("Audio wurde verändert; Cache und Transkription gesperrt.")
    local_model = model_path or resolve_model(data_root, model)
    model_hash = sha256_file(local_model / "model.bin")
    signature = {"rule": TRANSCRIBE_RULE, "model": model, "model_sha256": model_hash,
                 "tokenizer_sha256": sha256_file(local_model / "tokenizer.json"),
                 "config_sha256": sha256_file(local_model / "config.json"),
                 "faster_whisper_version": importlib.metadata.version("faster-whisper"),
                 "ctranslate2_version": importlib.metadata.version("ctranslate2"),
                 "audio_sha256": source["audio_sha256"], "audio_track": source["audio_track"],
                 "language": "de", "device": "cpu", "compute_type": "int8",
                 "cpu_threads": cpu_threads, "beam_size": 5, "word_timestamps": True,
                 "vad_filter": False}
    parent = directory / "transcribe"
    if not force:
        for manifest in sorted(parent.glob("*/manifest.json"), reverse=True):
            previous = read_json(manifest)
            if previous.get("signature") == signature:
                if sha256_file(manifest.parent / "transcript.json") != previous["transcript_sha256"]:
                    raise PipelineError("Transkript im Cache wurde verändert; --force für neue Version verwenden.")
                return {"path": str(manifest.parent), "cache_hit": True,
                        "timing": previous["timing"], "version": previous["version"]}
    if model_factory is None:
        from faster_whisper import WhisperModel
        model_factory = WhisperModel
    version = new_version()
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".transcribe-", dir=directory))
    try:
        started = time.perf_counter()
        samples = load_audio(audio)
        engine = model_factory(str(local_model), device="cpu", compute_type="int8",
                               cpu_threads=cpu_threads, local_files_only=True)
        segments, info = engine.transcribe(samples, language="de", beam_size=5,
                                            word_timestamps=True, vad_filter=False)
        rows = []
        for segment in segments:  # Generator vollständig verbrauchen, erst dann Uhr stoppen.
            start, end = _interval(segment.start, segment.end, source["duration_ms"])
            words = None if segment.words is None else [
                {"start_ms": a, "end_ms": b, "text": word.word, "probability": word.probability}
                for word in segment.words
                for a, b in [_interval(word.start, word.end, source["duration_ms"])] if b > a
            ]
            if end > start:
                rows.append({"start_ms": start, "end_ms": end, "text": segment.text,
                             "words": words, "speaker": None})
            if progress:
                progress(end, source["duration_ms"])
        elapsed = time.perf_counter() - started
        timing = {"elapsed_seconds": round(elapsed, 3), "source_duration_ms": source["duration_ms"],
                  "seconds_per_source_hour": round(elapsed * 3_600_000 / source["duration_ms"], 3),
                  "includes": "model_load + audio_decode + complete_inference; excludes download/hash/cache",
                  "machine": platform.node(), "processor": platform.processor() or None}
        transcript = {"schema": "ttclip.transcript/1", "source_id": source_id, "version": version,
                      "model_revision": local_model.name, "signature": signature,
                      "language": info.language, "timing": timing, "segments": rows}
        write_json(staging / "transcript.json", transcript)
        write_json(staging / "manifest.json", {**{k: v for k, v in transcript.items() if k != "segments"},
                                              "transcript_sha256": sha256_file(staging / "transcript.json")})
        staging.rename(parent / version)
    finally:
        discard_staging(staging, directory, ".transcribe-")
    return {"path": str(parent / version), "cache_hit": False, "timing": timing, "version": version}
