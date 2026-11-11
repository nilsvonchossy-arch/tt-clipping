"""Phase 2b: Kandidatenentwurf prüfen, Priorität berechnen und unveränderlich versionieren.

Das Ranking selbst schreibt ein Agent nach `prompts/ranking_v1.md` als Entwurf. Dieses Modul
rechnet die Priorität nach BAUPLAN §7, prüft den Entwurf und schreibt `candidates.json`.
"""

from __future__ import annotations

import copy
import re
import tempfile
from pathlib import Path

from ttclip.pipeline import (PipelineError, artifact_dir, discard_staging, load_source, new_version,
                             read_json, sha256_file, write_json)

PROMPT_VERSION = "ranking_v1"
DRAFT_SCHEMA = "ttclip.candidates-draft/1"
SCHEMA = "ttclip.candidates/1"
MANIFEST_SCHEMA = "ttclip.candidates-manifest/1"
TOP_N = 5
# Reihenfolge und Gewichte exakt wie BAUPLAN §7.
WEIGHTS = {"hook": 0.25, "payoff": 0.25, "standalone": 0.20, "surprise": 0.20, "audience": 0.10}
UNCERTAINTY_ORDER = {"low": 0, "medium": 1, "high": 2}
EXCLUSION_RULES = {"rights_not_covered", "misleading_edit", "technically_unusable",
                   "no_understandable_event"}
MIN_CLIP_MS, MAX_CLIP_MS = 5_000, 180_000          # harte Grenzen
TYPICAL_MIN_MS, TYPICAL_MAX_MS = 20_000, 60_000    # außerhalb: nur Warnung
MAX_OVERLAP_RATIO = 0.5
PEAK_EVIDENCE_TOLERANCE_MS = 3_000
EVENT_ID = re.compile(r"E\d{2,3}")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def prompt_path(version: str = PROMPT_VERSION) -> Path:
    return repo_root() / "prompts" / f"{version}.md"


def _weighted(scores: dict, fill: int | None) -> float | None:
    total = 0.0
    for key, weight in WEIGHTS.items():
        value = scores[key]
        if value is None:
            if fill is None:
                return None
            value = fill
        total += weight * value
    return round(25 * total, 2)


def compute_priority(scores: dict) -> dict:
    """`priority` ist `null`, sobald ein Wert `null` ist; Unter-/Obergrenze sind immer gesetzt."""
    return {"priority": _weighted(scores, None), "priority_lower": _weighted(scores, 0),
            "priority_upper": _weighted(scores, 4)}


def sort_key(entry: dict) -> tuple:
    value = entry["priority"] if entry["priority"] is not None else entry["priority_lower"]
    return (-value, UNCERTAINTY_ORDER[entry["uncertainty"]["level"]], entry["start_ms"])


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _norm(text: str) -> str:
    return " ".join(text.casefold().split())


def _segments(windows_doc: dict) -> list[dict]:
    seen, result = set(), []
    for window in windows_doc["windows"]:
        for segment in window["segments"]:
            key = (segment["start_ms"], segment["end_ms"], segment["text"])
            if key not in seen:
                seen.add(key)
                result.append(segment)
    return result


def _check_interval(prefix: str, item: dict, duration_ms: int, errors: list[str]) -> bool:
    start, end = item.get("start_ms"), item.get("end_ms")
    if not (_is_int(start) and _is_int(end)):
        errors.append(f"{prefix}: start_ms/end_ms müssen ganzzahlige Millisekunden sein.")
        return False
    if not 0 <= start < end <= duration_ms:
        errors.append(f"{prefix}: Intervall [{start}, {end}) liegt nicht innerhalb [0, {duration_ms}].")
        return False
    return True


