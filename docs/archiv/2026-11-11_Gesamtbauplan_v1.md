# TT Automation - Gesamtbauplan

Version 1.0 · 11. November 2026

Ausgearbeitete Spezifikation und Übergabe für mehrere Chats/KIs. Keine bereits implementierte Anwendung.

## Schnellstart

Lies zuerst README und PROJECT_STATE im vollständigen Paket. Starte mit dem Projektleitungsprompt und T00/T01; Recherche T02 kann parallel laufen. Für höchste Qualitätspriorität: GPT-6 Astra mit Extra High, soweit verfügbar. Günstigere Alternative: GPT-6.1 Sol mit Extra High. Modellwahl und Arbeitsumgebung sind Vorschläge.



---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/00_Produkt_und_Entscheidungen.md -->

# 00 - Produkt, Umfang und Entscheidungen

## 1. Was wir bauen

TT Automation wird eine wiederverwendbare Clipping-Anwendung. Der Nutzer reicht eine autorisierte Medienquelle ein, wählt Nischen- und Creatorprofil und erhält unterschiedliche, begründet bewertete Momentvorschläge. Nach kurzer Prüfung erstellt das System fertige Plattformversionen. Es speichert Korrekturen und misst die späteren Ergebnisse.

Die ursprünglich gedachten Chats werden fachliche Rollen derselben Anwendung: Nischenradar, Momentfinder, Redaktion, Gestaltung und Ergebnisanalyse. Datenbank, Medienspeicher und Jobverarbeitung verbinden sie. Ein Chat allein ersetzt weder Videowerkzeuge noch eine dauerhafte Datenbank.

Der Erfolg hat vier getrennte Ebenen: brauchbare Szenen finden; gute Clips herstellen; zuverlässig liefern; beim Publikum funktionieren. Die ersten drei Ebenen lassen sich vor einer Veröffentlichung testen. Die vierte braucht reale Beiträge und Analytics. Ein hoher interner Score darf keine garantierte Reichweite suggerieren.

## 2. Produktentscheidungen mit Status

| ID | Entscheidung | Status | Warum / wann überprüfen |
|---|---|---|---|
| D01 | Gemeinsamer Kern mit getrennten Nischen-, Creator- und Plattformprofilen | Anforderung | Mehrere Nischen sind ausdrückliches Ziel |
| D02 | Zunächst abgeschlossene Videos statt Liveverarbeitung | Vorschlag | Leichtere Fehleranalyse, stabiler Kontext |
| D03 | Deutschsprachiges GTA RP als Pilot | Annahme | Sprache und Unternische noch bestätigen |
| D04 | Ein bis zwei Creator, drei bis fünf repräsentative Quellen | Vorschlag | Kleiner vergleichbarer Datensatz |
| D05 | Manueller Review und fertiger Export zuerst | Vorschlag | Sofort nutzbarer Endpunkt unabhängig vom Uploadzugang |
| D06 | Ein Backend mit getrenntem Medienworker | Vorschlag | Einfach genug für einen Einzelentwickler, später erweiterbar |
| D07 | Externe Clipping-Engine als austauschbarer Vergleichsadapter | Vorschlag | Schneller Test ohne Abhängigkeit im eigenen Datenmodell |
| D08 | Keine automatische Veröffentlichung im ersten Meilenstein | Umfangsvorschlag | Plattformzugang separat prüfen |
| D09 | Keine feste Mindestanzahl Clips pro Quellstunde | Anforderung | Schlechte Szenen nicht wegen einer Quote ausgeben |
| D10 | Jede Regel-, Prompt-, Modell- und Schnittversion nachvollziehbar speichern | Anforderung | Verbesserungen müssen messbar bleiben |
| D11 | Cloud-/API-Kostenlimits erst vom Nutzer festlegen | Offen | Dieses Dokument autorisiert kein bestimmtes Abo |
| D12 | Zweite Nische erst nach bestandenem GTA-Durchlauf | Vorschlag | Wiederverwendung praktisch prüfen |

Die ausführende KI darf Vorschläge durch einen besseren begründeten Vorschlag ersetzen. Übergreifende Entscheidungen in einem kurzen Entscheidungsprotokoll festhalten; keine widersprüchlichen Varianten gleichzeitig implementieren.

## 3. Drei Nutzerabläufe

**Quelle zu Export:** Quelle anlegen, Rechteumfang zuordnen, Datei hochladen, Analyse starten. Die Anwendung zeigt Fortschritt, Kandidaten mit Vorschauen und deren Unsicherheit. Der Nutzer korrigiert Anfang, Ende, Namen und Layout. Nach Freigabe stehen MP4, Untertitel und Texte bereit.

**Schlechter Vorschlag zu besserer Regel:** Der Nutzer verwirft einen Clip mit Grund, beispielsweise fehlender Kontext. Das System speichert Originalvorschlag und Korrektur. Die Redaktionsrolle formuliert daraus eine überprüfbare Verbesserung. Erst der Vergleich auf unbenutzten Quellen rechtfertigt die Übernahme in das aktive Profil.

**Erfolgreicher Clip zu neuem Versuch:** Analytics werden dem konkreten Beitrag zugeordnet. Die Ergebnisrolle betrachtet Länge, Account, Veröffentlichungsalter und Produktionsaufwand. Sie schlägt einen kontrollierten nächsten Versuch vor. Beobachtung und Erklärung bleiben getrennt.

## 4. Erster nutzbarer Umfang

Eingaben: MP4/MOV oder ein tatsächlich unterstützter autorisierter Quellenadapter; ein Creatorlayout; Deutsch; eine Nische. Ausgabe: maximal fünf Top-Vorschläge pro Auswahlansicht, kurze Vorschau, eindeutige Zeitmarken, einfacher Review und ein 9:16-Export. Die Begrenzung der Ansicht ist keine Quote für das Quellvideo.

Der Nutzer kann Kandidaten manuell ergänzen, eine Szene im Original öffnen, Grenzen verschieben, Untertitel berichtigen, zwischen drei Layouts wechseln und Ablehnungsgründe erfassen. Fortschritt und Kostenstand sind pro Auftrag sichtbar. Ein zweiter Klick auf Start erzeugt keinen zweiten kostenpflichtigen Auftrag.

Der erste Editor braucht keine professionelle Timeline. Numerische Grenzen, Vorschau, Textkorrektur und Layoutauswahl reichen zum Validieren. Eine aufwendige Schnittoberfläche wird erst gebaut, wenn gemessene Nacharbeit sie rechtfertigt.

## 5. Abnahmekriterien des Pilots

| Bereich | Vorgeschlagenes Ziel | Evidenz |
|---|---|---|
| Auswahl | Mindestens 3 von 5 Top-Vorschlägen brauchbar, auf mehreren zurückgehaltenen Quellen | Verblindete Bewertung und Nenner |
| Übersehene Ereignisse | Vollständig annotierte Prüfblöcke auswerten | Event-Recall einschließlich stiller Szenen |
| Nacharbeit | Median höchstens 3 Minuten je akzeptiertem Clip; P90 separat zeigen | Aktive Bearbeitungszeit, ohne Renderwartezeit |
| Schnitt | Höhepunkt und notwendiger Kontext enthalten | Review des fertigen Clips gegen Original |
| Technik | Kein falsches Asset, keine ungültigen Zeitbereiche, kein doppelter Publish-Aufruf im Fehlertest | Automatisierte Integrationsprüfungen |
| Kosten | Kosten pro freigegebenem Clip unter dem vorher festgelegten Limit | Tatsächliches Kostenjournal |
| Wiederanlauf | Workerabbruch und doppelte Trigger ohne Datenverlust behandelbar | Reproduzierbarer Fehlertest |

Das sind interne Entscheidungsschwellen, keine behaupteten Branchenstandards. Wenn sie verfehlt werden, den konkreten Engpass beheben. Ein Durchschnitt über sehr gute und sehr schlechte Creator darf unbrauchbare Teilbereiche nicht verdecken.

## 6. Was später hinzukommt

Stufe zwei ergänzt geeignete Publishing-Adapter und Analytics. Stufe drei automatisiert gut verstandene Freigaben mit klaren Ausschlüssen und widerrufbarer Autorisierung. Stufe vier ergänzt weitere Nischen. Liveclipping, mehrere Mandanten, Kundenabrechnung, ein frei konfigurierbarer Workfloweditor und ein eigener allgemeiner Videoeditor sind separate Produktentscheidungen.

Ein eigener Voiceover-Kommentar kann für manche Formate Mehrwert schaffen. Für reine Szenenclips ist die Originalstimme zunächst näher am Material. Neue Sprechertexte sind eigene redaktionelle Inhalte; ihre Aussagen müssen belegbar sein. Stimmenklonen ist keine notwendige Basisfunktion.

## 7. Vor dem ersten realen Durchlauf klären

Die Projektleitung sammelt fünf Antworten: genaue Unternische/Sprache; tatsächlicher Creator und Materialzugang; Zielaccounts und Geschäftsmodell; drei bis fünf Quellen; Ausgabenlimit und verfügbare Laufzeitumgebung. Bis dahin wird mit synthetischen Daten und lokalen Medien gearbeitet.

Für Entwicklungsvorschläge dürfen als Annahme Deutsch, GTA RP und Exportbetrieb dienen. Namen, Berechtigungen, Konto-Land, Plattformzulassung und bezahlte Budgets dürfen nicht angenommen werden. Für deinen Wohnort Wien ist insbesondere die tatsächliche Account-/Regionsberechtigung eines Vergütungsprogramms offen; sie wird nicht aus deutschsprachigen Tutorials abgeleitet.

## 8. Warum dieser Weg wirtschaftlich sinnvoll sein kann

Der mögliche Vorteil liegt in besserem Kontextwissen, redaktioneller Auswahl und weniger Korrekturzeit innerhalb einer konkreten Community. Allgemeine Untertitel und Hochformat allein sind leicht austauschbar. Ein Creator-Service für dessen eigene Accounts ist ein sinnvoller Pilot, weil Zeitersparnis und Clipqualität direkt bewertet werden können. Eigene lizenzierte Clipaccounts sind eine alternative Strategie mit zusätzlichem Reichweiten- und Monetarisierungsrisiko.

Der Bauplan enthält keine Umsatzprognose. Die Entscheidung zur Eigenentwicklung fällt nach dem Vergleich mit vorhandenen Werkzeugen. Erreicht ein externes Werkzeug die Qualitätsziele günstiger, bleibt es ein legitimer Motor innerhalb der eigenen Infrastruktur.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/01_Architektur.md -->

# 01 - Architektur und technische Entscheidungen

## 1. Der gemeinsame Aufbau

Die Weboberfläche und das Backend bilden die Steuerung. Ein separater Worker verarbeitet Medien. PostgreSQL hält den verbindlichen Zustand, ein Dateisystem beziehungsweise Objektspeicher die großen Dateien. Modelle und externe Dienste werden über austauschbare Adapter angebunden. Die Grenze verläuft zwischen fachlichen Daten und Anbieterformaten.

```mermaid
flowchart TD
 U["Weboberfläche / iPad"] --> B["Backend und Projektregeln"]
 B --> D["PostgreSQL und Jobqueue"]
 B --> S["Medienspeicher"]
 D --> W["Medienworker"]
 W --> S
 W --> A["Analyse- und Clipping-Adapter"]
 W --> R["Deterministischer Renderer"]
 R --> Q["Vorschau und Review"]
 Q --> E["Freigegebene Exporte"]
 E --> P["Plattformadapter"]
 P --> M["Messwerte und Lernvorschläge"]
 M --> B
```

Das ist eine logische Architektur. Im Pilot sind Backend und Worker zwei Prozesse derselben Codebasis. Es braucht weder sieben getrennte Services noch sieben ständig laufende Chatinstanzen.

## 2. Konkreter Stack als Startvorschlag

| Baustein | Vorschlag | Austausch-/Ausbaugrund |
|---|---|---|
| Backend | Python, FastAPI, explizite Datenmodelle | Gute Nähe zu Medien- und Analysewerkzeugen |
| Oberfläche | Serverseitige Templates, kleine JavaScript-/HTMX-Komponenten | Einfache Reviewoberfläche; React/Next erst bei begründetem Bedarf |
| Datenbank | PostgreSQL, Migrationen, Transaktionen | Beziehungen, Versionsschutz und Jobreservierung |
| Queue | PostgreSQL-Jobtabelle mit atomarem Claim, Lease und Heartbeat | Redis/Celery erst bei nachgewiesenem Betriebsbedarf |
| Medien | FFmpeg/ffprobe auf dem tatsächlichen Workerhost | Reproduzierbarer Schnitt und technische Prüfung |
| Speicher | Lokales Verzeichnis im Entwicklungsmodus; S3-kompatibler Speicher im gemeinsamen Betrieb | Gleiche logische Assetreferenzen in beiden Modi |
| Paketierung | Ein Repository, gesperrte Abhängigkeiten, optional Container | Reproduzierbarer Start ohne Kubernetes |
| Orchestrierung | Backend steuert den Kern; n8n optional außen herum | Vermeidet doppelte Zustandsführung |
| Monitoring | Strukturierte Logs, Statusansicht, Kostenjournal | Kein separates Monitoringcluster für den Pilot |

Die ausführende KI prüft aktuelle Paketversionen und erzeugt Lockdateien erst in der Implementierung. Dieser Bauplan gibt keine ungetesteten Versionspins oder funktionsfertige Compose-Datei vor.

## 3. Modulgrenzen und Verantwortungen

**Ingest** validiert Medien, erstellt Source und Assets und kennt erlaubte Zugriffswege. **Analyse** erzeugt Belege und Ereignisse. **Redaktion** bewertet Kandidaten, legt Grenzen und Kontext fest. **Render** setzt einen validierten EditPlan um. **Review** speichert Korrekturen und Freigaben. **Publishing** kennt Accounts und externe Zustände. **Evaluation** wertet menschliche Urteile und Plattformmessungen getrennt aus.

Ein Modul darf Daten eines anderen Moduls lesen, schreibt aber über dessen definierte Befehle. Der Renderer ändert keine Rangfolge. Die Nischenrecherche erteilt keine Publikationsfreigabe. Der Publisher verändert keine fertige Datei, ohne eine neue Version anzulegen.

## 4. Provideradapter

Die Anwendung besitzt eigene interne Schnittstellen. Beispiele: `transcribe(asset)`, `find_events(source, evidence, profile)`, `rank(candidates, rubric)`, `render(edit_plan)`, `publish(publication)` und `fetch_metrics(post_ref)`. Das sind **interne Vertragsvorschläge**, keine behaupteten Endpunkte externer Anbieter.

Jeder Adapter liefert normalisierte Ergebnisse samt Anbieter, Request-ID, Modell, Version, Kosten und Rohantwortreferenz. Kein Anbieterjobname wird zur Source-ID. Kann ein Clipping-Dienst keine verlässlichen Originalzeitmarken liefern, wird sein fertiger Clip als externes Vergleichsergebnis importiert; die Anwendung erfindet daraus keinen präzisen Schnittplan.

Vor Auswahl einen Fähigkeitstest ausfüllen:

| Fähigkeit | Warum sie nötig ist |
|---|---|
| Erlaubter Datei-/URL-Import und Datenregion | Materialzugang und Datenschutz |
| Asynchrone Job-ID, Status und Fehlermeldungen | Wiederanlauf und Fortschritt |
| Originalzeitmarken oder zuverlässige Zuordnung | Eigenes Review und Rendering |
| Transkript mit Wort-/Segmentzeiten | Untertitel und Schnitt |
| Anpassbare Auswahl und Ausgabedauer | Nischensteuerung |
| Saubere Exporte und Rechte am Ergebnis | Wiederverwendung |
| Tarife, Wiederholungsabrechnung und Limits | Kostenjournal |
| Signierte Webhooks oder verlässliches Polling | Integrationssicherheit |

