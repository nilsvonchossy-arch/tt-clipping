"""Phase 2b Runde 2: Regeln von `ranking_v2`, nur mit synthetischen Daten.

Prüft auch, dass Runde-1-Entwürfe (`ranking_v1`) unverändert behandelt werden.
"""

import copy
import hashlib
import json
from pathlib import Path

import pytest

import test_ranking as legacy
from ttclip.pipeline import PipelineError, read_json
from ttclip.ranking import (EXAMPLES_VERSION, PROMPT_V2, PROMPT_VERSION, WEIGHTS, candidates,
                            check_candidates, examples_path, expected_order, prompt_path)

RANKING_V1_SHA256 = "92ae08c189e0be67bf2a7d5ef96c5749f2535c0c29ce33eea32b3a2e81473b23"


def _v2_fields(entry):
    entry.update(event_kind="humor",
                 narrative={"setup": "Anlass", "progression": "Entwicklung", "resolution": "Auflösung"},
                 boundary_notes={"start": "erster Satz", "end": "nach der Pointe"},
                 asr_caveats=[], variant_of=None, variant_reason=None, length_reason=None)
    return entry


@pytest.fixture
def local_input(tmp_path):
    path = tmp_path / "Referenz ä" / "beispiele lokal.json"
    path.parent.mkdir()
    path.write_text('{"beispiel": 1}', encoding="utf-8")
    return path


def _v2(local_path: Path | None = None):
    draft = legacy._null_draft()
    draft.update(prompt_version=PROMPT_V2, round=2, examples_version=EXAMPLES_VERSION,
                 rule_changes=["Länge über 60 s mit Begründung erlaubt."],
                 local_inputs_read=[{"path": str(local_path or "C:/nicht/vorhanden.json"),
                                     "sha256": hashlib.sha256(local_path.read_bytes()).hexdigest()
                                     if local_path else "0" * 64, "role": "Beispiele"}])
    for entry in draft["ranked"]:
        _v2_fields(entry)
    return draft


def _variant(draft):
    """Kurze Fassung E03 innerhalb von E01, als Variante verbunden."""
    child = copy.deepcopy(draft["ranked"][0])
    child.update(event_id="E03", start_ms=19_000, end_ms=33_000, variant_of="E01",
                 variant_reason="Kurzfassung ab der Polizei.", why_not_top5="gleiches Ereignis wie E01")
    child["evidence"] = [{"start_ms": 20_000, "end_ms": 22_000, "quote": "die Polizei!"},
                         {"start_ms": 30_000, "end_ms": 32_500, "quote": "geschafft"}]
    draft["ranked"].append(child)
    return draft


def validate(draft):
    return legacy._validate(draft)


# --- Runde 1 bleibt unverändert -------------------------------------------------------------

def test_ranking_v1_prompt_is_unchanged():
    """Der Runde-1-Prompt darf nie verändert werden; sein Hash steht im Runde-1-Manifest."""
    assert hashlib.sha256(prompt_path(PROMPT_VERSION).read_bytes()).hexdigest() == RANKING_V1_SHA256


def test_v1_draft_still_rejects_v2_features():
    draft = _variant(legacy._null_draft())
    draft["ranked"][2].pop("variant_of")
    errors, _ = validate(draft)
    assert any("Doppeltes Ereignis: E01 und E03" in e for e in errors)
    draft = legacy._null_draft()
    draft["ranked"][0]["peak_ms"] = None
    assert any("peak_ms muss ganzzahlig" in e for e in validate(draft)[0])


def test_v1_long_clip_only_warns_and_needs_no_new_fields():
    draft = legacy._null_draft()
    entry = draft["ranked"][0]
    entry.update(start_ms=0, end_ms=90_000, window_ids=["w0001", "w0002"])
    errors, warnings = validate(draft)
    assert errors == []
    assert any("typischen 20–60 s" in w and "Eintrag 1" in w for w in warnings)


def test_v1_candidates_manifest_has_no_example_fields(data_root, tmp_path):
    path = tmp_path / "v1.json"
    path.write_text(json.dumps(legacy._null_draft()), encoding="utf-8")
    folder = Path(candidates(data_root, legacy.SOURCE_ID, path)["path"])
    manifest = read_json(folder / "manifest.json")
    assert "examples_sha256" not in manifest and "local_inputs_read" not in manifest
    assert "examples_version" not in read_json(folder / "candidates.json")


data_root = legacy.data_root  # Fixture wiederverwenden


# --- Runde 2: gültige Fälle -------------------------------------------------------------------

