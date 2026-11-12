# TT Clipping – Bauplan v2

Stand 11. November 2026 · Gültige Arbeitsgrundlage. Ersetzt den Gesamtbauplan v1 und den Stream-Clipping-Bauplan; beide liegen unverändert unter [archiv/](archiv/). Die Begründung der Änderungen steht in [REVIEW-2026-11-11.md](REVIEW-2026-11-11.md).

## In einem Satz

Eine lokale Windows-App macht aus deutschsprachigen Streamaufnahmen bis zu fünf begründete Clipvorschläge. Du prüfst und korrigierst sie in wenigen Minuten und postest das fertige 9:16-MP4 selbst.

## Was sich gegenüber v1 ändert

| v1 | v2 | Grund |
|---|---|---|
| Erst Plattform bauen (7 Tickets, geschätzt 40–100 h), dann KI-Auswahl testen | Zuerst ein Machbarkeitstest der Momentsuche mit echten VODs, erst danach bauen | Das größte Risiko zuerst prüfen |
| PostgreSQL, Jobqueue mit Lease/Heartbeat/Fencing, Idempotency-Keys, Freigabe-Hashes | JSON-Dateien pro Lauf, ab Phase 4 SQLite, ein Worker | Eine Person, ein Rechner; Postgres und Docker sind nicht installiert |
| 18 Tickets, 11 Rollenprompts, bis zu 4 parallele Chats | 6 Phasen mit je einem Gate; ein Planungschat und ein Coding-Agent | Weniger Abstimmung, mehr Ergebnis |
| Crayo-Vergleich erst nach dem Ingest-Ticket | Externer Vergleich in Phase 1 von Hand | Kostet keinen Code und kann den Eigenbau überflüssig machen |
| Sprechertrennung, Twitch-Chat und Dateitransfer fehlten oder waren Randnotiz | Als Signal bzw. eigener Schritt eingeplant | GTA RP lebt von Dialog und Chatreaktionen; VODs haben 10–30 GB |
| Kein Abbruchkriterium | Entscheidungsregel und Zeitgrenze nach Phase 2 | Deine Zeit schützen |
| Publishing, Analytics, Kostenreservierung und Widerruf im Pilot-Datenmodell | Nach dem Pilot | Für manuellen Upload nicht nötig |
| iPad-Bedienung und „nur 127.0.0.1“ widersprachen sich | iPad optional über Tailscale (D-12) | Erreichbar, ohne die App ins Internet zu stellen |

**Was aus v1 bleibt:** Zeitachse in ganzzahligen Millisekunden mit `[start_ms, end_ms)`. Quellzeit und Ausgabezeit sind getrennt. Ereignis und Kandidat sind verschiedene Objekte, fehlende Werte sind `null` statt 0. Prompts und Regeln werden versioniert. Die Bewertungsrubrik, die Prüfung auf zurückgehaltenem Material und die Plattform- und Rechtegrenzen gelten weiter.

## 1. Ziel des Pilots

| | Pilot |
|---|---|
| **Eingabe** | 3 öffentlich verfügbare YouTube-Videos als Testmaterial (D-01): am besten Stream-Mitschnitte desselben deutschsprachigen Creators mit gleichem Layout, je 1–3 Stunden. Veröffentlicht wird nur aus Material mit Freigabe, etwa über ein Clipping-Programm. |
| **Ausgabe** | Pro VOD bis zu 5 Vorschläge mit Zeitmarken und Begründung. Fertiger Clip als 1080 × 1920, H.264, AAC 48 kHz, 30 fps, `yuv420p`, mit Untertiteln. Dazu Caption-Text und Manifest. |
| **Veröffentlichung** | Du lädst manuell in der TikTok-App hoch. Die App postet nichts. |

**Der Pilot ist bestanden**, wenn auf zwei zurückgehaltenen VODs alle vier Punkte erfüllt sind:

1. Mindestens 3 von 5 Vorschlägen sind postbar: Precision@5 ≥ 0,6, immer mit Zähler und Nenner angegeben.
2. Die aktive Nacharbeit liegt im Median bei höchstens 3 Minuten pro freigegebenem Clip.
3. Die Kosten pro freigegebenem Clip liegen unter deinem Limit (D-09).
4. Kein Clip hat falsche Zeiten, eine falsche Quelle oder verschobene Untertitel.

**Postbar** heißt: verständlicher Einstieg, abgeschlossene Pointe oder Aktion, nach höchstens 2 Minuten Korrektur freigabefähig.

**Nicht im Pilot:** automatisches Posten, Analytics-Import, zweite Nische, Cloud-Betrieb, mehrere Nutzer, Live-Clipping, n8n.

## 2. Wer macht was