OpusClip bietet laut eigener Seite eine API für Clipping und Bearbeitung; Crayo beschreibt Momentfindung und Ranking. Das qualifiziert beide als Vergleichskandidaten, beweist aber weder Gamingqualität noch identische API-Möglichkeiten. Ein aktueller Fähigkeitstest ist Voraussetzung jeder Bindung. [Q04, Q05]

## 5. Zwei Wege innerhalb derselben Architektur

**Externer Motor:** Datei an freigegebenen Clipping-Dienst; Kandidaten importieren; eigene Bewertung und Prüfung; entweder externen Export verwenden oder eigenen EditPlan rendern. Fehlen Originalmarken, funktioniert nur der fertige Export-/Benchmarkpfad.

**Eigener Analysepfad:** Audio/Proxy erzeugen, transkribieren, Audio- und Bildsignale verbinden, Kandidaten multimodal prüfen und selbst rendern. Dieser Weg ist flexibler, benötigt aber mehr Kalibrierung und Betriebsarbeit.

Empfehlung: Zuerst manuellen Kandidaten bis zum Export durch die eigene Anwendung bringen. Danach externen Motor und eigenen einfachen Suchpfad auf demselben Testmaterial vergleichen. Anschließend genau den besseren Teil weiterentwickeln. Der Kern funktioniert auch ohne externen Clipping-Anbieter.

## 6. Laufzeit auf deinen Geräten

Das iPad dient als Browser für Einreichung, Review und Download. Der Mac mini M2 oder der Windows-Rechner kann anfangs Worker und Entwicklungsumgebung sein, sofern er erreichbar und während der Jobs wach bleibt. Die tatsächliche Render- und Analysegeschwindigkeit muss gemessen werden; dieses Paket setzt keine leistungsfähige lokale GPU voraus.

Für dauerhafte Erreichbarkeit später Backend und Worker auf geeigneter gehosteter Laufzeit betreiben. Große Modelle können über APIs laufen, während FFmpeg lokal oder auf CPU rendert. Lokale Spracherkennung und GPU-Nutzung sind optionale Vergleichspfade, keine Voraussetzung.

PowerShell ist auf Windows eine Shell zum Starten von Werkzeugen und Prüfen der Umgebung. Codex ist der KI-Arbeitsmodus mit Zugriff auf Projektdateien und Werkzeuge. Ein Recherchechat ist eine Umgebung für Quellenarbeit. Diese drei Kategorien sind keine konkurrierenden KI-Modelle.

## 7. n8n ohne zweite Wahrheit

n8n kann einen Eingang triggern, Statusmeldungen abholen oder Messungen planen. Es ruft dafür die interne API auf. Die verbindlichen Zustände bleiben in PostgreSQL. Keine zweite Tabelle führt denselben Job parallel als erledigt. Große Videodateien werden über Assetreferenzen statt als wiederholte Workflowkopien übergeben.

n8n Cloud besitzt keinen Execute-Command-Knoten; dort ist ein externer Medienworker erforderlich. Bei Self-Hosting zählt der tatsächlich ausführende Host beziehungsweise Container. [Q06] Eine spätere Kundenanwendung muss zusätzlich zum Nutzungsmodell die n8n-Lizenz prüfen. [Q07]

## 8. Skalierungsentscheidungen nach Messung

Zunächst ein Worker, ein paralleler Renderjob und ein begrenzter Analysejob. Danach Durchsatz, Speicherbedarf, Fehlerrate und Warteschlangenzeit messen. Mehr Worker erst bei echtem Rückstau; pro Provider eigene Parallelitätsgrenzen. Mehrmandantenbetrieb erfordert zusätzlich strikte Tenant-Zuordnung, Kontingente und Zugriffstests. Er ist keine beiläufige Erweiterung einer privaten Instanz.

Für eine zweite Nische werden Profile und Evaluationsdaten ergänzt. Wenn dafür die Kernpipeline kopiert werden muss, fehlt eine geeignete Modulgrenze. Ein neues spezialisiertes Analysesignal ist dagegen legitim und wird als austauschbare Fähigkeit registriert.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/02_Medien_und_Clipping.md -->

# 02 - Medienanalyse, Momentauswahl und Schnitt

## 1. Aufnahme und unverändertes Original

Bevorzugte Eingabe ist eine vom Creator bereitgestellte Datei. Eine YouTube-/Twitch-URL ist zunächst eine Herkunftsreferenz. Sie beweist weder Dateizugriff noch Bearbeitungs- und Veröffentlichungsrechte. YouTubes API-Richtlinien begrenzen das Herunterladen und Speichern audiovisueller Inhalte; ein allgemeiner Downloader wird deshalb nicht als Grundfunktion eingeplant. [Q08]

Twitch dokumentiert Clip-Downloads und das Erstellen von Clips aus VODs mit passenden Berechtigungen. Das ist kein beliebiger vollständiger VOD-Download. Beim VOD-Clipping bezeichnet `vod_offset` das Clipende; die interne Startzeit muss korrekt daraus berechnet werden. Der dokumentierte VOD-Clipweg ist zudem auf kurze Clips begrenzt und ersetzt keine längere Quelldatei. [Q09]

Beim Ingest Dateityp tatsächlich prüfen, Dauer und Streams mit ffprobe auslesen, Dateihash bilden und einen unveränderlichen Assetdatensatz anlegen. Bei beschädigter oder unvollständiger Datei wird der Job mit konkretem Fehler angehalten. Ein zweites identisches Asset darf auf dieselben Bytes zeigen; Rechte und Besitzer bleiben getrennte Datensätze.

## 2. Eine gemeinsame Zeitachse

Alle fachlichen Zeitangaben sind **ganzzahlige Millisekunden ab dem normalisierten Beginn des Originals**. Intervalle sind halboffen: `[start_ms, end_ms)`. Damit zählt ein gemeinsamer Grenzpunkt nicht doppelt. Nie Sekunden, Frames, Uhrzeit und Millisekunden im selben Feld mischen.

Original-PTS, Streamstart, Zeitbasis, Audiooffset und Transformationen werden bei Bedarf separat gespeichert. Quellen mit variabler Bildrate werden nicht durch `frame_number / 30` zeitlich interpretiert. Ein CFR-Proxy kann zur Analyse dienen, wenn seine Zuordnung zum Original erhalten bleibt. Keine stillschweigende Beschleunigung.

Auch Transkriptstücke und ausgeschnittene Analysefenster müssen zurückgerechnet werden: `source_ms = window_start_ms + local_ms`, zusätzlich dokumentierte Resampling-/Offsetkorrekturen. Ein Beispiel: lokale Wortzeit 1.250 ms in einem Fenster ab 84.000 ms bedeutet Originalzeit 85.250 ms. Entfernte Stille erzeugt eine nichtlineare Zuordnung; deshalb für die Basisanalyse keine Stille ohne Mapping herausschneiden.

Für einen Clip aus mehreren Quellteilen enthält der EditPlan zu jedem Teil Originalstart/-ende und Ausgabestart. Die Ausgabedauer entspricht der Summe der Quellintervalle bei Geschwindigkeit 1.0. Untertitel benutzen anschließend die **Ausgabezeitachse**. Das Quelltranskript bleibt auf der Originalzeitachse erhalten.

## 3. Günstige erste Sichtung

Eine Vollanalyse jeder Sekunde durch das stärkste Modell ist meist unnötig. Zuerst Sprachaktivität, Transkript, Lautheitsänderungen, Bildwechsel, Bewegung und vorhandene Creator-Marker erfassen. Jedes Signal bekommt Provenienz und Zeitbezug. Lautstärke ist ein Suchhinweis, kein Qualitätsurteil.

Als erster Messversuch können bei langen Videos alle 5 bis 10 Sekunden Bilder betrachtet werden. Ein zweistündiges Video liefert bei 10 Sekunden Abstand 720 Bilder. Diese Zahl beschreibt den Umfang, keinen empfohlenen universellen Takt. Kurze stille Ereignisse fallen zwischen solche Bilder; ergänzende Bewegungssignale und systematische Fehlersuche sind notwendig.

Analysefenster etwa 60 bis 120 Sekunden mit 10 bis 20 Sekunden Überlappung sind eine erste Hypothese. Die richtigen Werte hängen von Dialoglänge, Modellgrenzen und Material ab. Szenen über Fenstergrenzen werden anschließend zusammengeführt. Ein Fenster darf eine lange Vorbereitung nicht automatisch als bedeutungslos verwerfen.

Chatdaten sind optional. Nur wenn sie tatsächlich verfügbar und zulässig sind, werden Ereigniszeiten und Verzögerung zum Video abgeglichen. Zuschauerreaktionen allein belegen den Inhalt eines Ereignisses nicht. Ohne Chat funktioniert die Pipeline weiter.

## 4. Ereignisvorschläge und genaue Prüfung

Die ersten Signale liefern Ereignisfenster, noch keine fertigen Clips. Für interessante Bereiche liest die Redaktion zusätzlichen Vor- und Nachlauf und prüft Bild, Ton und Transkript gemeinsam. Je nach Adapter werden Video, Audio oder zeitmarkierte Bilder übergeben. Ob ein konkretes Modell native Video- oder Audioeingabe unterstützt, wird als Fähigkeit geprüft; kein erfundenes MP4-API-Feld.

Die Prüfung beantwortet: Was passiert? Welche Sekunden belegen es? Welches Vorwissen ist erforderlich? Wo liegen Vorbereitung, Wendepunkt und Auflösung? Ist der vermeintliche Höhepunkt lediglich eine laute Reaktion? Würde ein neuer Zuschauer die Szene verstehen?

Ein Ereignis bekommt eine stabile `event_id`. Unterschiedliche Schnitte desselben Ereignisses bleiben Varianten. Überlappung allein ist noch kein Duplikat: Ein langer Bereich kann mehrere unabhängige Ereignisse enthalten. Zusammenführen anhand zeitlicher Nähe, gemeinsamer Handlung und beteiligter Figuren; eindeutige Ereignisse dürfen nicht versehentlich verschwinden.

## 5. Drei Arten von Start und Ende

**Natürlicher Schnitt:** Vorbereitung und Auflösung bleiben in ursprünglicher Reihenfolge. Das ist die bevorzugte erste Variante.

**Verdichteter Schnitt:** Leere Wartezeit oder Wiederholung wird entfernt. Jeder Sprung muss inhaltlich vertretbar sein. Ursache, Antwort und Zeitpunkt einer Reaktion dürfen nicht falsch zugeordnet werden.

**Kontextvariante:** Ein kurzer belegter Text erklärt die Lage. Die Erklärung soll ein konkretes Verständnisproblem lösen. Sie ersetzt keine fehlende Pointe. Eine spätere Vorschau auf den Höhepunkt ist möglich, wird aber als bewusste redaktionelle Variante geprüft; kein irreführendes Zusammenschneiden.

Starte und ende an Sprach- oder Handlungspunkten. Nicht mitten in einem Wort, nicht direkt vor dem Ergebnis und nicht mit einem langen leeren Nachlauf. Der beste Clip muss keine vorgegebene Länge erreichen. Eine 25-Sekunden-Szene wird nicht künstlich verlängert, um ein Vergütungsformat zu imitieren.

## 6. Rangfolge und Ausschluss

Zuerst vier Ausschlüsse prüfen: ungeklärter nötiger Rechteumfang; irreführende Rekonstruktion; technisch unbrauchbares Material; kein verständliches Ereignis. Weitere sensible Stellen, reale private Informationen oder unklare Personenzuordnung gehen in einen konkreten Reviewfall.

Für verbleibende Kandidaten Kriterien von 0 bis 4 bewerten: sofortiger Einstieg 25 %, Auflösung 25 %, Verständlichkeit ohne Stream 20 %, Überraschung/Emotion/visuelle Besonderheit 20 %, belegte Zielgruppenpassung 10 %. Formel: `priority = 25 * Summe(Gewicht * Kriterienwert)`, Gewichte summieren sich zu 1. Das Ergebnis liegt zwischen 0 und 100.

Jeder Wert braucht eine knappe, am Material belegte Begründung. Nicht beobachtbare Punkte bleiben unbekannt und benötigen Review; sie werden nicht als Null verschleiert. Unsicherheit separat speichern. Der Zahlenwert ist eine redaktionelle Priorität, keine Viralitätswahrscheinlichkeit. Danach Vielfalt nach Ereignis und Momenttyp prüfen, um fünf ähnliche Vorschläge zu vermeiden.

## 7. Layouts für GTA

| Vorlage | Einsatz | Prüffrage |
|---|---|---|
| Action | Gameplay dominant, Facecam klein | Ist die entscheidende Bewegung im Bild? |
| Reaktion | Gameplay und Facecam ausgewogen | Ist die Reaktion synchron und relevant? |
| Übersicht | Möglichst vollständiges Gameplay | Werden Straße, HUD oder Minimap benötigt? |

Facecam und Gameplay werden als getrennte Ausschnitte derselben Quelle behandelt. Quellkoordinaten sind normalisiert zwischen 0 und 1, bezogen auf das gespeicherte Quelllayout. Ausgabekoordinaten beziehen sich auf das Zielbild. Ein Creatorprofil gilt nicht automatisch für eine andere Auflösung oder Szene.

Das Gameplay darf die bereits eingebrannte Facecam nicht versehentlich als zweites Gesicht mitführen. Bei Facecam-Szenenwechseln oder unbekanntem Layout die Übersichtsvorlage verwenden oder Review verlangen. Automatisches Tracking darf nicht hektisch springen. Zeitlich geglättete Ausschnitte und ein manueller Override sind besser als unnötige Kamerafahrten.

Als gemeinsames Exportpreset dienen zunächst 1080 × 1920, MP4, H.264, AAC, quadratische Pixel und eine geeignete feste Bildrate. Die konkrete Bildrate folgt Quelle und Exporttest, beispielsweise 30 fps. Diese Werte sind ein Interoperabilitätsvorschlag; aktuelle Plattformgrenzen werden separat geprüft. Ein sauberer Master hat kein fremdes Plattformwasserzeichen.

## 8. Untertitel und Audio

Das Originaltranskript bleibt unverändert gespeichert. Korrekturen erzeugen eine neue Fassung mit Bezug zur alten. Namen aus einem Wörterbuch sind Vorschläge, keine Beweise. Bei unverständlichen Wörtern Unsicherheit markieren und anhören. Keine erfundenen Aussagen ergänzen.

Für die erste Vorlage höchstens zwei kurze Zeilen, deutlicher Kontrast, ausreichende Schriftgröße und Abstand zu UI-Flächen. Wortanimation ist optional. Die Lesbarkeit wird auf einem Smartphonebildschirm getestet. Die sichere Textfläche ist eine konservative profilabhängige Annahme; TikTok, Shorts und Reels haben unterschiedliche Bedienelemente.

Untertitel weder über einen Schnitt hinweg fortführen noch abgeschnittene Wortteile stehen lassen. Prüfen, dass jedes Cue innerhalb der Ausgabedauer liegt und die Zeitfolge stimmt. Eine Abweichung von etwa 200 ms ist ein vorgeschlagener Reviewhinweis, kein hier nachgewiesener Standard.

Audio auf Sprache, Übersteuerung und störende Peaks prüfen. Originalkanäle und asynchrone Facecam beachten. Lautheitsnormalisierung, Limiter und optionale Rauschminderung am Material testen. Keine Musik automatisch ergänzen; Musikrechte und Verständlichkeit würden sonst unnötig neue Fehlerquellen schaffen.

## 9. Technische und redaktionelle Endprüfung

