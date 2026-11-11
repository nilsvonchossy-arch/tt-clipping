# Entscheidungen

Nur hier gelten Entscheidungen. Chats und Agenten schlagen vor, der Nutzer entscheidet. Status: **offen** · **Annahme** (wird bis zur Bestätigung so behandelt) · **festgelegt** (gilt; Änderung nur mit neuem Eintrag im Protokoll).

| ID | Thema | Status | Festlegung bzw. Frage | v1-Bezug |
|---|---|---|---|---|
| D-01 | Material und Freigabe | festgelegt (11.11., Nutzer) | **Testen:** beliebige öffentliche YouTube-Videos, nur lokal und zur Auswertung (auch per KI-API und Crayo), nicht veröffentlichen. **Veröffentlichen:** nur mit Freigabe, etwa über ein Clipping-Programm (z. B. Papaplatte, Regeln noch prüfen). Die App hat keinen YouTube-Downloader. Quellen tragen `publish_allowed` (Standard `false`), Testexporte `NUR-TEST` im Namen | v1 00 §7 |
| D-02 | Geschäftsmodell | **offen** | Dienstleistung für einen Creator (Posten auf dessen Accounts) oder eigene Clip-Accounts? Davon hängen Rechte, Monetarisierung und spätere Upload-Anbindungen ab. | v1 00 §8 |
| D-03 | Nische im Pilot | Annahme | Deutschsprachige Streamer-Inhalte (Variety, Just Chatting oder GTA RP). Für die drei Pilot-Videos möglichst ein Creator mit festem Layout, z. B. Papaplatte | D03, D04 |
| D-04 | Umfang des Pilots | festgelegt (v2) | Abgeschlossene VODs, manueller Review, manueller Upload, kein automatisches Posten | D02, D05, D08 |
| D-05 | Reihenfolge | festgelegt (v2) | Erst Machbarkeitstest der Momentsuche (Phase 2), dann Clip-Qualität und Oberfläche | 08 §5 (geändert) |
| D-06 | Technik | festgelegt (v2) | Python 3.12 mit uv, FFmpeg, faster-whisper auf der CPU, JSON-Dateien, ab Phase 4 SQLite, ein Worker. Kein PostgreSQL und kein Docker im Pilot | D06, 01 §2 (geändert) |
| D-07 | Repo und Ablage | festgelegt (11.11.) | Privates GitHub-Repo `tt-clipping` ist die Quelle der Wahrheit. Medien liegen lokal in `TTClipping-Daten`, auch der Eingang `inbox`. Dropbox nur optional für fertige Clips (`TT-Clipping/exports`), weil der Dropbox-Speicher nicht für VODs reicht | 09 §1 |
| D-08 | Externes Tool | festgelegt (v2) | Crayo und/oder OpusClip als Vergleich in Phase 1, von Hand. Als Finder zulässig, wenn es besser ist | D07 |
| D-09 | Budget | **offen** | Limit pro Lauf, pro Monat und für den Pilot gesamt. v1 nannte 100–150 € als Diskussionsrahmen | D11 |
| D-10 | Rechner für die Transkription | **offen** | Windows-Laptop als Standard. Mac mini M2 oder API-Transkription, falls die gemessene Laufzeit in Phase 2 zu lang ist | 01 §6 |
| D-11 | API-Anbieter für `ttclip rank` | **offen** | Anthropic oder OpenAI. Erst in Phase 2b nötig; vorher Ranking über das vorhandene Abo | 07 |
| D-12 | iPad-Zugang | **offen** | Tailscale oder nur Desktop. Erst in Phase 4 nötig | 01 §6, 05 §4 |
| D-13 | Keine Clip-Quote | festgelegt | Keine Mindestanzahl Clips pro VOD; schwache Szenen werden nicht ausgegeben | D09 |
| D-14 | Nachvollziehbarkeit | festgelegt | Jede Prompt-, Modell-, Regel- und Schnittversion wird gespeichert | D10 |
| D-15 | Zweite Nische | festgelegt | Erst nach bestandenem Pilot. Bis dahin sind Profile nur Konfigurationsdateien | D01, D12 |
| D-16 | Externes Tool als Beispielquelle | festgelegt (11.11., Nutzer; geändert: OpusClip) | Die Vorschläge von **OpusClip** zum Kalibrierungs-VOD werden von dir bewertet (Vorlage `templates/crayo-bewertung.csv`, Spalte `tool = opusclip`). Postbare werden zu Positiv-, verworfene zu Negativbeispielen für den Highlight-Prompt (Runde 2 in Phase 2b). Das Tool ist kein Maßstab für „gut“, nachgeahmt wird nicht | – |
| D-17 | Zeitpunkt der Annotation | festgelegt (11.11.) | Phase 2 startet schon mit Freigabe und Kalibrierungs-VOD. Annotation und Crayo-Bewertung müssen erst bis Phase 2c fertig sein und werden vor dem Ansehen von Vorschlägen erstellt. Test-VODs erst bis Phase 5 | 06 §2 |
| D-18 | Externe Werkzeuge | festgelegt (11.11., Nutzer) | Agenten schlagen rechtzeitig externe Anwendungen vor, die Arbeit sparen: zu Beginn jeder Phase und sobald etwas zäh wird (BAUPLAN §14, Liste in WERKZEUGE.md). Der Nutzer entscheidet über jeden Einsatz | 07 §9 |