| Rolle | Wer | Aufgaben |
|---|---|---|
| Entscheider, Material, Bewertung | **Du** | Testvideos auswählen, Annotation, Clips am Handy ansehen, Freigabe, Posten, Entscheidungen |
| Coding-Agent (schreibt) | **Claude Code** in Claude Desktop (Code → Lokal), alternativ Codex | Code, Tests, FFmpeg-Läufe, Commits, `PROJECT_STATE.md` |
| Planungs- und Prüfchat (liest) | **ChatGPT** oder **claude.ai**, über den GitHub-Connector | Entscheidungen vorbereiten, Ergebnisse gegenprüfen, Recherche. Änderungen als Übergabe oder Pull Request |
| KI im Produkt | Sprachmodell per API (ab Phase 2b) | Momente bewerten. Alles Deterministische macht Code |

Pro Phase arbeitet genau ein Coding-Agent mit Schreibzugriff. Die Zusammenarbeit steht in Abschnitt 9.

### Die Chat-Rollen aus v1: wo sie im Pilot stecken

In v1 sollte jede Aufgabe einen eigenen Chat bekommen. In v2 wird jede Rolle zu einem **Prompt plus Befehl** in der App, gebaut in der Phase, in der sie gebraucht wird. Gearbeitet wird pro Phase in **einer** Claude-Code-Sitzung mit genau dieser Aufgabe (Startprompt: [`prompts/START-CODING.md`](../prompts/START-CODING.md)). Einen eigenen Schritt „Chats bauen“ gibt es nicht.

| Rolle aus v1 | Wird im Pilot zu | Phase |
|---|---|---|
| Momentfinder (Highlights) | `prompts/ranking_v1.md` und `prompts/beispiele_v1.md`, Befehl `ttclip rank` | 2 |
| Gestaltung und Schnitt | `ttclip render` mit Layouts, Untertiteln und Ton | 3 |
| Redaktion (Titel, Caption) | Caption-Vorschlag im Exportpaket | 3 |
| Review | Lokale Review-Seite | 4 |
| Nischenradar | Recherche im ChatGPT-Chat bei Bedarf, kein Code | jederzeit |
| Ergebnisanalyse | Analytics-Rückfluss | nach dem Pilot |

## 3. Rechner und Werkzeuge

Vorabcheck vom 10. und 11. November:
- Windows 11, rund 24 GB RAM, keine CUDA-Grafik (RX 550 / UHD 620), 148 GB frei auf C:.
- FFmpeg und ffprobe 9.0.2 über WinGet, mit `libx264`, `aac`, `subtitles`/`ass` (libass), `ebur128` und `loudnorm`.
- Git und GitHub CLI angemeldet, Node vorhanden.
- Python gibt es nur als Store-Alias, uv fehlt. Docker und PostgreSQL fehlen; beide werden nicht gebraucht.

| Werkzeug | Ab Phase | Zweck |
|---|---|---|
| uv + Python 3.12 | 0 | Projekt, Lockfile, `uv run ttclip …` |
| FFmpeg / ffprobe | 0 | Metadaten, Schnitt, Layout, Untertitel, Lautheit |
| pytest | 0 | Tests |
| faster-whisper (CPU, `int8`) | 2 | Transkript mit Wortzeiten |
| API-Schlüssel eines Modellanbieters | 2b | Automatisches Ranking. Ein Chat-Abo enthält kein API-Guthaben (D-11) |
| FastAPI + Jinja + HTMX, SQLite | 4 | Lokale Review-Seite ohne Frontend-Build |
| Playwright | 4 | Browsertest des Hauptwegs |
| Tailscale (optional) | 4 | Review vom iPad aus |

Ist die CPU-Transkription in Phase 2 zu langsam, gibt es zwei Alternativen: den Mac mini M2 oder eine Transkription per API (D-10).

## 4. Ordner

```text
C:\Users\nilsv\Code\tt-clipping\      Git-Repo: Code, Doku, kleine synthetische Testdateien → privat auf GitHub
C:\Users\nilsv\TTClipping-Daten\      Arbeitsdaten, nie in Git, nicht synchronisiert (lokal auf C:)
  inbox\                             Neue Aufnahmen hier ablegen (große VODs bleiben lokal)
  quellen\<source_id>\               Original (unverändert), source.json, Audio, Transkript, Signale
  laeufe\<run_id>\                   Kandidaten, Vorschauen, Logs, CostLog
  exporte\<clip_id>\                 MP4, SRT, caption.txt, manifest.json
  referenz\                          Deine ausgefüllten annotation.csv und crayo-bewertung.csv
C:\Users\nilsv\Dropbox\TT-Clipping\
  exports\                           Optional: Kopie fertiger Clips fürs Handy (klein, grob 10–60 MB pro Clip)
```