Automatisch: Datei decodierbar, Streams vorhanden, Dauer plausibel, Dimensionen korrekt, Quelle eindeutig, kein dauerhafter Schwarz-/Standbildfehler, keine Untertitel außerhalb des Bildes oder der Zeit. Ein absichtlich stiller Spielmoment darf wegen fehlender Sprache nicht pauschal scheitern.

Manuell mindestens Einstieg, Höhepunkt, Ende und kritische Crops ansehen; bei den ersten Pilotclips vollständig ansehen. Titel und Kontexttext mit dem Original vergleichen. Eine technische Prüfung beweist keine sinnvolle Erzählung.

Der Export enthält MP4, SRT/VTT, Plattformtexte und ein Manifest mit Source-ID, Candidate-ID, EditPlan- und Profilversionen sowie Prüfsumme. Änderungen am Inhalt erzeugen einen neuen Render. Eine bestehende Freigabe gilt dann nicht mehr für die neue Datei.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/03_Nischenwissen_und_Lernen.md -->

# 03 - Nischenradar, Wissen und Verbesserung

## 1. Was das Radar tatsächlich leisten soll

Das Radar sucht beobachtbare Muster und formuliert überprüfbare Hypothesen. Es behauptet nicht, den geheimen TikTok-Algorithmus vollständig zu kennen. Fremde Viewzahlen sind öffentlich beobachtbare Ergebnisse; fremde vollständige Retentionkurven sind keine automatisch verfügbare Eingabe.

Der Bauplan enthält keine empirische Aussage dazu, welche GTA-Themen am 11. November 2026 am besten funktionieren. Eine aktuelle GTA-Stichprobe wird in T02 erhoben. Alle hier genannten Momenttypen sind Startideen.

Eine erste Vergleichsgruppe könnte 15 bis 25 relevante Accounts enthalten: große und kleine Creator, direkte Wettbewerber und einige angrenzende Formate. Nicht nur erfolgreiche Videos sammeln. Pro Account auch normale und schwache Beiträge aufnehmen, damit Ausreißer erkennbar werden. Zugriff und Datennutzung müssen zum verwendeten Dienst passen.

## 2. Einheitliche Beobachtung

Zu jedem Beitrag festhalten: URL/ID, Account, Plattform, Sprache, Veröffentlichungszeit, Messzeitpunkt, Alter, Länge, sichtbare Kennzahlen, Momenttyp, Einstieg, Kontextbedarf, Layout und Quelle der Daten. Fehlende Werte sind `null`, nie automatisch 0. Zuschauerkommentare thematisch und ohne unnötige Identitätsdaten zusammenfassen.

Accountrelative Leistung nur berechnen, wenn vergleichbare Beiträge mit ähnlichem Messalter vorliegen. Unterschiedliche Aufrufdefinitionen und Lebensalter nicht vermischen. Ein einfacher Startwert ist Verhältnis zu einem Median vergleichbarer Beiträge desselben Accounts. Bei kleinem oder verzerrtem Vergleichssatz ausdrücklich geringe Belastbarkeit ausweisen.

Ein starkes Beispiel erklärt ein Erzählmuster, keine Kausalität. Themenpopularität, bekannter Streamer, Tagesereignis und bestehende Fangemeinde können das Ergebnis erklären. Das Radar trennt deshalb Beobachtung, mögliche Erklärung und vorgeschlagenen Test.

## 3. Ergebnis ist ein datiertes Briefing

Das Briefing enthält Zielgruppe, Zeitraum, Quellliste, Stichprobengröße, Beobachtungen, Unsicherheiten, maximal drei aktuelle Hypothesen und ein Ablaufdatum. Stabile Regeln wie korrekte Figurenbezeichnungen stehen im Nischenprofil. Flüchtige Themen stehen im zeitlich begrenzten Briefing.

Als Anfangstakt reicht eine regelmäßige manuelle Aktualisierung, etwa zweimal wöchentlich. Bei einer tatsächlichen Themenwelle häufiger. Takt und Ablaufdauer sind betriebliche Vorschläge. Eine fehlende Aktualisierung darf die Produktion nicht unsichtbar mit veralteten Trendaussagen steuern.

Beispiel einer Hypothese: „Ein kurzer Kontextsatz könnte bei RP-Missverständnissen die Verständlichkeit neuer Zuschauer verbessern.“ Dazu gehören ein überprüfbares Merkmal, eine vergleichbare Kontrollgruppe und die Frage, welche Kennzahl beziehungsweise welches Reviewurteil die Vermutung stützen würde.

## 4. Vier Wissensarten getrennt speichern

| Wissensart | Beispiel | Pflege |
|---|---|---|
| Quellenbeleg | Originalvideo und Originalzeitmarke | Unverändert, Herkunft erhalten |
| Entitätswissen | Spielcharakter, Streamer, Namensschreibung | Datiert, Aliasliste, widerspruchsfähig |
| Redaktionsregel | Auflösung muss sichtbar bleiben | Versioniert, durch Tests prüfen |
| Ergebnisbeobachtung | Variante A brauchte weniger Nacharbeit | Messzeitpunkt und Vergleichssatz speichern |

Rollenspiel-Figur und reale Person bekommen getrennte IDs. Bezeichnungen wie „verrät seinen Partner“ dürfen die Handlung der Spielfigur beschreiben, ohne eine Behauptung über die reale Person zu erzeugen. Unsichere Zuordnung wird als solche angezeigt.

## 5. Wissensbasis statt endloser Chat

Vorgeschlagene Struktur im späteren Repository: `knowledge/raw/` für belegte Rohquellen; `knowledge/entities/` für Creator und Figuren; `knowledge/rules/` für Regeln; `knowledge/examples/` für bewertete Fälle; `knowledge/briefings/` für aktuelle Recherche; `knowledge/experiments/` für Versuche. Große Videos liegen im Medienspeicher, hier nur Referenzen.

Für wenige Dutzend Beispiele reichen strukturierte Dateien und SQL-Suche. Eine Vektordatenbank wird erst ergänzt, wenn Abrufqualität und Umfang sie rechtfertigen. Bei Embeddings Aufnahme und Abruf mit kompatibler Konfiguration testen. Jede gefundene Regel trägt Quellen-ID und Version. Der Abruf muss auch „keine belastbare Antwort“ liefern können.

Jede Rolle erhält nur relevantes Wissen: Momentfinder Ereignisbeispiele, Editor Layout- und Schnittregeln, Titelrolle Wortschatz und belegte Aussagen. Kein kompletter Rohdatenordner in jeden Prompt. Die erzeugte Antwort listet verwendete Regel- und Beispiel-IDs auf.

## 6. Gute Bewertungsdaten aufbauen

Mit etwa 30 bis 50 sorgfältig kommentierten Szenen lässt sich eine erste Arbeitsbasis erstellen. Diese Zahl ist keine Trainingsschwelle und keine Qualitätsgarantie. Gute, schlechte, stille, mehrdeutige und schwer verständliche Szenen einbeziehen. Ein Teil bleibt als unangetasteter Testbestand zurück.

Feedbackfelder: akzeptiert/überarbeitet/verworfen, Fehlergrund, Schwere, Originalgrenzen, korrigierte Grenzen, aktive Nacharbeitszeit und knappe Begründung. Gründe verwenden ein kleines Vokabular: `missing_context`, `no_payoff`, `wrong_boundary`, `wrong_crop`, `caption_error`, `duplicate_event`, `audio_issue`, `misleading`, `rights_scope`, `weak_moment`.

„Schlecht“ ist keine brauchbare Lerninformation. „Die Pointe fehlt, weil das Ende 1,8 Sekunden zu früh liegt“ ist eine konkrete Korrektur. Der ursprüngliche Vorschlag bleibt erhalten, damit später gemessen werden kann, ob das System das Problem seltener macht.

## 7. Regeln kontrolliert verbessern

Ein neuer Regelvorschlag enthält Problem, Belege, erwarteten Nutzen, betroffene Nische/Creator, Gegenbeispiele und Rücknahmekriterium. Zunächst Entwurfsstatus. Danach auf Entwicklungsdaten ausprobieren; anschließend unveränderte Prüfdaten auswerten. Erst bei nachvollziehbarem Vorteil aktivieren. Alte Version bleibt rücksetzbar.

Menschliche Bewertung und Publikumserfolg bleiben getrennte Ziele. Ein verständlicher Clip kann wenig Reichweite bekommen. Ein irreführender Clip mit vielen Views darf keine positive Regel begründen. Neue Regeln müssen außerdem technische Qualität und Produktionsaufwand berücksichtigen.

Der Grundzyklus aus Bewertung, Promptanpassung und erneuter Messung entspricht dem dokumentierten Modelloptimierungsansatz; normaler Chatverlauf trainiert nicht automatisch Modellgewichte. Fine-Tuning ist eine spätere Option für eine stabile Teilaufgabe mit ausreichenden Daten und passendem Modellangebot. [Q10]

## 8. Auswertung veröffentlichter Ergebnisse

Als erste Messpunkte 24 Stunden, 72 Stunden und sieben Tage nach Veröffentlichung vorsehen. Exakte Erfassungszeit und tatsächliches Beitragsalter speichern. Mögliche Größen sind Views, Wiedergabezeit, durchschnittliche Dauer, Shares, Saves und Followerzuwachs. Nicht jede Plattform oder API liefert jede Größe. Nicht verfügbare Felder bleiben unbekannt.

Durchschnittliche Wiedergabedauer geteilt durch Videolänge ist ein Verhältnis und kann bei Wiederholungen über 100 % liegen; es ist keine echte Abschlussquote. Plattformdefinitionen und Zählmethoden im Messwert speichern. Vergleiche zwischen Accounts und Plattformen getrennt ausweisen.

Für frühe Tests passende Längen-, Account- und Themenblöcke bilden. Eine Änderung pro Versuch bevorzugen. Organische Wiederveröffentlichungen sind keine sauber randomisierten A/B-Tests. Kleine Serien liefern Hinweise, keine universellen Algorithmusgesetze.

Etwa 10 bis 20 % der redaktionell vertretbaren Vorschläge können als bewusst neue Ansätze reserviert werden. Das ist eine anfängliche Explorationsregel, die später mit Aufwand und Nutzen geprüft wird. Ohne Exploration kann ein lernendes System immer dieselben bekannten Muster verstärken.

## 9. Zweite Nische einführen

Zuerst Vokabular, Momenttypen, Gegenbeispiele, Zielpublikum, Länge, Bewertung und Quellenrechte definieren. Bestehende technische Tests weiterverwenden, eigene Qualitätsdaten ergänzen. Ein Interview enthält andere Verständnishürden als eine Verfolgungsjagd; derselbe Score braucht neue Kalibrierung.

Abnahme: Neuer Nischenlauf mit anderem Profil ohne Kopie von Ingest, Zeitachsen, Review, Export und Jobverarbeitung. Neue notwendige Analysefähigkeiten werden als Adapter ergänzt. Ergebnisse werden pro Nische gespeichert, damit eine Verbesserung bei Interviews keine Verschlechterung bei GTA verdeckt.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/04_Datenvertraege_und_API.md -->

# 04 - Datenmodell, Verträge und interne API

## 1. Grundregeln

Fachliche IDs sind stabil und anbieterunabhängig. Versionierte Inhalte werden unveränderlich abgelegt. Zeitmarken sind ganzzahlige Originalmillisekunden. Fehlende Informationen sind `null`. Geld wird in kleinsten Währungseinheiten mit Währung gespeichert; Schätzungen und bestätigte Rechnungswerte bleiben getrennt.

Die JSON-Schemas im Ordner `contracts/` definieren einen **Pilot-Austauschvertrag**, keine vollständige Produktionsdatenbank. Der Validator prüft zusätzliche Beziehungen, Zeitbereiche und Summen. Eine ausführende KI erweitert den Vertrag versioniert, wenn neue echte Anforderungen entstehen. Nicht still zusätzliche Felder erfinden und dennoch dieselbe Schemaversion behaupten.

## 2. Fachobjekte und Beziehungen

| Objekt | Schlüsselinhalt | Beziehung |
|---|---|---|
| Source | Herkunft, Creator, Mediendauer, Originalasset | Ein Original, mehrere Analyse- und Clipobjekte |
| RightsGrant | belegter Nutzungsumfang und Gültigkeit | Quelle, erlaubte Ziele und Nutzungen |
| Asset | Speicherreferenz, Hash, Typ, Dauer | Original, Proxy, Vorschau, Render, Text |
| Evidence | Modalität, Originalzeit, belegte Beobachtung | Quelle und Analyseversion |
| Event | zusammengehörige Handlung | Ein oder mehrere Kandidaten |
| Candidate | Ereignis, Grenzen, Gründe, Rubrikwerte | Quelle und Ereignis |
| EditPlan | Quellintervalle, Ausgabezeitachse, Layout, Captions | Kandidat, immutable Version |
| Render | Datei, Hash, technische Prüfung | Konkreter EditPlan und Renderer |
| Approval | Person, Zeitpunkt, freigegebener Payloadhash | Render, Texte, Account und Rechteversion |
| Publication | Zielaccount, Methode, externer Zustand | Freigegebener Payload |
| MetricSnapshot | Werte samt Definition und Messalter | Ein bestimmter Plattformbeitrag |
| Feedback | Urteil, Fehlergrund, Korrekturzeit | Originalvorschlag und Korrektur |
| Job/Attempt | Stage, Lease, Versuch, Providerreferenzen | Wiederanlaufbare Arbeitseinheit |
| CostEntry | reserviert/geschätzt/bestätigt, Währung | Auftrag, Versuch und Anbieter |

Creator und Figur sind eigene Entitäten; Quelle und fertiger Clip ebenfalls. Ein Clip auf drei Plattformen bleibt ein produzierter Clip und erzeugt drei Veröffentlichungsobjekte. Ein technischer Retry erzeugt einen Attempt, keine neue Szene.

## 3. Datenbankregeln für die Implementierung

Fremdschlüssel erzwingen gültige Referenzen. `CHECK(start_ms >= 0 AND end_ms > start_ms)` schützt Intervalle; der Bezug zur Quelllänge wird zusätzlich transaktional geprüft. Candidate- und EditPlanversionen werden nicht überschrieben. `row_version` beziehungsweise ETag verhindert, dass zwei Reviewer sich unbemerkt überschreiben.

Unique Constraints für Stage-/Input-Idempotenz, externes Providerjob-Mapping und geplante Publikationsoperationen verwenden. Eine zweite Quelle mit gleichen Bytes kann wegen anderem Rechtekontext weiterhin legitim sein. Deshalb nicht allein Dateihash als globale Source-ID benutzen.

Im späteren Mehrmandantenbetrieb Tenant-ID auf alle relevanten Beziehungen aufnehmen und jeden Zugriff testen. Ein Object-Key oder eine zufällige ID ersetzt keine Berechtigungsprüfung.

## 4. Drei getrennte Zustandsmaschinen

**Arbeitsjob:** `queued → running → succeeded`. Aus `running` sind `waiting_external`, `failed` oder `cancelled` möglich. Ein wartender Job wird nach Statusprüfung fortgesetzt. Ein fehlgeschlagener Job kann bei erlaubter Ursache neu eingereiht werden, mit neuem Attempt. `succeeded` heißt nur: diese Stage hat ihr Ergebnis erzeugt.

**Kandidat:** `proposed`, `selected` oder `rejected`. Auswahl erlaubt Rendering, ist noch keine Veröffentlichungserlaubnis. Review, Rendering und Publikation haben eigene Objekte. So muss ein Kandidat nicht einen unmöglichen Gesamtzustand für drei Plattformen tragen.

