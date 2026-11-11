# Vorlagen

| Datei | Wofür | Wann |
|---|---|---|
| `freigabe-checkliste.md` | Was die schriftliche Freigabe des Creators abdecken sollte | Phase 1 |
| `annotation.csv` | Deine Referenzmomente im Kalibrierungs-VOD, **vor** dem Ansehen von Vorschlägen | bis Phase 2c; Test-VODs erst in Phase 5 |
| `crayo-bewertung.csv` | Deine Bewertung der Crayo- bzw. OpusClip-Top-5; daraus werden Beispiele für die KI | bis Phase 2c, nach der Annotation |
| `bewertung.csv` | Blindbewertung der KI-Vorschläge | Phase 2c und 5 |
| `HANDOFF.md` | Übergaben zwischen Chats und Sitzungen | immer |

Arbeitskopien mit echten Inhalten gehören in den Datenordner (`C:\Users\nilsv\TTClipping-Daten\referenz\`), nicht ins Repo.

## annotation.csv

- **Zeiten** als `hh:mm:ss` im Original-VOD. Das Tool rechnet sie in Millisekunden um.
- **typ:** `dialog_pointe`, `action`, `fail`, `reaktion`, `rp_konflikt`, `verfolgung`, `sonstiges`
- **kontext_noetig:** `ja` oder `nein`, also ob ein neuer Zuschauer Vorwissen braucht.
- **still:** `ja`, wenn der Moment ohne viel Sprache funktioniert. Wichtig, weil ein Transkript solche Momente nicht sieht.
- Die Beispielzeile beim Ausfüllen löschen.

## crayo-bewertung.csv

- **tool:** `crayo` oder `opusclip`. **rang:** Platz in der Liste des Tools (1–5).
- **start_hhmmss / ende_hhmmss:** ungefähre Stelle im Original-VOD. Leer lassen, wenn sie sich nicht finden lässt.
- **zitat:** ein paar wörtlich gesprochene Worte aus dem Clip. Darüber findet der Coding-Agent die Stelle im Transkript, auch ohne genaue Zeit. Anführungszeichen im Zitat verdoppeln (`""`).
- **postbar:** `ja` oder `nein`. **fehlergrund:** wie bei `bewertung.csv`. **was_gut:** bei postbaren Clips kurz, warum.
- Erst ausfüllen, wenn `annotation.csv` fertig ist.

## bewertung.csv

- **postbar:** `ja` oder `nein`, Definition in BAUPLAN §1.
- **Rubrikwerte** 0–4, Definition in BAUPLAN §7. Leer lassen, wenn sich ein Wert nicht beurteilen lässt.
- **fehlergrund:** `missing_context`, `no_payoff`, `wrong_boundary`, `wrong_crop`, `caption_error`, `duplicate_event`, `audio_issue`, `misleading`, `weak_moment`
- **nacharbeit_min:** aktive Minuten bis freigabefähig, ohne Renderwartezeit.
