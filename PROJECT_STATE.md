# Projektstatus

Stand: 12.11.2026 · Plan: [docs/BAUPLAN.md](docs/BAUPLAN.md) v2 · Branch: `phase-2b-runde2` (ausgehend von `main` e8d9276)

## Aktuelle Phase

**Phase 2b Runde 2 und Phase 2c: technisch fertig, redaktionelle Abnahme offen.** Runde 2 (Ranking mit
Beispielen und Codex-Forschung) ist versioniert. Beide Runden sind als Vorschau gerendert und
in einem Blindpaket gemischt. **Das Phase-2-Qualitätsgate (mindestens 3 von 5 postbar,
Precision@5, Treffer gegen die Annotation) wartet auf deine Bewertung.** Kennzahlen gibt es erst danach.
Runde 1 ist seit fb054ac in `main`; Runde 2 und 2c liegen auf `phase-2b-runde2` und sind noch nicht gemergt.

> **Vor der Blindbewertung:** Bitte keine Kandidatenlisten, `candidates.json`, Vorschauordner,
> `INTERN_…`-Protokolle oder `zuordnung.json` öffnen. Deshalb steht hier auch keine Top-5-Tabelle mehr.
> Die Runde-1-Tabelle stand bis Commit e8d9276 in dieser Datei. Wer sie gelesen hat, kennt einen Teil der
> Herkunft; die Bewertung ist dann nur teilweise blind.

## Bewertung durch dich (offen)

