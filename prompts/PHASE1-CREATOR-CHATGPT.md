# Phase 1 in ChatGPT: Creator gewinnen, Freigabe, Lieferung

> **Seit 11.11. erst für die Veröffentlichung nötig (D-01).** Zum Trainieren und Testen reichen öffentliche YouTube-Videos. Diese Anleitung brauchst du erst, wenn du Clips posten willst und dafür eine Freigabe einholst. Gibt es ein Clipping-Programm des Creators, ersetzt dessen Regelwerk die Schritte 1–3; prüfe es dann mit Prompt 2 gegen die Checkliste.

Ziel: Am Ende liegen eine schriftliche Freigabe und das erste Kalibrierungs-VOD in `C:\Users\nilsv\TTClipping-Daten\inbox`. D-01 ist im Repo eingetragen.

**ChatGPT liest das Repo, schreibt aber nicht hinein.** Was ins Repo gehört, liefert ChatGPT als Übergabe; ein Coding-Agent übernimmt sie.

**Modellwahl.** Die Namen stammen aus den Plänen vom 10./11.11.; maßgeblich ist, was dein Modellmenü zeigt.

| Schritt | Modell | Aufwand |
|---|---|---|
| 0 Verbindung testen | beliebig | niedrig |
| 1 Anfrage an den Creator | GPT-6.1 Sol | Mittel |
| 2 Antwort des Creators auswerten, Freigabe-Text | GPT-6.1 Sol | Hoch (Rechte genau nehmen) |
| 3 Lieferanleitung für den Creator | GPT-6.1 Sol | Mittel |
| 4 Übergabe fürs Repo | GPT-6.1 Sol | Mittel |

Wenn dir „Extra High“ oder GPT-6 Astra angeboten werden: Für diese Texte ist das nicht nötig und kostet nur Zeit.

## Schritt 0 · Einmalig einrichten (5 Minuten)

1. In ChatGPT unter Einstellungen → Connectors bzw. Apps **GitHub** verbinden. Zugriff auf `nilsvonchossy-arch/tt-clipping` erlauben; bei „ausgewählte Repositories“ das Repo ergänzen.
2. Ein ChatGPT-**Projekt** „TT Clipping“ anlegen und darin einen Chat „Phase 1 · Creator“ öffnen. Projekt-Chats teilen Dateien und Anweisungen.
3. Test-Prompt:
   ```text
   Lies PROJECT_STATE.md im GitHub-Repo nilsvonchossy-arch/tt-clipping (Branch main)
   und nenne in zwei Sätzen die aktuelle Phase und den nächsten Schritt.
   ```
   **Erwartet:** „Phase 0 abgeschlossen; nächster Schritt: Material/Freigabe (D-01) und Kalibrierungs-VOD.“ Kommt das nicht, ist der Connector noch nicht freigegeben.

## Schritt 1 · Anfrage an den Creator

```text
Du bist Projektleitung für TT Clipping. Lies im Repo nilsvonchossy-arch/tt-clipping
PROJECT_STATE.md, AGENTS.md, docs/DECISIONS.md (D-01, D-02, D-16, D-17),
docs/BAUPLAN.md Abschnitt 1, Phase 1 und Abschnitt 10 sowie
templates/freigabe-checkliste.md.

Aufgabe: Schreib mir eine kurze, freundliche Anfrage an einen deutschsprachigen
GTA-RP-Streamer, die ich selbst per [Twitch-Whisper | Discord | E-Mail] schicke.
Angaben zum Creator: [Kanalname, Größe, wie ich ihn kenne – oder „unbekannt“].
Mein Angebot: [z. B. kostenlose Test-Clips für seinen Kanal | Clips für meinen Account mit Nennung].

Die Anfrage soll:
- in 6–10 Sätzen erklären, was ich mache und was er davon hat
- um 1 VOD zum Testen bitten, später 2 weitere
- offen sagen, dass Material durch KI-Dienste und ein Vergleichstool (Crayo)
  verarbeitet wird
- nach dem Weg der Datei fragen (VOD hat 10–30 GB; kein Dropbox-Upload bei mir)
- fragen, ob getrennte Tonspuren und das Chat-Log möglich sind
- noch keine rechtlichen Details aufzählen, die kommen nach seinem Interesse

Gib zwei Varianten (locker und etwas formeller). Erfinde keine Zahlen über
Reichweite oder Einnahmen. Nenne am Ende, welche Angaben D-02 (Geschäftsmodell)
von mir braucht.
```