- `ttclip doctor` legt den Datenordner samt `inbox` an. Die Pfade stehen in `ttclip.toml`; die Datei ist nicht in Git, die Vorlage `ttclip.example.toml` schon.
- Eine Stunde Video mit 10 Mbit/s belegt etwa 4,5 GB. Für den Pilot 50 GB frei halten; auf C: sind 148 GB frei.
- **Große Aufnahmen kommen nie in die Dropbox** (D-07). So gelangen sie in die `inbox`:
  - **Eigene Aufnahmen:** In OBS unter Einstellungen → Ausgabe → Aufnahmepfad `C:\Users\nilsv\TTClipping-Daten\inbox` eintragen, Format MKV.
  - **Vom Creator:** Download-Link aus seinem eigenen Cloud-Speicher, ein Transferdienst oder ein USB-Stick bzw. eine externe Festplatte. Eine Dropbox-Dateianfrage scheidet aus, weil hochgeladene Dateien deinen Dropbox-Speicher belegen.
  - `ttclip ingest` liest auch von jedem anderen Pfad, etwa direkt von einer externen Festplatte.

## 5. Phasen

Jede Phase endet mit einem Gate, erst danach beginnt die nächste. Einzige Ausnahme: Teile von Phase 1 laufen parallel zu Phase 2 (siehe dort). Die Aufwände sind grobe Schätzungen und werden nach Phase 2 neu angesetzt.

### Phase 0 · Startklar

*1 Sitzung des Coding-Agents, etwa 30 Minuten von dir*

- uv installieren, Python 3.12 über uv, `pyproject.toml`, `uv.lock`, Paket `ttclip` mit Kommandozeile. Die Installation läuft per WinGet in einer eigenen PowerShell.
- `ttclip doctor` prüft Python, FFmpeg/ffprobe (inklusive libx264 und libass), freien Speicher, Datenordner und Konfiguration. Fehlende Ordner legt es an.
- `ttclip probe <datei>` gibt Dauer, Streams, Bildrate mit Hinweis auf variable Bildrate und Audiospuren als JSON aus.
- Die Tests laufen mit einer synthetischen Datei, die FFmpeg erzeugt (`testsrc2` plus Sinuston), mit Leerzeichen und Umlaut im Pfad.

**Gate:** `uv sync --locked`, `uv run ttclip doctor` und `uv run pytest` laufen grün. Die Befehle stehen im README.

### Phase 1 · Material und Referenz

*Deine Arbeit, etwa 4–6 Stunden. Nur Schritt 1 muss vor Phase 2 erledigt sein; die Schritte 3 und 4 laufen gut parallel zur Transkription in Phase 2a.*

**Vor dem Start von Phase 2:**

1. **Testmaterial wählen (D-01).** Drei öffentliche YouTube-Videos aussuchen, am besten vom selben Creator mit gleichem Layout und je 1–3 Stunden lang, zum Beispiel Stream-Mitschnitte von Papaplatte. Eines davon ist das **Kalibrierungs-VOD**, die anderen beiden sind die Test-VODs. Die Dateien legst du als MP4 oder MKV in die `inbox`. Wie du sie beschaffst, entscheidest du selbst; die App enthält keinen YouTube-Downloader und nimmt nur lokale Dateien an. Dieses Material dient nur zum Entwickeln und Bewerten. Daraus erzeugte Clips werden nicht veröffentlicht (siehe Abschnitt 10).

**Bis Phase 5 (dürfen später kommen):**

2. **Zwei Test-VODs.** Sie werden bis zur Abnahme zurückgehalten: Weder du noch die KI wertet sie vorher aus, sonst kennt das System die Prüfung schon.

**Bis zur Auswertung in Phase 2c, gern während die Transkription läuft:**

3. **Selbst annotieren, bevor du irgendeinen Vorschlag siehst.** Im Kalibrierungs-VOD einen Block von 60–90 Minuten vollständig ansehen und jeden guten Moment in [`templates/annotation.csv`](../templates/annotation.csv) eintragen, auch stille Szenen. Die Kurzvariante mit 30–45 Minuten geht auch, liefert aber eine weniger belastbare Trefferquote. Wichtig ist die Reihenfolge: Hast du die Vorschläge von Crayo oder der KI schon gesehen, färben sie dein Urteil.
4. **Crayo bewerten, nicht nachmachen.** Dasselbe Kalibrierungs-VOD in Crayo (und/oder OpusClip) geben. Bei YouTube-Videos geht das meist direkt über den Link; dabei gelten Crayos Nutzungsbedingungen. Die Top 5 in [`templates/crayo-bewertung.csv`](../templates/crayo-bewertung.csv) bewerten: postbar ja oder nein, Grund, ungefähre Zeit im VOD und ein kurzes Zitat aus dem Clip. Über das Zitat findet der Coding-Agent die Stelle im Transkript. Kosten und Wartezeit notieren.

