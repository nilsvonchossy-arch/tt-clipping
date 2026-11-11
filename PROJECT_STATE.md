# Projektstatus

Stand: 11.11.2026 · Plan: [docs/BAUPLAN.md](docs/BAUPLAN.md) v2 · Branch: `phase-0-startklar`

## Aktuelle Phase

**Phase 0 (Startklar):** Code und Tests sind geschrieben, aber **nicht ausgeführt**, weil uv fehlt. **Phase 1 (Material):** kann parallel starten und liegt beim Nutzer.

## Erledigt (mit Beleg)

- 11.11.: Gesamtbauplan v1 geprüft, siehe [docs/REVIEW-2026-11-11.md](docs/REVIEW-2026-11-11.md).
- 11.11.: Bauplan v2 geschrieben, Entscheidungsregister angelegt.
- 11.11.: Privates GitHub-Repo `nilsvonchossy-arch/tt-clipping` angelegt und gepusht.
- 11.11.: Dropbox-Ordner `TT-Clipping/inbox` und `TT-Clipping/exports` angelegt.
- 11.11.: Phase-0-Code auf `phase-0-startklar`:
  - `pyproject.toml`, `.python-version` (3.12)
  - Paket `src/ttclip/` mit `ttclip doctor` und `ttclip probe`
  - `ttclip.example.toml`
  - Tests unter `tests/` mit synthetischen Medien (Umlaut- und Leerzeichenpfade, MKV mit zwei Tonspuren, variable Bildrate, abgeschnittene MP4)
- 11.11.: Testmedien-Annahmen vorab direkt mit FFmpeg 9.0.2 geprüft:
  - Die Datei mit variabler Bildrate meldet `r_frame_rate 30/1` gegen `avg_frame_rate 59/3`.
  - Eine abgeschnittene MP4 lässt ffprobe mit Exit-Code 1 enden.
  - Die Spurtitel im MKV werden gelesen.

## Gate Phase 0

| Prüfung | Stand |
|---|---|
| `uv sync --locked` | nicht ausgeführt (uv fehlt) |
| `uv run ttclip doctor` | nicht ausgeführt |
| `uv run pytest` | nicht ausgeführt |
| Befehle im README | noch offen, folgt nach grünem Lauf |

## Nächster Schritt

- **Nutzer:** in einer eigenen PowerShell `winget install --id astral-sh.uv -e` ausführen. Danach in einem neuen Fenster `uv python install 3.12`.
- **Coding-Agent:** danach `uv lock`, `uv sync --locked`, `uv run pytest`, `uv run ttclip doctor` und `uv run ttclip probe` auf einer Testdatei ausführen. Fehler beheben, README-Befehle eintragen, nach `main` mergen, pushen.
- **Nutzer:** D-01 klären (Creator mit Freigabe oder eigene Aufnahmen), Dropbox-Speicherplatz prüfen, ChatGPT-GitHub-Connector für `tt-clipping` freigeben.

## Offene Entscheidungen (Top 5)

D-01 Material · D-02 Geschäftsmodell · D-09 Budget · D-10 Rechner für die Transkription · D-11 API-Anbieter

## Blocker

- uv und Python 3.12 fehlen (Nutzer installiert sie).
- Kein Testmaterial (D-01). Phase 2 kann erst danach beginnen.

## Umgebung (geprüft 11.11.2026)

- FFmpeg/ffprobe 9.0.2 (gyan.dev über WinGet) mit libx264, aac, libass (`subtitles`, `ass`), `ebur128`, `loudnorm`.
- Git, GitHub CLI (angemeldet), Node.js. 148 GB frei auf C:.
- Es fehlen uv und Python 3.12 (`python` ist nur der Store-Alias). Nicht benötigt: Docker, PostgreSQL.
- Windows hat ein eigenes `clip.exe`, daher heißt der Befehl `ttclip`.
