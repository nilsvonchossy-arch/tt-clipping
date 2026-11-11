# TT Clipping

Lokale Windows-App: aus freigegebenen GTA-RP-Streamaufnahmen begründete Clipvorschläge erstellen, prüfen und als 9:16-MP4 exportieren. Gepostet wird manuell.

**Stand:** Planung abgeschlossen, noch kein lauffähiger Code. Details in [PROJECT_STATE.md](PROJECT_STATE.md).

| Datei | Inhalt |
|---|---|
| [PROJECT_STATE.md](PROJECT_STATE.md) | Wo wir stehen, nächster Schritt, Blocker |
| [docs/BAUPLAN.md](docs/BAUPLAN.md) | Gültiger Plan (v2) mit Phasen und Gates |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Entscheidungen und offene Fragen |
| [docs/REVIEW-2026-11-11.md](docs/REVIEW-2026-11-11.md) | Prüfung des Gesamtbauplans v1 |
| [docs/archiv/](docs/archiv/) | Gesamtbauplan v1 und Stream-Clipping-Bauplan (historisch) |
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | Regeln für KI-Agenten |
| [prompts/](prompts/) | Startprompts für ChatGPT und Coding-Agenten |
| [templates/](templates/) | Annotation, Bewertung, Freigabe, Übergabe |

## Mit ChatGPT und Claude arbeiten

- **Claude Code** schreibt Code und führt FFmpeg aus. Ordner: `C:\Users\nilsv\Code\tt-clipping`, Startprompt [prompts/START-CODING.md](prompts/START-CODING.md).
- **ChatGPT** liest das Repo über den GitHub-Connector, plant und prüft gegen. Startprompt: [prompts/START-CHATGPT.md](prompts/START-CHATGPT.md).
- **Medien** liegen nie im Repo, sondern in `C:\Users\nilsv\TTClipping-Daten`. Ein- und Ausgang läuft über Dropbox `TT-Clipping/`.

Regeln und Einrichtung: [docs/BAUPLAN.md §9](docs/BAUPLAN.md#9-zusammenarbeit-von-chatgpt-und-claude).

## Befehle

Noch keine; sie folgen ab Phase 0.