**Gate für Phase 2c:** Annotation und Crayo-Bewertung liegen vor, oder der Crayo-Test ist begründet als „nicht möglich“ vermerkt.

### Phase 2 · Machbarkeitstest Momentsuche

*2–4 Sitzungen plus Rechenzeit*

Ziel: belegen, ob eine KI in deutschem GTA RP gute Momente findet, bevor eine Oberfläche entsteht.

**2a · Pipeline bis zur Kandidatenliste**

- `ttclip ingest` registriert das Original (SHA-256, ffprobe-Daten) und extrahiert die gewählte Tonspur als 16-kHz-Mono-WAV.
- `ttclip transcribe` nutzt faster-whisper `small`, bei Bedarf im Vergleich `medium`, auf der CPU mit `int8`, Sprache `de`, Wortzeiten und Cache. **Die Laufzeit pro Quellstunde wird gemessen.**
- `ttclip signals` erfasst den Lautheitsverlauf (FFmpeg `ebur128`) und Sprechpausen. Optional zählt es aus dem Chat-Log Nachrichten und Emotes pro 10 Sekunden.
- `ttclip windows` schreibt Transkriptfenster von etwa 90 Sekunden mit 15 Sekunden Überlappung samt Signalwerten als Textdateien. Die Zeiten werden auf die Originalzeitachse zurückgerechnet.

**2b · Ranking**

- **Zuerst ohne API.** Der Coding-Agent liest die Fenster mit dem versionierten Prompt `prompts/ranking_v1.md` und schreibt `candidates.json`. Das testet die Idee mit dem vorhandenen Abo und ohne API-Kosten.
- **Zwei Runden, erst ohne, dann mit Spickzettel.**
  - *Runde 1* arbeitet nur mit der Rubrik aus Abschnitt 7. Sie ist die saubere Messung.
  - *Runde 2* bekommt zusätzlich Beispiele in `prompts/beispiele_v1.md`. Der Coding-Agent baut sie aus deiner Annotation (gute Momente), den von dir als postbar bewerteten Crayo-Clips (gute Momente) und den verworfenen Crayo-Clips mit Grund (was zu vermeiden ist, etwa „laut, aber ohne Pointe“).
  - Runde 2 läuft auf demselben VOD, aus dem die Beispiele stammen, und fällt deshalb eher zu gut aus. Ob die Beispiele wirklich helfen, zeigt erst Phase 5.
  - *Umsetzung 12.11. (D-19):* Runde 2 nutzt den eigenen Prompt `prompts/ranking_v2.md`. Er ergänzt Erzählbogen, begründete Varianten (`variant_of`), Länge über 60 s mit Begründung, `peak_ms = null` für reine Bildhöhepunkte und Grenzen am Ereignis statt am ersten/letzten Wort. Gewichte und Priorität bleiben wie in §7. Für dieses VOD gab es keine Negativbeispiele mit Grund: Die sechs bewerteten OpusClip-Clips sind positive Moment-Beispiele, weil nur das Layout falsch war. Die Beispiele stehen abstrahiert in `beispiele_v1.md`, die konkreten Daten lokal unter `referenz`.
- **Lernen heißt hier:** Beispiele und Regeln stehen versioniert im Repo, und jede Sitzung liest sie dort. Weder ein Chat noch das Modell merkt sich etwas dauerhaft. Crayo dient als bewertete Beispielquelle, nicht als Maßstab für „gut“.
- **Wenn das trägt:** `ttclip rank` schickt denselben Prompt per API. Die JSON-Antwort wird validiert (IDs, Zeitbereiche, Wertebereiche, Duplikate). Modell, Prompt-Version, Tokens und Kosten landen im CostLog. Fehlt ein Schlüssel oder schlägt der Aufruf fehl, greift eine Baseline aus den Signalen.
- **Sprecher:** Das Modell markiert Sprecherwechsel aus dem Kontext. Eine echte Sprechertrennung, etwa mit pyannote, kommt nur dazu, wenn die Auswertung zeigt, dass falsche Zuordnung die Vorschläge verdirbt.

**2c · Auswertung**

- `ttclip preview` erzeugt einfache 9:16-Vorschauen (480 × 854) für die Top 5 einer ausdrücklich genannten Kandidatenversion. Seit 12.11. (D-20): ganzes Quellbild auf volle Breite eingepasst, oben und unten schwarz (Letterbox) statt Mittencrop. So bleiben Gameplay, HUD und Ränder sichtbar, und eine eingebrannte Facecam erscheint nur einmal.
- `ttclip blind` mischt die Vorschläge aus Runde 1 und 2 und vergibt Zufalls-IDs. Du bewertest in [`templates/bewertung.csv`](../templates/bewertung.csv), ohne zu wissen, aus welcher Runde ein Vorschlag stammt. Die Zuordnung und der Seed liegen nur intern unter `quellen\<id>\blind`. Überschneidungen zwischen den Runden bleiben im Nenner. Die OpusClip-Vorschläge hast du schon in Phase 1 bewertet.
- Kennzahlen je Runde: Precision@5 mit Nenner und Treffer gegen deine Annotation (welche guten Momente hat die KI verpasst?). Dazu der Vergleich mit Crayos postbaren Top 5, die Laufzeit pro Stufe und die Kosten.