def _check_entry(entry: dict, index: int, *, duration_ms: int, windows_doc: dict,
                 segments: list[dict], errors: list[str], warnings: list[str]) -> None:
    eid = entry.get("event_id")
    prefix = f"Eintrag {index + 1} ({eid})"
    if not isinstance(eid, str) or not EVENT_ID.fullmatch(eid):
        errors.append(f"{prefix}: event_id muss wie E01 aussehen.")
    for key in ("label", "reason"):
        if not isinstance(entry.get(key), str) or not entry[key].strip():
            errors.append(f"{prefix}: {key} fehlt.")
    if not _check_interval(prefix, entry, duration_ms, errors):
        return
    start, end, peak = entry["start_ms"], entry["end_ms"], entry.get("peak_ms")
    if not _is_int(peak) or not start <= peak < end:
        errors.append(f"{prefix}: peak_ms muss ganzzahlig in [start_ms, end_ms) liegen.")
        peak = None
    length = end - start
    if not MIN_CLIP_MS <= length <= MAX_CLIP_MS:
        errors.append(f"{prefix}: Clipdauer {length} ms außerhalb [{MIN_CLIP_MS}, {MAX_CLIP_MS}].")
    elif not TYPICAL_MIN_MS <= length <= TYPICAL_MAX_MS:
        warnings.append(f"{prefix}: Clipdauer {length} ms außerhalb der typischen 20–60 s.")

    scores, reasons = entry.get("scores"), entry.get("score_reasons")
    if not isinstance(scores, dict) or set(scores) != set(WEIGHTS):
        errors.append(f"{prefix}: scores braucht genau {sorted(WEIGHTS)}.")
        scores = None
    else:
        for key, value in scores.items():
            if value is not None and (not _is_int(value) or not 0 <= value <= 4):
                errors.append(f"{prefix}: scores.{key} muss 0–4 oder null sein.")
    if not isinstance(reasons, dict) or set(reasons) != set(WEIGHTS) or not all(
            isinstance(v, str) and v.strip() for v in reasons.values()):
        errors.append(f"{prefix}: score_reasons braucht eine Begründung je Kriterium.")

    uncertainty = entry.get("uncertainty")
    if (not isinstance(uncertainty, dict) or uncertainty.get("level") not in UNCERTAINTY_ORDER
            or not isinstance(uncertainty.get("notes"), list)
            or not all(isinstance(n, str) and n.strip() for n in uncertainty["notes"])):
        errors.append(f"{prefix}: uncertainty braucht level (low/medium/high) und notes.")
    elif scores is not None:
        nulls = [k for k, v in scores.items() if v is None]
        if nulls and uncertainty["level"] == "low":
            errors.append(f"{prefix}: null-Werte {nulls} verlangen uncertainty.level ≥ medium.")
        for key in nulls:
            if not any(key in note for note in uncertainty["notes"]):
                errors.append(f"{prefix}: uncertainty.notes muss das unbeobachtbare Kriterium {key} nennen.")

    window_ids = entry.get("window_ids")
    known = {w["window_id"]: w for w in windows_doc["windows"]}
    if not isinstance(window_ids, list) or not window_ids:
        errors.append(f"{prefix}: window_ids fehlt.")
    else:
        if len(set(window_ids)) != len(window_ids):
            errors.append(f"{prefix}: window_ids enthält Dubletten.")
        for wid in window_ids:
            window = known.get(wid)
            if window is None:
                errors.append(f"{prefix}: unbekanntes Fenster {wid}.")
            elif window["start_ms"] >= end or window["end_ms"] <= start:
                errors.append(f"{prefix}: Fenster {wid} überschneidet den Clip nicht.")
        expected = sorted(w for w, row in known.items() if row["start_ms"] < end and row["end_ms"] > start)
        if sorted(window_ids) != expected:
            errors.append(f"{prefix}: window_ids muss alle überlappenden Fenster nennen: {expected}.")

    evidence = entry.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        errors.append(f"{prefix}: mindestens ein Beleg (evidence) nötig.")
        return
    near_peak = False
    for number, item in enumerate(evidence, 1):
        label = f"{prefix} Beleg {number}"
        if not isinstance(item, dict) or not _check_interval(label, item, duration_ms, errors):
            continue
        if item["start_ms"] < start or item["end_ms"] > end:
            errors.append(f"{label}: liegt nicht innerhalb des Clips.")
        quote = item.get("quote")
        if not isinstance(quote, str) or not _norm(quote):
            errors.append(f"{label}: quote fehlt.")
            continue
        overlapping = [s for s in segments
                       if s["start_ms"] < item["end_ms"] and s["end_ms"] > item["start_ms"]]
        if not any(_norm(quote) in _norm(s["text"]) for s in overlapping):
            errors.append(f"{label}: Zitat steht nicht im Transkript dieses Intervalls: {quote!r}.")
        if peak is not None and (item["start_ms"] - PEAK_EVIDENCE_TOLERANCE_MS <= peak
                                 <= item["end_ms"] + PEAK_EVIDENCE_TOLERANCE_MS):
            near_peak = True
    if peak is not None and not near_peak:
        errors.append(f"{prefix}: kein Beleg innerhalb von 3 s um peak_ms.")