- Paket: `C:\Users\nilsv\TTClipping-Daten\referenz\blind\20261112T002500483369-d5e296eda6c0-NUR-TEST\`
- Darin `bewertung.csv` (10 Zeilen, nur `blind_id` ausgefüllt), `videos\B-XXXX-NUR-TEST.mp4`, `LIES_MICH.txt`.
- Jede Zeile: `postbar` ja/nein, die fünf 0–4-Werte, bei „nein“ ein `fehlergrund`, `nacharbeit_min`, `notiz`.
- Danach rechnet ein Agent je Runde Precision@5, Treffer gegen deine Annotation und den Opus-Vergleich und
  trägt die Entscheidung nach BAUPLAN Phase 2 in `docs/DECISIONS.md` ein.

## Phase 2c · technische Fertigstellung

Ausgeführt am 12.11.2026 mit FFmpeg 9.0.2, kein Upload, keine KI-API.

| Prüfung | Ergebnis |
|---|---|
| `ttclip preview` Runde 1 (Kandidaten `20261111T224038446867-e892f0666563`) | bestanden: Vorschau `20261112T002008956299-e724dde0a16f`, 5 Dateien |
| `ttclip preview` Runde 2 (Kandidaten `20261112T002339769266-84da089d3a94`) | bestanden: Vorschau `20261112T002340917530-c35a3947d3e0`, 5 Dateien |
| Gleiche Vorschauparameter für beide Runden | bestanden: 480×854, ganzes Quellbild auf volle Breite (480×270), Letterbox, H.264/AAC, ohne Metadaten (D-20) |
| ffprobe je Datei | bestanden: Größe, Codecs; Dauer +20 bis +32 ms gegenüber dem Intervall (Grenze ±150 ms) |
| Visuelle Sichtung (Kontaktbögen, je 12 Bilder) | bestanden: Gameplay, Minimap/HUD, eingebrannte Facecam, Chat und Spieluntertitel sichtbar, keine Randverluste, keine doppelte Facecam. Nachteil: Bildband klein, Text am Handy kaum lesbar |
| Ton | bestanden: `volumedetect` auf allen 10, mittlerer Pegel −16,9 bis −23,1 dB; **nicht angehört** |
| `ttclip blind` | bestanden: Paket `20261112T002500483369-d5e296eda6c0-NUR-TEST`, 10 Zufalls-IDs, Zuordnung und Seed nur intern |
| Informationsleck im Paket | bestanden: Dateinamen, CSV, `LIES_MICH.txt`, `paket.json` ohne Runde, Rang, Score, Arbeitstitel oder Versionen (automatische Prüfung und Stichprobe); gleiche Zeitstempel der Videos. Nicht verdeckt: Clipdauer und Dateigröße |
| Überschneidungen zwischen den Runden | 3 Paare, bleiben im Nenner (in `zuordnung.json` vermerkt) |
| Redaktionelle Abnahme, Kennzahlen, Phase-2-Gate | **nicht ausgeführt**, wartet auf deine Bewertung |

## Phase 2b · Runde 2

Erstellt am 12.11.2026 durch claude-opus-5-5 (Claude Code, Abo), **kein API-Aufruf, keine Kosten**.
Auftrag: `referenz\codex-opus-uebergabe-v1\CLAUDE_AUFTRAG.md` (Übernahme aus Codex).

| Prüfung | Ergebnis |
|---|---|
| Runde 1 unverändert | bestanden: `ranking_v1.md` SHA-256 `92ae08c1…` gleich (Test); `candidates-check` der Runde-1-Version mit neuem Code ok, dieselben 2 Längenwarnungen |
| `prompts/ranking_v2.md`, `prompts/beispiele_v1.md` | erledigt; abstrahiert, ohne Zitate oder Quellzeiten; Ladeverweise mit SHA-256 auf lokale Daten |
| Lokale Beispieldatei | erledigt: `referenz\beispiele_v1_lokal.json` (17 Beispiele: H01–H05 Nutzer, O1–O6 Opus positiv wegen `wrong_crop`, O7–O12 nur beobachtet) |
| Tatsächlich gelesene lokale Quellen | 12 Dateien mit Hash im Manifest (`local_inputs_read`); der Codex-Patch wurde nur gelesen |
| Entwurf aus allen 30 Fenstern, Grenzen mit Bild geprüft | erledigt: 17 Ereignisse, 15 Kontaktbögen aus dem Original, Szenenhinweise (`scdet`) und Wortzeiten nur als Hinweise |
| Erster Lauf `20261112T001959124162-e78543bd7af6` | **fehlerhaft und ersetzt:** Bei der Vorschau-Sichtung zeigte sich bei einem Kandidaten ein zu hoher Hook-Wert, weil die Bildhandlung später einsetzt als notiert (Details im internen Protokoll; nach der Bewertung offenlegen). Die Version bleibt erhalten, wird aber nicht verwendet |
| Korrektur 1 `20261112T002339769266-84da089d3a94` | bestanden: `candidates` und `candidates-check` ok, 0 Warnungen; `round = 2`, Prompt- und Beispiel-Hashes im Manifest |
| Regeländerungen offen ausgewiesen | erledigt: `rule_changes` im Entwurf, D-19 |
| Aussagekraft | Kalibrierung auf bekannten Beispielen desselben VODs, **kein Blindtest**, kein Nachweis allgemeiner Qualität oder Opus-Ähnlichkeit |

Intern (erst nach der Bewertung öffnen): `quellen\<source_id>\entwuerfe\INTERN_laufprotokoll_runde2_2c_vor_bewertung_nicht_oeffnen.md`.

## Tests (12.11.2026, tatsächlicher Checkout)

| Prüfung | Ergebnis |
|---|---|
| `uv run --offline --locked pytest` | bestanden: 155 Tests (107 bisherige + 32 Ranking v2 + 16 Vorschau/Blind), synthetische Medien |
| `uv run --offline --locked ttclip doctor` | bestanden: 0 Fehler, 0 Warnungen |
| Forschungs-Gesamttest von Codex | nicht übernommen: dort 3 OneDrive-bedingte Doctor-Fehler; die Abnahme oben stammt nur aus diesem Checkout |

## Phase 2b · Runde 1

Erstellt am 11.11.2026 in einem frischen Kontext durch claude-opus-5-5 (Claude Code, Abo).
**Kein API-Aufruf, kein Download, keine Kosten** (daher kein CostLog-Eintrag). Seit fb054ac in `main`.
Gelesen wurden nur Rubrik, Fenster, Signale und Quelle; keine Referenzen oder Beispiele.

| Prüfung | Ergebnis |
|---|---|
| `prompts/ranking_v1.md` nach §7 | erledigt; SHA-256 steht im Manifest jeder Kandidatenversion |
| Entwurf gegen 30 Fenster validiert | erster Lauf **fehlgeschlagen** (drei unvollständige `window_ids`), nach Korrektur bestanden |
| `ttclip candidates` | bestanden: Version `20261111T224038446867-e892f0666563`, Top 5 + 7 weitere, 2 Ausschlüsse |
| `ttclip candidates-check` | bestanden, 2 Längenwarnungen (19,7 s und 19,5 s) |
| Redaktionelle Qualität | wird mit dem Blindpaket bewertet |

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
- Runde 1 lief am 11.11. in einem frischen Kontext ohne diese Referenz. Runde 2 nutzt sie ausdrücklich als
  Beispielquelle (12.11., `beispiele_v1`).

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

- 12.11.: Phase 2b Runde 2 und Phase 2c auf `phase-2b-runde2` (Übernahme aus Codex):
  `prompts/ranking_v2.md`, `prompts/beispiele_v1.md`, Regeln je Promptversion in `src/ttclip/ranking.py`
  (Varianten, `peak_ms = null`, Länge mit Begründung, Erzählbogen, Hashes lokaler Beispielquellen),
  `src/ttclip/preview.py` (`ttclip preview`), `src/ttclip/blind.py` (`ttclip blind`), 48 neue Tests,
  README, D-19, D-20. Ergebnisse siehe oben.
- 11.11.: Phase 2b Runde 1 (seit fb054ac in `main`): versionierter Prompt `prompts/ranking_v1.md`,
  Modul `src/ttclip/ranking.py` mit `ttclip candidates` (Entwurf prüfen, Priorität rechnen,
  unveränderlich versionieren) und `ttclip candidates-check`, 32 neue Tests, README-Abschnitt.
  Ergebnis am Kalibrierungs-VOD siehe „Phase 2b · Runde 1“.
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
- Ranking Runde 1 beruht nur auf Transkript und Lautheit. Pointen, die nur im Bild passieren, sind
  `null` oder als unsicher markiert. Sprecher (Spielfigur oder Streamer) sind nicht getrennt.
- Die Belegprüfung stellt nur fest, dass Zitate wörtlich im Transkript stehen. Ob die Deutung stimmt,
  prüft sie nicht. Dass „Vielfalt“ beachtet wurde, steht nur als Hinweis im Ergebnis und wird nicht maschinell erzwungen.
- Ohne `PYTHONIOENCODING=utf-8` zeigt die Windows-Konsole Umlaute in Fehlermeldungen als `?`; die Dateien sind korrekt UTF-8.
- Runde 2 ist auf demselben VOD kalibriert, aus dem die Beispiele stammen. Ob die Regeln allgemein helfen,
  zeigt erst eine unbekannte Quelle (Phase 5).
- Bildprüfung in Runde 2 über Kontaktbögen (Stichproben im Abstand von Sekunden), kein Ansehen in Echtzeit.
  Eine falsche Grenznotiz wurde erst bei der Vorschau-Sichtung gefunden (Korrektur 1).
- Die Vorschau zeigt das volle Bild nur als kleines Band (480×270). Für die Momentbewertung reicht das,
  zum Posten nicht. Das Layout folgt in Phase 3.
- Im Blindpaket verraten Clipdauer und Dateigröße nichts direkt, unterscheiden sich aber; Runde-2-Clips
  sind im Mittel länger. Wer die alte Runde-1-Tabelle kennt, kann Inhalte zuordnen.
- Die Variantenprüfung stellt nur fest, dass eine Begründung vorhanden ist, nicht ob sie redaktionell stimmt.

## Nächster Schritt

- **Du:** das Blindpaket bewerten (siehe „Bewertung durch dich“). Bitte vorher keine Kandidaten- oder
  Vorschaudaten öffnen. Vorhandene Bewertungen werden nie überschrieben; ein neues Paket hätte neue IDs.
- **Danach (Agent):** Zuordnung auflösen, Kennzahlen je Runde mit Nennern (Precision@5, Treffer gegen
  H01–H05, Vergleich mit den Opus-Momenten) berechnen und die Phase-2-Entscheidung als Vorschlag in
  `docs/DECISIONS.md` eintragen. Überschneidungen zwischen den Runden bleiben im Nenner.
- **Merge:** `phase-2b-runde2` nach `main`, sobald du die technische Fertigstellung freigibst.
- **Unabhängig:** Codex untersucht die nachgereichten Opus-Plätze 13–18 separat; daraus wurde hier nichts
  übernommen. Die zwei Test-VODs bleiben bis Phase 5 unangetastet.
- **Nutzer, nebenbei:** den ChatGPT-GitHub-Connector für `tt-clipping` freigeben.

## Offene Entscheidungen (Top 5)

D-02 Geschäftsmodell · D-09 Budget · D-10 Rechner für die Transkription · D-11 API-Anbieter · D-12 iPad-Zugang

## Blocker

- Keine technischen Blocker. Die redaktionelle Abnahme und das Phase-2-Gate warten auf deine Bewertung des Blindpakets.

## Umgebung (geprüft 11.11.2026, Doctor erneut 12.11.2026)

- uv 0.13.7 über WinGet. Python 3.12.16 wird von uv verwaltet; `python` im System ist weiter nur der Store-Alias, das ist egal.
- FFmpeg/ffprobe 9.0.2 (gyan.dev über WinGet) mit libx264, aac, libass, `ebur128`, `loudnorm`.
- Git, GitHub CLI angemeldet. 141 GB frei auf C: (12.11.).
- Lokale Konfiguration `ttclip.toml` (nicht in Git) zeigt auf `C:\Users\nilsv\TTClipping-Daten`. Die Inbox ist lokal; als Exports-Kopie dient `Dropbox\TT-Clipping\exports`.
