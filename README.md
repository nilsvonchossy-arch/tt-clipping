# TT Clipping

Lokale Windows-App: aus freigegebenen GTA-RP-Streamaufnahmen begründete Clipvorschläge erstellen, prüfen und als 9:16-MP4 exportieren. Gepostet wird manuell.

**Stand:** Phase 2c technisch umgesetzt: Ranking Runde 1 und 2 ohne API, Vorschauen und Blindpaket. Die redaktionelle Bewertung durch den Nutzer steht aus. Details in [PROJECT_STATE.md](PROJECT_STATE.md).

| Datei | Inhalt |
|---|---|
| [PROJECT_STATE.md](PROJECT_STATE.md) | Wo wir stehen, nächster Schritt, Blocker |
| [docs/BAUPLAN.md](docs/BAUPLAN.md) | Gültiger Plan (v2) mit Phasen und Gates |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Entscheidungen und offene Fragen |
| [docs/WERKZEUGE.md](docs/WERKZEUGE.md) | Externe Werkzeuge pro Phase, die Arbeit sparen können |
| [docs/REVIEW-2026-11-11.md](docs/REVIEW-2026-11-11.md) | Prüfung des Gesamtbauplans v1 |
| [docs/archiv/](docs/archiv/) | Gesamtbauplan v1 und Stream-Clipping-Bauplan (historisch) |
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | Regeln für KI-Agenten |
| [prompts/](prompts/) | Startprompts für ChatGPT und Coding-Agenten, Phase-1-Anleitung für ChatGPT |
| [templates/](templates/) | Annotation, Bewertung, Freigabe, Übergabe |

## Mit ChatGPT und Claude arbeiten

- **Claude Code** schreibt Code und führt FFmpeg aus. Ordner: `C:\Users\nilsv\Code\tt-clipping`, Startprompt [prompts/START-CODING.md](prompts/START-CODING.md).
- **ChatGPT** liest das Repo über den GitHub-Connector, plant und prüft gegen. Startprompt: [prompts/START-CHATGPT.md](prompts/START-CHATGPT.md).
- **Medien** liegen nie im Repo, sondern lokal in `C:\Users\nilsv\TTClipping-Daten`. Neue Aufnahmen kommen in den Unterordner `inbox`. Fertige Clips können zusätzlich nach Dropbox `TT-Clipping/exports`, damit du sie am Handy hast.

