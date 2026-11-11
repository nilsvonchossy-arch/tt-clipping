# Startprompt für Coding-Sitzungen (Claude Code oder Codex)

Ordner: `C:\Users\nilsv\Code\tt-clipping`. In Claude Desktop: Code → Lokal.

## Neue Phase beginnen

```text
Lies AGENTS.md und PROJECT_STATE.md. Prüfe git pull, git status und den Branch.
Arbeite nur an Phase [N] aus docs/BAUPLAN.md, auf Branch phase-[N]-[kurzname].
Zusatz: [optional, z. B. Übergabe aus ChatGPT übernehmen: <Datei/Text>]

Nenne zuerst, welche externen Werkzeuge aus docs/WERKZEUGE.md für diese Phase
Arbeit sparen könnten (BAUPLAN §14), und warte bei Kosten oder Uploads auf mein OK.

Führe die Gate-Prüfungen der Phase aus und melde jede als bestanden,
fehlgeschlagen oder nicht ausgeführt. Trag funktionierende Befehle ins README ein.
Aktualisiere PROJECT_STATE.md, committe und pushe. Nenne den nächsten Befehl
und offene Entscheidungen.
```

## Sitzung fortsetzen

```text
Lies PROJECT_STATE.md und mach beim „Nächsten Schritt“ weiter.
Gleiche Regeln wie in AGENTS.md.
```

## Kritische Gegenprüfung (frische Sitzung, nur lesen)

```text
Prüfe den Stand von Phase [N] gegen docs/BAUPLAN.md und docs/DECISIONS.md.
Nur lesen und Tests ausführen, nichts ändern. Priorität: falsche Zeitzuordnung
(Quell- vs. Ausgabezeit, VFR, Fensteroffsets), Datenverlust, überschriebene
Versionen, Medien oder Geheimnisse in Git, Tests, die nur Mocks prüfen.
Jeder Befund mit Datei:Zeile, Auslöser, Folge, Schwere und kleinster Korrektur.
```