def _overlap_errors(entries: list[dict]) -> list[str]:
    errors = []
    rows = [e for e in entries if _is_int(e.get("start_ms")) and _is_int(e.get("end_ms"))
            and e["start_ms"] < e["end_ms"]]
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            overlap = min(a["end_ms"], b["end_ms"]) - max(a["start_ms"], b["start_ms"])
            shorter = min(a["end_ms"] - a["start_ms"], b["end_ms"] - b["start_ms"])
            if overlap > 0 and overlap > MAX_OVERLAP_RATIO * shorter:
                errors.append(f"Doppeltes Ereignis: {a.get('event_id')} und {b.get('event_id')} "
                              f"überschneiden sich um {overlap} ms.")
    return errors


def validate_draft(draft: dict, *, source: dict, windows_doc: dict) -> tuple[list[str], list[str]]:
    """Prüft einen Entwurf. Gibt (Fehler, Warnungen) zurück; leere Fehlerliste heißt bestanden."""
    errors: list[str] = []
    warnings: list[str] = []
    duration_ms = source["duration_ms"]
    if draft.get("schema") != DRAFT_SCHEMA:
        errors.append(f"schema muss {DRAFT_SCHEMA} sein.")
    if draft.get("source_id") != source["source_id"]:
        errors.append("source_id passt nicht zur Quelle.")
    if draft.get("windows_version") != windows_doc["version"]:
        errors.append("windows_version passt nicht zu den gelesenen Fenstern.")
    if draft.get("prompt_version") != PROMPT_VERSION:
        errors.append(f"prompt_version muss {PROMPT_VERSION} sein.")
    if draft.get("round") not in (1, 2):
        errors.append("round muss 1 oder 2 sein.")
    if not isinstance(draft.get("model"), str) or not draft["model"].strip():
        errors.append("model fehlt.")
    if not _is_int(draft.get("api_calls")) or draft["api_calls"] < 0:
        errors.append("api_calls muss eine ganze Zahl ≥ 0 sein.")
    if not isinstance(draft.get("notes"), list):
        errors.append("notes muss eine Liste sein.")
    for number, item in enumerate(draft.get("excluded") or [], 1):
        label = f"Ausschluss {number}"
        if not isinstance(item, dict):
            errors.append(f"{label}: Objekt erwartet.")
            continue
        _check_interval(label, item, duration_ms, errors)
        if item.get("rule") not in EXCLUSION_RULES:
            errors.append(f"{label}: rule muss eine von {sorted(EXCLUSION_RULES)} sein.")
        if not isinstance(item.get("note"), str) or not item["note"].strip():
            errors.append(f"{label}: note fehlt.")

    ranked = draft.get("ranked")
    if not isinstance(ranked, list) or not ranked:
        errors.append("ranked muss mindestens ein Ereignis enthalten.")
        return errors, warnings
    if not all(isinstance(e, dict) for e in ranked):
        errors.append("ranked darf nur Objekte enthalten.")
        return errors, warnings
    segments = _segments(windows_doc)
    for index, entry in enumerate(ranked):
        _check_entry(entry, index, duration_ms=duration_ms, windows_doc=windows_doc,
                     segments=segments, errors=errors, warnings=warnings)
        why = entry.get("why_not_top5")
        if index < TOP_N and why is not None:
            errors.append(f"Eintrag {index + 1}: why_not_top5 nur ab Platz {TOP_N + 1}.")
        if index >= TOP_N and (not isinstance(why, str) or not why.strip()):
            errors.append(f"Eintrag {index + 1}: why_not_top5 fehlt.")
    ids = [e.get("event_id") for e in ranked]
    if len(set(ids)) != len(ids):
        errors.append("event_id ist nicht eindeutig.")
    errors.extend(_overlap_errors(ranked))
    if not errors:
        enriched = [{**e, **compute_priority(e["scores"])} for e in ranked]
        if [sort_key(e) for e in enriched] != sorted(sort_key(e) for e in enriched):
            errors.append("ranked ist nicht nach Priorität, Unsicherheit und Start sortiert.")
    if len(ranked) < TOP_N:
        warnings.append(f"Weniger als {TOP_N} Ereignisse bewertet.")
    return errors, warnings


