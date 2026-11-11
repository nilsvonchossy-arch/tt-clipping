# Externe Werkzeuge

Kandidaten, die Arbeit sparen oder Qualität bringen können, sortiert nach Phase. Die Regel dazu steht in [BAUPLAN §14](BAUPLAN.md#14-externe-werkzeuge-rechtzeitig-vorschlagen): Der Agent schlägt rechtzeitig vor, der Nutzer entscheidet. Erst nach dem OK gibt es eine Anmeldung, einen Kauf, eine Installation oder einen Upload.

**Status:** Idee · vorgeschlagen · eingeplant · getestet · im Einsatz · verworfen

Stand 11.11.2026. Tests mit deinem Material und Freigaben stehen beim jeweiligen Werkzeug. Preise und Bedingungen werden vor einer Nutzung neu geprüft und mit Datum notiert.

## Phase 1 · Material und Vergleich

| Werkzeug | Wofür / was es spart | Kosten | Daten und Rechte | Status |
|---|---|---|---|---|
| **Crayo** | Vergleich und Quelle bewerteter Beispiele (D-08, D-16) | kostenpflichtig, vor dem Test prüfen | Upload zu einem Drittanbieter; die Freigabe muss das erlauben | zurückgestellt (nur kostenpflichtig) |
| **OpusClip** | Vergleich und Quelle bewerteter Beispiele (D-08, D-16); laut Anbieter auch API | kostenlose Stufe genutzt (11.11.) | wie Crayo | **im Einsatz** |
| **TwitchDownloader** (Open Source, MIT; Windows-App und CLI) | Lädt den **Chat eines VODs als JSON**, auf Wunsch auch das VOD. Liefert das Chat-Signal für Phase 2 ohne Handarbeit | kostenlos | Nur für VODs des Creators mit Freigabe oder eigene. Der Chat enthält Nutzernamen; nur zählen, nicht veröffentlichen | vorgeschlagen, sobald der Creator feststeht |
| **Twitch Video Producer** (offiziell) | Der Creator lädt seine eigenen VODs herunter | kostenlos | beim Creator | eingeplant (Lieferweg) |
| **OBS Studio** | Eigene Aufnahmen direkt in die `inbox`, als MKV mit getrennten Tonspuren | kostenlos | lokal | eingeplant, falls eigene Aufnahmen |

## Phase 2 · Momentsuche

| Werkzeug | Wofür / was es spart | Kosten | Daten und Rechte | Status |
|---|---|---|---|---|
| **faster-whisper** | Lokale Transkription mit Wortzeiten | kostenlos (Open Source, MIT; 11.11.2026 geprüft) | lokal; keine Audiodaten hochgeladen | im Einsatz: Nutzer hat Paketinstallation und `small`-Download am 11.11.2026 separat freigegeben; Laufzeitmessung in PROJECT_STATE.md |
| **WhisperX** (mit pyannote) | Genauere Wortzeiten plus **Sprechertrennung**, falls die Kontext-Erkennung nicht reicht | kostenlos; pyannote braucht ein Hugging-Face-Konto und das Akzeptieren der Modellbedingungen | lokal | Idee, erst wenn die Auswertung es verlangt |
| **API-Transkription** (z. B. OpenAI, Deepgram, AssemblyAI) | Spart Stunden CPU-Zeit, falls lokal zu langsam (D-10) | pro Audiominute, vorher prüfen | Audio verlässt den Rechner; die Freigabe muss das abdecken | Idee, nach der Laufzeitmessung |
| **Mac mini M2** mit whisper.cpp oder MLX | Schnellere lokale Transkription ohne Cloud | vorhanden | lokal | Idee (D-10) |
| **Sprachmodell-API** (Anthropic oder OpenAI) | Automatisches Ranking `ttclip rank` (Runde 2b) | pro Token, Limit in `ttclip.toml` | Transkriptausschnitte verlassen den Rechner | eingeplant (D-11) |
| **Ollama** | Lokales Sprachmodell, alles bleibt lokal | kostenlos | lokal | Idee; auf diesem Laptop vermutlich langsam, messen |

## Phase 3 · Clips

| Werkzeug | Wofür / was es spart | Kosten | Daten und Rechte | Status |
|---|---|---|---|---|
| **Remotion** (+ offizieller Agent Skill) | Animierte Untertitel und Branding, falls FFmpeg/ASS nicht reicht | Lizenzbedingungen prüfen (für Firmen ab einer Größe kostenpflichtig) | lokal (Node) | Idee |
| **CapCut / Descript** | Manueller Feinschliff einzelner Clips, wenn die Nacharbeit über 3 Minuten liegt | kostenlos bzw. Abo | Desktop bzw. Cloud | Idee, als Notlösung |
| **Higgsfield** | Generative KI-Video-Plattform: viele Videomodelle, Kamera-Presets, Upscaling, Hintergrund entfernen, Stimme. Für Stream-Clips höchstens **Cover, kurze Hook-Einblendungen oder Upscaling** | Abo, laut Reviews etwa 9–119 $/Monat, prüfen | Upload zum Anbieter. Generiertes muss auf TikTok als KI gekennzeichnet werden; echte Szenen nie erfinden oder verfälschen; Freigabe des Creators für Veränderungen nötig | Idee (Vorschlag des Nutzers), frühestens Phase 3, wenn Cover oder Hook ein Engpass sind |
| **Google Fonts (OFL)** | Lizenzfreie Schriften für Untertitel | kostenlos | – | eingeplant |

## Phase 4 · Oberfläche

| Werkzeug | Wofür | Kosten | Daten und Rechte | Status |
|---|---|---|---|---|
| **Playwright** | Automatischer Browsertest | kostenlos | lokal | eingeplant |
| **Tailscale** | Review vom iPad aus, ohne Internet-Freigabe | kostenlos für Privatnutzung, prüfen | privates Netz | Idee (D-12) |

## Phase 5 und danach · Posten und Auswerten

| Werkzeug | Wofür | Kosten | Daten und Rechte | Status |
|---|---|---|---|---|
| **TikTok Studio** (Web, offiziell) | Posts von Hand planen und Statistiken ansehen | kostenlos | dein Konto, du bedienst es | sofort nutzbar |
| **Metricool** | Planung und Auswertung über mehrere Plattformen | Abo | Kontoverbindung; Plattformregeln prüfen | Idee, nach dem Pilot |
| **vidIQ** | Recherche zu YouTube-Kanälen und Trends; laut früherer Recherche im ChatGPT-Katalog vorhanden | Credits | – | Idee |
| **n8n** | Automatisierung rund um die App (Eingang, Benachrichtigungen) | selbst gehostet oder Cloud, Lizenz prüfen | – | Idee, nach dem Pilot |

## Organisation (jederzeit)

| Werkzeug | Wofür | Status |
|---|---|---|
| GitHub-Connector in ChatGPT | ChatGPT liest das Repo | eingeplant, Nutzer richtet ein |
| Eigener Skill `clip-qa` (Claude/Codex) | Wiederholbare Clip-Prüfung (ffprobe, Kontaktbogen, Checkliste) | Idee, sobald die Prüfung in Phase 3 feststeht |

## Quellen

- [faster-whisper (Projekt, MIT-Lizenz und CPU/int8-Aufruf)](https://github.com/SYSTRAN/faster-whisper), [Modell small (MIT, Dateigrößen und Revisionen)](https://huggingface.co/Systran/faster-whisper-small/tree/main): geprüft am 11.11.2026; relevante Modelllade- und Transkriptionspfade vor Einsatz gelesen.
- [Higgsfield-Funktionsübersicht (Anbieter)](https://geo.higgsfield.ai/higgsfield-ai-features-guide), [Review mit Preisen](https://fluxnote.io/guides/higgsfield-ai-review), [Review](https://hackceleration.com/labs/review/higgsfield): abgerufen am 11.11.2026, teils Werbetext des Anbieters
- TwitchDownloader (Projekt lay295/TwitchDownloader, [Übersicht](https://awesome.ecosyste.ms/projects/github.com%2Flay295%2FTwitchDownloader)): Chat-Export als JSON, MIT-Lizenz, abgerufen am 11.11.2026
- Weitere Einträge stammen aus der Recherche im Stream-Clipping-Bauplan vom 10.11. ([archiv](archiv/2026-11-10_Stream-Clipping-Bauplan.md), Abschnitt 4) und aus dem Gesamtbauplan v1
