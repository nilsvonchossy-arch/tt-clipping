# Projektstatus

Stand: 11.11.2026 · Plan: [docs/BAUPLAN.md](docs/BAUPLAN.md) v2 · Branch: `main` (Phase 2a gemergt)

## Aktuelle Phase

**Phase 2a (lokale Pipeline): abgeschlossen, technisches Gate bestanden.** Ausschließlich `ingest`, `transcribe`, `signals`, `windows`; Phase 2b/2c nicht begonnen. Phase 0 bleibt abgeschlossen. Fünf Nutzerhighlights liegen als lokale Rohfassung vor; Crayo-Bewertung weiterhin offen (D-17).

## Gate Phase 2a

Geprüft am 11.11.2026 auf Windows, Python 3.12.16, uv 0.13.7, FFmpeg 9.0.2,
faster-whisper 1.2.1, CTranslate2 4.9.0; Intel Core i7-8550U (4 Kerne / 8 Threads).

| Prüfung | Ergebnis |
|---|---|
| `git pull --ff-only`, `git status`, Branch zu Beginn | bestanden: `main` sauber und aktuell; Arbeitsbranch `phase-2-momentsuche` angelegt |
| Paket- und Modellfreigaben | bestanden: Nutzer hat beide Downloads separat freigegeben; danach keine weiteren Downloads |
| `uv sync --locked --offline`, `ttclip doctor` | bestanden, auch nach dem Messlauf: Lockfile installiert, 0 Fehler / 0 Warnungen |
| Tests | bestanden: 75 Tests, keiner übersprungen; synthetische Medien, Whisper-Testadapter ohne Download |
| Ingest am Kalibrierungs-VOD | bestanden: Original-/Audioprüfsumme, 16-kHz-Mono-PCM16, 66.087 dekodierte Videozeitstempel, keine fehlenden oder nicht monotonen PTS; 33–34 ms Abstand, keine VFR erkannt. Dauer separat aus Paketen bestätigt |
| Transkription am Kalibrierungs-VOD | bestanden: vollständiger Lauf, 667 Segmente / 3.684 Wörter; sämtliche Segment- und Wortintervalle ganzzahlige ms innerhalb der Quelle. Messung siehe unten |
| Transkript-Cache am Kalibrierungs-VOD | bestanden: erneuter CLI-Aufruf liefert `cache_hit: true` und dieselbe unveränderte Version; keine erneute Inferenz |
| Signale am Kalibrierungs-VOD | bestanden: 22.051 EBU-R128-Werte, 48 akustische Pausen; Chat `null` |
| Fenster am Kalibrierungs-VOD | bestanden: 30 UTF-8-Textdateien, 90 s / 15 s Überlappung; erstes Fenster `[0, 90000)`, letztes `[2175000, 2205106)` ms. Quellzeitgrenzen und Signal-/Transkriptversionen geprüft |
| Original, Audio und Artefaktprüfsummen / Git-Ausschlüsse / `git diff --check` | bestanden: Eingang und Originalkopie SHA-identisch; Audio, Transkript, Signale und alle Fensterdateien stimmen mit Manifesten überein; lokale Daten nicht in Git |
| `medium`-Vergleich / optionales Chat-Signal | nicht ausgeführt: kein Bedarf bzw. kein Chat-Log; `medium` nicht heruntergeladen |
| Gesamtes Gate Phase 2 (postbare Top 5, Annotation, Vergleich, Kosten) | nicht ausgeführt: gehört zu Phase 2b/2c, nicht zu diesem Auftrag |

Ein erster Testlauf war fehlgeschlagen (MKV mit versetztem Start); durch paketbasierte Spieldauer
behoben und im grünen Testlauf geprüft. Der erste echte Transkriptionsversuch war fehlgeschlagen:
faster-whisper 1.2.1 ruft einen von PyAV 19 entfernten Parameter auf. Behoben durch direkte Übergabe
der lokal eingelesenen PCM-Samples; kein zusätzlicher Download und keine Änderung am VOD.