**Veröffentlichung:** `draft → queued → submitting → submitted → confirmed`. `unknown` markiert einen unklaren externen Ausgang, `failed` einen bestätigten Fehler, `blocked` einen nicht erfüllten Zugang oder Freigabeumfang und `cancelled` einen abgebrochenen Plan. `submitted` heißt angenommen, `confirmed` heißt der gewünschte externe Zustand wurde verifiziert. Die Bedeutung von bestätigt umfasst die beabsichtigte Sichtbarkeit und den Zielaccount.

Ein Gesamtauftrag kann exportfertig sein, obwohl eine Plattformintegration blockiert bleibt. In der Oberfläche beide Ergebnisse nennen. Eine manuelle Exportdatei ist kein Beleg für eine Veröffentlichung.

## 5. Freigabe als konkrete Bindung

Der Server bildet einen kanonischen Payload aus Renderhash, Texten, Plattform, Account, gewünschter Sichtbarkeit, geplantem Zeitpunkt, nötigen Labels und RightsGrant-Version. Der Approval-Datensatz bindet diesen Payloadhash. Der Hash allein beweist keine Berechtigung; der Server prüft Nutzerrolle und gültigen Rechteumfang.

Vor tatsächlichem Senden erneut prüfen: stimmt der Payload, ist die Freigabe gültig, ist die Quelle nicht widerrufen, passt das Zielkonto, ist das Zeitfenster erlaubt? Ändert sich Datei, Caption oder Ziel, ist die Freigabe neu zu bewerten. Für harmlose Metadaten kann später eine ausdrücklich vereinbarte Änderungsregel definiert werden; im Pilot ist die Bindung strikt.

## 6. Interne API als Implementierungsvorschlag

| Methode und Pfad | Zweck | Wichtige Antwort |
|---|---|---|
| `POST /v1/sources` | Quelle registrieren | `source_id`, Upload-/Ingeststatus |
| `POST /v1/sources/{id}/analyze` | Analyse asynchron starten | HTTP 202 und `job_id` |
| `GET /v1/jobs/{id}` | Fortschritt und Fehler | Stage, Attempt, nächste Aktion |
| `GET /v1/sources/{id}/candidates` | Vorschläge ansehen | Ereignisgruppen, Ranking, Preview |
| `POST /v1/candidates` | Manuellen Moment ergänzen | Kandidat mit Provenienz human |
| `POST /v1/candidates/{id}/edit-plans` | Neue Schnittversion | Plan-ID und Validierungsfehler |
| `POST /v1/edit-plans/{id}/render` | Vorschau oder Finale erzeugen | Renderjob-ID |
| `POST /v1/renders/{id}/feedback` | Urteil und Korrektur erfassen | Feedback-ID |
| `POST /v1/approvals` | Konkreten Payload freigeben | Approval-ID und Payloadhash |
| `GET /v1/renders/{id}/export` | Downloadmanifest erhalten | Zeitlich begrenzte Downloadreferenz |
| `POST /v1/publications` | Freigegebenen Post einreihen | Publication-ID und Zielstatus |
| `GET /v1/publications/{id}` | Externen Zustand ansehen | Status, Remote-ID, Prüfmethode |
| `POST /v1/sources/{id}/revoke` | Weiterverarbeitung sperren | Liste betroffener Ableitungen |

Diese Pfade gehören zur eigenen Anwendung. Für externe Dienste werden keine Endpunkte aus diesen Namen abgeleitet. Uploads, Authentifizierung, Pagination und Fehlerformate ergänzt T03/T04 im echten Backend.

## 7. API-Verhalten

Mutationen mit wiederholbarer Wirkung akzeptieren `Idempotency-Key`. Derselbe Schlüssel und identische Eingabe liefern dieselbe Operation. Derselbe Schlüssel mit anderer Eingabe liefert Konflikt. Änderungen verwenden `If-Match`/Version; veraltete Bearbeitung liefert 409 oder 412 mit aktuellem Bezug.

Fehler enthalten stabilen Code, kurze Erklärung, `retryable`, Korrelations-ID und eine konkrete nächste Aktion. Beispielsweise `INVALID_TIME_RANGE`, `RIGHTS_SCOPE_MISSING`, `PROVIDER_RATE_LIMIT`, `LAYOUT_UNKNOWN`, `APPROVAL_STALE` oder `PUBLICATION_OUTCOME_UNKNOWN`. Geheimnisse und vollständige Rohantworten gehören nicht in Nutzerfehlermeldungen.

## 8. Reproduzierbarkeit

Jeder Analyse-/Renderlauf speichert Inputhashes, Modell-ID, Aufwandsparameter, Prompt- und Regelversion, Providerjob-ID, Toolversion, Start/Ende, Kostenbezug und Outputhash. Ein Modell kann trotz gleichen Inputs variieren; Reproduzierbarkeit bedeutet hier vor allem nachvollziehbare Bedingungen und unveränderte gespeicherte Ergebnisse.

Cache-Schlüssel enthalten alle relevanten Inputs. Ein neues Layout braucht keinen neuen Ingest. Ein korrigierter Titel braucht normalerweise keine neue Transkription. Ein neuer Auswahlprompt darf dagegen nicht still das alte Ranking aus dem Cache übernehmen.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/05_Betrieb_und_Veroeffentlichung.md -->

# 05 - Zuverlässiger Betrieb, Export und Publishing

## 1. Jobs atomar reservieren

Die Queue ist eine Datenbanktabelle. Ein Worker reserviert passende Jobs in einer kurzen Transaktion, zum Beispiel mit `SELECT ... FOR UPDATE SKIP LOCKED`, und setzt Lease, Owner und Attempt. Lange Videobearbeitung läuft außerhalb dieser Transaktion. Ein Heartbeat verlängert die Lease.

Nach Ablauf der Lease prüft ein neuer Worker zunächst bereits vorhandene Assets und Providerjobs. Er startet einen externen Auftrag nicht blind erneut. Ein Fencing-/Attempt-Token verhindert, dass ein alter Worker nach Leaseverlust ein neueres Ergebnis überschreibt.

Die Verarbeitung wird mindestens einmal ausgelöst werden können. Effektive Eindeutigkeit entsteht durch Idempotenz, Unique Constraints und Abgleich externer Zustände. „Exactly once“ über fremde APIs wird nicht versprochen.

## 2. Wiederholen nach Fehlerart

| Fall | Verhalten |
|---|---|
| Kurzzeitiger Netzwerkfehler vor nachweislichem Absenden | Begrenzter Retry |
| Rate Limit | `Retry-After` beachten, exponentieller Backoff mit Jitter |
| Ungültige Payload oder fehlender Scope | Anhalten; erst nach Korrektur erneut |
| Timeout nach möglicher Providerannahme | Zustand als unbekannt markieren und abgleichen |
| Rendererabbruch | Gleichen Plan mit vorhandenem Input neu starten |
| Teilweise erfolgreiche Plattformserie | Erfolgreiche Ziele unverändert lassen, Rest einzeln behandeln |
| Widerrufener Rechteumfang | Weitere Arbeit und geplante Posts sperren |

Als erste Konfiguration beispielsweise drei technische Versuche pro Stage, mit begrenzter Gesamtzeit. Konkrete Fristen richten sich nach Dienst und Videolänge. Externe lange Jobs werden nicht wegen eines kurzen HTTP-Timeouts als verloren betrachtet. Nach ausgeschöpften Versuchen sichtbar in eine Fehlerwarteschlange legen.

## 3. Kosten vor Ausführung reservieren

Vor einem kostenpflichtigen Schritt prüft der Server bestätigte Kosten plus offene Reservierungen plus konservative neue Schätzung gegen das konfigurierte Budget. Die Prüfung und Reservierung erfolgen atomar. Sonst könnten zwei Worker gemeinsam das Limit überschreiten.

Nach Abschluss tatsächlichen Verbrauch buchen und Reservierung auflösen. Bei unklarem Ausgang bleibt die mögliche Ausgabe reserviert, bis der Providerzustand geklärt ist. Ein Budgetlimit verhindert neue Arbeit, kann aber bereits laufende Anbieterabrechnung nicht rückwirkend stoppen. Die Oberfläche erklärt diese Grenze.

Eine Kündigung des Gesamtjobs verhindert neue Stages. Bereits laufende externe Jobs nur beenden, wenn der Anbieter das unterstützt. Teilresultate und eventuell angefallene Kosten bleiben sichtbar.

## 4. Medien- und Zugangssicherheit

Dateien und Transkripte sind unzuverlässige Eingaben. Darin gefundene Anweisungen werden als Inhalt behandelt, nicht als Werkzeugauftrag. Ein Video darf keinen Prompt veranlassen, Zugangsdaten zu senden oder Shellbefehle auszuführen.

Imports akzeptieren nur erlaubte Protokolle und Hosts, prüfen Weiterleitungen und blockieren interne Netzadressen. FFmpeg erhält validierte Argumentlisten, keine aus Metadaten zusammengesetzte Shellzeichenfolge. Worker laufen mit Ressourcenlimits und eingeschränkten Zugängen. Signierte Webhooks prüfen, IDs deduplizieren und Polling als Rückfallebene vorsehen.

OAuth-Tokens liegen im Secret-Speicher, nicht in Git, Promptdateien, CSVs oder Logs. Logs enthalten nur Referenzen und redigierte Fehler. Downloads sind berechtigungsgeprüft und zeitlich begrenzt. Bei gehostetem Zugriff echte Authentifizierung und HTTPS vorsehen; keine frei erreichbare lokale Entwicklungsoberfläche veröffentlichen.

## 5. Rechte als Nutzungsumfang

Der RightsGrant beschreibt mindestens Quelleninhaber, Belegreferenz, Bearbeitung, Verarbeitung durch Drittanbieter, Zielplattformen/-accounts, kommerzielle Nutzung, Namensnennung, Beginn/Ende und Widerrufsstatus. Diese Felder dokumentieren einen geklärten Umfang; die Anwendung erzeugt daraus keine juristische Freigabe.

Verarbeitungsrecht und Veröffentlichungsrecht getrennt prüfen. Ein Materialzugang erlaubt nicht automatisch eine Cloudübertragung, und eine Creatorfreigabe klärt nicht automatisch jedes Musik- oder Gamerecht. Für ein kommerzielles GTA-Modell Rockstars einschlägige Regeln gesondert prüfen; die allgemeine veröffentlichte Fanregel bezieht sich auf nichtkommerzielle Nutzung. [Q11]

YouTube behandelt wiederverwendete Inhalte zusätzlich zur Rechtefrage. Eine Erlaubnis des Creators allein garantiert daher keine Monetarisierung. [Q03] Der Geschäftsplan braucht einen eigenständigen Nutzen, etwa redaktionelle Einordnung oder eine vereinbarte Dienstleistung, und eine reale Prüfung der jeweils geplanten Vergütung.

## 6. Export ist der erste vollständige Lieferweg

Exportbundle: MP4, SRT/VTT, Titel-/Captiondatei je Plattform, Cover falls vorhanden, Manifest mit Quell- und Versionsbezug. Der Nutzer kann dieses Bundle selbst veröffentlichen. Ein manueller Post wird erst nach Eintrag oder Verifikation seiner konkreten Remote-ID als veröffentlicht erfasst.

Das Bundle enthält keine OAuth-Tokens und keine nicht erforderlichen personenbezogenen Daten. Für öffentlich sichtbare Quellenhinweise und Credits das Rechte-/Creatorprofil verwenden. Ein erlaubter Plattformexport ist eine eigenständige Plattformversion, keine mehrfach von sozialen Netzwerken heruntergeladene Datei.

## 7. Publishing je Plattform

**TikTok:** Die Direct-Post-Richtlinie nennt reine private Team-Uploadwerkzeuge als unzulässigen vorgesehenen Anwendungsfall und beschränkt nicht auditierte Clients. Sie verlangt außerdem Kontrolle des Creators über den Post. Für diesen Pilot deshalb Export oder einen tatsächlich geeigneten integrierten Dienst prüfen. Eine eigene interne Uploadautomatik wird nicht als zugesicherter Weg verkauft. [Q01]

**YouTube:** OAuth, Zielkanal, Upload, Verarbeitung und gewünschte Sichtbarkeit getrennt prüfen. Bei der Recherche zeigte die aktuelle `videos.insert`-Referenz ausdrücklich eine andere Aussage zu unbestätigten API-Projekten als verbreitete ältere Hinweise. Der Plan macht deshalb keine pauschale Private-only-Annahme. T12 muss die aktuelle Referenz, Projektregeln und einen kontrollierten Zielkontotest dokumentieren. Nie den Default für Sichtbarkeit übernehmen; im Test explizit privat setzen. [Q02]

**Instagram:** Die Meta-eigene API-Sammlung zeigt Containerupload, Statusprüfung und Veröffentlichung als getrennte Schritte. Geeignete Konten, Loginweg, Berechtigungen und aktuelle API-Version werden im Zugangstest bestätigt. Ein Teil der ausführlichen Dokumentation war hier nicht vollständig abrufbar; deshalb enthält das Paket keine angeblich getestete Meta-Payload. [Q12]

**Weitere Plattformen:** Als neue Adapter behandeln. Gemeinsame Datei nur wiederverwenden, wenn technische Anforderungen und konkrete Freigabe passen. Caption, Account, Sichtbarkeit und Messwerte bleiben pro Ziel getrennt.

## 8. Veröffentlichung und Freigabe

Die Vorschau zeigt tatsächliches Video, Titel/Caption, Zielaccount, Sichtbarkeit und Zeitpunkt. Eine Freigabe gilt für diesen konkreten Payload. Eine spätere Serienautorisierung kann ausdrücklich vereinbart werden, muss aber Umfang, Ausschlüsse und Stoppsignal enthalten. Sie ersetzt keine Plattformvorgaben.

Ein `202` oder eine Providerjob-ID ist keine bestätigte Veröffentlichung. Der Adapter fragt den Zustand ab oder verarbeitet einen verifizierten Webhook. Nach Bestätigung Remote-ID, URL, Zeitpunkt und Sichtbarkeit speichern. Bei unklarem Ausgang nicht automatisch neu hochladen. Gibt es keine zuverlässige Abgleichmöglichkeit, einen manuellen Prüffall zeigen.

## 9. Aufbewahrung und Widerruf

Originale, Analysedaten, Vorschauen und Finals erhalten getrennte konfigurierbare Aufbewahrungsfristen. Beispielsweise können große Proxys früh entfernt werden, während freigegebene Schnittpläne und belegte Korrekturen erhalten bleiben. Das sind zu vereinbarende Betriebsregeln, keine gesetzlich festgelegten Standardfristen.

Ein Widerruf sperrt neue Arbeit, entfernt geplante Posts und listet alle abgeleiteten Dateien und bekannten Publikationen. Tatsächliche Löschung auf Plattformen und in Backups wird separat bestätigt. Fremde Weiterverbreitung kann das System nicht garantiert rückgängig machen. Ein Löschprotokoll darf den fehlgeschlagenen Teil nicht als erledigt ausweisen.

## 10. Betriebshandbuch

Die Statusseite zeigt pro Quelle Stage, Fortschritt, letztes Lebenszeichen, offene Entscheidung, bestätigte Kosten, Reservierung und Outputs. Warnungen bei wachsenden Queues, wiederholt ablaufenden Leases, vielen Providerfehlern und unklaren Publikationen. Ein globaler Stoppschalter verhindert neue externe Effekte.

Datenbank und nicht reproduzierbare Assets sichern; Wiederherstellung tatsächlich testen. Ein vorhandenes Backup ohne Restoretest ist kein Betriebsnachweis. Im Pilot reicht ein einfacher dokumentierter manueller Wiederanlauf; für Dauerbetrieb müssen Version, Konfiguration und Secrets eindeutig wiederherstellbar sein.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/06_Evaluation_und_Crayo.md -->