def test_v2_prompt_and_examples_exist_without_raw_transcripts():
    prompt = prompt_path(PROMPT_V2).read_text(encoding="utf-8")
    examples = examples_path().read_text(encoding="utf-8")
    for needle in ("BAUPLAN §7", "variant_of", "peak_ms: null", "length_reason", "boundary_notes",
                   "asr_caveats", "Titel externer Werkzeuge sind keine Inhaltsbelege"):
        assert needle in prompt
    assert "positive Momente" in examples and "wrong_crop" in examples
    assert "beobachtete Werkzeugauswahl" in examples
    # Keine Quellzeiten im Format mm:ss oder hh:mm:ss und keine ms-Zeitstempel im Repo.
    import re
    assert not re.search(r"\b\d{1,2}:\d{2}(:\d{2})?\b", examples)
    assert not re.search(r"\b\d{5,7}\b", examples.replace("2026", ""))


def test_v2_valid_draft_passes(local_input):
    errors, warnings = validate(_v2(local_input))
    assert errors == []
    assert any("unter typischen 20 s" in w for w in warnings)


def test_v2_variant_is_allowed_and_kept_out_of_top5(local_input):
    draft = _variant(_v2(local_input))
    errors, _ = validate(draft)
    assert errors == []
    assert expected_order(draft["ranked"]) == ["E01", "E02", "E03"]


def test_v2_top5_holds_one_version_per_event(local_input):
    draft = _v2(local_input)
    base = draft["ranked"][1]
    for number in range(4, 9):                       # fünf weitere, schwächere Ereignisse
        extra = copy.deepcopy(base)
        extra.update(event_id=f"E{number:02d}", start_ms=120_000 + number * 6_000,
                     end_ms=125_500 + number * 6_000, peak_ms=None, window_ids=["w0002"],
                     evidence=[{"start_ms": 170_000, "end_ms": 172_000, "quote": "Tschüss"}])
        extra["scores"] = dict.fromkeys(WEIGHTS, 1)
        extra["uncertainty"] = {"level": "medium", "notes": ["peak_ms nur im Bild"]}
        draft["ranked"].append(extra)
    draft = _variant(draft)  # Variante E03 mit der höchsten Priorität aller Einträge
    draft["ranked"][-1]["scores"] = dict.fromkeys(WEIGHTS, 4)
    order = expected_order(draft["ranked"])
    # Die Variante führt; ihre Elternfassung E01 rutscht hinter alle anderen Gruppen.
    assert order[:5] == ["E03", "E02", "E04", "E05", "E06"]
    assert order[5:] == ["E01", "E07", "E08"]


def test_v2_null_peak_with_note_is_allowed(local_input):
    draft = _v2(local_input)
    entry = draft["ranked"][1]
    entry["peak_ms"] = None
    entry["uncertainty"]["notes"].append("peak_ms nur im Bild sichtbar.")
    assert validate(draft)[0] == []


def test_v2_long_clip_with_reason(local_input):
    draft = _v2(local_input)
    entry = draft["ranked"][0]
    entry.update(start_ms=0, end_ms=90_000, window_ids=["w0001", "w0002"])
    assert any("length_reason" in e for e in validate(draft)[0])
    entry["length_reason"] = "Aufbau nötig."
    errors, warnings = validate(draft)
    assert errors == [] and not any("Eintrag 1" in w for w in warnings)


@pytest.mark.parametrize("mutate, message", [
    (lambda d: d.update(round=1), "round muss 2"),
    (lambda d: d.update(examples_version="beispiele_v0"), "examples_version"),
    (lambda d: d.update(local_inputs_read=[]), "local_inputs_read"),
    (lambda d: d["local_inputs_read"][0].update(sha256="xyz"), "64 hex"),
    (lambda d: d.update(rule_changes=[]), "rule_changes"),
    (lambda d: d["ranked"][0].update(event_kind="laut"), "event_kind"),
    (lambda d: d["ranked"][0]["narrative"].update(resolution=" "), "narrative"),
    (lambda d: d["ranked"][0].pop("boundary_notes"), "boundary_notes"),
    (lambda d: d["ranked"][0].update(asr_caveats="keine"), "asr_caveats"),
    (lambda d: d["ranked"][0].update(variant_reason="ohne Verweis"), "variant_reason ohne variant_of"),
    (lambda d: d["ranked"][1].update(peak_ms=None), "peak_ms = null verlangt"),
    (lambda d: (d["ranked"][1].update(peak_ms=None),
                d["ranked"][1]["uncertainty"].update(level="low", notes=["peak_ms im Bild"])), "peak_ms = null verlangt"),
])
def test_v2_invalid_drafts_are_rejected(local_input, mutate, message):
    draft = _v2(local_input)
    mutate(draft)
    errors, _ = validate(draft)
    assert any(message in e for e in errors), errors


