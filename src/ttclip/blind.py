"""Phase 2c: Blindpaket aus mehreren Vorschauversionen.

Alle Vorschauen werden gemischt und bekommen undurchsichtige Zufalls-IDs. Im Paket für den Nutzer
(unter `<daten>/referenz/blind/`) stehen nur IDs, Videos und eine leere `bewertung.csv`. Herkunft,
Rang, Scores, Arbeitstitel und Seed stehen ausschließlich intern unter
`<daten>/quellen/<source_id>/blind/<paket>/zuordnung.json`.
"""

from __future__ import annotations

import csv
import os
import random
import re
import secrets
import shutil
import tempfile
import time
from pathlib import Path

from ttclip.pipeline import (PipelineError, discard_staging, load_source, new_version, read_json,
                             sha256_file, write_json)
from ttclip.preview import load_preview

PACKAGE_SCHEMA = "ttclip.blind-package/1"
MAPPING_SCHEMA = "ttclip.blind-mapping/1"
ID_ALPHABET = "ACDEFHJKMNPRTUVWXY3479"
ID_LENGTH = 4
TEMPLATE = Path(__file__).resolve().parents[2] / "templates" / "bewertung.csv"
FAILURE_REASONS = ("missing_context", "no_payoff", "wrong_boundary", "wrong_crop", "caption_error",
                   "duplicate_event", "audio_issue", "weak_moment")

README_TEXT = """Blindbewertung (lokales Testmaterial, NUR-TEST)

Paket: {package_id}
Videos: {count} Stück im Ordner videos/

So bewertest du:
1. Jedes Video ansehen. Die Reihenfolge in bewertung.csv ist zufällig; du kannst in beliebiger
   Reihenfolge bewerten.
2. Pro Zeile ausfüllen:
   postbar            ja / nein
   einstieg_0_4 … zielgruppe_0_4   0 = fehlt, 4 = herausragend (leer lassen, wenn unklar)
   fehlergrund        bei "nein" einer von: {reasons}
   nacharbeit_min     geschätzte Minuten bis postbar (leer, wenn unklar)
   notiz              frei
3. Das Bildformat ist eine einfache Vorschau: ganzes Quellbild, oben und unten schwarz.
   Bewerte vor allem den Moment und die Schnittgrenzen; das endgültige Layout folgt später.

Bitte vor dem Bewerten keine internen Projektdaten öffnen, aus denen die Herkunft der Videos
hervorgeht. Zwei Videos können ähnliche Szenen zeigen; jedes wird einzeln bewertet.
Diese Datei und die Videos werden nicht veröffentlicht.
"""


LEAK_WORDS = re.compile(r"\b(runde|round|rang|rank|priorit\w*|score\w*|ranking_v\d|E\d{2,3}|c\d{2})\b",
                        re.IGNORECASE)


def template_header() -> list[str]:
    with TEMPLATE.open(encoding="utf-8", newline="") as stream:
        header = next(csv.reader(stream))
    if not header or header[0] != "blind_id":
        raise PipelineError("templates/bewertung.csv hat keine gültige Kopfzeile.")
    return header


def make_ids(rng: random.Random, count: int) -> list[str]:
    ids: list[str] = []
    while len(ids) < count:
        candidate = "B-" + "".join(rng.choice(ID_ALPHABET) for _ in range(ID_LENGTH))
        if candidate not in ids and not LEAK_WORDS.search(candidate):
            ids.append(candidate)
    return ids


def _overlap_pairs(items: list[dict]) -> list[dict]:
    pairs = []
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            if a["preview_version"] == b["preview_version"]:
                continue
            inter = min(a["end_ms"], b["end_ms"]) - max(a["start_ms"], b["start_ms"])
            if inter <= 0:
                continue
            union = max(a["end_ms"], b["end_ms"]) - min(a["start_ms"], b["start_ms"])
            shorter = min(a["end_ms"] - a["start_ms"], b["end_ms"] - b["start_ms"])
            pairs.append({"blind_ids": sorted([a["blind_id"], b["blind_id"]]), "overlap_ms": inter,
                          "iou": round(inter / union, 4), "shorter_coverage": round(inter / shorter, 4)})
    return pairs


def forbidden_terms(items: list[dict], extra: list[str]) -> list[str]:
    terms = set(extra)
    for item in items:
        terms.update({item["candidate_id"], item["candidates_version"], item["preview_version"],
                      item["source_file"]})
        if item.get("label"):
            terms.add(item["label"])
    return sorted(t for t in terms if t)


def find_leaks(package: Path, terms: list[str]) -> list[str]:
    """Sucht in Dateinamen und Textdateien des Pakets nach Herkunftsmerkmalen."""
    leaks = []
    for path in sorted(package.rglob("*")):
        rel = path.relative_to(package).as_posix()
        texts = [rel]
        if path.is_file() and path.suffix in (".csv", ".txt", ".json"):
            texts.append(path.read_text(encoding="utf-8"))
        for text in texts:
            folded = text.casefold()
            for term in terms:
                if term.casefold() in folded:
                    leaks.append(f"{rel}: enthält {term!r}")
            for match in LEAK_WORDS.finditer(text):
                leaks.append(f"{rel}: enthält {match.group(0)!r}")
    return leaks


