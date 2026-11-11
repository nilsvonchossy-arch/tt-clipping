# Projektstatus

Stand: 11.11.2026 · Plan: [docs/BAUPLAN.md](docs/BAUPLAN.md) v2 · Branch: `main`

## Aktuelle Phase

**Phase 0 (Startklar):** noch nicht begonnen. **Phase 1 (Material):** kann parallel starten und liegt beim Nutzer.

## Erledigt (mit Beleg)

- 11.11.: Gesamtbauplan v1 geprüft, siehe [docs/REVIEW-2026-11-11.md](docs/REVIEW-2026-11-11.md).
- 11.11.: Bauplan v2 geschrieben, Entscheidungsregister angelegt.
- 11.11.: Repo angelegt und als privates GitHub-Repo `nilsvonchossy-arch/tt-clipping` gepusht.
- 11.11.: Dropbox-Ordner `TT-Clipping/inbox` und `TT-Clipping/exports` angelegt.

## Nächster Schritt

- **Coding-Agent:** Phase 0 umsetzen. uv per WinGet installieren (das macht der Nutzer in einer eigenen PowerShell). Danach Projektgerüst, `clip doctor`, `clip probe`, Tests mit synthetischer Datei.
- **Nutzer:** D-01 klären (Creator mit Freigabe oder eigene Aufnahmen), außerdem Dropbox-Speicherplatz prüfen.
- **Nutzer:** ChatGPT-GitHub-Connector für `tt-clipping` freigeben (BAUPLAN §9).

## Offene Entscheidungen (Top 5)

D-01 Material · D-02 Geschäftsmodell · D-09 Budget · D-10 Rechner für die Transkription · D-11 API-Anbieter

## Blocker

- Kein Testmaterial (D-01). Phase 2 kann erst danach beginnen.

## Umgebung (geprüft 11.11.2026)

- FFmpeg/ffprobe 9.0.2 (gyan.dev über WinGet) mit libx264, aac, libass (`subtitles`, `ass`), `ebur128`, `loudnorm`.
- Git, GitHub CLI (angemeldet), Node.js. 148 GB frei auf C:.
- Es fehlen uv und Python 3.12 (`python` ist nur der Store-Alias). Nicht benötigt: Docker, PostgreSQL.
