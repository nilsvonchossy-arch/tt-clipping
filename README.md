# TT Clipping

Lokale Windows-App: aus freigegebenen GTA-RP-Streamaufnahmen begründete Clipvorschläge erstellen, prüfen und als 9:16-MP4 exportieren. Gepostet wird manuell.

**Stand:** Phase 0 abgeschlossen (Systemcheck und Metadaten). Die Momentsuche folgt in Phase 2. Details in [PROJECT_STATE.md](PROJECT_STATE.md).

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