## Protokoll

| Datum | Eintrag |
|---|---|
| 11.11.2026 | Phase 2a: Nutzer genehmigt faster-whisper samt Paketabhängigkeiten und separat das Modell `small` (Systran/faster-whisper-small, MIT, rund 486 MB). Installation über `uv add faster-whisper`, Modellcache lokal in `TTClipping-Daten\modelle`. CPU/int8 und Sprache de wie D-06. Die Befehle laden keine Modelle automatisch nach. Die lokale PCM-Eingabe umgeht die inkompatible Dateidecoder-Kombination faster-whisper 1.2.1/PyAV 19 ohne zusätzliche Downloads. D-10 bleibt bis zur Bewertung der Laufzeit offen. |
| 11.11.2026 | Gesamtbauplan v1 geprüft (siehe [REVIEW-2026-11-11.md](REVIEW-2026-11-11.md)). Der Nutzer beauftragt die Überarbeitung zu einem für ihn realisierbaren Plan und das Anlegen von Repo und Ablage. Daraus entstehen Bauplan v2 sowie D-04 bis D-08 als „festgelegt (v2)“. Der Nutzer kann jede dieser Festlegungen mit einem neuen Eintrag ändern. |
| 11.11.2026 | Der Befehl heißt `ttclip` statt `clip`, die Konfiguration `ttclip.toml`. Grund: Windows bringt `C:\Windows\System32\clip.exe` (Zwischenablage) mit. Ein versehentlich gestartetes `clip` würde dort auf Eingabe warten. Das Paket heißt `ttclip`, das Projekt `tt-clipping`. |
| 11.11.2026 | Phase 0 nutzt nur die Python-Standardbibliothek (argparse, tomllib), ohne CLI-Framework. Weniger Abhängigkeiten; ein Framework kann später kommen, wenn die Befehle wachsen. |
| 11.11.2026 | Idee des Nutzers: Die KI soll von Crayo lernen. Umgesetzt als D-16 (bewertete Beispiele, zwei Runden ohne und mit Beispielen) und D-17 (Annotation darf später kommen, aber vor dem Ansehen von Vorschlägen). Die Rollen aus v1 sind in BAUPLAN §2 den Phasen zugeordnet; einen eigenen Schritt „Chats bauen“ gibt es nicht. Neue Vorlage `templates/crayo-bewertung.csv`. |
| 11.11.2026 | Der Dropbox-Speicher des Nutzers reicht nicht für große Aufnahmen. Der Eingang ist jetzt lokal (`TTClipping-Daten\inbox`, Standard in `ttclip.toml`), D-07 ist angepasst. Dropbox bleibt optional für fertige Clips. Der leere Ordner `Dropbox\TT-Clipping\inbox` wurde entfernt. |
| 11.11.2026 | Wunsch des Nutzers: externe Werkzeuge (z. B. Higgsfield) rechtzeitig vorschlagen. Umgesetzt als D-18, BAUPLAN §14 und `docs/WERKZEUGE.md` mit Kandidaten pro Phase. Higgsfield ist dort als „Idee, frühestens Phase 3“ bewertet (Cover, Hook, Upscaling; KI-Kennzeichnung nötig). |
| 11.11.2026 | Der Nutzer will zum Trainieren beliebige YouTube-Videos nutzen statt einen Creator anzufragen. D-01 ist festgelegt mit zwei Stufen (Testen vs. Veröffentlichen), D-03 erweitert. Ein offizielles Papaplatte-Clipping-Programm ließ sich per Websuche nicht belegen; die Regeln werden vor dem ersten Post gelesen. `prompts/PHASE1-CREATOR-CHATGPT.md` gilt erst für die Veröffentlichungsfreigabe. |
| 11.11.2026 | Crayo geht nur kostenpflichtig; der Nutzer nutzt die kostenlose Stufe von **OpusClip** und hält es für die bessere Seite. OpusClip ersetzt Crayo als Vergleich und Beispielquelle (D-16). Die Vorlage `crayo-bewertung.csv` gilt unverändert mit `tool = opusclip`. |
| 11.11.2026 | OpusClip-Bewertung durch den Nutzer: alle 6 Top-Clips **nicht postbar** (`wrong_crop`, zu wenig Gameplay sichtbar). Die Momente selbst waren stark, und die vergrößerte Facecam bei lauten Reaktionen war gut. Folgen: Die Opus-Momente gelten in Runde 2 als **positive Moment-Beispiele** (Fehler im Layout, nicht in der Auswahl). Für Phase 3 sind „Gameplay groß“ als Standard und eine dynamische Facecam (`layout_timeline`) in BAUPLAN festgehalten. Nach BAUPLAN §5 („gute Auswahl, falscher Crop → Layout verbessern“) liegt der Hebel beim Layout. |