Du schickst die Nachricht selbst. ChatGPT sendet nichts.

## Schritt 2 · Er hat Interesse: Freigabe festhalten

```text
Der Creator hat geantwortet: [Antwort einfügen; Kontaktdaten weglassen].

Prüfe die Antwort gegen templates/freigabe-checkliste.md. Liefere:
1. Eine Tabelle: Punkt der Checkliste | geklärt / offen | Zitat aus seiner Antwort
2. Eine kurze Bestätigungsnachricht, die alle Freigabe-Punkte in einfachen Sätzen
   zusammenfasst und ihn um ein „Ja, passt“ bittet (das ist die schriftliche Freigabe)
3. Rückfragen nur für Punkte, die noch offen sind
Keine Rechtsberatung; wo es um kommerzielle Nutzung oder Rockstar geht, markiere
das als „gesondert prüfen“.
```

Speichere seine Zustimmung (Screenshot oder Text) lokal unter `C:\Users\nilsv\TTClipping-Daten\referenz\freigabe\`, nicht im Repo.

## Schritt 3 · Lieferanleitung für den Creator

```text
Schreib dem Creator eine Schritt-für-Schritt-Anleitung, wie er mir ein VOD schickt:
- VOD herunterladen (Twitch Video Producer bzw. seine OBS-Aufnahme)
- Wenn möglich: OBS-Aufnahme als MKV mit getrennten Spuren für Mikrofon und Spiel
- Übertragung per [Google Drive | WeTransfer | anderer Dienst, den er nutzt]
  oder USB-Stick – die Datei hat 10–30 GB
- Optional das Chat-Log (z. B. mit TwitchDownloader als JSON), siehe docs/WERKZEUGE.md
Kurz, ohne Fachjargon, höchstens 10 Schritte. Prüfe Menünamen nicht aus dem
Gedächtnis; wo du unsicher bist, schreibe „heißt ungefähr so“.
```

## Schritt 4 · Übergabe fürs Repo

```text
Erstelle eine Übergabe nach templates/HANDOFF.md für den Coding-Agenten:
- D-01 in docs/DECISIONS.md: Status „festgelegt“, Text: Creator [Kanalname oder
  Kürzel], Freigabe vom [Datum] liegt lokal unter referenz\freigabe\, Umfang [...]
- Protokolleintrag mit Datum
- PROJECT_STATE.md: Erledigt + Nächster Schritt (Phase 2a, sobald das VOD da ist)
- falls besprochen: Vorschlag für D-02
Gib die Änderungen als exakte Textblöcke an.
```

Diese Übergabe fügst du in eine Coding-Sitzung ein: Claude Code (Code → Lokal, Ordner `C:\Users\nilsv\Code\tt-clipping`) oder **Codex in der ChatGPT-Desktop-App (Local)** mit dem Satz „Übernimm diese Übergabe, committe und pushe.“

## Danach

Sobald das VOD in der `inbox` liegt, beginnt Phase 2a. Die läuft auf deinem Rechner (Transkription, FFmpeg), also nicht im normalen Chat, sondern in einer Coding-Sitzung mit `prompts/START-CODING.md`. Wenn du ChatGPT-Kontingent nutzen willst, geht das mit Codex Local; die Regeln in `AGENTS.md` gelten dort genauso.

Während die Transkription läuft, annotierst du (`templates/annotation.csv`). Erst danach Crayo.