def build_candidates(draft: dict, *, version: str) -> dict:
    """Erzeugt das endgültige Dokument aus einem geprüften Entwurf."""
    rows = []
    for rank, entry in enumerate(draft["ranked"], 1):
        row = copy.deepcopy(entry)
        row.update(compute_priority(entry["scores"]))
        rows.append({"candidate_id": f"{version}-c{rank:02d}", "rank": rank, **row})
    return {"schema": SCHEMA, "source_id": draft["source_id"], "version": version,
            "windows_version": draft["windows_version"], "prompt_version": draft["prompt_version"],
            "round": draft["round"], "model": draft["model"], "api_calls": draft["api_calls"],
            "weights": WEIGHTS, "notes": draft["notes"], "excluded": draft.get("excluded") or [],
            "candidates": rows[:TOP_N], "also_considered": rows[TOP_N:]}


def validate_candidates(doc: dict, *, source: dict, windows_doc: dict) -> tuple[list[str], list[str]]:
    """Prüft eine fertige `candidates.json` inklusive nachgerechneter Priorität und Ränge."""
    errors: list[str] = []
    if doc.get("schema") != SCHEMA:
        return [f"schema muss {SCHEMA} sein."], []
    if doc.get("weights") != WEIGHTS:
        errors.append("weights weichen von BAUPLAN §7 ab.")
    rows = list(doc.get("candidates") or []) + list(doc.get("also_considered") or [])
    if len(doc.get("candidates") or []) != min(TOP_N, len(rows)):
        errors.append(f"candidates muss die besten {TOP_N} enthalten.")
    for rank, row in enumerate(rows, 1):
        if row.get("rank") != rank or row.get("candidate_id") != f"{doc.get('version')}-c{rank:02d}":
            errors.append(f"Rang {rank}: rank oder candidate_id stimmt nicht.")
        if isinstance(row.get("scores"), dict) and set(row["scores"]) == set(WEIGHTS):
            expected = compute_priority(row["scores"])
            if any(row.get(k) != v for k, v in expected.items()):
                errors.append(f"Rang {rank}: Priorität falsch berechnet.")
    draft = {"schema": DRAFT_SCHEMA, "ranked": [
        {k: v for k, v in r.items() if k not in ("candidate_id", "rank", "priority", "priority_lower",
                                                 "priority_upper")} for r in rows]}
    draft.update({k: doc.get(k) for k in ("source_id", "windows_version", "prompt_version", "round",
                                          "model", "api_calls", "notes", "excluded")})
    draft_errors, warnings = validate_draft(draft, source=source, windows_doc=windows_doc)
    return errors + draft_errors, warnings


