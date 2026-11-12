"""Phase 2c: Vorschau-Geometrie, Renderprüfung, Versionierung und Blindpaket ohne Informationsleck.

Alle Medien sind synthetisch (testsrc2 mit farbigen Randstreifen und Sinuston).
"""

import csv
import json
import re
import subprocess
from pathlib import Path

import pytest

import test_ranking as legacy
import test_ranking_v2 as v2tests
from conftest import FFMPEG, FFPROBE, ffmpeg, requires_ffmpeg
from ttclip.blind import TEMPLATE, blind, find_leaks, forbidden_terms
from ttclip.cli import main
from ttclip.pipeline import PipelineError, read_json, sha256_file
from ttclip.preview import (HEIGHT, WIDTH, fit_geometry, ms_to_seconds_arg, preview, render_args,
                            video_filter)

SID = legacy.SOURCE_ID
data_root = legacy.data_root  # Fixture wiederverwenden


# --- reine Funktionen -------------------------------------------------------------------------

@pytest.mark.parametrize("size, expected", [
    ((640, 360), {"scaled_w": 480, "scaled_h": 270, "pad_x": 0, "pad_y": 292}),
    ((1920, 1080), {"scaled_w": 480, "scaled_h": 270, "pad_x": 0, "pad_y": 292}),
    ((1280, 720), {"scaled_w": 480, "scaled_h": 270, "pad_x": 0, "pad_y": 292}),
    ((1080, 1920), {"scaled_w": 480, "scaled_h": 852, "pad_x": 0, "pad_y": 1}),
    ((720, 1600), {"scaled_w": 384, "scaled_h": 854, "pad_x": 48, "pad_y": 0}),
    ((2560, 1080), {"scaled_w": 480, "scaled_h": 202, "pad_x": 0, "pad_y": 326}),
])
def test_fit_geometry_keeps_full_frame_and_aspect(size, expected):
    g = fit_geometry(*size)
    assert {k: g[k] for k in expected} == expected
    assert g["scaled_w"] <= WIDTH and g["scaled_h"] <= HEIGHT
    assert g["scaled_w"] % 2 == 0 and g["scaled_h"] % 2 == 0
    # Seitenverhältnis bleibt bis auf die Rundung auf gerade Pixel erhalten.
    assert abs(g["scaled_w"] / g["scaled_h"] - size[0] / size[1]) < 0.02 * size[0] / size[1]
    # Ganze Breite oder ganze Höhe wird genutzt: nie beidseitig kleiner (kein Mittencrop, kein Schrumpfen).
    assert g["scaled_w"] >= WIDTH - 2 or g["scaled_h"] >= HEIGHT - 2


def test_filter_pads_instead_of_cropping():
    vf = video_filter(fit_geometry(640, 360))
    assert "crop" not in vf
    assert vf.startswith("scale=480:270") and "pad=480:854:0:292:color=black" in vf


def test_ms_to_seconds_is_exact():
    assert ms_to_seconds_arg(1514800) == "1514.800"
    assert ms_to_seconds_arg(5) == "0.005"
    assert ms_to_seconds_arg(2029220) == "2029.220"


def test_render_args_are_a_list_with_explicit_mapping(tmp_path):
    args = render_args(tmp_path / "Quelle ä.mp4", tmp_path / "out.mp4", start_ms=1000, end_ms=6500,
                       audio_track=1, geometry=fit_geometry(640, 360))
    assert args[args.index("-ss") + 1] == "1.000" and args[args.index("-t") + 1] == "5.500"
    assert "0:a:1" in args and "-map_metadata" in args and "-n" in args
    assert str(tmp_path / "Quelle ä.mp4") in args


# --- Fixture: synthetische Quelle mit zwei Kandidatenversionen -----------------------------------