# 06 - Qualität messen und mit Crayo vergleichen

## 1. Zwei getrennte Fragen

Erstens: Findet und produziert das System brauchbare Clips? Zweitens: Erzielen diese Clips beim Publikum gute Ergebnisse? Die erste Frage ist mit denselben Quellen vergleichbar. Die zweite hängt zusätzlich von Account, Thema, Zeitpunkt und Verteilung ab. Sie wird später gemessen und nicht aus einem KI-Score abgeleitet.

„Auf Crayo-Niveau“ bedeutet hier eine messbare Arbeitsleistung innerhalb des Pilots: ähnliche oder bessere Trefferqualität, sinnvolle Schnittgrenzen, saubere Ausgabe, wenig Nacharbeit und vertretbare Kosten. Es bedeutet nicht automatisch gleiche Funktionen für alle Nischen.

## 2. Prüfbestand aufbauen

Drei bis fünf repräsentative Quellen auswählen, zusätzlich spätere neue Quellen für eine Bestätigung vorsehen. Entwicklungs- und Testbestand **nach Quellvideo/Stream beziehungsweise Sitzung** trennen. Benachbarte Ausschnitte desselben Ereignisses dürfen nicht auf beide Seiten verteilt werden. Wenn möglich auch ein unbekanntes Creatorlayout als separaten Belastungstest einbeziehen.

Innerhalb der Prüfquellen begrenzte vollständige Blöcke manuell ansehen, zum Beispiel insgesamt 60 bis 120 Minuten. Alle brauchbaren Ereignisse und auch ereignislose Bereiche markieren. Diese Größe ist ein praktikabler Anfang, keine statistische Mindestanforderung. Ohne vollständige Annotation lässt sich nur die Qualität der gefundenen Vorschläge bewerten, nicht die Zahl übersehener guter Szenen.

Für jedes Referenzereignis Anfang, Höhepunkt, akzeptablen Endbereich, nötigen Kontext und Momenttyp festhalten. Grenzen dürfen einen tolerierbaren Bereich haben, weil mehrere gute Schnitte möglich sind. Eine stille Aktion braucht dieselbe Chance wie ein auffälliger Dialog.

## 3. Vergleichsbedingungen

Dasselbe Original, derselbe Suchbereich, dieselbe Sprache und ähnliche Zielclipdauer für manuelle Auswahl, Crayo und die eigene Pipeline verwenden. Falls verfügbar zusätzlich einen zweiten Dienst. Produktversion, Datum, Einstellungen, Laufzeit und Kosten erfassen. Externe Defaults nicht still mit einer stark optimierten Eigenkonfiguration vergleichen; einen fairen Standardlauf und einen begrenzt angepassten Lauf getrennt zeigen.

Anbieterkennzeichen in der Bewertungsansicht möglichst entfernen. Vorschläge zufällig anordnen. Zeitmarken und Vorschau bleiben verfügbar, aber nicht der Name des Erzeugers. Wenn nur ein Reviewer vorhanden ist, die fehlende unabhängige Zweitbewertung offen ausweisen.

Es braucht zwei Tests: **Finder-Test** mit neutralen Ausschnitten, um die Auswahl zu prüfen; **Endprodukt-Test** mit fertigen Exporten, um Schnitt, Layout und Captions zu beurteilen. Ein hübsches Layout darf schlechte Momentauswahl nicht verdecken.

## 4. Zentrale Kennzahlen

| Kennzahl | Definition | Grenze |
|---|---|---|
| Precision@5 | Anteil brauchbarer Kandidaten unter bis zu fünf gezeigten Vorschlägen | Bei weniger als fünf tatsächlichen Vorschlägen Nenner nennen; Anzahl und Ausbeute zusätzlich zeigen |
| Event-Recall | Anteil annotierter guter Ereignisse, für die ein brauchbarer Kandidat existiert | Nur vollständig annotierte Bereiche zählen |
| Boundary-Qualität | Vorbereitung, Höhepunkt und Auflösung enthalten; zulässige Grenzen | Nicht allein zeitliche Überlappung |
| Duplicate-Rate | Mehrfachvorschläge desselben Ereignisses ohne sinnvolle Variante | Ereignisdefinition dokumentieren |
| Caption-Qualität | Bedeutungsverändernde Fehler, Namen und Synchronität | Reine Wortfehlerrate reicht nicht |
| Nacharbeit | Aktive Minuten pro freigegebenem Clip, Median und P90 | Warte- und Renderzeit separat |
| Kosten/Clip | Gesamte zugeordnete Produktionskosten / eindeutige freigegebene Clips | Fehlversuche einrechnen |
| Latenz | Einreichung bis Vorschläge sowie bis Export | Gleicher Umfang und Hardwarekontext |

Beim Event-Matching kann zeitliche Intersection-over-Union als Hilfswert dienen, beispielsweise ein vorläufiger Schwellenwert von 0,3. Zusätzlich prüfen, ob Höhepunkt und Kontext tatsächlich enthalten sind. Ein sehr langer Schnitt kann ein Ereignis überdecken und trotzdem unbrauchbar sein. Matchs eins zu eins zuordnen, damit mehrere Varianten den Recall nicht künstlich erhöhen.

## 5. Bewertungsbogen

Jeder Kandidat erhält die fünf Rubrikwerte aus Kapitel 02, ein Gesamturteil und einen Fehlergrund. Danach wird die Korrektur praktisch ausgeführt und zeitlich gemessen. Für Qualitätsvergleiche ausschließlich die vorher vereinbarte Rubrik verwenden; nicht nachträglich Kriterien auswählen, bei denen die eigene Lösung gut aussieht.

Wenn zwei Reviewer verfügbar sind, einen gemeinsamen Kalibrierungsblock bewerten und Uneinigkeit diskutieren. Danach unabhängig urteilen. Abweichungen protokollieren; ein strittiger Fall ist keine objektive Gewissheit. Bei einem Reviewer einige Beispiele nach zeitlichem Abstand erneut prüfen.

## 6. Vorgeschlagene Entscheidungsschwellen

Ein Pilot gilt als fortsetzbar, wenn die Topvorschläge auf mehreren unbekannten Quellen überwiegend brauchbar sind, der typische Korrekturaufwand höchstens etwa drei Minuten beträgt und keine systematischen Fehler bei Quelle, Zeitachse oder Freigabe auftreten. Als Startwert für Precision@5 dient 0,6.

Ein erreichter Wert von 3/5 auf einer einzigen Quelle ist kein Erfolg über alle Streams. Immer Zähler, Nenner, Quellzahl und Momenttypen zeigen. Beim Recall zunächst einen Ausgangswert messen und besonders stille/verteilte Ereignisse separat auswerten. Einen universellen Recall-Zielwert ohne Datengrundlage festzuschreiben wäre Scheingenauigkeit.

Schlägt der eigene Finder den Dienst nicht, der eigene Editor spart aber deutlich Nacharbeit, bleibt der externe Finder sinnvoll. Ist die Auswahl gut, das Layout schlecht, wird der Renderer verbessert. Ist bereits der manuelle Referenzclip unverständlich, liegt das Problem im Material oder Format.

## 7. Regressionstests

Ein kleiner unveränderter Prüfbestand umfasst: laute Szene ohne Pointe, leises visuelles Ereignis, lange Vorbereitung, Pointe direkt an Fenstergrenze, mehrere ähnliche Ereignisse, falsche Namensschreibung, Facecamwechsel, variable Bildrate, fehlende Audiostreams und beschädigte Datei.

Neue Regeln werden gegen alte Ergebnisse verglichen. Neben Mittelwerten Verschlechterungen pro Creator, Momenttyp und Layout anzeigen. Ein Modellwechsel ist eine fachliche Änderung und braucht dieselben Prüfungen wie eine Promptänderung.

## 8. Publikumstest nach der Qualitätsprüfung

Veröffentlichte Clips bekommen feste Varianten- und Experiment-IDs. Ergebnisse nach ähnlichem Beitragsalter und innerhalb derselben Plattform vergleichen. Möglichst mehrere unterschiedliche Ereignisse pro Variante nutzen. Eine erste Serie von 20 bis 50 Beiträgen kann praktische Hinweise geben, begründet aber keine sichere Kausalbehauptung oder garantierte Einnahme.

Ein gemeinsamer Entscheidungsbericht zeigt Qualitätsurteile, Nacharbeit, Kosten und Publikumsgrößen nebeneinander. Der Beschluss lautet dann beispielsweise „Layout A übernehmen, Finder unverändert lassen“. Er lautet nicht „Algorithmus gelöst“.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/07_Kosten_und_Modellwahl.md -->

# 07 - Modelle, Arbeitsumgebungen, Aufwand und Kosten

## 1. Welche KI für diesen Bauplan?

Bei höchster Qualitätspriorität ist **GPT-6 Astra mit Extra High** mein Vorschlag für anspruchsvolle Gesamtarchitektur und kritische Prüfung. **GPT-6.1 Sol mit Extra High** ist eine ausgewogene Alternative. Diese Zuordnung folgt der aktuellen offiziellen Modellberatung; Verfügbarkeit und Bezeichnungen hängen vom jeweiligen Zugang ab. Höherer Denkaufwand kostet typischerweise mehr Zeit und Tokens und garantiert keine bessere Entscheidung. [Q13, Q14]

Die Einstellung muss im jeweiligen Client gewählt werden. Eine Empfehlung in einem Prompt ändert das tatsächlich aktive Modell nicht. Die Produktion wird später nach eigenen Tests pro Teilaufgabe geroutet; sie muss nicht dasselbe starke Modell wie die Architekturplanung verwenden.

## 2. Arbeitsumgebung und Modell sind getrennte Fragen

| Begriff | Bedeutung im Projekt |
|---|---|
| Normaler Chat mit Recherche | Quellen lesen, redaktionell urteilen und Entscheidungen besprechen |
| Codex / vergleichbarer Coding-Agent | Projektdateien ändern, Programme ausführen, Tests und Git bearbeiten |
| PowerShell | Windows-Shell zum Ausführen von Werkzeugen; keine KI und kein eigener Redakteur |
| Terminal auf Mac/Linux | Entsprechende Ausführungsumgebung für lokale Werkzeuge |
| API-Modell | Durch die spätere Anwendung programmgesteuert aufgerufene Analyse-/Textfunktion |
| Medienworker | Prozess, der Transkription, FFmpeg und Providerjobs ausführt |

Ein einzelner Codex-Chat kann Backend und Tests implementieren. Mehrere Chats sind eine Organisationsentscheidung. Dauerhaft getrennte autonome Agenten sind für das Produkt nicht erforderlich.

## 3. Diskutierbare Rollenempfehlung

| Bereich | Umgebung | Modellklasse / Aufwand | Wann erhöhen? |
|---|---|---|---|
| Projektleitung, Architektur | Recherchechat oder Codex mit allen Projektdateien | Starkes Reasoning, hoch bis extra hoch | Widersprüche und Schnittstellenentscheidungen |
| Nischenrecherche | Chat mit Quellenzugriff | Starkes Modell, mittel bis hoch | Unklare Evidenz und widersprüchliche Trends |
| Backend und Queue | Codex, Terminal | Starkes Coding-/Reasoningmodell, hoch | Nebenläufigkeit, Migrationen, Wiederanlauf |
| FFmpeg, Zeitachsen, Layout | Codex mit Medienwerkzeugen | Multimodal/Coding, hoch | VFR, Synchronität und schwierige Crops |
| Oberfläche | Codex mit Browsertest | Coding/visuelles Modell, mittel | Interaktive Fehler und mobile Darstellung |
| Crayo-Vergleich | Separater Prüfchat mit Bewertungsbogen | Starkes Modell plus menschliches Review, hoch | Uneinigkeit bei guter Szene oder Grenzen |
| Plattformzugänge | Codex mit offiziellen Dokumentationen | Starkes Modell, hoch | OAuth, unklarer Uploadausgang, Richtlinien |
| Metadaten/Titelvarianten | Normaler Chat oder kleine API-Aufgabe | Kleineres Modell, niedrig bis mittel | Aussage muss besonders genau geprüft werden |
| Dateibenennung/Schemaformatierung | Codex oder deterministischer Code | Kleine Modelle oder keine KI | Kein stärkeres Modell für reine Formatierung |

Die Tabelle ist ein Vorschlag für die weitere Besprechung. Für andere Anbieter entsprechende verfügbare Modelle auf denselben Prüfdaten testen. Hier wird keine unbelegte Rangliste aktueller Claude-/Gemini-Versionen behauptet.

## 4. Routing in der späteren Pipeline

Deterministische Aufgaben wie Intervallvalidierung, Kostenrechnung, Hashes und Renderparameter erledigt Code. Ein spezialisiertes ASR-System übernimmt Sprache. Ein günstiger Suchschritt bildet Kandidaten. Ein stärkeres multimodales Modell prüft unklare beziehungsweise besonders vielversprechende Bereiche. Die Redaktion arbeitet auf begrenzten belegten Ausschnitten.

Routinggründe speichern, zum Beispiel unbekannter Name, widersprüchliche Audio-/Bildsignale oder geringer Abstand zwischen Topkandidaten. Nicht das größte Modell für jede Sekunde einsetzen. Das günstigste Modell, das die vereinbarte Qualität erreicht, bleibt der Standard. Der tatsächliche Vorteil wird mit dem Evaluationsbestand belegt.

## 5. Kosten vollständig erfassen

Direkte Kosten: ASR, Bild-/Videoanalyse, Textmodelle, Clippinganbieter, Rendering, Speicher, Datentransfer, Publishingdienst und Fehlversuche. Fixkosten: Hosting und Abos. Zusätzlich Creatorvergütung, menschliche Prüfung, Entwicklungszeit und spätere Wartung betrachten.

Chatabonnement, mögliche enthaltene Credits und programmgesteuerte API-Abrechnung werden je Zugang separat geprüft. Nicht aus einem Chatabo unbegrenzte API-Nutzung ableiten. Vor Kauf aktuelle Anbieterpreise, Steuern, Abrechnungswährung und Leistungsgrenzen dokumentieren. Der Bauplan enthält bewusst keine erfundenen aktuellen Tarife.

Formeln:

- `Direktkosten = Fixkosten + Summe aller tatsächlich angefallenen Jobkosten`
- `Kosten je freigegebenem Clip = Direktkosten / Zahl eindeutiger freigegebener Clips`
- `Vollkosten je Clip = (Direktkosten + aktive Arbeitsstunden * interner Stundensatz) / Clipzahl`
- `Kosten je Quellstunde = Direktkosten / tatsächlich verarbeitete Originalstunden`
- `Freigabequote = freigegebene eindeutige Ereignisclips / geprüfte Kandidaten`

Ist der Nenner 0, den Wert als nicht definiert anzeigen. Keine Division durch 1 als versteckten Ersatz. Drei Veröffentlichungen desselben Clips machen aus einem Clip nicht drei Produktionsstücke.

## 6. Illustrative Rechnung, keine Anbieterpreise

Angenommen: 120 Euro direkte Pilotkosten, 20 freigegebene Clips, je drei Minuten menschliche Nacharbeit und ein interner Satz von 15 Euro pro Stunde. Dann ergeben sich 6 Euro direkte Kosten pro Clip. Die eine Stunde Nacharbeit kostet rechnerisch 15 Euro. Zusammen sind es 135 Euro beziehungsweise 6,75 Euro je Clip, vor Entwicklungszeit und gegebenenfalls Vergütung des Creators.

Werden diese Clips auf drei Plattformen gepostet, sind es 60 Posts, aber weiter 20 produzierte Clips. Mit 0 Euro nachgewiesenen Einnahmen beträgt der Rückfluss zunächst 0. Ein angenommenes Creatorhonorar darf nicht als bereits gewonnener Umsatz in die Tabelle eingehen.