Regeln und Einrichtung: [docs/BAUPLAN.md §9](docs/BAUPLAN.md#9-zusammenarbeit-von-chatgpt-und-claude).

## Einrichtung (einmalig)

Voraussetzungen: Git, [uv](https://docs.astral.sh/uv/) (`winget install --id astral-sh.uv -e`) und FFmpeg mit libass (`winget install --id Gyan.FFmpeg -e`). In PowerShell:

```powershell
Set-Location C:\Users\nilsv\Code\tt-clipping
uv python install 3.12
uv sync --locked
Copy-Item ttclip.example.toml ttclip.toml   # Pfade bei Bedarf anpassen
uv run --locked ttclip doctor
```

`ttclip doctor` muss mit „0 Fehler“ enden. Warnungen erklären sich in der Zeile selbst.

## Befehle

| Befehl | Wirkung |
|---|---|
| `uv run --locked ttclip doctor` | Prüft Python, FFmpeg (libx264, aac, libass, Lautheit), Datenordner (mit `inbox`), Speicher und den optionalen Exports-Ordner. Legt fehlende Datenordner an. Mit `--nur-pruefen` legt er nichts an |
| `uv run --locked ttclip probe <datei>` | Dauer, Video- und Tonspuren als JSON (Zeiten in ms). Warnt bei fehlendem Ton, variabler Bildrate und versetztem Start. Beschädigte Dateien: Exit-Code 1 |
| `uv run --locked pytest` | Alle Tests; die Testvideos erzeugt FFmpeg selbst |

Wichtig: immer `uv run … ttclip` eingeben, nie nur `clip`. `clip` ist ein Windows-Programm für die Zwischenablage.

## Phase 2a: lokale Pipeline

Im Repo-Ordner mit vorhandener `ttclip.toml`, installiertem Lockfile und bewusst heruntergeladenem
Modell `small` im Cache `<daten>\modelle` (siehe [Werkzeuge](docs/WERKZEUGE.md)):

```powershell
$quelle = uv run --offline --locked ttclip ingest 'C:\Users\nilsv\TTClipping-Daten\inbox\videoplayback (1).mp4' | ConvertFrom-Json
uv run --offline --locked ttclip transcribe $quelle.source_id
uv run --offline --locked ttclip signals $quelle.source_id
uv run --offline --locked ttclip windows $quelle.source_id
```

`--offline` verhindert Paket-Downloads durch uv. `transcribe` lädt zusätzlich Modelle immer mit
`local_files_only=True`; bei fehlenden Modelldateien bricht es mit einer Meldung ab. Vor jedem
Paket- oder Modell-Download den Nutzer fragen. Kein automatischer Download als Fehlerbehandlung.

- `ingest --audio-track 1` wählt die **zweite Tonspur**, gezählt ab 0, nicht den globalen Streamindex
  aus `probe`. Optional: `--creator 'Name' --origin-url 'https://…'`. Fehlende Herkunft bleibt `null`,
  `publish_allowed` bleibt `false`. Herkunftsangaben sind beim ersten Import festzulegen.
- Ein Original bekommt pro Tonspurauswahl eine Source-ID `<vollständiger SHA-256>-a<Spur>`.
  Originalkopie, `source.json` und `audio.wav` liegen in `<daten>\quellen\<source_id>`.
  Ein identischer Import mit identischen Herkunftsangaben nutzt nach Hash-Prüfung die vorhandenen Daten.
- Der Import prüft dekodierte Videozeitstempel, erkennt VFR am tatsächlichen Zeitverlauf und ermittelt
  die Spieldauer aus Paketzeitstempeln. Der Containerstart wird auf Quellzeit 0 abgebildet; verzögerter
  Ton wird mit Stille aufgefüllt. Die Originaldatei bleibt unverändert.
- `transcribe` verwendet standardmäßig `small`, CPU/int8, 4 Threads, Sprache `de`, Beam 5 und Wortzeiten.
  Das normalisierte PCM-WAV wird direkt als float32-Samples eingelesen. Damit hängt die Transkription
  nicht vom PyAV-Dateidecoder ab (faster-whisper 1.2.1 ist dort mit PyAV 19 inkompatibel).
  `--model medium` setzt ein separat genehmigtes, bereits lokal vorhandenes Modell voraus.
- Modell-/Tokenizer-/Konfigurationshash, Bibliotheksversionen, Parameter, Audiospur und Audiohash bilden
  den Transkript-Cache-Schlüssel. `--force` erzeugt eine neue Fassung. Veränderungen an Cache-Dateien
  werden erkannt. Abgebrochene Läufe hinterlassen keine fertige Version.
- `timing.seconds_per_source_hour` misst **Modellladen + PCM-Lesen + vollständige Inferenz**,
  einschließlich des Segmentgenerators. Download, Hash-Prüfung und Cachetreffer zählen nicht als neue
  Transkription. Die Rohwerte stehen in Transkript und Manifest.
- `signals` schreibt EBU-R128-Momentanlautheit (400-ms-Fenster, 100-ms-Schritte) und akustische Pausen
  ab 500 ms unter −35 dB. Die ersten drei Lautheitswerte sind `null`. Pausen sind keine Sprechertrennung
  und unterscheiden nicht zuverlässig Sprache, Spielton und Musik. Chat ist optional und hier `null`.
- `windows` schreibt 90-s-Textfenster mit 15 s Überlappung, Signalwerten und **absoluten Quellzeiten in ms**.
  Die letzte Datei endet an der Quelle. An Fenstergrenzen wird nur der passende Worttext übernommen.
  Signale sind Suchhinweise, keine Bewertung. Es werden keine Momente ausgewählt oder Clips erzeugt.
- Transkripte, Signale und Fenster liegen in jeweils neuen Versionsordnern `transcribe`, `signals`,
  `windows`. Ein `manifest.json` kennzeichnet eine vollständig geschriebene Version. Standardmäßig
  nutzt `windows` die jüngsten fertigen Eingaben; `--transcript-version <version>` und
  `--signals-version <version>` machen die Auswahl explizit reproduzierbar.

Alle Medien und VOD-Transkripte bleiben außerhalb von Git. Tests erzeugen eigene Medien und ersetzen
Whisper-Inferenz durch einen Testadapter; sie laden keine Modelle und berühren keine echten Benutzerdaten.
Der Lauf mit dem Kalibrierungs-VOD und seine Gate-Ergebnisse stehen in `PROJECT_STATE.md`.

## Phase 2b: Ranking ohne API

Ein Agent liest die Fenster nach [`prompts/ranking_v1.md`](prompts/ranking_v1.md) und schreibt einen
**Entwurf** als JSON in den Datenordner, etwa `<daten>\quellen\<source_id>\entwuerfe\ranking_v1-runde1.json`.
Er bleibt außerhalb von Git, weil er Transkriptzitate enthält. Das Skript rechnet die Priorität,
prüft den Entwurf und schreibt eine neue, unveränderliche Version:

```powershell
$id = 'b4f2fc4c7c0f3c6adf691fcb050c69e94b7a6648c2890af8a2347977c1036d9b-a0'
$env:PYTHONIOENCODING = 'utf-8'   # Umlaute in der Konsolenausgabe
uv run --offline --locked ttclip candidates $id --draft "C:\Users\nilsv\TTClipping-Daten\quellen\$id\entwuerfe\ranking_v1-runde1.json"
uv run --offline --locked ttclip candidates-check $id
```

- `candidates` schreibt `<daten>\quellen\<source_id>\candidates\<version>\candidates.json` (Top 5 und
  `also_considered`) sowie `manifest.json` mit SHA-256 von Prompt, Fenstern, Entwurf und Ergebnis.
  Ist der Entwurf ungültig, wird nichts geschrieben; die Fehler stehen einzeln in der Meldung.
- Geprüft wird: Zeiten als ganzzahlige ms innerhalb der Quelle, `start ≤ peak < end`, Clipdauer
  (hart 5–180 s, Warnung außerhalb 20–60 s), Werte 0–4 oder `null` mit Begründung je Kriterium,
  `null` nur mit Unsicherheit ≥ `medium`, wörtliche Belege gegen das Transkript, ein Beleg nahe
  `peak_ms`, vollständige `window_ids`, eindeutige Event-IDs, keine Überschneidung über 50 %, Sortierung.
- `candidates-check [--version <v>]` prüft eine gespeicherte Version erneut, auch auf nachträgliche
  Änderungen an Ergebnis, Prompt oder Fenstern. Exit-Code 1 bei Fehlern.
- `priority = 25 × Σ(Gewicht × Wert)` nach BAUPLAN §7. Bei `null` bleibt `priority` `null`;
  sortiert wird dann nach `priority_lower` (null als 0). Gleichstand: geringere Unsicherheit, dann früherer Start.

## Phase 2b Runde 2: Ranking mit Beispielen

Runde 2 nutzt [`prompts/ranking_v2.md`](prompts/ranking_v2.md) und [`prompts/beispiele_v1.md`](prompts/beispiele_v1.md)
(D-19). Die konkreten Beispiele mit Zeiten liegen nur lokal unter `<daten>\referenz`. Der Entwurf nennt jede
gelesene lokale Datei mit SHA-256 in `local_inputs_read`; `candidates` prüft diese Hashes und schreibt sie ins
Manifest, zusammen mit dem SHA-256 von `beispiele_v1.md`.

```powershell
$id = 'b4f2fc4c7c0f3c6adf691fcb050c69e94b7a6648c2890af8a2347977c1036d9b-a0'
$env:PYTHONIOENCODING = 'utf-8'
uv run --offline --locked ttclip candidates $id --draft "C:\Users\nilsv\TTClipping-Daten\quellen\$id\entwuerfe\ranking_v2-runde2-korrektur1.json"
uv run --offline --locked ttclip candidates-check $id --version 20261112T002339769266-84da089d3a94
```

- Die Regeln hängen an `prompt_version`. `ranking_v1` wird genau wie in Runde 1 geprüft.
- Nur in `ranking_v2`: `round = 2`, Pflichtfelder `event_kind`, `narrative`, `boundary_notes` und `asr_caveats`.
  Dazu `length_reason` über 60 s, `peak_ms: null` nur mit Unsicherheit ≥ `medium` und einer Notiz zu `peak_ms`.
  Hohe Überlappung ist nur mit `variant_of` und `variant_reason` erlaubt, exakte Duplikate nie. In den Top 5 steht
  höchstens eine Fassung je Variantengruppe; die Sortierung nach §7-Priorität bleibt.
- `candidates-check` meldet einen geänderten Prompt oder eine geänderte Beispieldatei als Fehler. Eine danach
  veränderte lokale Beispielquelle erscheint als Warnung.

## Phase 2c: Vorschau und Blindpaket

```powershell
uv run --offline --locked ttclip preview $id --candidates 20261111T224038446867-e892f0666563
uv run --offline --locked ttclip preview $id --candidates 20261112T002339769266-84da089d3a94
uv run --offline --locked ttclip blind $id --preview <vorschau_runde1> --preview <vorschau_runde2>
```

- `preview` verlangt die Kandidatenversion ausdrücklich und prüft sie vorher mit `candidates-check`. Es rendert
  die Top 5 (`--top N`) aus dem unveränderten `original.mp4` nach `<daten>\quellen\<id>\previews\<version>`.
  Das Format ist 480×854: ganzes Quellbild auf volle Breite, Seitenverhältnis erhalten, oben und unten schwarz
  (D-20). Kodiert wird mit H.264 und AAC, ohne Metadaten. Jede Datei wird zuerst temporär geschrieben,
  dann mit ffprobe geprüft (Größe, Codecs, Dauer ±150 ms) und erst danach übernommen. Dazu kommt je Clip ein
  Kontaktbogen mit 12 Bildern. Bei `publish_allowed: false` tragen die Dateien `NUR-TEST` im Namen. Ein
  Renderfehler hinterlässt keine Version.
- `blind` braucht mindestens zwei Vorschauversionen. Es mischt alle Clips und vergibt Zufalls-IDs (`B-XXXX`).
  Das Paket entsteht unter `<daten>\referenz\blind\<paket>-NUR-TEST\` mit `videos\`, `bewertung.csv`
  (Kopf aus `templates/bewertung.csv`, ohne Beispielzeile, Felder leer), `LIES_MICH.txt` und `paket.json`.
  Zuordnung, Seed und Überschneidungen zwischen den Versionen stehen nur intern in
  `<daten>\quellen\<id>\blind\<paket>\zuordnung.json`. Vor dem Schreiben prüft `blind` das Paket auf
  Herkunftsmerkmale. Jeder Aufruf erzeugt ein neues Paket; vorhandene Bewertungen werden nie überschrieben.
- Nicht verdeckt bleiben die Clipdauer und Inhalte, die man schon aus anderen Quellen kennt.