def blind(data_root: Path, source_id: str, preview_versions: list[str], *, seed: int | None = None,
          package_root: Path | None = None) -> dict:
    """Mischt alle Vorschauen der genannten Versionen zu einem neuen, versionierten Blindpaket."""
    if len(preview_versions) < 2 or len(set(preview_versions)) != len(preview_versions):
        raise PipelineError("Mindestens zwei verschiedene Vorschauversionen ausdrücklich angeben.")
    directory, source = load_source(data_root, source_id)
    header = template_header()
    items = []
    for version in preview_versions:
        folder, manifest = load_preview(data_root, source_id, version)
        cand_dir = directory / "candidates" / manifest["candidates_version"]
        cand_doc = read_json(cand_dir / "candidates.json")
        rows = {r["candidate_id"]: r for r in cand_doc.get("candidates", []) + cand_doc.get("also_considered", [])}
        for entry in manifest["items"]:
            row = rows.get(entry["candidate_id"], {})
            items.append({"preview_version": version, "candidates_version": manifest["candidates_version"],
                          "round": manifest.get("round"), "prompt_version": manifest.get("prompt_version"),
                          "rank": entry["rank"], "candidate_id": entry["candidate_id"],
                          "event_id": entry["event_id"], "label": row.get("label"),
                          "priority": row.get("priority"), "start_ms": entry["start_ms"],
                          "end_ms": entry["end_ms"], "source_file": entry["file"],
                          "source_path": str(folder / entry["file"]), "sha256": entry["sha256"]})
    if seed is None:
        seed = secrets.randbits(64)
    rng = random.Random(seed)
    rng.shuffle(items)
    for item, blind_id in zip(items, make_ids(rng, len(items))):
        item["blind_id"] = blind_id

    test_only = not source.get("publish_allowed", False)
    suffix = "-NUR-TEST" if test_only else ""
    package_id = new_version()
    root = package_root or (data_root / "referenz" / "blind")
    root.mkdir(parents=True, exist_ok=True)
    target = root / f"{package_id}{suffix}"
    if target.exists():
        raise PipelineError(f"Paket existiert bereits, nichts überschrieben: {target}")
    internal_parent = directory / "blind"
    internal_parent.mkdir(parents=True, exist_ok=True)

    staging = Path(tempfile.mkdtemp(prefix=".blind-", dir=root))
    internal = Path(tempfile.mkdtemp(prefix=".blind-", dir=directory))
    try:
        (staging / "videos").mkdir()
        stamp = time.time()
        for item in items:
            name = f"{item['blind_id']}{suffix}.mp4"
            dest = staging / "videos" / name
            shutil.copyfile(item["source_path"], dest)
            if sha256_file(dest) != item["sha256"]:
                raise PipelineError(f"Kopie stimmt nicht: {dest}")
            item["package_file"] = f"videos/{name}"
        for path in (staging / "videos").iterdir():
            os.utime(path, (stamp, stamp))   # gleiche Zeitstempel: Reihenfolge der Kopien verrät nichts
        with (staging / "bewertung.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(header)
            for item in items:
                writer.writerow([item["blind_id"]] + [""] * (len(header) - 1))
        (staging / "LIES_MICH.txt").write_text(
            README_TEXT.format(package_id=package_id, count=len(items), reasons=", ".join(FAILURE_REASONS)),
            encoding="utf-8", newline="\n")
        write_json(staging / "paket.json", {
            "schema": PACKAGE_SCHEMA, "package_id": package_id, "count": len(items),
            "publish_allowed": not test_only, "test_only_label": "NUR-TEST" if test_only else None,
            "template_sha256": sha256_file(TEMPLATE),
            "files_sha256": {"bewertung.csv": sha256_file(staging / "bewertung.csv"),
                             **{i["package_file"]: i["sha256"] for i in sorted(items, key=lambda x: x["blind_id"])}}})
        leaks = find_leaks(staging, forbidden_terms(items, [source_id]))
        if leaks:
            raise PipelineError("Blindpaket verrät die Herkunft:\n- " + "\n- ".join(leaks))

        pairs = _overlap_pairs(items)
        write_json(internal / "zuordnung.json", {
            "schema": MAPPING_SCHEMA, "source_id": source_id, "package_id": package_id,
            "package_path": str(target), "seed": seed, "preview_versions": preview_versions,
            "denominator_note": "Alle Vorschläge bleiben im Nenner, auch wenn sich Szenen zwischen den "
                                "Versionen überschneiden; Überschneidungen stehen in cross_version_overlaps.",
            "items": [{k: v for k, v in item.items() if k != "source_path"} for item in items],
            "cross_version_overlaps": pairs})
        write_json(internal / "manifest.json", {
            "schema": "ttclip.blind-manifest/1", "source_id": source_id, "version": package_id,
            "zuordnung_sha256": sha256_file(internal / "zuordnung.json"),
            "package_path": str(target), "bewertung_csv_sha256_initial": sha256_file(staging / "bewertung.csv")})
        internal.rename(internal_parent / package_id)
        staging.rename(target)
    finally:
        discard_staging(staging, root, ".blind-")
        discard_staging(internal, directory, ".blind-")
    return {"package_path": str(target), "package_id": package_id, "count": len(items),
            "bewertung_csv": str(target / "bewertung.csv"),
            "mapping_path": str(internal_parent / package_id / "zuordnung.json"),
            "cross_version_overlaps": len(pairs)}
