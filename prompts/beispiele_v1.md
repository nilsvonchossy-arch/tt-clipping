# Beispiele v1 (`beispiele_v1`) für Ranking Runde 2

Gehört zu [`ranking_v2.md`](ranking_v2.md). Diese Datei enthält **abstrahierte** Beispiele und die
Lehren daraus, ohne Transkriptzitate, ohne Quellzeiten und ohne Rohdaten. Die konkreten Beispiele
mit Zeiten und Zitaten liegen nur lokal (AGENTS.md: keine echten VOD-Transkripte in Git). Diese Datei
wird nicht nachträglich verändert; ihr SHA-256 steht im Manifest jeder Runde-2-Kandidatenversion.

## Lokale Quellen (laden, nicht überschreiben)

Alle Pfade unter `C:\Users\nilsv\TTClipping-Daten\referenz\`. Ein Lauf liest sie und nennt jede
tatsächlich gelesene Datei mit SHA-256 in `local_inputs_read`.

| Datei | Inhalt | SHA-256 (Stand 12.11.2026) |
|---|---|---|
| `beispiele_v1_lokal.json` | 17 konkrete Beispiele (H01–H05, O1–O12) mit Quellintervallen, Herkunft und Lehre; aus den drei Dateien darunter gebaut | `e3d94f8b4927e5a9418832f5856a3db9b8f263c6c7daaf682a888d78c76da08e` |
| `annotation_KAL-01_v1.json` | fünf vom Nutzer notierte gute Momente, ungefähre Zeiten | `d5538657ff174c43dec7520643f52f1e49d3814ae528b00e60d684514b82b30d` |
| `opus-bewertung.csv` | Nutzerurteil zu OpusClip-Plätzen 1–6 | `4b2923bbbb07e6a41f9710671019853a118259ea1e5ac923ef4e021025430fe0` |
| `codex-opus-uebergabe-v1\daten\opus_referenz_1_bis_12.json` | aus Audio rekonstruierte Quellintervalle der OpusClip-Plätze 1–12 (etwa 0,1 s genau) | `397ae14dd99b3593bf4958dfdd77f69832bde12363c88b9da6afa50219296d81` |
| `codex-opus-uebergabe-v1\befunde\*.md` | Codex-Befunde zu Bögen, Varianten, Schnittgrenzen und Bildkontext | siehe Manifest im Übergabeordner |

## Herkunft und Gewicht der Beispiele

| Kennung | Herkunft | Gilt als |
|---|---|---|
| H01–H05 | Nutzerannotation | **positive Momente** (vom Nutzer selbst gewählt) |
| O1–O6 | OpusClip, vom Nutzer bewertet: postbar = nein, Grund `wrong_crop`, „Moment stark“ | **positive Momente**. Die Ablehnung betrifft das Layout (zu wenig Gameplay), nicht die Auswahl |
| O7–O12 | OpusClip-Ausgaben ohne Nutzerurteil | **beobachtete Werkzeugauswahl**, kein Nutzerurteil. Hinweis auf mögliche Momenttypen, kein Beleg für Qualität |

Negativbeispiele mit Grund gibt es für dieses VOD nicht. Eine Stelle, die weder der Nutzer noch das
Werkzeug gewählt hat, ist **unbekannt**, nicht verworfen. OpusClip ist kein Maßstab für „gut“ (D-16).

## Lehren (abstrahiert)

**1. Gute Momente sind nicht nur laut.** Neben Fehlschlägen mit lauter Reaktion (H01, O10, O1) und
Action mit sichtbarem Höhepunkt (H02, O6, O7) stehen eine leise Erklärung mit Frage und Antwort
(O11), ein Meta-Gespräch über das Spiel (O12), eine leise Einbruchsszene mit Spannung (H05) und eine
Bildhandlung mit wenig deutscher Sprache (O9). Lautheit und Wortdichte erklären die Auswahl nicht.

**2. Ein Clip braucht Anlass, Entwicklung und Auflösung.** Beispiele: Rollenverwechslung → Fehlschlag →
Selbstironie (O10). Ziel → Versuch → Rückschlag (O9). Frage → Erklärung → Einsicht (O11). Fahrzeug →
Unfall → Polizei direkt daneben → Entschuldigung (O7). Wer nur den Schrei oder nur die Pointe
schneidet, verliert den Aufbau.

**3. Länge folgt dem Bogen.** Die positiven Beispiele reichen von etwa 20 s (O10) bis über zwei
Minuten (O4). 20–60 s ist typisch, aber keine Abschneideregel. Ein langer Bogen braucht trotzdem
durchgehend Inhalt; ein kurzer Mikrobogen ist nicht schlechter.

**4. Kurze und lange Fassung können beide tragen.** O8 liegt fast vollständig in O4 und endet am
selben Schluss-Satz; beide wurden angeboten. Solche Paare werden als Varianten verbunden
(`variant_of`), statt eine pauschal zu verbieten. Umgekehrt sind zwei **benachbarte** Mikrobögen mit
verschiedenem Schluss getrennte Ereignisse (O10 endet kurz vor dem Beginn von O1).

**5. Grenzen am Ereignis festmachen, nicht an der ersten oder letzten erkannten Silbe.** In O9 liegt
eine sichtbare Reaktion mehrere Sekunden vor dem ersten deutschen Satz. In O7 läuft die Handlung nach
dem letzten erkannten Satz weiter. Akustische Pausen erklären keine der Endgrenzen; Wortanfänge liegen
oft nahe an Clipanfängen, sind aber nur ein Hinweis. Szenenwechsel sind mögliche Grenzen, keine
Pflichtmarken. Kein fester Vorlauf (etwa „immer 6 s“).

**6. Mehrere Mikrobögen in einer langen Szene.** Eine Fahranfänger-Sequenz (H03) enthält Wagenwahl
und Rennen (O6), mehrere Fahrpannen und eine absurde Game-Over-Pointe (O3). Jeder Mikrobogen kann ein
eigener Clip sein; eine lange Gesamtfassung ist eine Variante, kein Ersatz.

**7. Die ganze Quelle durchsuchen.** Gute Momente liegen auch spät (O9 im letzten Zehntel, H05 in der
zweiten Hälfte). Eine Häufung früher Treffer ist kein Grund, den Rest flüchtig zu lesen.

**8. ASR und Titel sind unsicher.** Englischer Spieldialog wird teils als falsches Deutsch erkannt
(O11). Mehrdeutige Wörter nicht als Tatsache übernehmen. Automatische Werkzeugtitel nennen teils
Dinge, die weder im Transkript noch im Bild gesichert sind; sie sind keine Belege.

**9. Plattformrisiko benennen, nicht verschweigen.** Ein vom Nutzer gewählter Moment (H04) enthält
Schimpfwörter im englischen Spieldialog. Er bleibt ein positives Moment-Beispiel; das Risiko gehört in
`uncertainty` und die Zielgruppenbewertung.

**10. Layout ist nicht Auswahl.** Die Ablehnungen der Plätze 1–6 betreffen den Bildausschnitt. Für die
Momentsuche zählen sie als gute Momente; das Layout (Gameplay groß, Facecam klein, dynamisch) ist
Aufgabe von Phase 3.

## Grenzen dieser Beispiele

- Alle Beispiele stammen aus **einem** VOD (rund 37 Minuten, GTA-5-Story-Zusammenschnitt, kein RP), auf dem
  Runde 2 auch läuft. Das ist Kalibrierung, kein Blindtest.
- Die Nutzerzeiten sind ungefähr; die Opus-Zeiten sind rekonstruiert, keine Originalschnittliste.
- Die Beispiele bestimmen keine Gewichte. Maßstab bleibt BAUPLAN §7.