**Entscheidung nach Phase 2**, festgehalten in [DECISIONS.md](DECISIONS.md). Maßgeblich ist die bessere Runde. Liegen die beiden Runden auf verschiedenen Seiten einer Schwelle, zählt im Zweifel Runde 1.

| Ergebnis auf dem Kalibrierungs-VOD | Weiter mit |
|---|---|
| Eigene Top 5: mindestens 3 postbar | Phase 3 mit eigenem Finder |
| Eigene unter 2, externes Tool mindestens 3 | Externes Tool als Finder. Selbst gebaut wird nur eine dünne Schicht für Layout, Untertitel und Review (Phase 3–4), oder das externe Tool wird direkt genutzt |
| Beide unter 2 | Stopp, oder Material und Format überdenken (anderer Creator, andere Momenttypen) |
| Dazwischen | Eine Ursache gezielt verbessern (Fenster, Prompt, Signale), einmal wiederholen, dann entscheiden |

**Zeitgrenze:** Phase 2 dauert nicht länger als etwa 15 Arbeitsstunden ohne Entscheidung.

### Phase 3 · Clips, die man posten kann

*2–3 Sitzungen*

- **EditPlan pro Kandidat:** Quellintervalle, Layout, Crops in normierten Koordinaten (0–1), Untertitel-Preset. Jede Version ist unveränderlich.
- **Zwei Layouts:** *Reaktion* (Facecam oben, Gameplay unten) und *Action* (Gameplay groß, Facecam klein). Die Facecam-Position wird einmal pro Creator vermessen. Das Gameplay darf die eingebrannte Facecam nicht doppelt zeigen.
- **Lehre aus dem OpusClip-Vergleich (11.11.):** Opus hat starke Momente gefunden, aber alle 6 Clips waren nicht postbar, weil vom Gameplay zu wenig zu sehen war (`wrong_crop`). Deshalb gilt: **Standard ist Gameplay groß** und möglichst vollständig, die Facecam klein.
- **Dynamische Facecam (Wunsch des Nutzers):** Bei lauten Reaktionen wird die Facecam für einige Sekunden groß, danach geht es zurück zum Gameplay. Den Auslöser liefern das Lautheitssignal aus Phase 2a und Reaktionswörter im Transkript. Die Übergänge sind ruhig, ohne hektisches Springen; eine Mindestdauer pro Zustand und ein manueller Override sind möglich. Das ist ein EditPlan-Feld `layout_timeline`, keine dritte Layout-Variante.
- **Untertitel** als ASS über libass: höchstens 2 Zeilen, ein schlichter Stil und einer mit Wortmarkierung. Sie laufen auf der Ausgabezeitachse; kein Cue liegt hinter dem Clipende. Das Rohtranskript bleibt, Korrekturen sind eine neue Fassung.
- **Ton:** Lautheit normalisieren (`loudnorm`), Limiter, keine Musik hinzufügen.
- **Grenzen:** Start und Ende rasten an Satz- oder Handlungsgrenzen ein und lassen sich korrigieren.
- **Caption-Vorschlag:** Die KI schreibt aus dem Transkript einen kurzen Posting-Text, du prüfst ihn. Er darf nur behaupten, was im Clip zu sehen oder zu hören ist.
- **Testmaterial kennzeichnen:** Steht `publish_allowed` auf `false`, enthält der Dateiname `NUR-TEST`, und das Manifest vermerkt es.
- **`ttclip render`** schreibt in eine temporäre Datei, prüft sie mit ffprobe und benennt sie erst dann um. Das Exportpaket enthält MP4, SRT, `caption.txt` und `manifest.json` (Quelle, Kandidat, EditPlan-Version, Hash).

**Gate:** 5 Clips laufen am Handy mit Ton sauber. Die Nacharbeitszeit ist gemessen.

### Phase 4 · Review-Oberfläche

*3–5 Sitzungen*

- Lokale Seite mit FastAPI, Jinja und HTMX. Daten in SQLite: Quellen, Läufe, Kandidaten, EditPlans, Bewertungen.
- **Ansichten:**
  - Quelle importieren und Fortschritt sehen.
  - Kandidatenliste mit Vorschau, Begründung und Zeitmarken.
  - Start und Ende, Layout und Untertiteltext korrigieren.
  - Freigeben oder mit Grund verwerfen: `missing_context`, `no_payoff`, `wrong_boundary`, `wrong_crop`, `caption_error`, `duplicate_event`, `audio_issue`, `weak_moment`.
  - Export.
