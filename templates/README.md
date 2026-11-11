# Vorlagen

| Datei | Wofür | Wann |
|---|---|---|
| `freigabe-checkliste.md` | Was die schriftliche Freigabe des Creators abdecken sollte | Phase 1 |
| `annotation.csv` | Deine Referenzmomente im Kalibrierungs-VOD | Phase 1, Test-VODs erst in Phase 5 |
| `bewertung.csv` | Blindbewertung der Vorschläge | Phase 2 und 5 |
| `HANDOFF.md` | Übergaben zwischen Chats und Sitzungen | immer |

Arbeitskopien mit echten Inhalten gehören in den Datenordner (`C:\Users\nilsv\TTClipping-Daten\referenz\`), nicht ins Repo.

## annotation.csv

- **Zeiten** als `hh:mm:ss` im Original-VOD. Das Tool rechnet sie in Millisekunden um.
- **typ:** `dialog_pointe`, `action`, `fail`, `reaktion`, `rp_konflikt`, `verfolgung`, `sonstiges`
- **kontext_noetig:** `ja` oder `nein`, also ob ein neuer Zuschauer Vorwissen braucht.
- **still:** `ja`, wenn der Moment ohne viel Sprache funktioniert. Wichtig, weil ein Transkript solche Momente nicht sieht.
- Die Beispielzeile beim Ausfüllen löschen.

## bewertung.csv

- **postbar:** `ja` oder `nein`, Definition in BAUPLAN §1.
- **Rubrikwerte** 0–4, Definition in BAUPLAN §7. Leer lassen, wenn sich ein Wert nicht beurteilen lässt.
- **fehlergrund:** `missing_context`, `no_payoff`, `wrong_boundary`, `wrong_crop`, `caption_error`, `duplicate_event`, `audio_issue`, `misleading`, `weak_moment`
- **nacharbeit_min:** aktive Minuten bis freigabefähig, ohne Renderwartezeit.