## Kalibrierung Phase 2a

- Eingabe: `C:\Users\nilsv\TTClipping-Daten\inbox\videoplayback (1).mp4` (einzige Inbox-Datei beim Start).
- Dauer: 2.205.106 ms = 36 min 45,106 s = rund 0,61253 Quellstunden. Kürzer als die im Plan bevorzugten 1–3 h.
- Quelle: `b4f2fc4c7c0f3c6adf691fcb050c69e94b7a6648c2890af8a2347977c1036d9b-a0`.
- Original: 147.516.794 Bytes, 640 × 360, 29,97 fps; Tonspur 0 (globaler Streamindex 1).
- Herkunfts-URL / Creator / Freigabeverweis: `null`, `publish_allowed: false` (lokales Testmaterial).
- Ingest: 48,140 s. Signale: 3,522 s. Transkription: **1.388,975 s = 23 min 8,975 s**;
  **2.267,605 s = 37 min 47,605 s pro Quellstunde** (rund 0,630 Rechenstunden / Quellstunde).
  Gemessen mit `small`, CPU/int8, 4 Threads, Sprache `de`, Beam 5, Wortzeiten. Kein Upload und keine KI-API.
- Modellrevision: `536b0662742c02347bc0e980a01041f333bce120`, lokaler Cache `<daten>\modelle`.
- Die Messung umfasst Modellladen, PCM-Lesen und vollständige Inferenz (Generator bis zum Ende).
  Download, Hash-Prüfung und Cachetreffer sind davon getrennt. Formel:
  `seconds_per_source_hour = elapsed_seconds * 3600000 / source_duration_ms`.
  Dies ist ein einzelner Lauf auf diesem Material, kein Qualitätsvergleich und kein Hardware-Benchmark.
- Reproduzierbare Eingaben: Transkript `20261111T195322-90554c7bf3b4`, Signale
  `20261111T194945-f163ecdf8810`, Fenster `20261111T201650612573-812aa537628b`.
  Rohmessung, Modell-/Audiohashes und Parameter stehen im lokalen Transkript und Manifest.
- Alle VOD-Artefakte liegen ausschließlich unter `TTClipping-Daten\quellen\<source_id>`, nicht in Git.

## Nutzerreferenz zum Kalibrierungs-VOD

- 11.11.: Fünf vom Nutzer selbst notierte Highlights samt Titel als unveränderliche lokale Rohfassung
  `C:\Users\nilsv\TTClipping-Daten\referenz\annotation_KAL-01_v1.json` gesichert; Inhalte bleiben außerhalb von Git.
- Zeitangaben sind ungefähr. Eine vom Nutzer bestätigte Zeitkorrektur wurde übernommen;
  unbekannte Höhepunkte, Typen und Zusatzbewertungen bleiben `null`.
- Prüfung **bestanden**: fünf Einträge, alle Start-/Endintervalle innerhalb der registrierten Quelle,
  bestätigte Korrektur übernommen, JSON nach dem Schreiben erneut eingelesen.
  Abgleich mit dem Bildinhalt **nicht ausgeführt**; keine neuen KI-Vorschläge erzeugt.
- Nutzerhinweis: Das VOD war schwer zu bewerten; später ein weiteres Kalibrierungs-VOD versuchen.
  Die zwei zurückgehaltenen Test-VODs bleiben bis Phase 5 unangetastet. Die Aussagekraft dieses ersten VODs ist begrenzt.
- Dieser Chat kennt nun die Nutzerreferenz. Eine unabhängige Runde 1 muss in einem frischen Kontext
  ohne diese Referenz, Titel oder daraus abgeleitete Beispiele erfolgen. Phase 2b bleibt unbegonnen.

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