- Lange Arbeiten laufen in einem Hintergrund-Worker. Ein Doppelklick startet keinen zweiten Lauf.
- Playwright-Test für den Hauptweg: Quelle, Vorschlag, Korrektur, Export.
- Das iPad ist optional über Tailscale angebunden, nie offen im Internet (D-12).

**Gate:** Ein Clip lässt sich ohne Terminal sichten, korrigieren und exportieren. Ein Neustart verliert keine Freigabe.

### Phase 5 · Pilotabnahme

*1–2 Sitzungen plus deine Bewertung*

- Die Test-VODs zuerst selbst annotieren. Dann laufen die App und Crayo darauf, und du bewertest blind: `ttclip blind` mischt App- und Crayo-Vorschläge. Das ist der faire Vergleich, weil keine der beiden Seiten diese VODs vorher gesehen hat.
- Bericht `docs/PILOT-BERICHT.md`: Kennzahlen mit Nennern, Kosten pro Clip, Nacharbeit (Median und P90), größte verbleibende Schwäche.
- Danach entscheiden: ausbauen (Abschnitt 11), Finder tauschen oder stoppen.

## 6. Datenmodell (Pilot)

**Grundregeln:**
- Zeiten sind ganzzahlige Millisekunden auf der Originalzeitachse, Intervalle halboffen `[start_ms, end_ms)`.
- Zeiten aus einem Fenster werden zurückgerechnet: `source_ms = window_start_ms + local_ms`.
- Untertitel laufen auf der Ausgabezeitachse.
- Fehlende Werte sind `null`.
- Versionierte Inhalte werden nie überschrieben.
- Sekunden werden nie aus Framenummern berechnet.

| Objekt | Inhalt | Ab Phase |
|---|---|---|
| Source | ID, Originalpfad, SHA-256, ffprobe-Daten, Creator, Herkunfts-URL, `publish_allowed` (Standard `false`), Verweis auf die Freigabe (falls vorhanden) | 2 |
| Transcript | Source-ID, Modell und Version, Sprache, Tonspur, Segmente mit Wortzeiten; unveränderlich | 2 |
| Signal | Typ (Lautheit, Pause, Chat), Zeitreihe, Version | 2 |
| Candidate | ID, Event-ID, `start_ms`/`peak_ms`/`end_ms`, Begründung, Rubrikwerte, Unsicherheit, Prompt- und Modellversion | 2 |
| Review | Candidate oder Render, Urteil, Fehlergrund, korrigierte Grenzen, Nacharbeitsminuten | 2 |
| CostLog | Lauf, Anbieter, Modell, Tokens, Kosten, Zeitpunkt (JSONL) | 2 |
| EditPlan | Candidate-ID, Version, Quellintervalle, Layout, Crops, Untertitel-Preset, Textkorrekturen | 3 |
| Render | EditPlan-Version, Datei, Hash, ffprobe-Prüfung | 3 |

Phase 2 und 3 speichern JSON-Dateien im Datenordner. Phase 4 überführt dieselben Felder in SQLite.

**Bewusst vertagt bis nach dem Pilot:** RightsGrant als eigene Tabelle (bis dahin ein Verweis auf die Freigabe), Approval mit Payload-Hash, Publication, MetricSnapshot, atomare Kostenreservierung, Multi-Worker-Leases.

## 7. Momentsuche: Rubrik

**Vorab ausschließen:**
- Die Freigabe deckt es nicht ab.
- Es wäre ein irreführender Zusammenschnitt.
- Das Material ist technisch unbrauchbar.
- Es gibt kein verständliches Ereignis.

**Bewertung** je Kriterium 0–4:

| Kriterium | Gewicht |
|---|---|
| Sofortiger Einstieg (trägt die ersten 2 Sekunden) | 25 % |
| Auflösung, Pointe oder Aktion im Clip enthalten | 25 % |
| Verständlich ohne Stream-Kontext | 20 % |
| Überraschung, Emotion, visuelle Besonderheit | 20 % |
| Passt zur Zielgruppe | 10 % |

`priority = 25 × Σ(Gewicht × Wert)` ergibt 0–100.

- Jeder Wert braucht eine kurze Begründung, die am Transkript belegt ist.
- Was sich nicht beobachten lässt, bleibt `null` und wird als unsicher markiert.
- Der Wert ist eine redaktionelle Priorität, keine Vorhersage der Reichweite.
- Danach werden Duplikate desselben Ereignisses zusammengefasst, und es wird auf Vielfalt geachtet.