def test_v2_overlap_without_link_and_exact_duplicate_are_rejected(local_input):
    draft = _variant(_v2(local_input))
    draft["ranked"][2].update(variant_of=None, variant_reason=None)
    assert any("Variantenverweis fehlt" in e for e in validate(draft)[0])
    draft = _variant(_v2(local_input))
    draft["ranked"][2].update(start_ms=9_500, end_ms=33_000)
    assert any("Exaktes Duplikat" in e for e in validate(draft)[0])


@pytest.mark.parametrize("parent, message", [("E99", "verweist nicht"), ("E03", "verweist nicht"),
                                             ("E02", "überschneiden")])
def test_v2_invalid_variant_parent(local_input, parent, message):
    draft = _variant(_v2(local_input))
    draft["ranked"][2]["variant_of"] = parent
    assert any(message in e for e in validate(draft)[0])


def test_v2_variant_cycle_is_rejected(local_input):
    draft = _variant(_v2(local_input))
    draft["ranked"][0].update(variant_of="E03", variant_reason="Zyklus")
    assert any("Zyklus" in e for e in validate(draft)[0])


def test_v2_near_identical_variant_warns(local_input):
    draft = _variant(_v2(local_input))
    draft["ranked"][2].update(start_ms=9_600, end_ms=33_000)
    errors, warnings = validate(draft)
    assert errors == [] and any("fast identisch" in w for w in warnings)


def test_v2_wrong_order_names_expected_order(local_input):
    draft = _variant(_v2(local_input))
    draft["ranked"][1], draft["ranked"][2] = draft["ranked"][2], draft["ranked"][1]
    draft["ranked"][1]["why_not_top5"] = None
    draft["ranked"][2]["why_not_top5"] = "rutscht hinter die Variante"
    assert any("höchstens einer Fassung" in e for e in validate(draft)[0])


# --- Runde 2: Versionierung ---------------------------------------------------------------------

def test_v2_candidates_records_examples_and_inputs(data_root, tmp_path, local_input):
    path = tmp_path / "v2.json"
    draft = _variant(_v2(local_input))
    draft["ranked"][1]["peak_ms"] = None
    draft["ranked"][1]["uncertainty"]["notes"].append("peak_ms unbekannt")
    path.write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
    result = candidates(data_root, legacy.SOURCE_ID, path)
    folder = Path(result["path"])
    doc, manifest = read_json(folder / "candidates.json"), read_json(folder / "manifest.json")
    assert doc["round"] == 2 and doc["prompt_version"] == PROMPT_V2
    assert [c["event_id"] for c in doc["candidates"]] == ["E01", "E02"]
    assert doc["also_considered"][0]["variant_of"] == "E01"
    assert doc["candidates"][1]["peak_ms"] is None
    assert manifest["examples_version"] == EXAMPLES_VERSION
    assert manifest["examples_sha256"] == hashlib.sha256(examples_path().read_bytes()).hexdigest()
    assert manifest["local_inputs_read"][0]["sha256"] == hashlib.sha256(local_input.read_bytes()).hexdigest()
    check = check_candidates(data_root, legacy.SOURCE_ID, result["version"])
    assert check["ok"] is True, check

    # Lokale Eingabe nachträglich verändert: nur Warnung, das Ergebnis bleibt gültig.
    local_input.write_text('{"beispiel": 2}', encoding="utf-8")
    check = check_candidates(data_root, legacy.SOURCE_ID, result["version"])
    assert check["ok"] is True and any("Lokale Eingabe" in w for w in check["warnings"])


def test_v2_refuses_unread_or_changed_local_inputs(data_root, tmp_path, local_input):
    draft = _v2(local_input)
    draft["local_inputs_read"][0]["sha256"] = "f" * 64
    path = tmp_path / "v2.json"
    path.write_text(json.dumps(draft), encoding="utf-8")
    with pytest.raises(PipelineError, match="SHA-256 weicht ab"):
        candidates(data_root, legacy.SOURCE_ID, path)
    assert not (data_root / "quellen" / legacy.SOURCE_ID / "candidates").exists()


def test_check_detects_changed_examples_file(data_root, tmp_path, local_input, monkeypatch):
    path = tmp_path / "v2.json"
    path.write_text(json.dumps(_v2(local_input)), encoding="utf-8")
    version = candidates(data_root, legacy.SOURCE_ID, path)["version"]
    fake = tmp_path / "beispiele_v1.md"
    fake.write_text("verändert", encoding="utf-8")
    monkeypatch.setattr("ttclip.ranking.examples_path", lambda version=EXAMPLES_VERSION: fake)
    result = check_candidates(data_root, legacy.SOURCE_ID, version)
    assert result["ok"] is False and any("Beispieldatei" in e for e in result["errors"])