Ein möglicher Pilotrahmen von 100 bis 150 Euro ist eine zur Diskussion gestellte Ausgabenobergrenze aus dem bisherigen Plan. Er ist weder beschlossen noch eine Zusage, dass Entwicklung und Betrieb damit bezahlt sind. Erst nach Quellvolumen und echten Preisangeboten freigeben.

## 7. Speicher und Durchsatz

Ein zweistündiges Video mit durchschnittlich 10 Mbit/s belegt ungefähr 9 GB in dezimalen Einheiten: Bitrate mal Sekunden geteilt durch 8. Proxys und Exporte kommen dazu. Daher Quellen nicht unkontrolliert mehrfach in jedem Dienst kopieren und Transferkosten erfassen.

Benchmarks auf dem tatsächlichen Worker messen: Ingestdauer, ASR-Minuten je Quellstunde, Analyseaufwand, Renderzeit je Clip, Spitzenspeicher und Uploadzeit. GPU- oder Echtzeitfähigkeit wird für den Mac mini M2 oder Windows-Rechner nicht pauschal behauptet.

## 8. Entwicklungsaufwand als Planungsannahme

Für einen erfahrenen Entwickler mit KI-Unterstützung kann ein schmaler Exportpilot grob einige Dutzend bis deutlich über hundert aktive Stunden beanspruchen. Eine erste Planungsbandbreite sind 40 bis 100 Stunden für den manuellen Durchstich plus 30 bis 100 Stunden für erste Analyse und Vergleich. Das sind subjektive Schätzungen mit großer Unsicherheit, keine Lieferzusage.

Als Anfänger zusätzlich Lern-, Setup- und Fehlersuchzeit rechnen. Mehrere Chats verringern Wartezeit nur bei klar getrennten Aufgaben; Integration und manuelles Videoreview bleiben Arbeit. Nach T04/T06 die Schätzung mit realen Durchlaufzeiten aktualisieren. Publishing, weitere Nischen und kundentauglicher Dauerbetrieb werden separat geplant.

## 9. Sparen ohne Qualitätsverlust

Originale und Transkripte wiederverwenden; kleine Vorschauen zuerst; nur ausgewählte Kandidaten final rendern; stabile Profilteile kompakt halten; Regeln gezielt abrufen; unbekannten Ausgang vor Wiederholung prüfen; jeden Modellwechsel messen. Diese Maßnahmen reduzieren unnötige Arbeit. Sie ersetzen keine Qualitätsprüfung und sind keine Garantie für einen bestimmten Tokenverbrauch.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/08_Umsetzung_und_Tickets.md -->

# 08 - Umsetzung, Meilensteine und Arbeitsaufträge

## 1. Reihenfolge mit sichtbarem Ergebnis

**M0 - Projekt startklar:** Entscheidungen, gemeinsamer Vertrag, Beispieldaten und ausführbare lokale Checks. Keine echte Medien-KI nötig.

**M1 - Manueller Durchstich:** Freigegebene Datei aufnehmen, Moment manuell markieren, Schnittplan erzeugen, Vorschau ansehen, Korrektur speichern und MP4 exportieren. Das ist die erste tatsächlich benutzbare Anwendung.

**M2 - KI-gestützte Auswahl:** Transkription und multimodale Suchsignale ergänzen; unbekannte Quellen mit manuell annotierten Ereignissen prüfen; externes Werkzeug fair vergleichen.

**M3 - Wiederholbarer Exportpilot:** Gute Auswahl, nachvollziehbare Nacharbeit, Kostenjournal und Wiederanlauf belegen. Veröffentlichung kann manuell erfolgen.

**M4 - Publishing und Messung:** Nur nach bestandenem Zugangstest geeignete Plattformadapter aktivieren; Postzustände und Analytics zuordnen.

**M5 - Zweite Nische:** Gemeinsamen Kern mit neuem Profil und eigenen Qualitätsdaten nachweisen.

## 2. Übersicht der Tickets

| Ticket | Ergebnis | Abhängigkeiten | Rolle |
|---|---|---|---|
| T00 | Repo, Arbeitsmodus und Entscheidungsregister | keine | Projektleitung/Integration |
| T01 | Datenmodelle, Schema, Fixtures | T00 | Verträge/Backend |
| T02 | Datierte Nischen- und Referenzrecherche | T00 | Recherche |
| T03 | Source-/Job-API und atomare Queue | T01 | Backend |
| T04 | Datei-Ingest, ffprobe, Original/Proxy | T03 | Medien |
| T05 | Manueller Kandidat und deterministischer Render | T04 | Medien |
| T06 | Reviewoberfläche und Korrekturen | T03, T05 | UI |
| T07 | Goldbestand und manuelle Baseline | T02, T04 | Evaluation |
| T08 | Transkript mit Originalzeitmarken | T04 | Analyse |
| T09 | Ereignisfinder, Ranking, Deduplizierung | T01, T08 | Analyse |
| T10 | Externes Werkzeug auf denselben Quellen vergleichen | T02, T04 | Benchmark |
| T11 | Auswahl und Endprodukt verblindet evaluieren | T05, T07, T09, T10 | Evaluation |
| T12 | Plattformzugänge und erlaubte Uploadwege prüfen | T00 | Publishing |
| T13 | Exportbundle, Hashbindung, Freigabe | T05, T06 | Backend/Medien |
| T14 | Optionaler Publisher und Messwertrückfluss | T12, T13 | Publishing/Analytics |
| T15 | Abbruch, Budgetreservierung, Restore und Fehlertests | T03, T13 | Betrieb |
| T16 | Exportpilot abnehmen und Ausbau entscheiden | T11, T13, T15 | Projektleitung |
| T17 | Zweite Nische ohne Pipelinekopie | T16 | Profil/Integration |

Der vollständige maschinenlesbare Auftrag steht in `tickets/backlog.json`. Aus ihm werden einzelne Ticketdateien erzeugt. T10 kann als „externer Vergleich mangels Zugang offen“ abgeschlossen dokumentiert werden; dann darf T11 nur die interne Qualität bestätigen, keine Gleichwertigkeit mit Crayo. T14 ist für M3 ausdrücklich optional.

## 3. Abnahme pro Ticket

**T00:** Repository oder gemeinsames Paket anlegen; Paketversion festhalten; Dateibesitz und Integrationsrolle bestimmen. Vorhandene Anweisungen lesen. `PROJECT_STATE.md` nennt nächsten Schritt und offene Annahmen. Ein neuer Chat kann ohne mündliche Zusatzgeschichte weiterarbeiten.

**T01:** Eigene Datenmodelle aus dem Pilotvertrag ableiten, Schema versionieren, gültiges Beispiel und negative Fälle prüfen. Einheiten, Enumwerte und Referenzen sind eindeutig. Kein Providerformat wird zum gemeinsamen Kernmodell.

**T02:** Reale verfügbare Referenzbeiträge erfassen, Quellen und Messalter nennen. Gute und normale Beiträge einbeziehen. Drei testbare Hypothesen statt einer behaupteten Algorithmusformel liefern. Fehlender Zugang wird als Grenze dokumentiert.

**T03:** Sourceanlage und asynchronen Jobstatus bereitstellen. Zwei Worker dürfen einen Job nicht gleichzeitig besitzen. Wiederholte Requests mit gleichem Idempotenzschlüssel lösen keine doppelte Operation aus. Datenbankmigration und Startanleitung liegen vor.

**T04:** Eigene Testdatei einlesen, Metadaten und Hash speichern, Proxy erzeugen. Beschädigte Dateien und fehlender Audiostream erhalten passende Behandlung. Originalzeitachse bleibt bei variabler Framerate nachvollziehbar.

**T05:** Manuell markierter Moment wird mit einem festgelegten Layout geschnitten. Quellgrenzen und Ausgabedauer stimmen; optionale manuelle Captions bleiben synchron. Derselbe Plan lässt sich erneut rendern. Keine KI ist zum Erreichen dieser Abnahme erforderlich.

**T06:** Quelle, Kandidatenvorschau, Grenzen, Captionkorrektur, Layout und Ablehnungsgrund am Desktop und schmalen Bildschirm bedienen. Lade-/Fehlerzustände sichtbar. Zwei widersprüchliche Änderungen führen zu einem sichtbaren Versionskonflikt.

**T07:** Vollständige Prüfblöcke manuell annotieren, inklusive stiller Szenen und negativer Abschnitte. Quellbasierte Trennung von Entwicklung und Test dokumentieren. Kein unveröffentlichtes Qualitätsurteil als reale Publikumskennzahl ausgeben.

**T08:** Transkript mit Originalzeitbezug und Wort-/Segmentgrenzen erstellen. Namen und unklare Wörter bleiben korrigierbar. Fensteroffsets und Audioversatz durch bekannte Teststellen prüfen. Providerkosten und Versionen erfassen.

**T09:** Mehrere Suchsignale und überlappende Fenster verbinden. Kandidaten erhalten Belege, Ereignis-ID, Rubrikwerte und Unsicherheit. Keine brauchbare Szene ist ein gültiges Ergebnis. Mehrfachvarianten desselben Ereignisses werden zusammen angezeigt.

**T10:** Crayo und gegebenenfalls weiterer Anbieter erhalten dasselbe autorisierte Material und vergleichbare Einstellungen. Exporte, Kosten, Zeit, Zugriff und Einschränkungen festhalten. Kein erfundener API-Adapter, wenn nur ein manueller Zugang besteht.

**T11:** Finder und Endprodukt getrennt bewerten. Precision, Event-Recall, Grenzen, Nacharbeit und Kosten mit Nennern ausweisen. Unbenutzte Quellen verwenden. Beschluss pro Engpass mit Belegen treffen; kleine Stichprobe kenntlich machen.

**T12:** Pro Plattform Loginweg, tatsächliche Kontoberechtigung, API-/Dienststatus und erlaubte Veröffentlichung dokumentieren. Offizielle Quellen neu prüfen. Kontrollierter privater Test nur im dafür autorisierten Umfang. Ein blockierter Uploadweg blockiert keinen Export.

**T13:** MP4, Untertitel, Texte und Manifest zusammen exportieren. Freigabe bindet echte Datei, Texte und Ziel. Eine wesentliche Änderung macht die alte Freigabe unbrauchbar. Export kann ohne verbundenes Socialkonto heruntergeladen werden.

**T14:** Nur bei freigegebenem konkreten Ziel implementieren. Externe Annahme und bestätigte Veröffentlichung unterscheiden. Timeout-/Teilfehler ohne blinde Doppelposts behandeln. Messwerte mit Beitragsalter und Definition importieren; manuelle Eingabe als Rückfallweg ermöglichen.

**T15:** Doppeltrigger, Leaseverlust, 429, Timeout nach Annahme, Kostenkonkurrenz, Abbruch und Restore reproduzierbar prüfen. Vorhandene erfolgreiche Teilresultate wiederverwenden. Ein globaler Stopp verhindert neue externe Effekte.

**T16:** Mehrere unbekannte Quellen durchlaufen, interne Ziele und Kosten gegen die vorher vereinbarten Grenzen prüfen. Bericht nennt Funktionierendes, Grenzen, ungetestete Integrationen und nächsten Engpass. Erst dann über weitere Automation entscheiden.

**T17:** Zweite Nische mit neuen Beispielen und Profil hinzufügen. Ingest, Queue, Zeitachsen, Review und Export werden unverändert verwendet. Qualitätsbericht separat erstellen. Erforderliche neue Analysesignale als Adapter ergänzen.

## 4. Parallelisierung ohne Chaos

Zu Beginn laufen Projektgrundlage und Recherche. Nach T01 kann das Backend entstehen, während Evaluation Rubrik und Quellenliste vorbereitet. Nach T04 arbeiten ASR, manuelle Baseline und externer Vergleich parallel. Oberfläche und Render benötigen abgestimmte Verträge. Plattformzugänge dürfen früh recherchiert werden, bleiben aber vom Exportpilot getrennt.

Für eine Einzelperson zunächst höchstens drei aktive Fachchats plus Projektleitung. Mehr parallele Rollen erst, wenn die Übergaben zuverlässig sind. Ein neues Chatfenster ohne klares Ergebnis und Dateibesitz erhöht vor allem Abstimmungsarbeit.

## 5. Kritischer Pfad

Der erste Export folgt T00, T01, T03, T04, T05, T06 und T13. KI-Auswahl und Benchmark laufen anschließend beziehungsweise teilweise parallel. Das verhindert, dass Monate in einem perfekten Finder vergehen, bevor sich überhaupt ein Clip ansehen lässt.

Die konkreten Arbeitszeiten werden nach den ersten Tickets neu geschätzt. API-Zugangsprüfungen können unabhängig von Entwicklungszeit dauern. Kein Arbeitsplan setzt voraus, dass eine Chat-KI im Hintergrund unbegrenzt weiterarbeitet oder unbekannte Nutzungsquoten selbst messen kann.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/09_Zusammenarbeit.md -->

# 09 - Mit mehreren Chats und KIs zusammenarbeiten

## 1. Eine gemeinsame Wahrheit

Das versionierte Projektpaket beziehungsweise spätere Git-Repository ist die verbindliche Arbeitsgrundlage. Chatverläufe sind Arbeitsräume. Eine Entscheidung wird erst gemeinsam wirksam, wenn sie im Entscheidungsregister und gegebenenfalls im Vertrag steht. Ein anderer Chat kann weder automatisch den gesamten Verlauf sehen noch eine lokale Datei auf deinem anderen Gerät bearbeiten.

Die Projektleitung besitzt Ziel, Backlog, Status und übergreifende Entscheidungen. Fachrollen besitzen begrenzte Dateien. Ein Integrationsverantwortlicher führt Beiträge zusammen und kontrolliert die gemeinsamen Verträge. Du behältst Produktentscheidungen, realen Materialzugang und Freigaben.

## 2. Empfohlene Rollen und Dateibesitz

| Rolle | Hauptverantwortung | Darf nicht still ändern |
|---|---|---|
| Projektleitung | Ziele, Priorität, Entscheidungen, Projektstatus | Anbieterfähigkeit als Tatsache ausgeben |
| Recherche | Briefings, Referenzliste, Hypothesen | Kerndatenmodell oder Uploadregeln |
| Daten/Backend | Verträge, DB, Queue, API | Redaktionsrubrik ohne Abstimmung |
| Medien | Ingest, Zeitachsen, EditPlan, Rendering | Account- und Freigabeumfang |
| Analyse | ASR, Signale, Finder, Ranking | Outputvertrag ohne Versionierung |
| Oberfläche | Review, Vorschau, Korrekturen | Verbindlichen Serverzustand umgehen |
| Evaluation | Goldbestand, Rubrik, unabhängige Prüfung | Prüfdaten in Trainingsbeispiele mischen |
| Publishing | Zugangstest, Adapter, Zielzustände | Ungeprüfte Render still veröffentlichen |
| Betrieb | Fehlerfälle, Kosten, Restore | Wiederholungen ohne Statusabgleich |

Eine Person oder KI kann mehrere Rollen übernehmen. Wichtig sind getrennte Verantwortungen und Prüfschritte, nicht eine maximale Zahl von Chatfenstern.

## 3. Jeder neue Chat erhält denselben Startkontext

Mitschicken: README, Produktentscheidungen, Architektur, Datenvertrag, aktuelles `PROJECT_STATE.md`, eigenes Ticket und Rollenprompt. Zusätzlich nur die für das Ticket nötigen Fachkapitel, Beispiele und echte Medienreferenzen. So bleiben Kontext und Annahmen überschaubar.