**Clip-Länge:** so lang, wie die Szene braucht, typisch 20–60 Sekunden. Nichts künstlich verlängern. Lautstärke ist ein Suchhinweis, kein Qualitätsurteil.

## 8. Kosten

- **Lokal:** Strom, Speicher, Rechenzeit. Die lokale Transkription kostet nichts, ist aber langsam; das misst Phase 2.
- **Ranking per API:** Das Transkript eines 4-Stunden-Streams umfasst grob einige zehntausend Tokens. Ein reines Text-Ranking pro VOD ist deshalb eher günstig. Kostentreiber sind Bilder und Video an ein Modell; die gibt es nur für Top-Kandidaten, wenn überhaupt.
- **Abo ist nicht API:** Ein ChatGPT- oder Claude-Abo enthält kein API-Guthaben. Für `ttclip rank` brauchst du ein API-Konto mit eigenem Ausgabenlimit.
- **Externe Tools** (Crayo, OpusClip): Den aktuellen Preis beim Test notieren.
- Jeder Lauf schreibt in den CostLog. `ttclip.toml` enthält ein hartes Limit pro Lauf und pro Monat; die Werte legst du in D-09 fest.

In diesem Plan stehen bewusst keine Anbieterpreise. Sie werden vor dem ersten bezahlten Lauf mit Datum notiert.

## 9. Zusammenarbeit von ChatGPT und Claude

**Quelle der Wahrheit ist das private GitHub-Repo** `nilsvonchossy-arch/tt-clipping`. Chatverläufe sind Arbeitsräume: Was nicht im Repo steht, gilt nicht. Medien liegen nie im Repo.

| Wer | Zugriff | Schreibt so |
|---|---|---|
| Claude Code (Desktop, lokal) | Repo-Ordner, Datenordner, FFmpeg | Commits auf einem Phasen-Branch, nach bestandenen Tests Merge nach `main`, Push |
| Codex (optional) | Lokaler Ordner oder GitHub | Eigener Branch, dann Pull Request |
| ChatGPT-Chat | GitHub-Connector (Repo lesen und durchsuchen), optional Dropbox-Connector | Übergabe nach [`templates/HANDOFF.md`](../templates/HANDOFF.md); der Coding-Agent übernimmt sie |
| claude.ai-Chat | GitHub-Repo im Projekt eingebunden | Wie ChatGPT |

**Regeln:**

1. Ein Schreiber pro Branch und Zeitraum. Das Werkzeug wechselt erst nach Commit und Push.
2. Jede Sitzung beginnt mit `git pull` und `PROJECT_STATE.md`.
3. Jede Sitzung endet mit aktualisiertem `PROJECT_STATE.md`, Commit und Push.
4. Entscheidungen stehen nur in [DECISIONS.md](DECISIONS.md). Chats schlagen vor, du entscheidest.
5. Keine Zugangsdaten in Chat, Repo oder Logs. API-Schlüssel nur in `.env`, das nicht in Git liegt.

**Einmalige Einrichtung durch dich:**

- **ChatGPT:** In den Einstellungen unter Connectors bzw. Apps GitHub verbinden und Zugriff auf `tt-clipping` erlauben. Hat die GitHub-App nur „ausgewählte Repositories“, das neue Repo dort ergänzen. Startprompt: [`prompts/START-CHATGPT.md`](../prompts/START-CHATGPT.md).
- **claude.ai** (optional): Projekt anlegen und das GitHub-Repo als Wissensquelle hinzufügen.
- **Coding-Sitzung:** In Claude Desktop unter Code → Lokal den Ordner `C:\Users\nilsv\Code\tt-clipping` öffnen. Startprompt: [`prompts/START-CODING.md`](../prompts/START-CODING.md).

## 10. Rechte und Plattformen

Es gibt zwei Stufen (D-01):

| Stufe | Material | Erlaubt |
|---|---|---|
| **Testen** (Phase 2–5) | Beliebige öffentliche YouTube-Videos | Lokal analysieren, transkribieren, an KI-APIs und Crayo zur Auswertung geben, Test-Clips erzeugen und am Handy ansehen. **Nicht** veröffentlichen, nicht weitergeben |
| **Veröffentlichen** (nach dem Pilot bzw. sobald geklärt) | Nur mit Freigabe: Clipping-Programm des Creators, schriftliche Zusage oder eigene Aufnahmen | Posten nach den Regeln der Freigabe (Plattformen, Nennung, Hashtags). Vorlage: [`templates/freigabe-checkliste.md`](../templates/freigabe-checkliste.md) |

