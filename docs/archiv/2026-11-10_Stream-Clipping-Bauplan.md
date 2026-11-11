# Stream-Clipping-Studio

**Bauplan für eine lokale Windows-App, die aus Stream-Aufnahmen TikTok-Clips erstellt**  
Stand 10. November 2026 · Arbeitstitel: Stream-Clipping-Studio

## 0. So startest du

1. Lade die TXT-Version dieses Plans in einen normalen Claude- oder ChatGPT-Chat hoch. Nenne ihn **00 · Projektleitung**. Wenn du ein Chat-Projekt nutzt, lade den Plan dort als Projektquelle hoch. Der Chat hält Entscheidungen fest und bereitet den nächsten Auftrag vor. [Claude-Dateiupload](https://support.claude.com/en/articles/8241126-upload-files-to-claude) · [ChatGPT-Dateiupload](https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt) · [ChatGPT-Projekte](https://learn.chatgpt.com/docs/projects)
2. Lege drei bis vier eigene oder zur Bearbeitung und Veröffentlichung freigegebene Stream-Aufnahmen bereit. Wähle **einen Streamer und ein wiederkehrendes Layout** für den Start. Ideal sind eine Gesprächsszene, ein Gaming-Highlight mit Reaktion und eine Spielszene, deren Pointe vor allem im Bild liegt.
3. Kopiere den **Startprompt 00** aus Abschnitt 9 in den Projektleitungs-Chat. Danach wählst du **einen** Coding-Weg, entweder Codex in der Desktop-App oder Claude Code in PowerShell. Mit dem **Startprompt 01** beginnt der praktische Test.
4. Öffne spätere Chats erst bei ihrem Meilenstein. Der aktuelle Git-Stand und `docs/STATUS.md` sind die Übergabe zwischen Chats. Wenn du im normalen Chat planst, gib ihm den aktuellen Status als Datei oder Text.

**Standardentscheidung für dieses Vorhaben:** Codex Desktop im lokalen Modus für die Entwicklung, PowerShell 7 für reproduzierbare Befehle und ein separater normaler Chat für Produktentscheidungen. Wenn du lieber mit Claude arbeitest, nutzt du dieselbe Planung in Claude und öffnest Claude Code im gleichen Repo. Die App selbst verarbeitet Videos auch dann, wenn kein Coding-Chat läuft.

## 1. Ziel und erster Lieferumfang

| Bereich | Pilot |
|---|---|
| Quelle | Eine lokale OBS-Aufnahme oder ein autorisierter VOD als MP4 oder MKV. Ein Streamer, zunächst eine Sprache und ein überwiegend festes Stream-Layout. |
| Auswahl | Bis zu fünf unterschiedliche Kandidaten pro Aufnahme, zunächst meist 25–60 Sekunden. Anfang mit genügend Kontext, Ende nach Pointe oder Reaktion. Bei schwachem Material dürfen es weniger sein. |
| Bearbeitung | Vorschau, Start und Ende verschieben, Facecam-Ausschnitt einstellen, Untertitel korrigieren, Layout wechseln, Kandidaten freigeben oder verwerfen. |
| Export | 1080 × 1920, H.264, AAC, `yuv420p`, MP4, Ziel für den Pilot 30 fps. Zwei Presets für Facecam über Gameplay oder Gespräch im Hochformat. Optionaler Hook-Text. |
| Bedienung | Lokale Browseransicht auf `127.0.0.1`, ein Worker, Fortschritt, verständliche Fehler und ein erneuter Versuch nach Abbruch. Manuelle Veröffentlichung des fertigen MP4. |

**Fertig ist der Pilot**, wenn du einen VOD von 60–120 Minuten importieren, Vorschläge sichten, einen Schnitt korrigieren und einen sauberen Clip auf dem Handy ansehen kannst. Die Qualitätsfreigabe hat zusätzlich die Kriterien in Abschnitt 7. Mehrspur-Timeline, verschiedene Streaming-Plattformen, Live-Verarbeitung und TikTok-Direktposting sind spätere, eigenständige Projekte.

Crayo ist der Vergleich für zwei getrennte Fragen. **Findet die App gute Momente?** Und **sieht derselbe Ausschnitt sauber aus, wenn ihn beide Tools bearbeiten?** Crayos öffentlich dokumentierte AutoClip-API unterscheidet Transkript- und Audioenergie-Modus und unterstützt mehrere Layouts. Die API-Dokumentation beschreibt das beobachtbare Verhalten. [Crayo AutoClip](https://crayo.ai/docs/autoclip) · [Crayo Video Editor](https://crayo.ai/features/video-editor)

## 2. Rechner, Ordner und Werkzeuge

### Auf deinem Rechner

Der Vorabcheck am 10. November hat PowerShell 7.6.9, Git, WinGet, Node.js 26.13.0 und Claude Code im PATH gefunden. Codex ist in der Desktop-App vorhanden. `python` zeigte auf den Store-Alias, `uv`, `ffmpeg` und `ffprobe` waren im PATH nicht auflösbar. Der Rechner meldete rund 24 GiB RAM, eine Radeon RX 550, Intel UHD 620 und etwa 157 GiB freien Platz auf C:. **Plane mit CPU-Transkription und CPU-Encoding.** Die GPU ist keine CUDA-Basis für faster-whisper. Wie schnell deine Streams verarbeitet werden, ermittelt der Pilot auf echter Aufnahme.

Der bestehende Ordner `Claude-TikTok-Starter` enthält ein eigenständiges Projekt für Physik-Animationen. Lege das Clipping-Projekt daneben als **separates Git-Repo außerhalb von OneDrive** an. Beispielstruktur:

```text
%LOCALAPPDATA%\StreamClippingStudio\
  repo\          Quellcode, Lockfile, Dokumentation, kleine synthetische Testdaten
  data\
    inbox\       eigene oder autorisierte Quelldateien
    jobs\        temporäre Daten, Proxys, Transkripte und Job-Protokolle
    exports\     fertige MP4s
    studio.db    lokale SQLite-Datenbank ab Meilenstein 05
```

Die Datenwurzel soll konfigurierbar sein. Git enthält nur Code, Regeln, Lizenzhinweise und kleine Test-Fixtures. VODs, private Transkripte, API-Keys, SQLite-Dateien, Cache und Renders bleiben im Datenordner. Ein 10-Mbit/s-Video braucht pro Stunde ca. 4,5 GB für **eine** Kopie, vor Proxy und Export. Für den Pilot zunächst 30–50 GB Platz einplanen und tatsächlichen Verbrauch messen. Läufe mit Speicherknappheit sollen mit einer verständlichen Meldung enden.

### Was du wann brauchst

| Werkzeug | Zeitpunkt | Konkrete Rolle |
|---|---|---|
| Git und PowerShell 7 | 01 | Git-Historie, Branches, Diagnose, Setup und wiederholbare Befehle. GitHub-Remote ist optional, bei Bedarf privat. |
| Python 3.12 x64 über uv | 01 | Gemeinsame Runtime für CLI, Audioanalyse, Modelle und UI. `pyproject.toml`, `.python-version` und `uv.lock` versionieren. |
| FFmpeg und FFprobe | 01 | Videometadaten, Tonspur, Frame-genauer Schnitt, Layout, Untertitel und Exportprüfung. Build auf `libx264` und `subtitles`/libass prüfen. |
| faster-whisper | 03 | Transkription mit Wort-Zeitmarken. Start `small`, `device=cpu`, `compute_type=int8`, explizite Sprache für den Pilot. Modellgröße und VAD an einem kurzen Ausschnitt prüfen. |
| pytest | 01–02 | Tests für Schnittgrenzen, Untertitelzeiten, Export und Fehlerpfade. Kleine synthetische Dateien im Test erzeugen. |
| FastAPI, Uvicorn, Jinja2, wenig JavaScript, SQLite | 05 | Lokale Review-Seite ohne zusätzlichen Frontend-Build. SQLite verwaltet Jobs und Clip-Versionen. Browser und Worker verwenden dieselbe Python-Pipeline. |
| Playwright für Python | 05 | Browser-Smoke-Test für Import, Preview, Schnittkorrektur, Export und Download. |
| OBS Studio | Wenn du selbst aufnimmst | MKV-Aufzeichnung, optional getrennte Mikrofon-, Spiel- und Discord-Spuren. Eine Mixspur für den Export beibehalten. |

[uv-Installation](https://docs.astral.sh/uv/getting-started/installation/) · [FFmpeg-Downloads](https://ffmpeg.org/download.html#build-windows) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [FastAPI](https://fastapi.tiangolo.com/tutorial/) · [SQLite](https://docs.python.org/3.12/library/sqlite3.html) · [Playwright](https://playwright.dev/python/docs/intro) · [OBS-Aufnahme und Remux](https://obsproject.com/kb/standard-recording-output-guide) · [OBS-Tonspuren](https://obsproject.com/kb/multiple-audio-track-recording-guide)

### PowerShell für den Start

Erst Diagnose ausführen. Die zwei WinGet-Installationen nur bei fehlenden Tools ausführen und die Paketinformationen vorab ansehen. Nach Installation ein neues PowerShell-Fenster öffnen. Das Repo-Kommando gilt für einen neu gewählten Ordner. Falls dort bereits Dateien liegen, erst `Get-ChildItem -Force` und `git status` prüfen.

```powershell
# Diagnose
$PSVersionTable.PSVersion
Get-Command git, winget, uv, ffmpeg, ffprobe, claude, codex -ErrorAction SilentlyContinue
Get-CimInstance Win32_VideoController | Select-Object Name
Get-PSDrive C | Select-Object Name, Free

# Fehlende Tools nach Prüfung installieren
winget show --id astral-sh.uv -e
winget show --id Gyan.FFmpeg -e
winget install --id astral-sh.uv -e
winget install --id Gyan.FFmpeg -e

# In einem neuen PowerShell-Fenster verifizieren
uv --version
uv python install 3.12
uv python find 3.12
ffmpeg -version
ffprobe -version
ffmpeg -hide_banner -encoders | Select-String 'libx264'
ffmpeg -hide_banner -filters | Select-String 'subtitles'

# Separates, neues Repo vorbereiten
$studioRoot = Join-Path $env:LOCALAPPDATA 'StreamClippingStudio'
$studioRepo = Join-Path $studioRoot 'repo'
New-Item -ItemType Directory -Path $studioRepo -Force | Out-Null
Set-Location -LiteralPath $studioRepo
Get-ChildItem -Force
git init -b main
```

Die Entwicklungs-KI erzeugt in 01 das Python-Projekt und die Befehle `uv sync --locked` und `uv run …`. Erst nach Vorliegen des Lockfiles funktioniert der erste Befehl wie vorgesehen. Start und Tests brauchen dann keine manuelle Aktivierung von `.venv`. Wenn WinGet ein Paket nicht findet, nutze die verlinkte Hersteller- bzw. Build-Seite und prüfe anschließend erneut den PATH. [uv-Projekte](https://docs.astral.sh/uv/guides/projects/) · [Gyan Windows-Builds](https://www.gyan.dev/ffmpeg/builds/)

## 3. Chats, Modelle und Arbeitsaufteilung

**Coding-Weg A.** ChatGPT Desktop öffnen, den Ordner `repo` als lokales Projekt auswählen und einen **Codex-Chat · Local** starten. GPT-6.1 Sol (`gpt-6.1-sol`) mit **Medium** für normale Umsetzung, **High** für Zeitachsen, Fehlerbehandlung, Architektur oder Reviews. Luna ist optional für schnelle, lesende Aufgaben. Die verfügbaren Modellnamen und Stufen im eigenen Picker sind maßgeblich. Wenn du CLI bevorzugst, starte `codex` im Repo und wähle mit `/model`. [Codex auf Windows](https://learn.chatgpt.com/docs/windows/windows-app) · [Codex-Modi](https://learn.chatgpt.com/docs/environments/modes) · [OpenAI-Modellwahl](https://learn.chatgpt.com/docs/models)

**Coding-Weg B.** PowerShell im Repo öffnen, `claude --version` prüfen, dann `claude --model sonnet --effort medium` starten. Für schwierige Architektur und Review bei Bedarf `claude --model opus --effort high` oder im laufenden Chat `/model` und `/effort` verwenden. Sonnet und Opus sind bewegliche Aliase. Die aktuelle Doku führt Sonnet 5.5 und Opus 5.5. Bitte Claude für Windows-spezifische Befehle um PowerShell. Mit Git for Windows steht auch Git Bash zur Verfügung. Wenn du eine App bevorzugst, öffne in Claude Desktop den **Code**-Tab, wähle **Local** und öffne den Repo-Ordner. WSL2 ist eine mögliche spätere Umgebung für Linux-Tests. [Claude Code auf Windows](https://code.claude.com/docs/en/setup#native-windows) · [Claude Desktop Code](https://code.claude.com/docs/en/desktop-quickstart) · [Claude-Modellkonfiguration](https://code.claude.com/docs/en/model-config) · [CLI-Referenz](https://code.claude.com/docs/en/cli-reference)

| Chatname | Wann öffnen | Umgebung und Aufwand | Auftrag und Übergabe |
|---|---|---|---|
| **00 · Projektleitung** | Sofort, dann bei Entscheidungen | Normaler ChatGPT- oder Claude-Chat. GPT-6 mit High oder Opus, sofern verfügbar, für Pilotentscheidungen. Standard-Denkmodus oder Sonnet für Checklisten. | Pilot festlegen, Benchmarks vergleichen, nächste Phase abgrenzen. Ergebnis in `docs/DECISIONS.md` und `docs/STATUS.md` übernehmen. |
| **01 · Rechner und Vergleich** | Sobald du Material hast | Codex Local · Sol Medium **oder** Claude Code · Sonnet Medium, plus PowerShell. | Preflight, OSS-Vergleich, Repo und Testmaterial-Verzeichnis, erster Commit. |
| **02 · Video-Pipeline** | Sobald 01 abgenommen ist | Neuer lokaler Coding-Chat · Sol High oder Opus High für Zeitbasis und Rendering, dann Medium für Standardarbeit. | 02–03 umsetzen. Manueller Short, anschließend wortgetimte Untertitel. |
| **03 · Highlight-Ranking** | Sobald Transkript- und Kandidatenschema feststehen | Neuer Coding-Chat · Sol Medium/High oder Sonnet Medium/Opus High. | 04 umsetzen, Score-Varianten auf Kalibrierungsset vergleichen, Ergebnisse aufschreiben. |
| **04 · Review-App** | Sobald der CLI-Workflow funktioniert | Neuer Coding-Chat · Sol Medium oder Sonnet Medium. | 05 umsetzen. Lokale UI, Jobstatus, Fehlerbehandlung und Browser-Smoke-Test. |
| **05 · Abnahme** | Nach dem ersten UI-Export | Frischer Coding-Chat, zunächst lesend · Sol High oder Opus High. Optional normaler Chat für anonymisierte Kontaktbögen und Bewertungsdaten. | Diff und Tests prüfen, Fehler reproduzieren, unabhängigen Bericht mit Befehlen und Befunden liefern. Du sichtest die MP4s mit Ton. |
| **06 · Quellen und Live** | Erst nach bestandener Abnahme | Eigener Coding-Chat pro Integration · Sol High oder Opus High für OAuth und Hintergrundjobs. | Genau einen Ausbau aus Abschnitt 8 umsetzen. |

Chat 00 ist für Entscheidungen da. Zum Implementieren reicht jeweils **ein aktiver Coding-Chat mit Schreibzugriff**. Beide Anbieter können dasselbe Repo lesen. Wenn du Anbieter wechselst, committe den letzten überprüften Stand und gib der nächsten Sitzung `docs/STATUS.md` plus Commit-ID. Der lokale Coding-Modus bezeichnet den Ort der Werkzeugausführung. Halte private VODs, Transkripte und Zugangsdaten aus dem Modellkontext heraus und arbeite dort mit synthetischen Beispielen oder freigegebenen Auszügen. [ChatGPT-Modellverfügbarkeit](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt)

### Branch, Worktree, Fork und Unteragenten

- **Branch** bündelt Änderungen. Für jede Phase kannst du nach einem Basis-Commit einen Branch anlegen, etwa `git switch -c feat/02-manual-render`. Erst nach Tests und Review nach `main` integrieren. Committe den Quellcode samt Lockfile und dokumentierten Prüfungen.
- **Worktree** ist ein eigener lokaler Checkout für parallele Arbeit. Ab festem Schnittstellenvertrag sinnvoll, etwa für Ranking und unabhängige UI-Fixtures. In Codex dafür **Worktree** statt **Local** wählen. In Claude Code vom Basis-Repo aus etwa `claude --worktree ranking-eval --model sonnet --effort medium`. Startpunkt und Branch vor der Arbeit prüfen. Beide Worktrees dürfen dieselbe **schreibgeschützte Quelle** lesen, bekommen aber getrennte Test-DBs und Ausgabeordner. Merge nacheinander. [Codex Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees) · [Claude Code Worktrees](https://code.claude.com/docs/en/common-workflows#run-parallel-claude-code-sessions-with-git-worktrees)
- **Chat-Fork** ist ein separater Gesprächsverlauf zum Vergleichen einer Idee, etwa Audio-Score vs. LLM-Score. In der Codex-CLI gibt es `/fork`, in Claude Code etwa `claude --resume <session-id> --fork-session`. Prüfe bei Codeänderungen, welchen Checkout der neue Chat verwendet. [Codex-Befehle](https://learn.chatgpt.com/docs/developer-commands) · [Claude CLI](https://code.claude.com/docs/en/cli-reference)
- **GitHub-Fork** brauchst du, wenn du bewusst ein Upstream-Repo als Codebasis übernimmst und Änderungen in einem eigenen Repo verfolgen willst. Der Standardplan ist ein eigenes Repo und ein separater Benchmark. Wenn du MIT-Code übernimmst, halte Herkunft, Version und Lizenztext fest. Vor einem AGPL-Fork für eine Web-App oder vor Weitergabe die Bedingungen prüfen. [GitHub-Forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks) · [Clips-Kitty-Lizenz](https://github.com/ColinGPT9/clips-studio#license)
- **Unteragenten** lohnen sich für unabhängige Aufgaben. In 01 je einen lesenden Agenten für Lizenz und Windows-Setup, in 04 einen für Testfälle und in 05 einen für UI-Prüfung beauftragen. Zwei reichen meistens. Jeder bekommt einen klaren Auftrag, erlaubte Pfade, Schreibmodus und Rückgabeformat. Der Hauptagent integriert. Schreibende Agenten erst bei festen Verträgen und getrennten Worktrees einsetzen. [Codex-Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Claude-Subagents](https://code.claude.com/docs/en/sub-agents)

### Dateien als gemeinsames Gedächtnis

| Datei | Inhalt |
|---|---|
| `AGENTS.md` | Kurze Repo-Regeln, Start- und Testbefehle, Datenordner, aktueller Scope und Ausgabegrenzen. |
| `CLAUDE.md` | Eine Zeile `@AGENTS.md` für die gemeinsame Anleitung. Prüfen, dass Claude beim Start die Regeln geladen hat. |
| `docs/STATUS.md` | Phase, Branch/Commit, bestätigte Befehle, Testergebnisse, offene Blocker, nächste Phase. Am Ende jeder Session aktualisieren. |
| `docs/DECISIONS.md` | Festgehaltene Entscheidungen zu Scope, Stack, Datenübertragung, Lizenzen und Qualitätszielen. |
| `docs/EVAL.md` | Testdesign, anonymisierte Clip-IDs, Einstellungen, Leistungswerte und Vergleich. Rohe Transkripte und private Pfade bleiben lokal. |

[Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Claude CLAUDE.md](https://code.claude.com/docs/en/memory#share-one-file-with-other-coding-tools)

## 4. Recherche zu Tools, Plugins und Skills

| Kandidat | Entscheidung für dieses Projekt |
|---|---|
| **Crayo AutoClip / Find Viral Moments** | Externer Vergleich. Erst manuell im Browser testen, falls du Zugang hast und das Material hochladen darfst. Die API lohnt sich, wenn du Crayos Engine bewusst als kostenpflichtigen Dienst einbinden willst. AutoClip läuft asynchron und rechnet pro angefordertem Clip ab. Exportbedingungen und Kosten vor einem Lauf prüfen. [Features](https://crayo.ai/features/find-viral-moments) · [API und Limits](https://crayo.ai/docs/autoclip) · [API-Einstieg](https://crayo.ai/docs/getting-started) |
| **Clips Kitty / clips-studio** | Naheliegendster fertiger Vergleich unter Windows. Das Repo beschreibt VOD-Import, Highlight-Ranking, Face-Tracking und Review. Die dokumentierte GPU-Empfehlung ist NVIDIA. Auf deiner AMD/Intel-Konfiguration zuerst einen kurzen CPU-Test prüfen. Das Hauptprojekt ist AGPL-3.0-or-later. [Windows und Anforderungen](https://github.com/ColinGPT9/clips-studio#requirements) · [Lizenz](https://github.com/ColinGPT9/clips-studio#license) |
| **Auto Video Editor** | MIT-Referenz für lokale MP4/MKV-Verarbeitung, Split-Layout und Karaoke-Untertexte. Als zweiter Vergleich oder zur gezielten Übernahme eines passenden Bausteins. Vor Übernahme Commit, Lizenz und Windows-Test festhalten. [GitHub-Repo](https://github.com/kiy0ni/auto-video-editor) |
| **Steezy-code/clipper** | Kleine MIT-Referenz für Python, FastAPI, schnelleres Whisper, Ollama und FFmpeg. Interessant für die Schnittstelle zwischen Review-UI und Pipeline. In einem getrennten Benchmark-Ordner prüfen und Installationsskripte vor Ausführung lesen. [GitHub-Repo](https://github.com/Steezy-code/clipper) |
| **REA** | Für die erste Version entbehrlich. REA kann zugängliches Browserverhalten untersuchen. Für den Produktvergleich genügen die öffentliche Dokumentation und eigene Exporte. [Offizielles Repo](https://github.com/morluto/rea) |
| **Remotion und offizieller Remotion Agent Skill** | Erst prüfen, wenn du mehr Bewegung in Caption- und Branding-Presets brauchst, als das FFmpeg-Template gut abbildet. Separates Node-Rendering und Lizenzbedingungen vor Auswahl prüfen. [Agent Skills](https://www.remotion.dev/docs/ai/skills) · [Captions](https://www.remotion.dev/docs/captions/) · [Lizenz](https://www.remotion.dev/docs/license) |
| **Ollama oder LLM-API** | Nach 04 nur bei messbarem Gewinn für den Ranking-Schritt. Ollama ist die lokale Variante, auf diesem Rechner vorher Durchsatz messen. Für einen API-Test höchstens autorisierte Transkriptfenster und Kandidaten-IDs senden. Modell, Kostenlimit und Fallback festlegen. Chat-Abo und API-Nutzung getrennt kalkulieren. [Ollama Windows](https://docs.ollama.com/windows) · [Ollama JSON-Ausgabe](https://docs.ollama.com/capabilities/structured-outputs) · [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) · [Claude Structured Outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) |
| **Playwright MCP** | Optional für eine interaktive Agenten-Inspektion der eigenen lokalen Review-App. Für die Abnahme ein wiederholbares Playwright-Testskript einchecken. Der MCP-Server ersetzt dieses Skript nicht. [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Playwright Python](https://playwright.dev/python/docs/intro) |
| **GitHub-Connector oder GitHub MCP** | Erst bei regelmäßigem Zugriff auf Issues oder Pull Requests sinnvoll. Das lokale Repo braucht Git. GitHub und eine KI-Verbindung dazu kannst du später unabhängig hinzufügen. [GitHub MCP](https://github.com/github/github-mcp-server) |
| **vidIQ, Descript, Metricool** | Im Plugin-Katalog recherchierte Zusatzoptionen. vidIQ wurde im Katalog für dieses Konto als installiert angezeigt und eignet sich später für Vergleichsideen und redaktionelle Recherche. Descript wäre ein weiterer Schnittvergleich und Metricool eine Option für Auswertung nach Veröffentlichung. Der Pilot benötigt keine neue Verbindung. [ChatGPT Plugin-Katalog](https://chatgpt.com/plugins) |
| **OBS Source Record / Aitum Vertical** | Wenn der Streamer OBS kontrolliert, kann Source Record einzelne Quellen speichern oder Aitum eine separate vertikale Leinwand bereitstellen. Ein kurzer Synchronitäts- und Lasttest zeigt, ob sich das auf dem Streaming-PC lohnt. [Source Record](https://obsproject.com/forum/resources/source-record.1285/) · [Aitum Vertical](https://obsproject.com/forum/resources/aitum-vertical.1715/) |

Für den Start reichen lokale Dateien und Terminal. Einen eigenen Skill **`clip-qa`** legst du erst an, wenn die Prüfung wiederholbar ist. Er verweist auf eine gemeinsame QA-Anleitung im Repo und fordert FFprobe-Bericht, Kontaktbogen, manuelle Tonprüfung und Status-Update an. Codex lädt projektspezifische Skills aus `.agents/skills/<name>/SKILL.md`, Claude Code aus `.claude/skills/<name>/SKILL.md`. Bei Nutzung beider Clients können zwei kleine Einstiegspunkte auf dieselbe Anleitung zeigen. Tools, Skills, MCP und Plugins sind unterschiedliche Ebenen. FFmpeg verarbeitet Video, ein Skill beschreibt einen Arbeitsablauf und ein MCP-Server gibt einem Agenten Zugriff auf zusätzliche Werkzeuge. [Codex Skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Skills](https://code.claude.com/docs/en/skills)

## 5. Technischer Aufbau

```text
Lokale OBS-Aufnahme / autorisierter VOD
    → FFprobe: Metadaten, Audioauswahl und Quellzeit
    → faster-whisper: Segmente und Wort-Zeitmarken
    → Ranking: Kandidaten bilden, bewerten und Überschneidungen reduzieren
    → Review: Vorschau, Trim, Caption-Korrektur und Layout
    → FFmpeg: Hochformat-Export
    → FFprobe + Sichtprüfung
    → MP4 für manuellen TikTok-Upload
```

### Verträge, die vor der UI feststehen

| Objekt | Felder und Regeln |
|---|---|
| **Asset** | Stabile ID, relativer Pfad unter dem Datenordner, Dateifingerabdruck, Dauer, Auflösung, Bildrate, Video- und Audio-Streams, Quelle und Nutzungsfreigabe. Die Originaldatei bleibt erhalten. |
| **Transkript** | Schema-Version, Asset-ID, Modell und Version, Sprache, analysierte Tonspur, Segmente mit stabilen IDs und Wort-Zeitmarken. Ab Werk unveränderlich. Korrigierter Caption-Text ist ein eigener Entwurf. |
| **Kandidat** | ID, Asset-ID, `start_ms`, `end_ms`, zugehörige Segment-IDs, Grund, Signalwerte und Ranking-Version. |
| **Edit-Entwurf** | Kandidat, neue Start-/Endzeiten, Layout- und Caption-Preset, Crops, Caption-Änderungen, optionaler Hook, Export-Audiospur und Version. |
| **Job** | ID, Typ, Eingabe-ID und Version, Status, Fortschritt, Versuch, letzte Fehlermeldung, Zeitstempel und geprüfter Ausgabepfad. Jobzustände `queued`, `running`, `done`, `failed`, `cancelled`. |

- Nutze **eine normalisierte Quellzeit** als ganzzahlige Millisekunden und halboffene Bereiche `[start_ms, end_ms)`. Normalisiere Medienstart und Spur-Offsets beim Import, besonders bei OBS-MKV und Material mit variabler Bildrate. Untertitel werden beim Export auf Clipzeit umgerechnet. Teste, dass ein Trim keine Captions verschiebt oder nach dem Ende stehen lässt.
- Speichere Crops als normierte Rechtecke im Quellbild und prüfe sie gegen die tatsächlichen Pixelgrenzen. Gameplay-HUD, Facecam und Untertitel dürfen sich in den Pilot-Presets nicht verdecken. Preview und Export lesen denselben Entwurf. Für die erste verlässliche Vorschau reicht ein niedrig aufgelöster Render derselben Komposition.
- Cache-Schlüssel für die Transkription enthält Quellfingerabdruck, Audio-Stream, Modellrevision, Parameter und Schema-Version. Änderungen an Crop, Stil oder Text lösen nur einen neuen Render aus. Eine neue Tonspur oder ein geändertes Modell erzeugt einen neuen Transkript-Lauf.
- Übergib FFmpeg eine Argumentliste ohne Shell-String. Verarbeite Fortschrittsdaten über `-progress pipe:1` und speichere einen begrenzten Diagnoseauszug. Render zuerst in eine temporäre MP4 im Zielverzeichnis. Probe und prüfe diese Datei. Danach atomar umbenennen. Jeder Export gehört zu einer bestimmten Edit-Version.
- Der lokale Browserdienst bleibt auf `127.0.0.1`. Er akzeptiert verwaltete Asset-IDs und Dateien im vorgesehenen Datenordner. Prüfe Pfade, Dateigröße, Eingabedauer und erlaubte Ursprünge bei schreibenden Aktionen. Metadaten und Transkripte sind Eingaben. Zeige sie als Text an und leite daraus keine Shell-Befehle oder Agentenanweisungen ab.
- Verwende einen Worker mit Transaktion zur Jobübernahme. Nach Abbruch muss ein alter `running`-Eintrag erkennbar und manuell erneut startbar sein. Ein erneuter Start darf kein fertiges MP4 überschreiben. SQLite und Tempdateien bleiben auf demselben lokalen Rechner. [SQLite WAL](https://sqlite.org/wal.html) · [FFmpeg-Filter](https://ffmpeg.org/ffmpeg-filters.html)

## 6. Meilensteine für den Bau

Gehe nach jeder Etappe über die Abnahme, bevor du die nächste beginnst. Plane die eigentliche Rechenzeit nach dem gemessenen Durchsatz ein. Render- und Modelllaufzeit sind von der Arbeitszeit im KI-Chat getrennt.

### 01 · Rechnercheck, Baseline und Repo

1. Führe die Diagnose aus Abschnitt 2 aus. Installiere nur die für 01 fehlenden Werkzeuge. Erfasse Python-, FFmpeg- und Tool-Versionen.
2. Wähle einen kurzen eigenen Ausschnitt von 1–3 Minuten. Markiere einen konkreten Moment mit Start und Ende. Erfasse Rechte und Quelle lokal. Bereite weitere VODs für Abschnitt 7 vor.
3. Teste Crayo und einen vorhandenen lokalen Clipper auf einem autorisierten Ausschnitt. Wenn ein Tool wegen Zugang oder Hardware ausfällt, dokumentiere den Grund und verwende das nächste. Forke erst nach diesem Vergleich.
4. Richte das separate Repo mit `pyproject.toml`, Lockfile, `.gitignore`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/STATUS.md` und einem Befehl `studio doctor` ein. Die Benennung `studio` ist der gewünschte CLI-Einstieg für die folgenden Etappen.

**Abnahme.** `uv sync --locked` und `uv run studio doctor` funktionieren aus dem Repo. Git ist initialisiert. Testmaterial und Werkzeuge sind protokolliert. Ein geprüfter Basis-Commit liegt vor. Für den Build genau einen Grund festhalten, etwa weniger Schnittkorrektur, bessere Gaming-Ausschnitte oder lokale Datenhaltung. Wenn Crayo für die Abnahme nicht verfügbar ist, als Vergleich die vorab annotierten Highlights und den lauffähigen Clipper nutzen. Eine Aussage zu Crayo bleibt dann offen.

### 02 · Erster Short aus bekannten Zeitmarken

1. Implementiere `studio probe` für MP4/MKV und `studio render` für einen manuellen Bereich. Verwende zunächst eine einzige Quelle und eine konfigurierbare Tonspur. Gib Metadaten per FFprobe aus.
2. Erzeuge das Standardformat und das Gaming-Split-Layout. Prüfe das Bild auf dem Handy. Arbeite mit einem kleinen synthetischen Video und einem echten kurzen Ausschnitt.
3. Baue einen Test für Zeitgrenzen und echte MP4-Erzeugung ein. Teste Windows-Pfade mit Leerzeichen und Umlauten, ungültige Grenzen und eine beschädigte Datei. Bei einer Quelle ohne Audio einen verständlichen Status liefern. Ein stummer Export kann als expliziter Modus folgen, wenn du ihn brauchst.

**Abnahme.** Der manuell ausgesuchte Moment lässt sich reproduzierbar in 1080 × 1920 exportieren. Dauer, Codec, Audio und Bildformat sind geprüft. Ton und Bild passen zusammen. Die Originaldatei hat sich nicht verändert.

Die geplanten CLI-Aufrufe sehen nach Implementierung von 02 so aus. Setze `$vod` auf einen tatsächlichen Pfad und die Zeiten auf deinen markierten Abschnitt. Diese Befehle gehören zur späteren App.

```powershell
$vod = Join-Path $env:LOCALAPPDATA 'StreamClippingStudio\data\inbox\Pilot.mkv'
uv run --locked studio probe --input $vod
uv run --locked studio render --input $vod --start-ms 12000 --end-ms 42000 --layout split
uv run --locked pytest
```

### 03 · Transkription und Caption-Presets

1. Implementiere `studio transcribe` mit faster-whisper, Wort-Zeitmarken und Cache. Lade das Modell bei der Ersteinrichtung bewusst herunter und hinterlege seine Revision. Wähle bei Mehrspur-OBS die Sprachspur für ASR und eine separate Mixspur für den Export. Miss die Laufzeit für einen kurzen und einen längeren Abschnitt.
2. Erzeuge zwei Caption-Presets mit ASS/libass. Ein schlichter Stil und ein Stil mit Hervorhebung des gesprochenen Worts reichen. Platziere Text im sichtbaren Bereich des TikTok-Players und teste ihn auf dem Handy. Schrift und Lizenz mitführen oder eine installierte Schrift explizit konfigurieren.
3. Bewahre Rohtext und Korrekturen getrennt auf. Eine Korrektur, die Wortanzahl oder Segmentierung ändert, darf Zeilen-Timing verwenden, bis neue Wortzeiten vorliegen. Namenslisten helfen bei wiederkehrenden ASR-Fehlern. Erst nach einem Vergleich größere Modelle wählen.

**Abnahme.** Zehn markierte Sätze oder Zeilen im Referenzclip lassen sich vollständig und im richtigen Takt lesen. Eine Neuformatierung verwendet das vorhandene Transkript. Ein Abschnitt ohne Sprache erzeugt einen sinnvollen leeren Caption-Track.

### 04 · Automatische Highlights

1. Implementiere `studio suggest` zunächst deterministisch. Bilde Kandidaten aus Sprachabschnitten und lokalen Audiopeaks, ergänze Vorlauf und lasse Reaktionen ausklingen. Unterdrücke Pausen, Wiederholungen und ähnliche überlappende Vorschläge. Für Gameplay ohne Dialog zunächst Zeitmarken oder erkennbare Audioereignisse als zusätzliche Kandidatenquelle verwenden.
2. Bewerte getrennt **Hook, Verständlichkeit ohne Stream-Kontext, Pointe oder Aktion, Reaktion und Schnittbarkeit**. Audioenergie ist ein Signal. Eine laute Stelle kann belanglos sein und eine leise Aktion relevant. Zeige pro Vorschlag einen kurzen, überprüfbaren Auswahlgrund.
3. Nur bei schwacher Baseline einen optionalen Reranker erproben. Sende kleine Textfenster mit vorhandenen Kandidaten-IDs. Erwarte strukturierte Ausgabe mit Reihenfolge, Grund und optionalem Hook. Prüfe IDs, Werte, Duplikate und Textlänge in der App. Bei Ausfall, ungültiger Antwort oder Kostenlimit auf die Baseline zurückfallen. Vorschlagszeiten bleiben im validierten Schnittschema.

**Abnahme.** Vorschläge sind sortiert, plausibel begrenzt und nachvollziehbar. Ein leerer oder sehr ruhiger VOD liefert weniger oder keine Kandidaten. Schreibe die Ergebnisse aus dem Kalibrierungsset nach `docs/EVAL.md`. Der finale Vergleich verwendet zurückgehaltenes Material.

### 05 · Lokale Review-App und wiederaufnehmbare Jobs

1. Starte die lokale FastAPI-App. Eine Ansicht zeigt Import und Jobstatus. Die zweite zeigt Kandidatenliste, Video-Preview, Start/Ende, Layout, Caption-Text, Freigabe und Download. Beginne mit einfachen Zeitfeldern und Schaltflächen.
2. Führe die CLI-Pipeline als wiederverwendbare Python-Funktionen aus. Lange Aufgaben laufen im Worker. Die Web-Anfrage legt nur einen Job an oder liest dessen Zustand.
3. Teste in Playwright den Weg von einer synthetischen Datei über Vorschlag oder manuelle Markierung bis zu Export und Download. Teste separat einen abgebrochenen Render, einen Neustart während eines Jobs und erneute Ausführung. Fehler müssen sichtbar sein und der Fortschritt darf nicht ewig stehen bleiben.

**Abnahme.** Eine Person kann ohne Terminal einen Clip sichten, korrigieren und herunterladen, nachdem die App gestartet wurde. Ein Neustart verliert keinen freigegebenen Edit. Der Export nach Korrektur verwendet dieselbe Schnittzeit wie die Vorschau.

### 06 · Qualitätstest und Freigabe

1. Öffne Chat 05 als neuen, unabhängigen Review-Chat. Gib ihm den Commit, `docs/STATUS.md`, die Testbefehle und anonymisierte Befunde. Der Review prüft Zeitbasis, Cache, Wiederanlauf, Windows-Pfade und den UI-Fluss.
2. Führe den Benchmark aus Abschnitt 7 durch. Spiele die fertigen Clips mit Ton auf einem Handy ab. Benenne den größten verbleibenden Qualitäts- oder Zeitverlust und behebe ihn zuerst.
3. Schreibe in das README die Befehle für Installation, Start, Datenordner, Backup und Fehlerdiagnose. Halte einen getesteten Git-Stand fest. Optimiere den Pilot anhand dieses Vergleichs, bevor du eine Integration startest.

**Abnahme.** Technische Checks bestehen, dein Qualitätsziel ist erreicht oder seine Lücke ist mit einem konkreten Test dokumentiert. Das nächste Feature richtet sich nach dieser Lücke.

## 7. Qualitätsvergleich mit Crayo

### Material und Durchführung

1. Beschrifte die Highlights **vor** dem ersten Tool-Lauf. Nimm möglichst einen VOD zum Kalibrieren und drei getrennte Abschnitte oder VODs für die Abnahme. Wenn du erst drei VODs hast, nutze einen davon zur Kalibrierung und halte zwei bis zur Abnahme zurück. Verwende Gespräch, sichtbare Aktion und Reaktion als verschiedene Fälle. Notiere gewünschte Start-/Endzeit und Grund für jeden Referenzmoment.
2. Gib Crayo, einem lauffähigen Open-Source-Tool und deinem Build dieselben Quellen oder identischen Zeitfenster und vergleichbare Ziel-Längen. Verwende bis zu fünf Vorschläge pro Quelle und protokolliere die tatsächlich gelieferten. Miss Ranking getrennt vom Look. Für den Look-Vergleich bearbeitest du denselben manuell gewählten Abschnitt mit beiden Tools.
3. Schau die Vorschläge nach Möglichkeit ohne sichtbare Toolnamen an. Bewerte am Handy, inklusive Ton. Markiere Duplikate und zähle sie nicht als zusätzliche brauchbare Clips. Leere Plätze unter den ersten fünf zählen in der Kennzahl für Treffer pro fünf als ausgebliebene Vorschläge. Notiere zusätzlich die Zahl der gelieferten Clips.
4. Bewerte mit derselben Rubrik. Ein Vorschlag ist **postbar**, wenn er einen verständlichen Einstieg und eine abgeschlossene Pointe oder Aktion hat und nach höchstens zwei Minuten Korrektur freigabefähig ist. Gesondert prüfen, ob ein guter Moment nur wegen Caption oder Crop durchfällt.

| Messwert | Erfassung |
|---|---|
| Treffer pro fünf Vorschläge | `postbare, unterschiedliche Clips / 5` pro Quelle. Dazu Anzahl der tatsächlich erzeugten Vorschläge. |
| Abdeckung bekannter Highlights | Vorab markierte Highlights, zu denen mindestens ein Vorschlag die entscheidende Szene und genug Kontext enthält. |
| Schnitt, Bild, Captions, Ton | Je Clip grobe Fehler markieren, etwa fehlende Pointe, abgeschnittene Facecam, verdecktes HUD, Tonversatz oder falsche Namen. |
| Aufwand pro Clip | Minuten manueller Arbeit pro freigegebenem Clip und Zeit vom Start bis zur ersten Vorschau. |
| Maschinenlaufzeit und Platz | Transkription, Ranking, Preview und Export jeweils separat messen. Peak-Disk und Cache-Wiederverwendung notieren. |

**Vorgeschlagene Pilotgrenzen**, in Chat 00 anpassbar. Der technische Export muss in allen Testfällen funktionieren. Über die zurückgehaltenen VODs soll der Eigenbau im Mittel mindestens drei postbare Clips pro fünf Plätze erreichen und bei denselben Quellen höchstens einen postbaren Clip pro VOD hinter Crayo liegen. Ziel für die manuelle Korrektur sind im Median höchstens zwei Minuten pro freigegebenem Clip. Bei sehr wenigen echten Highlights zählt zusätzlich, wie gut das Tool die annotierten Treffer findet. Diese Stichprobe entscheidet über deinen Pilot und liefert keine allgemeine Aussage über alle Streamer.

**Wenn der Vergleich scheitert.** Gute Optik und schwache Auswahl führen zurück zu 04. Gute Auswahl und falscher Crop führen zu besseren Streamer-Presets in 02. Falsche Captions oder Timing führen zu einem Vergleich von Tonspuren, VAD und Modellgrößen in 03. Lange Wartezeit führt zuerst zu Messung pro Stufe, Cache und kleinen Vorschau-Rendern. Erst nach diesen Messungen zusätzliche Hardware oder einen Dienst einkaufen.

### Technischer Abnahmesatz

- Synthetischer Kurzclip mit Bild und Ton. Reproduzierbare Frame- und Zeitprüfung im Test.
- Eigener OBS-Ausschnitt mit zwei Tonspuren, Umlaut und Leerzeichen im Pfad, plus Szenenwechsel und schneller Sprache.
- Stiller Abschnitt, beschädigte Datei, ungültiger Trim, Quell-Datei mit variabler Bildrate und kein freier Speicher unter der definierten Schwelle.
- Lange Aufnahme von 60–120 Minuten. Verarbeitung unterbrechen, App neu starten und Auftrag erneut ausführen. Bereits fertige Ausgabe bleibt erhalten.
- MP4 per FFprobe auf Video-/Audiocodec, Pixel- und Bildformat, Dauer sowie Auflösung prüfen. Kontaktbogen für Layout und Caption-Position plus vollständige Sicht- und Hörprobe am Handy. [TikTok-Medienformate](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide)

## 8. Ausbaustufen nach dem Pilot

| Ausbau | Einstieg und Grenze |
|---|---|
| **Autorisierter Twitch-/YouTube-Import** | Eigene Twitch-Aufnahmen zunächst im Video Producer herunterladen, eigene YouTube-Uploads in Studio oder Takeout. Twitch `Get Videos` liefert Metadaten und Wiedergabe-URL. Offizielle Clip-Download-Endpunkte gelten für Clips und haben eigene Berechtigungen. Für bereits vorhandene Twitch-Clips sind `video_id` und `vod_offset` mögliche Hinweise. Fehlende Offsets sowie Unterschiede zwischen OBS- und VOD-Zeit testen. [Twitch VODs](https://help.twitch.tv/s/article/video-on-demand?language=en_US) · [Twitch Get Videos](https://dev.twitch.tv/docs/api/reference/#get-videos) · [Twitch Get Clips](https://dev.twitch.tv/docs/api/reference/#get-clips) · [Twitch Clips Download](https://dev.twitch.tv/docs/api/reference/#get-clips-download) · [Eigene YouTube-Videos herunterladen](https://support.google.com/youtube/answer/56100) |
| **Bessere Auswahl pro Spiel** | Für ein ausgewähltes Spiel ein Signal hinzufügen, etwa Scoreboard-Wechsel oder eine Action-Anzeige. Zuerst kleine Bildausschnitte rund um Kandidaten analysieren. Twitch-Marker oder aggregierte Chat-Aktivität können Kandidaten ergänzen. Bei Live-Chat OAuth, Wiederverbindung und Duplikate berücksichtigen. Zeitfenster-Counts reichen für das Ranking meist aus. [Twitch Marker](https://dev.twitch.tv/docs/api/markers/) · [Twitch Chat EventSub](https://dev.twitch.tv/docs/eventsub/eventsub-subscription-types/#channelchatmessage) |
| **Live-Clipping** | Für Streams, deren OBS du kontrollierst, Replay Buffer und Hotkey einrichten. Erst die vollständig geschriebene Datei importieren. Danach optional lokal und passwortgeschützt per OBS WebSocket speichern. Miss, ob Transkription und Render den Stream-Rechner merklich belasten. Ein 24/7-Dienst mit mehreren Kanälen ist ein eigenes Projekt. [OBS-Überblick](https://obsproject.com/kb/obs-studio-overview) · [OBS WebSocket](https://github.com/obsproject/obs-websocket) |
| **TikTok-Integration** | Für den eigenen Workflow ist der MP4-Export mit manuellem Upload der Standard. Die Content Posting API bietet einen Upload-Entwurf mit genehmigtem und autorisiertem `video.upload`, den der Creator in TikTok fertigstellt. Öffentliches Direct Post erfordert unter anderem `video.publish`, Nutzereinwilligung und Audit. TikTok schließt rein interne Upload-Werkzeuge für eigene oder Team-Konten und beliebiges Reposting aus dem vorgesehenen Direct-Post-Einsatz aus. Eignung vor Implementierung prüfen. [Upload-Flow](https://developers.tiktok.com/docs/en/content-posting-api-get-started-upload-content) · [TikTok-Richtlinien](https://developers.tiktok.com/docs/en/content-sharing-guidelines) |
| **Cloud und mehrere Nutzer** | Erst wenn Nutzung oder Laufzeit den lokalen Pilot übersteigen. Dann App mit Auth, private Objektablage, kurze signierte Upload-URLs, Postgres, getrennte Job-Queue und Worker, Aufbewahrungsregeln, Secrets, Backups und Budgetlimits einplanen. Für den ersten Remote-Test genügen synthetische Dateien. Rechte, Einwilligung und Speicherfristen vor Uploads realer VODs klären. [Beispiel für signierte Uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) · [Lebenszyklusregeln](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) |

**Planung von Aufwand und Kosten.** Arbeite in mindestens sechs kleinen Abnahmeschritten. Tool-Installation, Codec- und Tonspurprobleme, Datenvorbereitung und Qualitätsiteration können den Aufwand stärker verändern als das Schreiben des Codes. Für die lokale Variante fallen Rechenzeit, Speicher und gegebenenfalls der bereits genutzte Coding-Tarif an. Vergleiche optionalen Dienst oder Hardware nach **Kosten und Arbeitsminuten pro freigegebenem Clip**, einschließlich verworfener Vorschläge. Vor einem API-Test notiere Anbieter, Modell, erwartete Menge, Kostenlimit und welche Daten den Rechner verlassen. Vor Weitergabe der App prüfe die Lizenzen der tatsächlich gebündelten FFmpeg-Builds, Fonts, Modelle und übernommenen Dateien. [FFmpeg-Lizenzhinweise](https://ffmpeg.org/legal.html)

## 9. Kopierfertige Prompts

### Startprompt 00 · Normaler Projektleitungs-Chat

```text
Lies den angehängten Stream-Clipping-Bauplan als Arbeitsgrundlage.
Hilf mir, das Projekt auf Windows in kleinen abnehmbaren Schritten zu bauen.
Wir starten mit eigenen oder autorisierten VOD-Dateien, einem Streamer,
lokaler Verarbeitung und manuellem TikTok-Upload.

Arbeite in dieser Nachricht nur die Pilotentscheidungen aus:
1. Schreibe einen Kurzbrief mit Stream-Typ, Sprache, Quelle, Facecam-Layout,
   Qualitätsziel und Testmaterial. Trenne bestätigte Fakten und Annahmen.
2. Frage höchstens nach zwei Angaben, die den ersten Test wirklich ändern.
3. Gib mir die konkrete Reihenfolge für Meilenstein 01 und sag mir,
   welchen lokalen Chat ich mit welchem Modell und Aufwand öffnen soll.

Verwende die CPU-Basis aus dem Plan. Wenn die Dateien oder Rechte fehlen,
schlage einen synthetischen Test vor und kennzeichne den realen Vergleich
als ausstehend. Gib keine erfundenen Laufzeiten, Tests oder Ergebnisse an.
```

### Startprompt 01 · Codex Local oder Claude Code

```text
Du arbeitest am neuen, separaten Windows-Repo für Stream-Clipping-Studio.
Lies Stream-Clipping-Bauplan.md und den Pilotbrief aus dem Projektleitungs-Chat.
Arbeite nur an Meilenstein 01. Prüfe zuerst aktuellen Ordner, Git-Status,
Python/uv, FFmpeg/FFprobe, Speicher und verfügbares autorisiertes Testmaterial.
Das vorhandene TikTok-Physics-Projekt gehört zu einem anderen Vorhaben.

Lege bei freier Toolchain das minimale Python-Projekt, Lockfile, Gitignore,
AGENTS.md, CLAUDE.md, README, docs/STATUS.md, docs/DECISIONS.md und den
studio-doctor-Befehl an. Lege die tatsächlichen Daten außerhalb von Git ab.
Falls ein Werkzeug fehlt, nenne den konkreten verifizierten Setup-Schritt.
Führe keine kostenpflichtigen API-Läufe oder externen Video-Uploads aus.
Nutze beim Vergleich nur Tools, deren Ausführung freigegeben ist.

Führe passende Checks aus. Dokumentiere Tool-Versionen, Ergebnisse und
offene Punkte. Liefere einen geprüften Basisstand für Meilenstein 02.
```

### Folgeprompt für jede Etappe

```text
Lies AGENTS.md, docs/STATUS.md, docs/DECISIONS.md und den Bauplan.
Prüfe git status und Commit-ID. Arbeite nur an Meilenstein [NUMMER].
Zusatzauftrag: [AUFTRAG AUS DER TABELLE].

Halte bestehende Änderungen und Datenquellen intakt. Nutze eine kleine
synthetische Testdatei und vorhandene autorisierte lokale Fixtures.
Wenn es hilft, delegiere höchstens zwei unabhängige lesende Prüfungen.
Gib ihnen klare Pfade und Aufgaben. Integriere die Ergebnisse selbst.

Führe die Abnahmetests aus. Unterscheide bestanden, fehlgeschlagen und nicht
ausgeführt. Liefere den geprüften Branch/Commit, exakte Befehle, Befunde,
offene Risiken und den nächsten Schritt. Aktualisiere docs/STATUS.md.
```

| Nummer | Zusatzauftrag |
|---|---|
| 02 | Implementiere und prüfe zunächst einen manuellen 9:16-Schnitt aus einer bekannten Start-/Endzeit mit festem Gaming-Split. Liefere ein lokales MP4 und einen FFprobe-Bericht. |
| 03 | Implementiere lokale CPU-Transkription, Wortzeiten, Cache und zwei Untertitel-Presets. Prüfe, dass ein späterer Trim die Caption-Zeit korrekt verschiebt. |
| 04 | Implementiere ein reproduzierbares Baseline-Ranking. Verwende nur das Kalibrierungsset für Änderungen. Liefere die Top-Vorschläge samt Gründen und Messwerten. |
| 05 | Implementiere eine lokale Review-Seite und wiederaufnehmbare Jobs. Prüfe Import, Vorschau, Korrektur, Export und Neustart mit Testmaterial. |
| 06 | Starte mit einem unabhängigen lesenden Review des angegebenen Commits. Reproduziere priorisierte Fehler und protokolliere den Crayo-Vergleich. Leite die nächste konkrete Korrektur aus den Befunden ab. |

### Übergabe an einen neuen Coding- oder Review-Chat

```text
Repo: [lokaler Repo-Pfad]
Branch/Commit: [git branch --show-current] / [git rev-parse --short HEAD]
Meilenstein und Auftrag: [...]
Was funktioniert: [...]
Abnahmebefehle und letzte Ergebnisse: [...]
Bekannte Fehler und offene Entscheidungen: [...]
Wo das autorisierte lokale Testmaterial liegt: [...]
Schreibmodus: [nur lesen | schreiben im eigenen Branch/Worktree]
```

Die Recherche stützt sich auf offizielle Dokumentation, Projekt-Readmes und den Windows-Vorabcheck. Der Plan schlägt Werkzeuge und Pilotgrenzen vor. Die Clipper wurden dafür noch nicht mit deinen Aufnahmen ausgeführt. Die erste Qualitätsaussage entsteht im Vergleich nach Abschnitt 7.