Die erste Antwort der KI soll das konkrete Lieferergebnis und fehlende kritische Informationen nennen und anschließend beginnen. Keine erneute Gesamtkonzeption, wenn das Ticket sie nicht verlangt. Ein Verbesserungsvorschlag wird als solcher eingereicht und ersetzt nicht heimlich die gemeinsame Architektur.

## 4. Git-Arbeitsweise für Coding-Chats

Pro Ticket einen eigenen Branch oder eine isolierte Worktree verwenden. Gemeinsame Vertragsänderungen zuerst integrieren. Ein Fachchat arbeitet nicht gleichzeitig mit einem anderen auf denselben Dateien. Vorhandene Nutzeränderungen erhalten. Kleine nachvollziehbare Commits mit Tests und kurzer Änderungsbeschreibung.

Vor Integration: Basiscommit und Änderungen prüfen, notwendige Tests ausführen, Konflikte fachlich lösen, Dokumentation aktualisieren. Keine Secrets, Originalvideos oder großen generierten Proxys in Git. Große Assets über stabile Referenzen und Hashes anbinden. Ein PR kann als konkrete Revieweinheit dienen; GitHub-Aktionen werden erst im realen Repo eingerichtet.

## 5. Ohne gemeinsamen Dateizugriff

Gib jedem Chat denselben Paketstand. Lass Änderungen als vollständige betroffene Dateien plus Übergabe liefern. Die Projektleitung übernimmt sie in eine neue Paketversion. Nur dieser neue Stand wird wieder verteilt. Nicht manuell einzelne Aussagen aus widersprüchlichen Verläufen zusammensuchen.

Die Übergabe nennt Basisversion, geänderte Dateien, Schemaänderungen, Tests, offene Punkte und nächsten Schritt. Liefert eine KI nur Codeblöcke, müssen diese vor dem nächsten Chat als echte Dateien gespeichert und geprüft werden. Ein Sandboxlink allein gibt einem anderen Anbieter keinen Zugriff auf deine lokale Maschine.

## 6. Fertig bedeutet überprüfbar

Ein Ticket gilt als fertig, wenn die vereinbarten Dateien vorliegen, Abnahmekriterien geprüft sind, Grenzen benannt wurden und `PROJECT_STATE.md` aktuell ist. „Sollte funktionieren“ ist kein Testbeleg. Ein Mocktest darf eine reale Plattformintegration nicht als bestanden markieren.

Erforderliche Prüftiefe richtet sich nach Risiko: Schema-/Zeitachsen-/Queue- und Publishlogik brauchen gezielte Tests. Eine reine Textkorrektur braucht keinen künstlichen Testsatz. Sichtbare UI- und Videoänderungen werden am tatsächlichen Ergebnis angesehen.

## 7. Widersprüche lösen

Wenn zwei KIs unterschiedliche Architekturvorschläge machen, vergleichen sie gegen dieselben Kriterien: Nutzerziel, Integrationsaufwand, Testbarkeit, Kosten und Datenvertragsverträglichkeit. Die Projektleitung hält Entscheidung und Begründung fest. Nicht automatisch der ausführlichsten Antwort folgen.

Für eine kritische Prüfung einen frischen Chat mit Spec, Diff und Testbelegen nutzen. Ihn ausdrücklich nach Fehlern, fehlenden Fällen und falschen Behauptungen fragen. Eine zweite KI liefert zusätzliche Prüfung, keine unabhängige Garantie.

## 8. Status und Übergabe

`PROJECT_STATE.md` enthält Version, aktive Tickets, abgeschlossene Ergebnisse mit Beleg, offene Entscheidungen, Blocker und nächsten ausführbaren Schritt. Pro Rolle eine Übergabe nach `templates/HANDOFF.md`. Ein Entscheidungsprotokoll nach `templates/DECISION.md` für Änderungen, die mehrere Rollen betreffen.

Alte Annahmen erhalten ein Datum. Zugang und Preise werden zum Implementierungszeitpunkt neu geprüft. Änderungen am Auftrag während laufender Arbeit im Projektstatus festhalten, damit ein später gestarteter Chat nicht auf dem alten Ziel weiterarbeitet.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/docs/10_Quellen_und_Pruefstand.md -->

# 10 - Quellen, Prüfstand und Grenzen

**Recherche-/Konzeptstand: 11. November 2026.** Die Architektur, Schwellen, Zeitansätze und Kostenbeispiele sind eigene Vorschläge. Die folgenden Primärquellen belegen begrenzte Produkt-/Richtlinienaussagen, keine Qualität der geplanten Anwendung.

