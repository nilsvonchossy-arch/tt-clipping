# Projektstatus

Stand: 11.11.2026 · Plan: [docs/BAUPLAN.md](docs/BAUPLAN.md) v2 · Branch: `main`

## Aktuelle Phase

**Phase 0 (Startklar): abgeschlossen.** Phase 1 (Material und Referenz) liegt beim Nutzer. Phase 2 beginnt, sobald Material und Freigabe da sind (D-01).

## Gate Phase 0

Geprüft am 11.11.2026 mit uv 0.13.7, Python 3.12.16, FFmpeg 9.0.2:

| Prüfung | Ergebnis |
|---|---|
| `uv sync --locked` | bestanden (7 Pakete, `uv.lock` eingecheckt) |
| `uv run --locked pytest` | bestanden: 46 Tests, keiner übersprungen |
| `uv run --locked ttclip doctor` (PowerShell, echte `ttclip.toml`) | bestanden: 0 Fehler, 0 Warnungen. Datenordner `C:\Users\nilsv\TTClipping-Daten` angelegt, Dropbox-Ordner gefunden |
| `uv run --locked ttclip probe` | bestanden auf einem synthetischen 1080p60-MKV mit zwei benannten Tonspuren im Umlaut-Pfad. Eine beschädigte Datei liefert eine verständliche Meldung und Exit-Code 1 |
| Befehle im README | erledigt |

## Erledigt (mit Beleg)

- 11.11.: Gesamtbauplan v1 geprüft: [docs/REVIEW-2026-11-11.md](docs/REVIEW-2026-11-11.md). Bauplan v2 und Entscheidungsregister angelegt.
- 11.11.: Privates GitHub-Repo `nilsvonchossy-arch/tt-clipping`, Dropbox-Ordner `TT-Clipping/inbox` und `exports`.
- 11.11.: Phase 0:
  - Paket `src/ttclip` mit `ttclip doctor` und `ttclip probe`
  - `ttclip.example.toml`
  - Tests unter `tests/` mit synthetischen Medien: Umlaut- und Leerzeichenpfade, MKV mit zwei Tonspuren, variable Bildrate, abgeschnittene MP4. Die Tests berühren den echten Benutzerordner nicht.
- Der Befehl heißt `ttclip`, weil Windows schon `clip.exe` hat (DECISIONS-Protokoll).
- 11.11.: Große Aufnahmen bleiben lokal, weil der Dropbox-Speicher nicht reicht. Neuer Standard-Eingang `C:\Users\nilsv\TTClipping-Daten\inbox` (von `ttclip doctor` angelegt). Dropbox nur noch optional für fertige Clips. 48 Tests grün.
- 11.11.: Regel für Werkzeugvorschläge (D-18, BAUPLAN §14) und [docs/WERKZEUGE.md](docs/WERKZEUGE.md) mit Kandidaten pro Phase, darunter Higgsfield (Idee, Phase 3) und TwitchDownloader (Chat-Log, Phase 1).

## Bekannte Grenzen

- Die VFR-Erkennung in `probe` ist eine Heuristik (`r_frame_rate` gegen `avg_frame_rate`). Eine belastbare Zeitstempelprüfung folgt beim Ingest in Phase 2.
- Bei MKV ist `duration_ms` pro Spur `null`, weil MKV die Dauer dort nur als Tag speichert. Die Gesamtdauer steht in `duration_ms` der Datei.

## Nächster Schritt

- **Nutzer, für den Start von Phase 2 nötig:** drei öffentliche YouTube-Videos aussuchen (möglichst ein Creator, gleiches Layout, je 1–3 h; D-01) und das erste davon als **Kalibrierungs-VOD** (MP4/MKV) nach `C:\Users\nilsv\TTClipping-Daten\inbox` legen. Die anderen beiden nicht ansehen und nicht auswerten, bis Phase 5.
- **Nutzer, darf später kommen (D-17):**
  - Annotation in `annotation.csv`, bevor du irgendeinen Vorschlag siehst; gut während der Transkription.
  - Danach Crayo-Top-5 in `crayo-bewertung.csv`. Beides muss bis Phase 2c fertig sein.
  - Die zwei Test-VODs werden erst in Phase 5 gebraucht.
- **Nutzer, nebenbei:** den ChatGPT-GitHub-Connector für `tt-clipping` freigeben.
- **Coding-Agent (Phase 2a):** sobald ein Kalibrierungs-VOD vorliegt, mit `ttclip ingest` und `ttclip transcribe` beginnen. Vorher faster-whisper per `uv add` aufnehmen und das Modell bewusst herunterladen.

## Offene Entscheidungen (Top 5)

D-02 Geschäftsmodell · D-09 Budget · D-10 Rechner für die Transkription · D-11 API-Anbieter · D-12 iPad-Zugang

## Blocker

- Das erste Testvideo liegt noch nicht in der `inbox`. Phase 2 startet, sobald es da ist.

## Umgebung (geprüft 11.11.2026)

- uv 0.13.7 über WinGet. Python 3.12.16 wird von uv verwaltet; `python` im System ist weiter nur der Store-Alias, das ist egal.
- FFmpeg/ffprobe 9.0.2 (gyan.dev über WinGet) mit libx264, aac, libass, `ebur128`, `loudnorm`.
- Git, GitHub CLI angemeldet. 148 GB frei auf C:.
- Lokale Konfiguration `ttclip.toml` (nicht in Git) zeigt auf `C:\Users\nilsv\TTClipping-Daten`. Die Inbox ist lokal; als Exports-Kopie dient `Dropbox\TT-Clipping\exports`.