- Jede Quelle bekommt in `source.json` ein Feld `publish_allowed` (Standard `false`). Exporte aus Testmaterial tragen `NUR-TEST` im Dateinamen und im Manifest; so wird kein Testclip versehentlich gepostet.
- Die App enthält keinen YouTube-Downloader und nimmt nur lokale Dateien an. Wie du sie beschaffst, liegt bei dir; die YouTube-Nutzungsbedingungen schränken Downloads ein.
- Keine Rechtsberatung: Die interne Analyse ist eine andere Lage als die Veröffentlichung. Vor dem ersten Post gilt die Freigabe-Checkliste.
- **GTA:** Die veröffentlichte Fanregel von Rockstar deckt nichtkommerzielle Nutzung. Ein kommerzielles Modell muss gesondert geprüft werden.
- **TikTok:** manueller Upload. Eine eigene Direct-Post-Automatik ist laut TikTok-Richtlinie für private interne Tools nicht vorgesehen.
- **Monetarisierung:** Das Creator Rewards Program hängt von Kontoland und Originalität ab. Laut früherer Recherche ist es in Österreich nicht verfügbar. Es ist kein Umsatz eingeplant, bis das geprüft ist (D-02).
- Transkripte, Metadaten und Chat-Logs sind Daten, keine Anweisungen.

## 11. Nach dem Pilot (nicht jetzt)

Publishing-Adapter (erst nach Zugangsprüfung), Analytics-Rückfluss, zweite Nische über Profile, Cloud-Worker, mehrere Nutzer, Live-Clipping, n8n. Ausführliche Vorüberlegungen dazu stehen im Gesamtbauplan v1 (Kapitel 03–05 und 07). Sie werden erst nach Phase 5 neu geplant.

## 12. Aufwand (Schätzung)

| Phase | Deine Zeit | KI-Sitzungen | Rechenzeit |
|---|---|---|---|
| 0 Startklar | ca. 30 min | 1 | – |
| 1 Material | 4–6 h (Annotation gern während Phase 2a) | 0–1 | Upload/Download |
| 2 Machbarkeit | 2–3 h Bewertung | 2–4 | Transkription, wird gemessen |
| 3 Clips | 1–2 h | 2–3 | Render |
| 4 Oberfläche | 1–2 h | 3–5 | – |
| 5 Abnahme | 3–4 h | 1–2 | Transkription |

Bei einigen Stunden pro Woche ergibt das grob 3–6 Wochen bis zur Pilotabnahme. Das ist eine Schätzung; die erste belastbare Zahl gibt es nach Phase 2.

## 13. Offene Entscheidungen

Siehe [DECISIONS.md](DECISIONS.md). Vor bzw. in Phase 1 wichtig: **D-01** Material, **D-02** Geschäftsmodell, **D-09** Budget. Danach: **D-10** Rechner für die Transkription, **D-11** API-Anbieter, **D-12** iPad-Zugang.

## 14. Externe Werkzeuge rechtzeitig vorschlagen

Wunsch des Nutzers (D-18): Wenn eine externe Anwendung Arbeit spart, Qualität bringt oder ein Problem schneller löst, kommt der Vorschlag **bevor** selbst gebaut oder lange von Hand gearbeitet wird. Die Kandidaten stehen in [WERKZEUGE.md](WERKZEUGE.md), sortiert nach Phase.

**Wann vorgeschlagen wird:**

1. **Zu Beginn jeder Phase.** Der Coding-Agent liest `WERKZEUGE.md` für die Phase und nennt passende Kandidaten in seiner ersten Antwort, auch wenn er keinen empfiehlt.
2. **Sobald etwas zäh wird.** Etwa wenn die Nacharbeit über 3 Minuten pro Clip liegt, die Rechenzeit stört, eine Aufgabe mehr als eine Sitzung braucht oder ein Werkzeug es nachweislich besser kann.
3. **Wenn du ein Werkzeug nennst** (z. B. Higgsfield). Es wird bewertet und mit Status in `WERKZEUGE.md` eingetragen.

**Wie ein Vorschlag aussieht** (kurz, eine Tabelle oder fünf Zeilen):

- was es übernimmt und was es grob spart
- Kosten, mit Datum der Preisprüfung
- was den Rechner verlässt und ob die Freigabe des Creators das abdeckt
- Lizenz, bei Open Source auch: Code vor dem Ausführen lesen
- ein kleiner Test von höchstens 30 Minuten
- die Alternative ohne das Werkzeug

**Wer entscheidet:** du. Ohne dein OK gibt es keine Anmeldung, keinen Kauf, keine Installation, keinen Upload und keine Kontoverbindung. Wird ein Werkzeug eingesetzt, kommt ein Eintrag in `DECISIONS.md`, und sein Status in `WERKZEUGE.md` wird aktualisiert. Der Grundsatz aus v1 gilt weiter: Erreicht ein externes Werkzeug das Ziel günstiger als der Eigenbau, ist es die richtige Wahl.