@pytest.fixture(scope="module")
def synthetic_original(tmp_path_factory):
    if not (FFMPEG and FFPROBE):
        pytest.skip("ffmpeg/ffprobe nicht im PATH")
    out = tmp_path_factory.mktemp("quelle") / "Original mit Rand ä.mp4"
    # 640×360, rote Kante links, blaue Kante rechts (Randbereiche, die erhalten bleiben müssen).
    ffmpeg("-f", "lavfi", "-i", "testsrc2=size=640x360:rate=10:duration=120",
           "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=120",
           "-vf", "drawbox=x=0:y=0:w=16:h=360:color=red:t=fill,drawbox=x=624:y=0:w=16:h=360:color=blue:t=fill",
           "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out))
    return out


@pytest.fixture
def source_root(data_root, synthetic_original, tmp_path):
    directory = data_root / "quellen" / SID
    (directory / "original.mp4").write_bytes(synthetic_original.read_bytes())
    source = read_json(directory / "source.json")
    source.update(original_file="original.mp4", audio_track=0, sha256="a" * 64,
                  probe={"video": [{"width": 640, "height": 360}]})
    (directory / "source.json").write_text(json.dumps(source), encoding="utf-8")
    local = tmp_path / "lokal ä.json"
    local.write_text("{}", encoding="utf-8")
    versions = {}
    for name, draft in (("v1", legacy._null_draft()), ("v2", v2tests._v2(local))):
        if name == "v2":
            draft["ranked"][1]["peak_ms"] = None
            draft["ranked"][1]["uncertainty"]["notes"].append("peak_ms nur im Bild")
        path = tmp_path / f"{name}.json"
        path.write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
        from ttclip.ranking import candidates
        versions[name] = candidates(data_root, SID, path)["version"]
    return data_root, versions


def _frame_rgb(video: Path, at: str = "1.0") -> bytes:
    proc = subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-ss", at, "-i", str(video),
                           "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                          capture_output=True, check=True)
    assert len(proc.stdout) == WIDTH * HEIGHT * 3
    return proc.stdout


def _px(frame: bytes, x: int, y: int) -> tuple[int, int, int]:
    i = (y * WIDTH + x) * 3
    return frame[i], frame[i + 1], frame[i + 2]


@pytest.fixture
def two_previews(source_root):
    data_root, versions = source_root
    first = preview(data_root, SID, versions["v1"], FFMPEG, FFPROBE)
    second = preview(data_root, SID, versions["v2"], FFMPEG, FFPROBE)
    return data_root, versions, first, second


# --- Vorschau ---------------------------------------------------------------------------------

@requires_ffmpeg
def test_preview_renders_checked_letterbox_files(two_previews):
    data_root, versions, first, second = two_previews
    folder = Path(first["path"])
    manifest = read_json(folder / "manifest.json")
    assert manifest["candidates_version"] == versions["v1"] and manifest["round"] == 1
    assert read_json(Path(second["path"]) / "manifest.json")["round"] == 2
    assert manifest["params"]["video_filter"] == video_filter(fit_geometry(640, 360))
    assert [i["file"] for i in manifest["items"]] == ["c01-NUR-TEST.mp4", "c02-NUR-TEST.mp4"]
    for item in manifest["items"]:
        assert item["probe"]["width"] == WIDTH and item["probe"]["height"] == HEIGHT
        assert abs(item["probe"]["duration_ms"] - (item["end_ms"] - item["start_ms"])) <= 150
        assert sha256_file(folder / item["file"]) == item["sha256"]
        assert (folder / item["contact_sheet"]).stat().st_size > 1000
        assert item["visual_review"] is None
    # peak_ms = null aus Runde 2 wird durchgereicht, nicht erfunden.
    assert read_json(Path(second["path"]) / "manifest.json")["items"][1]["peak_ms"] is None

    frame = _frame_rgb(folder / "c01-NUR-TEST.mp4")
    red, blue, top, middle = _px(frame, 3, 427), _px(frame, 476, 427), _px(frame, 240, 40), _px(frame, 240, 427)
    assert red[0] > 150 and red[2] < 100, red          # linker Rand sichtbar, nicht weggeschnitten
    assert blue[2] > 150 and blue[0] < 100, blue       # rechter Rand sichtbar
    assert max(top) < 30, top                          # Letterbox oben schwarz
    assert max(middle) > 30, middle                    # Bildinhalt in der Mitte


@requires_ffmpeg
def test_preview_requires_explicit_valid_version(source_root):
    data_root, versions = source_root
    with pytest.raises(PipelineError, match="ausdrücklich"):
        preview(data_root, SID, "", FFMPEG, FFPROBE)
    folder = data_root / "quellen" / SID / "candidates" / versions["v1"]
    doc = read_json(folder / "candidates.json")
    doc["candidates"][0]["end_ms"] += 1
    (folder / "candidates.json").write_text(json.dumps(doc), encoding="utf-8")
    with pytest.raises(PipelineError, match="besteht die Prüfung nicht"):
        preview(data_root, SID, versions["v1"], FFMPEG, FFPROBE)


@requires_ffmpeg
def test_render_error_leaves_no_version(source_root):
    data_root, versions = source_root
    directory = data_root / "quellen" / SID
    (directory / "original.mp4").write_bytes(b"kein Video")
    with pytest.raises(PipelineError, match="fehlgeschlagen"):
        preview(data_root, SID, versions["v1"], FFMPEG, FFPROBE)
    assert not [p for p in (directory / "previews").glob("*") if (p / "manifest.json").exists()]
    assert not list(directory.glob(".previews-*"))


@requires_ffmpeg
def test_preview_cli(source_root, tmp_path, capsys):
    data_root, versions = source_root
    config = tmp_path / "ttclip.toml"
    config.write_text(f"[pfade]\ndaten = '{data_root}'\n", encoding="utf-8")
    assert main(["--config", str(config), "preview", SID, "--candidates", versions["v2"], "--top", "1"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["round"] == 2 and len(out["items"]) == 1


# --- Blindpaket -------------------------------------------------------------------------------

def _package(result):
    return Path(result["package_path"])


@requires_ffmpeg
def test_blind_package_is_complete_and_leak_free(two_previews):
    data_root, versions, first, second = two_previews
    result = blind(data_root, SID, [first["version"], second["version"]])
    package = _package(result)
    assert package.parent == data_root / "referenz" / "blind" and package.name.endswith("-NUR-TEST")
    rows = list(csv.reader((package / "bewertung.csv").open(encoding="utf-8", newline="")))
    header = next(csv.reader(TEMPLATE.open(encoding="utf-8", newline="")))
    assert rows[0] == header and len(rows) == 1 + 4
    ids = [r[0] for r in rows[1:]]
    assert len(set(ids)) == 4 and all(re.fullmatch(r"B-[A-Z0-9]{4}", i) for i in ids)
    assert all(cell == "" for r in rows[1:] for cell in r[1:])
    assert "Beispielzeile" not in (package / "bewertung.csv").read_text(encoding="utf-8")
    videos = sorted(p.name for p in (package / "videos").iterdir())
    assert videos == sorted(f"{i}-NUR-TEST.mp4" for i in ids)
    assert len({p.stat().st_mtime for p in (package / "videos").iterdir()}) == 1

    mapping = read_json(Path(result["mapping_path"]))
    assert not str(Path(result["mapping_path"])).startswith(str(package))
    assert not list(package.rglob("zuordnung*"))
    assert isinstance(mapping["seed"], int) and {i["round"] for i in mapping["items"]} == {1, 2}
    # Gleiche Intervalle in beiden Versionen bleiben im Nenner und werden als Überschneidung vermerkt.
    assert len(mapping["items"]) == 4 and mapping["cross_version_overlaps"]
    assert any(p["iou"] == 1.0 for p in mapping["cross_version_overlaps"])

    # Kein Herkunftsmerkmal in Dateinamen, CSV, Hinweisdatei oder paket.json.
    assert find_leaks(package, forbidden_terms(mapping["items"], [SID])) == []
    text = " ".join(p.read_text(encoding="utf-8") for p in package.glob("*.*") if p.suffix != ".mp4")
    for term in [*versions.values(), first["version"], second["version"], "Ereignis E0", "round", "Runde"]:
        assert term not in text
    # Videometadaten enthalten nur Containerangaben, keine Titel oder Kommentare.
    probe = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format_tags", "-of", "json",
                            str(package / "videos" / videos[0])], capture_output=True, text=True, check=True)
    tags = json.loads(probe.stdout).get("format", {}).get("tags", {})
    assert set(tags) <= {"major_brand", "minor_version", "compatible_brands", "encoder"}


@requires_ffmpeg
def test_blind_never_overwrites_and_seed_is_internal(two_previews, monkeypatch):
    data_root, _, first, second = two_previews
    pair = [first["version"], second["version"]]
    one = blind(data_root, SID, pair, seed=7)
    csv_path = Path(one["bewertung_csv"])
    csv_path.write_text(csv_path.read_text(encoding="utf-8") + "# Nutzer hat bewertet\n", encoding="utf-8")
    before = csv_path.read_bytes()
    two = blind(data_root, SID, pair, seed=7)
    assert two["package_path"] != one["package_path"]
    assert csv_path.read_bytes() == before
    ids_one = [r[0] for r in csv.reader(open(one["bewertung_csv"], encoding="utf-8"))][1:5]
    ids_two = [r[0] for r in csv.reader(open(two["bewertung_csv"], encoding="utf-8"))][1:5]
    assert ids_one == ids_two                       # gleicher Seed, gleiche Mischung

    monkeypatch.setattr("ttclip.blind.new_version", lambda: one["package_id"])
    with pytest.raises(PipelineError, match="existiert bereits"):
        blind(data_root, SID, pair)
    assert csv_path.read_bytes() == before


@requires_ffmpeg
def test_blind_needs_two_versions_and_intact_files(two_previews):
    data_root, _, first, second = two_previews
    with pytest.raises(PipelineError, match="zwei"):
        blind(data_root, SID, [first["version"]])
    video = Path(first["path"]) / "c01-NUR-TEST.mp4"
    video.write_bytes(video.read_bytes()[:1000])
    with pytest.raises(PipelineError, match="verändert"):
        blind(data_root, SID, [first["version"], second["version"]])
    assert not list((data_root / "referenz" / "blind").glob("*-NUR-TEST"))