def _load_windows(directory: Path, version: str | None) -> tuple[Path, dict]:
    folder = artifact_dir(directory, "windows", version)
    manifest = read_json(folder / "manifest.json")
    if sha256_file(folder / "windows.json") != manifest["files_sha256"]["windows.json"]:
        raise PipelineError("windows.json passt nicht zum Manifest.")
    return folder, read_json(folder / "windows.json")


def candidates(data_root: Path, source_id: str, draft_path: Path) -> dict:
    """Entwurf prüfen und als neue, unveränderliche Kandidatenversion schreiben."""
    directory, source = load_source(data_root, source_id)
    draft = read_json(draft_path)
    windows_folder, windows_doc = _load_windows(directory, draft.get("windows_version"))
    errors, warnings = validate_draft(draft, source=source, windows_doc=windows_doc)
    if errors:
        raise PipelineError("Entwurf ungültig:\n- " + "\n- ".join(errors))
    prompt = prompt_path(draft["prompt_version"])
    if not prompt.is_file():
        raise PipelineError(f"Prompt nicht gefunden: {prompt}")
    version = new_version()
    doc = build_candidates(draft, version=version)
    parent = directory / "candidates"
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".candidates-", dir=directory))
    try:
        write_json(staging / "candidates.json", doc)
        write_json(staging / "manifest.json", {
            "schema": MANIFEST_SCHEMA, "source_id": source_id, "version": version,
            "prompt_version": draft["prompt_version"], "prompt_sha256": sha256_file(prompt),
            "windows_version": windows_folder.name,
            "windows_sha256": sha256_file(windows_folder / "windows.json"),
            "draft_sha256": sha256_file(draft_path),
            "candidates_sha256": sha256_file(staging / "candidates.json"), "warnings": warnings})
        staging.rename(parent / version)
    finally:
        discard_staging(staging, directory, ".candidates-")
    return {"path": str(parent / version), "version": version,
            "top": [{"rank": c["rank"], "event_id": c["event_id"], "label": c["label"],
                     "start_ms": c["start_ms"], "end_ms": c["end_ms"], "priority": c["priority"]}
                    for c in doc["candidates"]], "warnings": warnings}


def check_candidates(data_root: Path, source_id: str, version: str | None = None) -> dict:
    """Gespeicherte Version erneut prüfen: Hashes, Zeiten, Werte, Duplikate."""
    directory, source = load_source(data_root, source_id)
    folder = artifact_dir(directory, "candidates", version)
    manifest = read_json(folder / "manifest.json")
    errors = []
    if sha256_file(folder / "candidates.json") != manifest.get("candidates_sha256"):
        errors.append("candidates.json passt nicht zum Manifest (verändert?).")
    prompt = prompt_path(manifest.get("prompt_version", PROMPT_VERSION))
    if not prompt.is_file() or sha256_file(prompt) != manifest.get("prompt_sha256"):
        errors.append("Prompt-Datei fehlt oder wurde seit dem Lauf verändert.")
    doc = read_json(folder / "candidates.json")
    _, windows_doc = _load_windows(directory, doc.get("windows_version"))
    if sha256_file(artifact_dir(directory, "windows", doc.get("windows_version")) / "windows.json") \
            != manifest.get("windows_sha256"):
        errors.append("windows.json hat sich seit dem Lauf verändert.")
    more, warnings = validate_candidates(doc, source=source, windows_doc=windows_doc)
    errors.extend(more)
    return {"path": str(folder), "version": folder.name, "ok": not errors, "errors": errors,
            "warnings": warnings, "candidate_count": len(doc.get("candidates") or []),
            "also_considered_count": len(doc.get("also_considered") or [])}
