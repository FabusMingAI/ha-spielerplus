# Changelog / Änderungsprotokoll

## Unreleased / Unveröffentlicht

- EN: Update English/German installation instructions and HACS badges after inclusion in the default catalogue: search for SpielerPlus directly in HACS; no custom repository required.
- DE: Deutsche/englische Installationsanleitungen und HACS-Badges nach der Aufnahme in den Standardkatalog aktualisiert: SpielerPlus direkt in HACS suchen; kein benutzerdefiniertes Repository erforderlich.

## 0.4.1 — 2026-12-18

- EN: Require administrator access for user calls to `spielerplus.rebuild_dashboard`; preserve the existing ownership-marker and symlink checks protecting other files.
- DE: Administratorrechte für Benutzeraufrufe von `spielerplus.rebuild_dashboard` erforderlich; vorhandene Marker- und Symlink-Prüfungen zum Schutz fremder Dateien bleiben erhalten.
- EN: Add runtime regression tests for administrator access and foreign-file preservation; align the device software version with the release.
- DE: Laufzeittests für Administratorzugriff und den Schutz fremder Dateien ergänzt; Geräteversionsanzeige an das Release angeglichen.

## 0.4.0

- Rename the HA repository to ha-spielerplus, retaining existing history.
- Extract the independent local stdio server into spielerplus-mcp.
- Bundle the shared client with reviewed source revision and SHA-256 verification.
- Preserve the spielerplus domain, config-entry schema and entity identities.
- Document installation, migration, rollback and independent release processes.

## 0.3.0 — 2026-11-30

- EN: First published release; HACS/Hassfest validation, local integration branding, maintained metadata and Home Assistant-compatible dependency constraints. Requires Home Assistant 2026.10.1+. Optional account/attendance access remains experimental.
- DE: Erstes veröffentlichtes Release; HACS-/Hassfest-Prüfung, eigenes Integrationssymbol, gepflegte Metadaten und mit Home Assistant kompatible Abhängigkeiten. Benötigt Home Assistant 2026.10.1+. Die optionale Konto-/Teilnahmeabfrage bleibt experimentell.

- EN: Multiple children using one account: reuse locally stored credentials, select a membership per entry, discover calendar links when available, and generate a family dashboard with separate child tabs and a combined sports week.
- DE: Mehrere Kinder über ein Konto: lokal gespeicherte Anmeldung übernehmen, Mitgliedschaft je Eintrag wählen, verfügbare Kalenderlinks erkennen und ein Familien-Dashboard mit eigenen Kind-Tabs und gemeinsamer Sportwoche erzeugen.

- EN: Optional local account setup with membership selection; read-only own attendance and aggregate counts for the next training/game, separate meeting/start times, account diagnostics and an Attendance dashboard view.
- DE: Freiwillige lokale Kontoanmeldung mit Mitgliedschaftsauswahl; eigener Teilnahmestatus und Gruppen-Zähler für nächstes Training/Spiel, getrennte Treff-/Beginnzeiten, Kontodiagnose und Teilnahme-Dashboard.
- EN: No member names or absence reasons in entity data. Private cookie session, bounded HTML responses, same-origin redirects, endpoint allowlist and no automatic retries after confirmed authentication failures. Account errors leave successful ICS fetches healthy.
- DE: Keine Namen oder Abwesenheitsgründe in Entitätsdaten. Private Cookie-Sitzung, begrenzte HTML-Antworten, Weiterleitungen nur zum offiziellen Ursprung, Endpunkt-Allowlist und keine automatischen Wiederholungen nach eindeutigen Anmeldefehlern. Kontofehler lassen erfolgreiche ICS-Abrufe verfügbar.
- EN/DE: Coverage / Abdeckung: first five listed events / erste fünf aufgelistete Termine, no pagination / ohne weitere Seiten. Missing counts stay unknown / fehlende Zähler bleiben unbekannt. Additional login challenges are not automated / zusätzliche Sicherheitsabfragen werden nicht automatisiert.

## 0.2.0 — preview / Vorschau — 2026-11-22

### Added / Neu

- EN: Six sensors per subscription: next training, next game, countdown, next-seven-day count/list, last successful fetch and last change. Connection diagnostic and manual refresh button.
- DE: Sechs Sensoren pro Abonnement: nächstes Training, nächstes Spiel, Countdown, Anzahl/Liste der nächsten sieben Tage, letzter erfolgreicher Abruf und letzte Änderung. Verbindungsdiagnose und Aktualisieren-Button.
- EN: Shared coordinator, device grouping, English/German translations, status/coordinates/event links, quiet initial baseline and change events for upcoming appointments.
- DE: Gemeinsamer Abruf, Gerätezuordnung, deutsche/englische Übersetzungen, Status/Koordinaten/Terminlinks, stille Ausgangsbasis und Änderungsereignisse für kommende Termine.
- EN: Native-card dashboard template, automation examples, bilingual READMEs and screenshots with fictional data.
- DE: Dashboard-Vorlage mit Standardkarten, Automationsbeispiele, zweisprachige READMEs und Screenshots mit erfundenen Daten.

### Fixed / Behoben

- EN: Read the entire streamed ICS response with a cumulative size limit; a single stream read could truncate calendars. Preserve the original calendar unique ID.
- DE: Vollständiger Empfang gestreamter ICS-Antworten mit kumulativem Größenlimit; ein einzelner Leseaufruf konnte Kalender abschneiden. Die bisherige Kalender-Unique-ID bleibt erhalten.
- EN: Suppress HTTPX request INFO logs in the MCP server so they do not print private subscription URLs. Coordinator errors report only exception classes.
- DE: HTTPX-Request-Info-Logs im MCP-Server unterdrückt, damit private Abonnement-URLs dort nicht ausgegeben werden. Coordinator-Fehler nennen nur die Fehlerklasse.

### Limits / Grenzen

- EN: Read-only calendar data. No attendance/RSVP login or remote MCP gateway. The dashboard is manually registered. Change history is in memory and resets on restart/reload.
- DE: Lesende Kalenderanbindung. Kein Anwesenheits-/Zu-/Absage-Login und kein Remote-MCP-Gateway. Das Dashboard wird manuell registriert. Die Änderungshistorie liegt im Arbeitsspeicher und beginnt nach Neustart/Neuladen neu.

## 0.1.0 — initial source version / ursprüngliche Quellversion

- EN: Experimental Home Assistant calendar, UI setup, multiple subscriptions, local MCP stdio tools, URL validation, bounded downloads and parser/security tests.
- DE: Experimenteller HA-Kalender, UI-Einrichtung, mehrere Abonnements, lokale MCP-stdio-Werkzeuge, URL-Prüfung, begrenzte Downloads und Parser-/Sicherheitstests.
