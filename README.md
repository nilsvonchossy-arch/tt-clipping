# TT Clipping

Lokale Windows-App: aus freigegebenen GTA-RP-Streamaufnahmen begründete Clipvorschläge erstellen, prüfen und als 9:16-MP4 exportieren. Gepostet wird manuell.

**Stand:** Phase 2a: Import, lokale Transkription, Signale und Transkriptfenster. Ranking und Bewertung folgen separat. Details in [PROJECT_STATE.md](PROJECT_STATE.md).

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