- 11.11.: Phase 2a implementiert mit Tests: unveränderlicher Originalimport, Tonspurauswahl,
  tatsächliche PTS-/VFR-Prüfung, auf Quellzeit 0 normalisiertes Audio mit Verzögerungsausgleich;
  lokale Whisper-Wortzeiten mit Hash-/Parameter-Cache und Laufzeitmessung; EBU-R128 + akustische
  Pausen; versionierte 90-s-Fenster mit 15-s-Überlappung, Quellzeiten und Eingabehashes.
  Befehle und Grenzen im README. Reale Kalibrierung siehe oben.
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

- Die VFR-Erkennung in `probe` bleibt eine Heuristik (`r_frame_rate` gegen `avg_frame_rate`). `ingest` prüft tatsächlich dekodierte Videozeitstempel und Paketenden; keine Zeitrechnung aus Framenummern.
- Bei MKV ist `duration_ms` pro Spur `null`, weil MKV die Dauer dort nur als Tag speichert. Die Gesamtdauer steht in `duration_ms` der Datei.
- Pausen sind akustische Stille unter −35 dB für mindestens 500 ms, keine verlässliche Sprachaktivitäts-
  oder Sprechererkennung. Spielton/Musik können Pausen verdecken. Chat-Auswertung ist optional und noch nicht implementiert.
- Wortzeiten und Textqualität werden hier strukturell geprüft; die redaktionelle Eignung bewertet Phase 2b/2c.

## Nächster Schritt

- **Phase 2a ist fertig.** Der Stand bleibt auf `phase-2-momentsuche`; kein Merge nach `main` in dieser Sitzung.
- **Nutzer:** zwei Test-VODs bis Phase 5 zurückhalten und vorher weder ansehen noch auswerten.
- **Nutzer, darf später kommen (D-17):**
  - Fünf Highlights liegen als lokale JSON-Rohfassung vor (siehe Nutzerreferenz); ungefähre Zeiten sind gekennzeichnet.
    Vor der Auswertung bei Bedarf vervollständigen und in die Annotation-Tabelle überführen.
  - Danach Crayo-Top-5 in `crayo-bewertung.csv`. Beides muss bis Phase 2c fertig sein.
  - Die zwei Test-VODs werden erst in Phase 5 gebraucht.
- **Nutzer, nebenbei:** den ChatGPT-GitHub-Connector für `tt-clipping` freigeben.
- **Nach eigenem Auftrag für Phase 2b:** Runde 1 in frischem Kontext ausschließlich mit Fenstern und Rubrik,
  ohne Zugriff auf die Nutzerannotation, ihre Titel oder Beispiele. Zunächst ohne API. Kein Ranking in dieser Sitzung.

## Offene Entscheidungen (Top 5)

D-02 Geschäftsmodell · D-09 Budget · D-10 Rechner für die Transkription · D-11 API-Anbieter · D-12 iPad-Zugang

## Blocker

- Keine technischen Blocker für Phase 2a. D-10 kann anhand der gemessenen 37,79 min pro Quellstunde bewertet werden.
- Nutzerannotation liegt als vorläufige Rohfassung vor; Crayo-Bewertung fehlt weiterhin für Phase 2c.
  Die zwei zurückgehaltenen Test-VODs werden erst in Phase 5 benötigt.

## Umgebung (geprüft 11.11.2026)

- uv 0.13.7 über WinGet. Python 3.12.16 wird von uv verwaltet; `python` im System ist weiter nur der Store-Alias, das ist egal.
- FFmpeg/ffprobe 9.0.2 (gyan.dev über WinGet) mit libx264, aac, libass, `ebur128`, `loudnorm`.
- Git, GitHub CLI angemeldet. 148 GB frei auf C:.
- Lokale Konfiguration `ttclip.toml` (nicht in Git) zeigt auf `C:\Users\nilsv\TTClipping-Daten`. Die Inbox ist lokal; als Exports-Kopie dient `Dropbox\TT-Clipping\exports`.