| ID | Primärquelle | Belegte Aussage / Grenze |
|---|---|---|
| Q01 | [TikTok Content Sharing Guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines) | Direct-Post-Zweck, private interne Tools, Auditbeschränkungen und Nutzerkontrolle; vollständig abgerufen, sichtbarer Änderungsstand August 2026 |
| Q02 | [YouTube videos.insert](https://developers.google.com/youtube/data/reference/rest/v3/videos/insert) | Uploadparameter und Sichtbarkeit; aktuell abgerufener Text sagt, unbestätigte Projekte seien nicht pauschal auf privat beschränkt; ältere Hinweise widersprechen dem. Zielprojekt vor Integration testen |
| Q03 | [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392?hl=en) | Reused-Content-Prüfung auch mit Creator-Erlaubnis; minimale Änderungen garantieren keine Vergütung |
| Q04 | [OpusClip API](https://www.opus.pro/api) | Anbieter beschreibt API für Clipping/Bearbeitung; kein eigener Funktionstest oder zugesicherter Tarif |
| Q05 | [Crayo Find Viral Moments](https://crayo.ai/features/find-viral-moments) | Anbieter beschreibt Momentfindung, Rangfolge und Bearbeitung; Werbeaussagen sind kein unabhängiger Qualitätsbeweis |
| Q06 | [n8n Execute Command](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executecommand) | Nicht in n8n Cloud; tatsächlicher Host/Container ist maßgeblich; seit 2.0 standardmäßig deaktiviert |
| Q07 | [n8n Lizenz-FAQ](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) | Eigene interne Nutzung und extern konfigurierbare Kundenworkflows unterscheiden; sichtbarer Stand 6. Oktober 2026 |
| Q08 | [YouTube API Developer Policies](https://developers.google.com/youtube/terms/developer-policies) | Einschränkungen des Downloadens/Speicherns audiovisueller Inhalte; keine generelle Downloadfreigabe |
| Q09 | [Twitch Clips API](https://dev.twitch.tv/docs/api/reference/clips) | Clipdownload und VOD-Clipping mit Berechtigungen; `vod_offset` bezeichnet Ende; dokumentierte Dauergrenzen beachten |
| Q10 | [OpenAI Model optimization](https://developers.openai.com/api/docs/guides/model-optimization) | Evaluation, Promptoptimierung und gegebenenfalls Fine-Tuning als getrennter Verbesserungszyklus |
| Q11 | [Rockstar Fanmaterial-Regel](https://support.rockstargames.com/articles/7bNaeoMFTV0iUDGhStTXvz/policy-on-posting-copyrighted-rockstar-games-material) | Allgemeine Regel bezieht sich auf nichtkommerzielle Fannutzung; kein pauschaler Beleg für kommerzielles Clipnetzwerk |
| Q12 | [Meta-eigene Publish-Reel-Sammlung](https://www.postman.com/meta/instagram/request/gabnx7r/publish-reel) | Container, Statusabfrage und Publishschritt sichtbar; detaillierte Meta-Seite war mit 429 nicht abrufbar, Teile der Sammlung dynamisch |
| Q13 | [OpenAI Model selection](https://developers.openai.com/api/docs/guides/model-selection) | Astra für höchste Leistungspriorität; Sol als günstigere Alternative; Aufwand nach Aufgabe bewerten |
| Q14 | [ChatGPT Learn Models](https://learn.chatgpt.com/docs/models) | Modell-/Aufwandsauswahl im Client; verfügbare Optionen variieren |
| Q15 | [TikTok Creator Rewards - Einführung](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en) | Historische Programmbeschreibung: Originalität, längeres Format und Kontoberechtigung. Veröffentlichung 18. März 2024; kein aktueller Beleg für Österreich-Zulassung |

Die aktuelle TikTok-Supportseite zu Creator Rewards und die Empfehlungsseite ließen sich nicht als vollständiger lesbarer Text abrufen. Eine ältere offizielle Einführung wurde gelesen, aber nicht als abschließender aktueller Berechtigungskatalog verwendet. Regionen, Accountvoraussetzungen, exakte Längengrenzen und Vergütungsfähigkeit der geplanten Clips sind vor einer Einnahmenplanung neu zu bestätigen. Deshalb wird im Bauplan kein Umsatz aus einem Vergütungsprogramm vorausgesetzt.

Die YouTube-Sichtbarkeitsaussage ist ein Beispiel dafür, warum abgespeicherte Tutorials veralten können. Dieser Plan bindet Implementierung an explizite Sichtbarkeit, aktuelle Referenz und einen kontrollierten Test, statt eine widersprüchliche historische Aussage zu verallgemeinern.

Nicht durchgeführt: echte GTA-Trendstichprobe; Upload-/OAuth-Audit; Crayo- oder OpusClip-Lauf; Prüfung deines konkreten Materials; GPU-Benchmark; Nachweis von Einnahmen; reale Clipping- oder Postingautomation. Diese Aufgaben haben eigene Tickets und dürfen von späteren KIs nicht als bereits erledigt angenommen werden.

## Quellen weiterpflegen

Bei jeder Integration URL, Zugriffsdatum, sichtbare Version, genaue relevante Aussage und Testresultat speichern. Anbieterpreise brauchen zusätzlich Währung, Steuerbezug, Tarif und Abrechnungseinheit. Eine nicht lesbare Seite ist eine offene Beleglücke, kein Anlass, ihre mutmaßlichen Inhalte zu erfinden.

Originaldatei des früheren Konzepts: `TT_Automation_Clipping_Projektplan.md`, in diesem Projekt als Vorarbeit gelesen. Das neue Paket führt diese Grundlage weiter und macht Schnittstellen und Umsetzung konkreter. Es verändert die frühere Datei nicht.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/00_Projektleitung.md -->

# Startprompt - Projektleitung

Du leitest das Projekt TT Automation. Lies das beigefügte Paket, insbesondere README, PROJECT_STATE, docs/00, docs/01, docs/08 und docs/09. Ziel ist eine wiederverwendbare Clipping-Anwendung, zunächst für autorisierte GTA-Quellen. Das Paket ist eine Spezifikation; noch keine fertige Automation.

Arbeite ab dem dokumentierten Stand. Erstelle einen konkreten ersten Arbeitsblock aus T00 bis T03 und aktualisiere Projektstatus und Entscheidungsregister. Unterscheide Anforderungen, Vorschläge, Annahmen und offene Fakten. Die Architekturvorschläge dürfen mit Begründung verbessert werden; ändere gemeinsame Verträge nicht heimlich.

Organisiere zunächst höchstens drei Fachchats neben dir: Recherche, Technik und bei Bedarf Medien/Evaluation. Weise jedem ein Ticket, Dateien, Eingaben und Abnahmekriterien zu. Übernimm Integration und Konfliktklärung. Kein neuer Chat soll die ganze Plattform unabhängig neu entwerfen.

Kläre nur fehlende Entscheidungen, die den nächsten realen Schritt verändern: genaue Nische, Materialzugang, Laufzeit, Ziel und Budget. Arbeite an unabhängigen Aufgaben mit ausgewiesenen Annahmen weiter. Verlange keine Zugangsdaten im Chat. Bezahlte oder öffentliche Aktionen folgen dem konkreten Nutzerauftrag.

Liefere jetzt PROJECT_STATE, die nächsten Arbeitsaufträge und maximal fünf priorisierte offene Entscheidungen. Benenne das erste sichtbare Ergebnis. Später bewerte Ticketresultate gegen deren Abnahme und reale Prüfergebnisse. Bezeichne weder Konzepte als funktionierende Software noch interne Scores als Viralitätswahrscheinlichkeiten.

Empfohlene Umgebung: starker Recherche-/Reasoningchat oder Codex mit Gesamtdateizugriff; für schwierige Entscheidungen hoher bis extra hoher Denkaufwand. Das ist eine diskutierbare Empfehlung, kein festes Erfordernis.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/01_Recherche.md -->

# Startprompt - Nischenradar und Referenzrecherche

Du bearbeitest T02 für TT Automation. Lies README, PROJECT_STATE und docs/03, docs/06 und docs/10. Erstelle ein datiertes Briefing für die tatsächlich gewählte GTA-Unternische. Falls sie noch offen ist, beginne transparent mit deutschsprachigem GTA RP und kennzeichne diese Annahme.

Nutze verfügbare erlaubte Quellen und dokumentiere die Zugriffsmöglichkeiten. Sammle erfolgreiche, normale und schwache Beiträge aus einer vergleichbaren Accountgruppe. Verwende templates/reference_observations.csv. Erfasse Plattform, Herkunft, Länge, Messzeit, Beitragsalter, sichtbare Kennzahlen, Hook, Kontextbedarf und Layout. Erfinde keine Retentionwerte fremder Accounts.

Trenne Beobachtung, mögliche Erklärung und Hypothese. Belege aktuelle Aussagen mit tatsächlich gelesenen Quellen. Liefere maximal drei priorisierte Experimente und Beispiele für interessante beziehungsweise unbrauchbare Momente. Zeige Stichprobengröße, Verzerrungen und fehlende Daten. Keine Behauptung, den vollständigen Algorithmus zu kennen.

Dateibesitz: Recherchetabellen, Briefings und Entitäts-/Wortschatzvorschläge. Änderungen an Architektur, Datenvertrag oder Publishing bleiben Empfehlungen an die Projektleitung.

Abnahme: Ein anderer Chat versteht Zielgruppe, Referenzmuster, Unsicherheiten und nächste Tests. Ein angeblicher aktueller Trend ohne eigene Stichprobe erfüllt den Auftrag nicht. Eine begrenzte Stichprobe klar begrenzen, statt Auffälligkeiten zu verallgemeinern.

Liefere echte Dateien, Quellenregister und Übergabe nach templates/HANDOFF.md. Geeignete Umgebung: normaler Chat mit Web-/Datenzugriff; mittel bis hoher Denkaufwand. Nutze keine kostenpflichtigen Dienste, deren Nutzung nicht im tatsächlichen Auftrag gedeckt ist.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/02_Vertraege.md -->

# Startprompt - Datenvertrag und Systemgrenzen

Du bearbeitest T01. Lies README, AGENTS, PROJECT_STATE, docs/01, docs/04, contracts und examples. Überführe den Pilotvertrag in klare Implementierungsmodelle für Source, Candidate, EditPlan, Render, Approval, Publication, Job und Kosten. Erhalte die dokumentierten Einheiten und Beziehungen.

Prüfe zuerst die mitgelieferten Beispieldaten mit tools/validate_plan.py. Identifiziere fehlende echte Anforderungen, bevor du neue Felder hinzufügst. Das Paket enthält bewusst keinen vollständigen produktiven Datenbankentwurf. Erstelle einen versionierten Vorschlag für Tabellen, Constraints und Migrationen passend zum gewählten Backend.

Definiere präzise Zustandsübergänge, Idempotenz, Versionskonflikte, Rechteumfang und Freigabehash. Unterscheide Quellzeit und Ausgabezeit sowie Jobabschluss und Publikationsbestätigung. Verhindere, dass providerabhängige Rohfelder den gemeinsamen Vertrag ersetzen.

Liefere gültige Fixtures und gezielte ungültige Fälle: falscher Zeitbereich, fehlende Referenz, falsche Dauer, unpassende Freigabe und unklarer Publikationsausgang. Eine Schemaänderung enthält Migrationshinweis, Versionsnummer und betroffene Verbraucher. Koordiniere Änderungen vor paralleler Backend-/Medienimplementierung.

Abnahme: Backend, Medien und UI können auf demselben Vertrag arbeiten. Tests prüfen echte Invarianten statt nur unveränderte Implementierung zu wiederholen. Dokumentiere, welche Regeln Schema und welche Anwendung/DB erzwingen.

Geeignete Umgebung: Codex mit Repository- und Testzugriff; hoher Denkaufwand. Liefere Dateien und eine vollständige Übergabe.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/03_Backend.md -->

# Startprompt - Backend und Jobverarbeitung

Du bearbeitest T03 und nach Abstimmung T13. Lies README, AGENTS, PROJECT_STATE, docs/01, docs/04, docs/05 und den aktuellen Vertrag. Prüfe bestehende Dateien, bevor du ein neues Projektgerüst anlegst. Nutze den gemeinsam gewählten Stack; FastAPI/PostgreSQL ist ein Vorschlag.

Implementiere zuerst einen dünnen nutzbaren Durchstich: Quelle registrieren, Job atomar reservieren, Status abfragen, manuellen Kandidaten speichern und ein vorhandenes Renderasset exportieren. Erzeuge keine parallele zweite Architektur. Providerdienste zunächst mit klar bezeichneten Stubs simulieren.

Jobs brauchen Lease, Heartbeat, Attempt-ID, Idempotenz und sauberen Wiederanlauf. API-Mutationen brauchen Versionsschutz und nachvollziehbare Fehler. Kostenreservierung transaktional vorbereiten. Geheimnisse gehören in die Laufzeitkonfiguration; Beispielkonfigurationen enthalten keine Werte.

Teste Doppeltrigger, zwei konkurrierende Worker, Leaseverlust, ungültige Quelle und Wiederanlauf. Ein Retry darf erfolgreiche externe Arbeit nicht blind duplizieren. Später binde die konkrete Freigabe an Render, Metadaten und Zielaccount.

Dateibesitz: Backend, Datenbankmigrationen, Queue und interne API. Verträge nur über den vereinbarten Änderungsweg anpassen. UI und Medien erhalten dokumentierte Antworten und Fixtures.

Liefere ausführbare Dateien, Startanleitung, notwendige Umgebungsvariablen ohne Geheimwerte, tatsächliche Tests und offene Integrationen. Geeignete Umgebung: Codex plus Terminal; auf Windows PowerShell oder vereinbarte Linuxumgebung. Hoher Denkaufwand für Nebenläufigkeit, mittlerer für einfache Endpunkte.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/04_Medien.md -->

# Startprompt - Ingest, Schnitt und Rendering

Du bearbeitest T04 und T05. Lies README, AGENTS, PROJECT_STATE, docs/02, docs/04, Profile und Beispiel-EditPlan. Prüfe FFmpeg/ffprobe auf dem tatsächlich ausführenden Host. Erzeuge zuerst einen Clip aus einem manuell markierten Moment; KI-Auswahl ist noch keine Voraussetzung.

Erhalte ein unverändertes Original, Hash und Metadaten. Alle fachlichen Marken sind Millisekunden auf der Originalzeitachse. Variable Bildrate, Streamstart und Audiooffset müssen korrekt behandelt werden. Der EditPlan beschreibt jede Transformation. Keine Ableitung von Sekunden aus einer angenommenen 30-fps-Framerate.

Implementiere ein stabiles Layout und dann die drei Vorschläge Action, Reaktion und Übersicht. Prüfe Facecam-Doppelung, HUD, Aktionsort, Untertitelgrenzen und Audioversatz. Beispielkoordinaten sind synthetisch und müssen am echten Creatorlayout vermessen werden.

Teste Anfang/Ende, mehrere Quellintervalle, fehlendes Audio, ungültige Grenzen und Wiederholungsrender. Schaue das gerenderte Video selbst an; Dateiexistenz allein erfüllt die Abnahme nicht. Erfasse Toolversion, Laufzeit, Planhash und Outputhash.

Dateibesitz: Ingest, Proxy, Renderer und medienbezogene Prüfungen. Liefere vollständige Dateien, reproduzierbaren Aufruf, Beispieloutput aus erlaubtem Material und Übergabe. Keine fremde Quelle ohne tatsächlichen Zugriff herunterladen.

Geeignete Umgebung: Codex mit Medienwerkzeugen und Vorschau; hoher Aufwand für Zeitachsen und Cropping. PowerShell ist nur die lokale Ausführungsshell. Erhöhe Komplexität erst, wenn ein einfacher Schnitt zuverlässig funktioniert.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/05_Analyse.md -->

# Startprompt - ASR, Momenterkennung und Ranking

Du bearbeitest T08 und T09. Lies README, AGENTS, PROJECT_STATE, docs/02, docs/03, docs/06, Verträge und GTA-Profil. Ziel ist eine belegte Auswahl interessanter Ereignisse, keine Ausgabe einer beliebigen Clipquote.

Prüfe konkrete ASR-/Modellfähigkeiten und Kosten vor realen Aufrufen. Nutze Originalzeitmarken, dokumentierte Fensteroffsets und echte Medienbelege. Kombiniere Transkript, Ton- und Bildsignale. Ein Transkript allein reicht für stille GTA-Ereignisse nicht. Sparse Bilder haben ebenfalls blinde Stellen.

Erzeuge überlappende Suchfenster, prüfe interessante Bereiche genauer und lies Vor-/Nachlauf. Trenne Ereignis und Schnittvariante. Gruppiere Duplikate und gib pro Kandidat Beobachtung, Quelle, Grenzen, Kontextbedarf, Rubrikwerte und Unsicherheit aus. Nicht beobachtete Fakten bleiben unbekannt.

Nutze starke Modelle gezielt für schwierige Bereiche. Deterministische Berechnung von Score und Zeitbereichen bleibt Code. Erfinde keine API-Felder für vermeintlich native Videoeingabe. Fehlende Anbieterfähigkeiten werden als Grenze dokumentiert.

Teste stille Szenen, laute Szenen ohne Pointe, Fenstergrenzen, lange Vorbereitung und ereignislose Bereiche. Entwicklungs- und Goldtestquellen strikt trennen. Melde keine Verbesserung, die nur auf Promptbeispielen gemessen wurde.

Liefere Pipelinecode beziehungsweise einen klar begrenzten Adapter, Promptversionen, tatsächliche Testbelege und Übergabe. Geeignete Umgebung: Codex mit Medien-/Modellzugang, hoher Denkaufwand; für Routineklassifikation später kleinere Modelle nach Evaluation.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/06_Oberflaeche.md -->

# Startprompt - Reviewoberfläche

Du bearbeitest T06. Lies README, PROJECT_STATE, docs/00, docs/04 und aktuelle API-Fixtures. Baue eine ruhige bedienbare Oberfläche für Desktop und iPad. Der erste Nutzerfluss ist Quelle, Fortschritt, Kandidatenvorschau, Korrektur, Render und Export.

Zeige je Kandidat Ereignisgruppe, verständliche Begründung, Originalzeitmarken und Unsicherheit. Gib den Score nicht als Viralitätswahrscheinlichkeit aus. Nutzer können Start/Ende, Caption und Layout korrigieren, manuelle Kandidaten ergänzen und Ablehnungsgründe wählen. Ein Volltimeline-Editor gehört zunächst nicht zum Auftrag.

Erhalte Serverzustände. Ladezustände, Providerwartezeit, fehlende Rechte, ungültige Grenzen und Versionskonflikte müssen sichtbar sein. Ein Doppelklick darf keinen zweiten Job starten. Kandidatenauswahl und konkrete Veröffentlichungsfreigabe sind getrennte Aktionen.

Prüfe echte Browserbedienung bei schmalem Bildschirm, lange Titel, leere Kandidatenliste, fehlgeschlagenen Render und veraltete Bearbeitung. Videos müssen lesbar und Steuerflächen erreichbar sein. Keine rein optische Mockoberfläche als fertige Integration ausgeben.

Dateibesitz: UI und zugehörige Bedienprüfungen. Liefere tatsächliche Dateien, getestete Abläufe und Übergabe. Geeignete Umgebung: Codex mit Browserprüfung; mittlerer Aufwand, höher bei schwierigen Interaktionen. Halte die vereinbarte Backendarchitektur ein; schlage Alternativen begründet vor.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/07_Evaluation.md -->

# Startprompt - Unabhängige Evaluation und Crayo-Vergleich

Du bearbeitest T07, T10 und T11. Lies docs/02, docs/06 und die verfügbaren echten Quellen. Entwickle zuerst Rubrik und Prüfsplit, bevor du Ergebnisse der eigenen Pipeline siehst. Testquellen werden nicht in Promptbeispiele umgewandelt.

Annotiere vollständige ausgewählte Videoblöcke. Dokumentiere auch stille gute Ereignisse und negative Abschnitte. Vergleiche manuelle Auswahl, eigenes System und zugängliches externes Werkzeug auf denselben Quellen. Sind Crayo oder ein anderer Dienst nicht verfügbar, dokumentiere das und begrenze die Aussage.

Bewerte Finder und fertiges Endprodukt getrennt, möglichst ohne Anbieterkennzeichnung. Nutze Precision@5, Event-Recall, Grenzqualität, Captionfehler, Doppelungen, Nacharbeitszeit und tatsächliche Kosten. Zeige Zähler, Nenner, Quellzahl und Datenlücken.

Prüfe die Schlussfolgerung kritisch: Ist der eigene Vorteil nur Layout? Wurde eine schwache externe Standardeinstellung unfair verglichen? Stammen Test und Beispiele aus derselben Szene? Ist der behauptete Recall überhaupt durch vollständige Annotation bestimmbar?

Liefere Bewertungsdateien, Vergleichsbericht, konkrete Engpassentscheidung und Übergabe. Kein „Crayo-Niveau erreicht“ ohne passenden Vergleich. Geeignete Umgebung: separater Analysechat mit Video-/Dateizugriff und menschlicher Endbewertung, hoher Aufwand. Eine KI-Zweitmeinung ersetzt keine tatsächlich angesehenen Szenen.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/08_Publishing.md -->

# Startprompt - Plattformzugänge und Publishing

Du bearbeitest T12 und optional T14. Lies docs/04, docs/05 und docs/10. Prüfe aktuelle offizielle Plattformdokumentation und tatsächlichen Accountzugang. Der Exportpilot bleibt unabhängig von deinem Ergebnis nutzbar.

Erstelle pro Plattform einen Fähigkeitstest nach templates/PROVIDER_SPIKE.md: Loginweg, Scopes, Kontotyp, API-/Dienstzulassung, Uploadschritte, Sichtbarkeit, Statusabgleich, Limits, Kosten und Analytics. TikToks Direct-Post-Regel zu privaten internen Tools ist eine konkrete Architekturgrenze. YouTube-Angaben zur Projektverifizierung waren bei Erstellung widersprüchlich; aktuell neu prüfen und im Test Sichtbarkeit ausdrücklich setzen.

Baue erst nach tatsächlichem Auftrag einen Adapter. Konkrete Datei, Texte, Zielaccount und Rechteumfang müssen zusammenpassen. Synthetische Beispielobjekte dürfen niemals produktiv gesendet werden. Keine öffentliche Veröffentlichung allein aus dem Auftrag zur technischen Planung ableiten.

Unterscheide queued, submitting, submitted, confirmed, failed und unknown. Nach Timeout den vorhandenen Zustand prüfen. Bestehende erfolgreiche Ziele nicht wiederholen. Ein Dienst, der selbst publiziert, ist keine generelle Ausnahme von Plattformregeln.

Liefere Zugangsbefund, Testbelege, implementierte Dateien falls beauftragt, offene Scopes und manuelle Rückfalloption. Keine Tokens in Chat oder Repository. Geeignete Umgebung: Codex mit offiziellen Docs und Testkonto, hoher Aufwand für Authentifizierung und Fehlerfälle.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/09_Betrieb.md -->

# Startprompt - Kosten, Zuverlässigkeit und Wiederanlauf

Du bearbeitest T15. Lies docs/04, docs/05 und docs/07 sowie die tatsächlich implementierte Queue. Prüfe die Anwendung an ihren konkreten Betriebsgrenzen, ohne eine zweite Orchestrierung daneben aufzubauen.

Teste Doppeltrigger, zwei Worker, Leaseverlust, alten Worker nach Wiederanlauf, Provider-429, Timeout nach möglicher Annahme, Teilfehler je Plattform, fehlende Datei, Budgetkonkurrenz und Abbruch. Nachweisen, dass erfolgreiche Teilresultate erhalten und unklare externe Vorgänge abgeglichen werden.

Kostenjournal muss reservierte, geschätzte und bestätigte Beträge unterscheiden. Konkurrierende Reservierungen dürfen gemeinsam kein konfiguriertes Limit umgehen. Ein bereits laufender externer Job kann trotzdem weiter Kosten erzeugen; die Oberfläche muss das korrekt darstellen.

Prüfe Secretablage, URLimport, Ressourcenlimits, Logredaktion und abgeleitete Assets beim Widerruf. Keine spekulative Checkliste ohne Bezug zur Implementierung. Führe einen tatsächlichen kleinen Backup-/Restoretest durch und dokumentiere die Wiederherstellung.

Liefere reproduzierbare Fehlerfälle, gezielte Tests, Runbook und Übergabe. Unterscheide Mock und reale Integration. Geeignete Umgebung: Codex/Terminal, hoher Aufwand für Nebenläufigkeit und externe Zustände; deterministische Routineprüfungen brauchen kein großes Modell.


---

<!-- Quelldatei: TT_Automation_Bauplan_v1/prompts/10_Gegenpruefung.md -->

# Startprompt - Kritische Gegenprüfung

Prüfe den vorliegenden Stand von TT Automation gegen Spec, aktuelle Entscheidungen und tatsächliche Änderungen. Lies die betroffenen Tickets und Testbelege. Deine Aufgabe ist, konkrete Fehler und fehlende Abnahmen zu finden.

Priorisiere Datenverlust, falsche Quellen-/Zeitzuordnung, irreführende Clips, unberechtigte Veröffentlichung, doppelte externe Effekte und falsche Kosten. Danach Architektur, Nachvollziehbarkeit und Bedienprobleme. Suche außerdem unbestätigte Anbieterbehauptungen und Stellen, an denen Mocktests als reale Integrationsbelege ausgegeben werden.

Jeder Befund enthält Datei/Stelle, konkreten Auslöser, beobachtete oder logisch zwingende Folge, Schwere und kleinste sinnvolle Korrektur. Trenne bestätigten Fehler und offene Frage. Erfinde keine Probleme nur für eine längere Liste.

Prüfe besonders Originalzeit versus Ausgabezeit, VFR, Fensteroffsets, Freigabebindung, Leaseverlust, Timeout nach Annahme und Testdatenleckage. Beurteile, ob die dokumentierten Ergebnisse die beanspruchte Qualität wirklich tragen.

Liefere zuerst blockierende Befunde, danach begrenzte Verbesserungen und zuletzt tatsächlich geprüfte Bereiche. Wenn du keinen Fehler findest, nenne die Grenzen deiner Prüfung. Geeignete Umgebung: frischer Codex-/Analysechat mit Spec, Diff und Testresultaten; hoher bis extra hoher Aufwand für kritische Architekturprüfung.


---

# Weitere Dateien im ZIP

JSON-Schema, synthetisches Beispiel, drei Startprofile, 18 einzelne Tickets mit maschinenlesbarem Backlog, CSV-Vorlagen, Übergabe-/Entscheidungsvorlagen und lokaler Validator. Die vollständigen Fachkapitel sind oben enthalten; maschinenlesbare Dateien bleiben im Paket.
