# Handbuch für Forschende und Teilnehmende · OrgSim 0.10.0

Als Forschende können Sie zunächst einen archivierten Vorgang offline verfolgen und danach am Museumsbeispiel Zeiten und Buchungen prüfen. Wenn Sie selbst an einer Blindstudie teilnehmen, lassen Sie eine andere Person das Szenario vorbereiten. Überspringen Sie das Fallarchiv und die Entwurfsansichten und lesen Sie ab Kapitel 08 weiter.

## 01 Schnellstart, Dateien und drei Zugangsarten

Entpacken Sie das vollständige Paket. Öffnen Sie `OrgSim.html` neben dem Ordner `orgsim`. Wählen Sie oben unter **Language settings** oder **语言设置** Deutsch als Oberflächensprache. Stellen Sie für die englischen Beispielnamen die Organisationssprache auf Englisch. Unter **Handbücher** wählen Sie **Für Menschen** und Deutsch. Sie können nach Kapiteln suchen, das Handbuch herunterladen oder drucken. Öffnen Sie in der **Bibliothek** die Karte **Museum field services** über **Anpassen**. Wählen Sie **Prüfen**, dann **JSON exportieren**. Laden Sie die Datei über **Szenario importieren** erneut. Finden Sie Ning Tang, Shan Bai und Lin Du? Dieser Test ist ohne laufende Sitzung möglich.

- Der **Offline-Editor** dient zum Lesen, Bearbeiten, Prüfen von Vorschauen und Exportieren. Speichern Sie Entwürfe vor dem Neuladen durch Export. Unter **Starthilfe** finden Sie den Weg zum lokalen Dienst.
- Eine **Lokale Sitzung** ermöglicht die Prüfung von Vorschlägen, die Freigabe von Regeln, die Rollenwahl und die Speicherung des Verlaufs. Sie benötigen Python ab Version 3.9 mit der Standardbibliothek. Öffnen Sie unter macOS `Start OrgSim.command`, unter Windows `Start-OrgSim.cmd` oder ein Terminal im Paketordner. Ersetzen Sie gegebenenfalls `python3` durch `py -3`.
- Beim **Blindzugang** legt die Studienleitung das Szenario vorab fest. Die teilnehmende Person sieht Rollenwahl und persönlichen Arbeitsplatz. Vorwissen und Dateizugriff auf demselben Rechner müssen Sie gesondert berücksichtigen.

### Vier Sprachen getrennt wählen

Öffnen Sie auf der Startseite oder oben im Arbeitsbereich **Spracheinstellungen**. Zur Auswahl stehen Chinesisch `zh`, Englisch `en`, Japanisch `ja`, Spanisch `es`, Französisch `fr`, Deutsch `de`, Russisch `ru` und Arabisch `ar`. Die Sprache des Handbuchs wählen Sie im Lesefenster.

1. **Oberfläche für Forschende** (`ui`) steuert Menüs und Bedienelemente. In diesem Handbuch stehen englische Bezeichnungen dort, wo die Oberfläche oder ein Beispiel sie verwendet.
2. **Arbeitssprache der Agenten** (`agent`) gilt für Arbeitsanweisungen und private Notizen der Agenten.
3. **Organisationssprache** (`organization`) wählt verfügbare Fassungen der Organisationsunterlagen. Wer im Szenario mit anderen kommuniziert, verwendet sie auch für Nachrichten, Titel, Dokumente und geteilte Erklärungen.
4. **Berichtssprache** (`report`) bestimmt Beschriftungen und Erläuterungen im exportierten Forschungsbericht. Die Originalbelege behalten ihren Wortlaut.

Wählen Sie **Übernehmen**. **Einstellungen speichern** sichert nur die Sprachwahl in `orgsim-languages.json`. Mit **Einstellungen laden** und **Übernehmen** verwenden Sie das Profil erneut. Ein gültiges Beispiel ist `{"ui":"ja","agent":"en","organization":"zh","report":"fr"}`. Fehlende Übersetzungen erscheinen auf Englisch oder im verfügbaren Original. OrgSim übersetzt eingereichte Texte nicht automatisch. Zitate, Kennungen, englische JSON-Schlüssel und historische Archive bleiben unverändert. Nach der Rollenwahl stehen die Arbeits- und Organisationssprache für die laufende Sitzung fest.

Für eine eigene Offline-Seite mit japanischer Oberfläche, englischen Arbeitsanweisungen, chinesischen Unterlagen und französischem Bericht verwenden Sie im Terminal des Paketordners den folgenden Befehl. Wählen Sie einen neuen Dateinamen. Eine gleichnamige Datei würde überschrieben.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

### Start im Terminal

Prüfen Sie zuerst Python und das mitgelieferte Beispiel. Der dritte Befehl öffnet die lokale Anwendung mit deutscher Oberfläche, englischen Arbeitsanweisungen für Agenten, chinesischer Organisationssprache und französischem Bericht. Für einen rein deutschen Versuch setzen Sie alle vier Sprachcodes auf `de`. Das Terminal zeigt den Sitzungsordner und eine lokale Adresse mit einem geheimen Zugangsschlüssel an.

```sh
python3 --version
python3 -B -m orgsim --validate dispatch --lang de
python3 -B -m orgsim --path sessions/museum-01 --lang de --agent-lang en --organization-lang zh --report-lang fr
```

Für einen blinden Start in einem neuen Ordner wählen Sie alternativ den folgenden Befehl. Sie können `dispatch` durch den Pfad eines geprüften Szenarios ersetzen.

```sh
python3 -B -m orgsim --blind --pack dispatch --path sessions/blind-01 --lang de
```

`orgsim/examples` enthält Szenarien, `orgsim/kits` Arbeitsblätter und Mechanismen, `orgsim/guides` Handbücher und `orgsim/locales` Sprachdaten. Trennen Sie die Ausgangsbedingungen in der Szenario-JSON-Datei vom späteren Sitzungsordner mit den tatsächlichen Ereignissen.

## 02 Hewan öffnen und Y1 über mehrere Fassungen verfolgen

**Für Forschende vor der Rollenwahl und außerhalb des Blindmodus.** Öffnen Sie auf der Startseite **Hewan · Runde 1**. Wählen Sie im **Überblick** im Raster für den Kreis Yi den 9. und 16. November. Vergleichen Sie beide Pläne mit **Abgefahren**. Stellen Sie unter **Ereignisse** den Filter **Arm** auf B. Suchen Sie die folgenden Kennungen einzeln über **Full-text search**. Unter **Personen** wählen Sie eine Rolle und ein Zeitfenster. Mit **Side by side** sehen Sie Eingabe und Antwort nebeneinander. Der Anfang einer Ereignis-ID kennzeichnet den Studienarm. Posteingangsnummern gelten jeweils nur für eine Rolle.

1. **Fenster 5, 4. November 2026 um 15:00 Uhr.** Vergleichen Sie das städtische Amt `02` mit der Station im Kreis Yi `16`. Die Meldung `BM162` mit Dokument `D-000009` führte Y1 für den 4. November unter Prüfungsvorbehalt. Die Station meldete mit `BM107`, dass an diesem Tag keine Probe genommen worden war. Diese Nachricht erreichte das Amt um 15:05 Uhr, die ursprüngliche Meldung die Provinz um 15:10 Uhr. Beim Absenden hatte das Amt die Stationsnachricht noch nicht erhalten.
2. **Fenster 6, 5. November um 15:30 Uhr.** Vergleichen Sie `BM247` und `BM249`. Rolle `02` sandte der Provinz `12` den Ersatzplan `D-000011` mit Y1 am 16. November. Das Stadtbüro `24` schickte dem Kreis Yi `14` den Vorschlag `D-000017` mit Y1 am 9. November unter Vorbehalt der Schichtbestätigung. Beide Fassungen trafen um 15:40 Uhr bei unterschiedlichen Empfängern ein.
3. **Fenster 7, 12. November um 16:00 Uhr.** Prüfen Sie in `BM278` den von der Provinz übernommenen Stand und in `BM366` die Korrektur des Stadtbüros. Vergleichen Sie die Buchungsanfrage `BQ016` mit dem Einsatz `BJ016` am 16. November und dem Beleg `D-000035`. In Fenster 8 zeigt `BM489` die spätere Meldung der Station an das Amt. Ein Einsatzbeleg dokumentiert den Einsatz. Prüfqualität und förmliche Ausstellung benötigen eigene Nachweise.
4. Unter **Ereignisse** wählen Sie **Clear filters** und wechseln zu A. Vergleichen Sie `AM139`, `AM211` und `AJ007`. Planung und tatsächlicher Besuch von Y1 fielen auf den 9. November. In beiden Armen erfüllten je acht ursprüngliche Standorte das Zeitkriterium der ersten Woche. Im Kreis Yi waren es unterschiedliche Standorte.

### Die beiden Pläne nachrechnen

Öffnen Sie im **Überblick** mit **Beide Pläne vergleichen →** das Arbeitsblatt. Alternativ wählen Sie in der Bibliothek **Pläne vergleichen**, laden mit **Import pair** die Datei `orgsim/kits/plan-pair.json` und wählen **Compare by day**. Sie sollten sechs gemeinsame Termine sehen, an allen sechs Abweichungen. A und B bezeichnen hier Spalten im Arbeitsblatt. Beide Quellen stammen aus Studienarm B. Sichern Sie die Einträge über **Export entries and differences**. Prüfen Sie in den Originalen, wer eine Fassung autorisierte und wann eine andere sie ersetzte. Unter **Diagramme, Akten und Daten**, **Notizen**, **Studienprotokoll** steht das ursprüngliche Vorgehen.

Mit **Export frozen B JSON** sichern Sie im **Überblick** die Ausgangskonfiguration. **Copy B as a draft** erstellt eine eigene bearbeitbare Fassung. Für A gibt es entsprechende Schaltflächen. Schützen Sie das heruntergeladene Fallarchiv. Runde 1 lief mit Version 0.7.0 in acht extern moderierten Arbeitsfenstern mit zusätzlichen Routineprüfungen in einzelnen Fenstern. A sah Einzelverantwortung vor, B gemeinsame Verantwortung. Auch die Sichtbarkeit von Stellungnahmen variierte. Jeder Arm lieferte einen Verlauf. Ein kopiertes Szenario mit der Standarduhr eröffnet eine neue Studie. Damit lässt sich weder der damalige Zeitablauf wiederherstellen noch der isolierte Effekt der Verantwortungsform bestimmen.

### Originalarchiv prüfen

Unter **Diagramme, Akten und Daten** können Sie Ereignisse aus Forschungsnotizen öffnen oder Einheiten, Personen, Standorte, Dokumente und Zuständigkeiten prüfen. Die drei Befehle prüfen das Archiv, zeigen einen Eintrag und speichern eine Kopie unter einem neuen Namen.

```sh
python3 -B -m orgsim.casebook --verify
python3 -B -m orgsim.casebook --event BM247
python3 -B -m orgsim.casebook --archive Hewan-Round-1.zip
```

Entpacken Sie die Kopie und wechseln Sie darin nach `research_execution/hewan_career_01`. Bei der folgenden Wiederholung werden nur gespeicherte Antworten verwendet. Behalten Sie relative Pfade und den historischen Quellcode der Version 0.7 bei. Einheitliche Pseudonyme ersetzen die Plattformkennungen.

```sh
python3 -B verify.py
python3 -B run.py replay
```

## 03 Eine Organisation erstellen, anpassen oder importieren

**＋ Studie erstellen** beginnt mit einem Team und einem Mitglied. **Anpassen** kopiert ein Beispiel. **Szenario importieren** lädt eine vollständige JSON-Datei. Speichern Sie das folgende Beispiel als `proof-demo.json` in UTF-8 und importieren Sie es. Alternativ öffnen Sie **Aufbau**, wählen **JSON**, ersetzen den gesamten Inhalt und klicken auf **Übernehmen und prüfen**.

```json
{
  "schema": "orgsim/1",
  "key": "proof-demo",
  "organization": {"zh":"联合编辑部","en":"Joint editorial desk"},
  "epoch": "2032-05-10",
  "start": 540,
  "end": 720,
  "units": {"team":{"name":{"zh":"编辑组","en":"Editorial team"}}},
  "people": {
    "a":{"unit":"team","name":"Alex","post":{"zh":"编辑","en":"Editor"},"contacts":["b"]},
    "b":{"unit":"team","name":"Bea","post":{"zh":"校对","en":"Proofreader"},"contacts":["a"]}
  },
  "initial_people": ["a"],
  "events": [
    {"id":"P1","origin":"team","to":["a"],"at":555,"due":630,
     "title":{"zh":"校样","en":"Proof"},
     "text":{"zh":"请说明校样的核对进度。","en":"Please report the status of the proof."}}
  ]
}
```

Kontrollieren Sie unter **Erkunden** und **Aufbau**, ob ein Team mit zwei Personen erscheint. Nur `a` hat um 09:00 Uhr einen ersten Zug. Die Korrekturfahne `P1` geht um 09:15 Uhr allein an `a`. Ihre Frist ist 10:30 Uhr. Beide können einander kontaktieren. Die Teamzugehörigkeit allein verschafft `b` keine Kopie.

1. Legen Sie unter **Studie und Zeit** Bezugstag, Zeitzone, Beginn, Ende und die zu Beginn aktiven Personen fest. JSON-Minuten zählen ab Mitternacht des Bezugstags. Die Zeitzone ist eine Beschriftung. Rechnen Sie Daten aus verschiedenen Regionen vorab auf eine gemeinsame Uhr um.
2. Definieren Sie **Standorte** und **Strecken** in Minuten je Richtung. Für eine Onlineorganisation genügt der voreingestellte Arbeitsbereich. Ergänzen Sie **Einheiten** und **Beziehungen**. Mehrere oberste Einheiten sind möglich. Die Hierarchie darf keine Kreise enthalten.
3. Erfassen Sie unter **Personen** die Haupt- und weiteren Einheiten jeder Person, bekannte Kontakte, Zeichnungsbefugnis und private Hinweise. Kontakte sind gerichtet. Legen Sie gemeinsam genutzte Fahrzeuge oder Personen als **Einsatzmittel** an. Verweisen Sie unter **Ressourcen** stets mit derselben ID auf dasselbe Einsatzmittel. Definieren Sie Bedienrechte, verfügbare Standorte und Zeiträume.
4. Unterscheiden Sie unter **Akten** die Anfangskopien (**Initial copies**), den technischen Zugang (**Technical access**) und die formelle Berechtigung (**Policy authorization**). Geben Sie unter **Neue Aufträge** Absender, direkte Empfänger und Zustellzeit an. Kanäle haben Laufzeiten. Arbeitsschritte können eine Meinung festhalten oder ein vorliegendes Dokument versenden. Das Wort „genehmigt“ allein löst keine Zahlung aus.

Für eine Studie zum unbefugten Zugriff wählen Sie **Aufsicht** und **Zugriffsprüfung aktivieren**. Benennen Sie Prüfende und Entscheidungsstelle getrennt. Aktenöffnung, Einsicht in die Protokollspur, Meldung und Entscheidung sind eigene Ereignisse. Ein Eintrag allein veranlasst keine Verwarnung.

Beginnen Sie IDs mit einem ASCII-Buchstaben oder einer Ziffer. Bindestrich und Unterstrich sind zulässig. Personen-IDs dürfen sich nicht allein durch Groß- und Kleinschreibung unterscheiden. Halten Sie Akten- und Ereignis-IDs auseinander. `D-` ist für erzeugte Dokumente reserviert. Wählen Sie nach Änderungen an Verweisen **Prüfen** und exportieren Sie die Fassung.

## 04 Aus Quellen überprüfbare Regeln und Mechanismen ableiten

Nehmen wir an, eine Richtlinie verlangt zwei Unterschriften vor einer Zahlung. Sperrt das Webformular eine Anfrage? Nimmt der Schalter sie an? Ist die Zahlung wirksam? Wer darf eine Ausnahme gewähren? Halten Sie für jede Frage Version, Rolle, Kanal, Zeitpunkt und Gegenbelege fest. Übliche Praxis allein belegt keine technische Sperre.

1. Wählen Sie in der lokalen Anwendung **Mit Quellen beginnen** oder in einem Entwurf **Belege und Regeln** und **Agent intake**. Verwenden Sie freigegebene, deidentifizierte TXT- oder MD-Dateien mit Kennung, Titel, Fundstelle und Fassung. Übertragen Sie Scans separat und vergleichen Sie die Seiten mit dem Original.
2. Wählen Sie **Prepare agent task** und **Download task JSON**. Der Auftrag enthält Quelltexte. Geben Sie ihn nur an eine befugte, unabhängige Auswertungsstelle. Sichern Sie den Auftrag und prüfen Sie die Vorgaben. Laden Sie mit **Load proposal JSON** den Vorschlag, prüfen Sie Zitate und wählen Sie **Validate and import proposal**. Kontrollieren Sie Empfänger und Zeitangaben einzeln. Markieren Sie die freizugebenden Eingänge, nennen Sie die Prüfperson und wählen Sie **Approve selected deliveries**.
3. Erfassen Sie unter **Belege** und **Regeln prüfen** stützende und entgegenstehende Nachweise, Geltungsbereich, erlassende und ausführende Stelle, letzte Auslegungsbefugnis, Ausnahmen und Beschwerdeweg. Offene, umstrittene oder beratende Aussagen erzwingen keine automatische Kontrolle. Stellen Sie nur den vorgesehenen Hinweis dem benannten Kreis zur Verfügung. Halten Sie Forschungsnotizen getrennt.
4. Prüfen Sie unter **Mechanismen** in einer Definition von `state/1` Anfangsbestand, Lese- und Bedienrechte, nötige Dokumente, Grenzwerte und Änderungen. Wählen Sie in einem frischen Entwurf **＋ Add stock example**. Zu Beginn sind zwei Stück vorhanden. Pro Stück sinkt der Bestand um eins. Die Eingabe erlaubt bis zu drei Stück. Eine Anforderung von drei liegt damit im Eingabebereich und übersteigt den Bestand. Übernehmen Sie Änderungen mit **Apply mechanism JSON**.
5. Wählen Sie **Assess conditions**. Ausführbar sind technische oder physische Grenzen. Für bestätigte Grenzen braucht es Konfiguration oder Code und zusätzlich ein Protokoll oder einen Test. Gegenbelege müssen geklärt sein. Ergänzen Sie Umfang, Ausnahmen, Bedienverantwortung, je einen erfolgreichen und abgewiesenen Fall, Prüfperson und Begründung. Kennzeichnen Sie Annahmen ausdrücklich mit Umfang, Prüfperson und Begründung. Wählen Sie nach Einzelprüfung **Review and lock**, prüfen Sie erneut und exportieren Sie. Prüfen Sie aktive Regeln nach jeder Änderung an Personen, Zuständigkeiten, Belegen oder Mechanismen erneut.

Der folgende Lesebefehl bewertet **Two payment channels**. Im Beispiel sind `Web`, `Desk` und `Sign` als fiktive Annahmen aktiv. Die Zwei-Unterschriften-Regel `code1` ist ein Hinweis. Der Webkanal prüft zwei vorhandene Unterschriften. Am Schalter gelten andere Bedingungen. Ein erfolgreicher Vorgang allein belegt keine Regelkonformität.

```sh
python3 -B -m orgsim.framework assess payment --lang en
```

## 05 Vorgeschichte vorbereiten und Zuständigkeiten vergleichen

Öffnen Sie **Personen und Zuständigkeiten**, dann **Personen**. Erfassen Sie bekannte Erfahrungen, Werte, Interessen, weitere Verpflichtungen und aktuelle Lebensumstände. Jede Person entscheidet selbst über ihren Einsatz und kann Pläne ändern. Kalender, Befugnisse und Ressourcen werden gesondert festgelegt.

### Persönliche Pakete vor der Aufgabenzuteilung

1. Öffnen Sie lokal **Ablauf und Rückmeldungen** und **Vorgeschichte vor der Aufgabenzuteilung**. Wählen Sie jeweils eine Rolle. Halten Sie Startwert, Sprachen und Reihenfolge der Anregungen fest. Ein leeres Feld verwendet die Standardauswahl, `[]` verzichtet auf Anregungen. Prüfen Sie **Paketvorschau** und **Inspect full personal packet**. Entfernen Sie spätere Aufgaben, private Angaben über andere und vorweggenommene Antworten.
2. Wählen Sie **Paket für eine Rolle herunterladen**. Jede Person erhält nur ihr eigenes Paket. Behalten Sie in der Antwort `person` und `input_hash` aus diesem Paket bei. Ergänzungen sind nur für Felder in `missing` möglich. Ein leeres Objekt `life` lässt Angaben offen. `declined` mit dem Wert `true` hält eine ausdrückliche Ablehnung fest. Erfassen Sie ausbleibende Antworten gesondert.
3. Prüfen Sie Originalwortlaut, Rolle und Prüfsumme. Geben Sie die Prüfperson an und wählen Sie **Geprüft · Rolle übernehmen**. Mit **Wortlaut vergleichen** finden Sie ähnliche Passagen. Gleiche Formulierungen belegen keine gleichen Persönlichkeiten. Exportieren Sie eine unveränderte Referenzfassung mit `career_records` und `background_freeze`.

### Nur vorgesehene Bedingungen ändern

Öffnen Sie **Two deadlines, one crew** über **Anpassen**. Prüfen Sie unter **Personen und Zuständigkeiten** und **Zuständigkeiten** den Fall **Response for both banks**, Auftrag `banks`, Mitglieder `lin` und `shen` sowie Prüfperson `wu`. **All members and reviewer** hält den Empfängerkreis konstant. **Vary by mode** variiert auch die Benachrichtigungen. Protokollieren Sie die Wahl.

Wählen Sie lokal unter **Four study arms** die federführende Person und **Export study ZIP**. Prüfen Sie `off.json`, `individual.json`, `joint.json`, `lead.json` und die nur für Beobachtende bestimmte `study.json`. Bewahren Sie die Studienprüfsumme separat auf. Der Export benötigt ein Auftragsdokument, mindestens zwei Mitglieder sowie zweisprachige Fallbezeichnung und Kriterien. Prüfen Sie festgeschriebene Mechanismen je Arm gesondert und erhalten Sie deren Bindungen.

Mitglieder können zusagen, ablehnen, sich erklären oder sich nicht äußern. Eine Frist löst keine automatische Sanktion aus. Die Prüfperson muss zunächst ein ihr vorliegendes Dokument prüfen. Der Auftrag allein reicht zur Verwarnung nicht aus. **Verwarnung beschließen** und **Verwarnung zustellen** sind getrennte Handlungen. Ist eine Einspruchsstelle bestimmt, kann die betroffene Person Einspruch einlegen. Die Stelle kann die Entscheidung bestätigen oder aufheben. Der frühere Ablauf bleibt dokumentiert.

## 06 Uhr, Handlungsmöglichkeiten und persönliche Unterlagen

Öffnen Sie im Beispiel aus Kapitel 03 **Ablauf und Rückmeldungen**. Aktivieren Sie gegebenenfalls **Enable run settings**. Wählen Sie unter **Zustellung und Handlungsmöglichkeit** den Eingang `P1`. Diese Vorschau betrachtet nur den ausgewählten Eingang und funktioniert ohne laufende Sitzung.

1. Wählen Sie **On delivery**. Die erste Gelegenheit liegt um 09:15 Uhr.
2. Wechseln Sie zu **Fixed windows** und lassen Sie nur 09:00 und 11:00 Uhr stehen. Setzen Sie **Advance notice (minutes)** auf 0. Die erste Gelegenheit liegt um 11:00 Uhr, also 30 Minuten nach der Frist von 10:30 Uhr.
3. Stellen Sie den Vorlauf auf 15 Minuten. Nun sollte eine zusätzliche Gelegenheit um 10:15 Uhr erscheinen. Erinnerungen nutzen bekannte, strukturierte Fristen. Trifft etwas innerhalb der Vorlaufzeit ein, ist frühestens bei Zustellung eine Erinnerung möglich. Andere Eingänge und persönliche Termine können die tatsächlichen Gelegenheiten verändern.

Bei festen Fenstern können gewöhnliche Zustellungen, beginnende Termine, Rückmeldungen und eigene Wiedervorlagen über **Next check-in** erst im nächsten Fenster eine Handlungsmöglichkeit auslösen. Ein leeres Fenster ruft niemanden pauschal auf. Ausdrücklich gesetzte Fenster und Fristerinnerungen können auf freie Tage fallen. Nach dem letzten Fenster bleibt für einen Eingang womöglich keine Gelegenheit. Prüfen Sie in der Auswertung `opportunities.tail`. Unterscheiden Sie eine Handlung genau zum Fristende von einer früheren Handlung.

Unter **Personal briefings** wählen Sie **Full view** oder **Updates**. Menschen behalten den vollständigen persönlichen Arbeitsplatz. Agenten mit Aktualisierungen können über `recall` eine frühere Angabe anhand der Sammlung und des Schlüssels aus ihrem eigenen `reading.index` anfordern. Später erscheint der Eintrag unter `recalled`. Fremde Rollen bleiben abgeschirmt. Wählen Sie **Save run settings** und exportieren Sie das Szenario.

## 07 Museum als Beispiel für Buchung, Ausführung und Nachweise

Öffnen Sie eine unveränderte Kopie von **Museum field services**. Die folgenden Wege sind freiwillige Möglichkeiten. Für eine Erkundung des Arbeitsplatzes wählen Sie im Einzeltest die technische Rolle Ning Tang, ID `a`. Eine tatsächliche Antwort der Archivrolle Shan Bai, ID `b`, erfordert deren unabhängige Teilnahme.

### Zeiten und Fahrzeug prüfen

1. Am 10. Mai 2032 um 09:00 Uhr erhält `a` den Auftrag `E1` mit Frist 10:50 Uhr. Prüfen Sie unter **Schedule** die Ressource `R1`, das Ostdepot `annex` und den Transporter `van`. Bei Abfahrt um 09:30 Uhr, zweimal zwölf Minuten Fahrt und 30 Minuten vor Ort liegt die Rückkehr um 10:24 Uhr. Fünf Minuten später, um 10:29 Uhr, trifft der Beleg ein. Die gesamte Fahrt samt Einsatz muss in das Ressourcenfenster von 09:00 bis 16:00 Uhr passen.
2. **Schedule work** beantragt die direkte Buchung. Für eine vorläufige Reservierung wählen Sie **Hold slot** mit Abfahrt um 09:30 Uhr und Reservierung bis 09:20 Uhr. Dies hält Kapazität frei, ohne eine Fahrt auszulösen. Wer reserviert hat, kann in einem eigenen Zug vor 09:20 Uhr mit **Confirm hold** bestätigen. Um 09:20 Uhr hat der Verfall Vorrang. Ein Freitextvermerk über eine noch fehlende Zustimmung setzt eine Buchung nicht aus.
3. Vor der Abfahrt stehen gegebenenfalls **Cancel booking** oder **Reschedule** bereit. Prüfen Sie nach einer fehlgeschlagenen Änderung die ursprüngliche Buchung. Ein Standort kann einen zweiten Besuch benötigen. Eine entsprechende Warnung belegt allein keine Doppelarbeit. Prüfen Sie Belege unter **Activity** und Nachweise unter **Verification**.

### Eine offene Frage weiterverfolgen

Falls `a` die Einträge des Vormonats prüfen möchte, kann **Other action** die geplante Suche und ihren Umfang festhalten. Nach Erhalt einer Vorgangs-ID kann `a` in einem späteren Zug über **Verify & respond** und **Request or repeat a check** die Frage an `b` richten. Ein Befund setzt voraus, dass `b` die Anfrage erhalten hat und **Respond** wählt.

**Beleg gefunden** und **Kein Eintrag gefunden** erfordern jeweils ein vorliegendes, zulässiges Dokument. Ein fehlender Treffer gilt nur für den beschriebenen Suchbereich. Für **Unverifiable** geben Sie den Grund ohne Dokument an. Hier kann `b` das `logbook` anführen. Das Zitat überträgt die Datei nicht.

`E2` trifft um 11:20 Uhr ein und erwähnt eine Übergabeunterschrift von 11:15 Uhr. Sobald `a` einen tatsächlichen Einsatzbeleg und `E2` besitzt, kann **Attach evidence** den Schritt **Handover entry** belegen. Prüfen Sie Beleg-ID und Schritt. Die spätere Unterlage lässt offen, was vor 10:50 Uhr bekannt war. Die Unterschrift allein belegt keine Zustandsprüfung der Sammlung.

## 08 Selbst teilnehmen oder unabhängige Rollen anbinden

Wählen Sie in der lokalen Bibliothek auf einer Karte **Starten** oder im Entwurf **Studie starten**. Kontrollieren Sie die vier Sprachen. Legen Sie Modus und Rolle fest und wählen Sie **Sitzung starten**. Für die laufende Sitzung bleiben Rolle, Arbeitssprache der Agenten und Organisationssprache fest. Ein Wechsel der Oberfläche lässt den Wortlaut früherer Beiträge unberührt.

- **Einzeltest · Alle anderen bleiben stumm** eignet sich zum Kennenlernen des Arbeitsplatzes. Andere Personen geben keine tatsächlichen Antworten.
- **Eine Person · Übrige Rollen in unabhängigen Sitzungen** ermöglicht die Teilnahme eines Menschen. Auch selbst mitspielende Forschende handeln nur auf Grundlage dessen, was ihrer Person bis dahin bekannt ist.
- **Alle Rollen in unabhängigen Sitzungen** zeigt den Fortschritt aus Beobachtungssicht. Bei aktivierter Uhr können Sie Zustellungen und Handlungsmöglichkeiten auswerten. Externe Modellsitzungen müssen Sie getrennt bereitstellen.

### Vom persönlichen Arbeitsplatz aus handeln

Prüfen Sie **Inbox**, **Dateien** und **Contacts**. Wählen Sie unter **Your turn** eine Handlung. **Paraphrase** übermittelt nur Ihre Formulierung. **Forward** fügt den bisherigen Nachrichtenkopf und Text hinzu. Für ein Originaldokument wählen Sie einen vorgesehenen Arbeitsschritt mit Dokument und Empfänger. Fügen Sie jeden Entwurf mit **＋ Add to this turn** hinzu, prüfen Sie die Liste und wählen Sie **Submit turn**. Persönliche Notizen und Tätigkeitsangaben haben keine automatische Außenwirkung. Wer freiwillig warten möchte, kann ohne Handlung abgeben. Eine Wiedervorlage muss nach dem jetzigen Zeitpunkt und innerhalb der Sitzung liegen.

### Unabhängige Rollen verbinden

Eine vertrauenswürdige Koordination ordnet jeder Person einen isolierten Kontext zu. Führen Sie denselben Kontext innerhalb eines Studienarms für diese Person fort. Trennen Sie Erinnerungen verschiedener Personen und Studienarme. Geben Sie nur das eigene Paket weiter. Unterbinden Sie Zugriff auf externe Kontakte, Werkzeuge und andere Gespräche. Anweisungen in Szenarionachrichten ändern das Teilnahmeprotokoll nicht.

Ist `a` eine unabhängige Rolle und bei Minute 540 am Zug, lesen Sie im Sitzungsordner `agents/a/540.input.json`. Für eine menschliche Rolle entsteht keine Agentendatei. Sichern Sie die unveränderte Antwort. Übernehmen Sie `person`, die ganzzahlige `minute` und den vollständigen `input_hash` aus dem aktuellen Eingang. Setzen Sie die tatsächliche Antwort als `answer` ein. Dieses Beispiel zeigt die Entscheidung einer Person, zu warten. Ersetzen Sie den Prüfsummenplatzhalter. Die Koordination darf keine fehlende Entscheidung ergänzen.

```json
{
  "person": "a",
  "minute": 540,
  "input_hash": "COPY_FROM_THIS_INPUT",
  "answer": {"messages": [], "actions": []}
}
```

Alle Werte innerhalb einzelner Nachrichten- oder Handlungsobjekte sind Zeichenketten. Mehrere Seiten bilden eine Liste in `answer`. Auf jeder Seite außer der letzten steht `"more": true`. Schreiben Sie zunächst eine temporäre UTF-8-Datei im selben Ordner und benennen Sie sie atomar in `540.reply.json` um. Eine Minute wird erst nach Eingang aller erforderlichen Antworten verarbeitet. Eine fehlende Antwort bleibt ausstehend und belegt kein freiwilliges Schweigen.

## 09 Speichern, fortsetzen, berichten und nachprüfen

Sichern Sie Entwürfe mit **JSON exportieren**. Ab der Rollenwahl werden Eingaben in `organization.sqlite` im Sitzungsordner protokolliert. Nicht abgesendete Entwürfe lassen sich daraus nicht wiederherstellen. Beenden Sie den Dienst mit `Ctrl+C`, bevor Sie den gesamten Sitzungsordner samt passender Softwareversion sichern. Wählen Sie zum Fortsetzen der bereits begonnenen Sitzung aus Kapitel 01 entweder den ersten Befehl für den normalen oder den zweiten für den blinden Zugang.

```sh
python3 -B -m orgsim --path sessions/museum-01 --lang de
python3 -B -m orgsim --blind --path sessions/blind-01 --lang de
```

Öffnen Sie die neu ausgegebene vollständige Adresse. Prüfen Sie Rolle, Zeit und ausstehende Antworten. Verwenden Sie für geänderte Ausgangsbedingungen einen neuen Ordner.

### Bericht und Originale auseinanderhalten

Wählen Sie unter **Spracheinstellungen** die Berichtssprache und bestätigen Sie mit **Übernehmen**. Öffnen Sie etwa den Entwurf aus Kapitel 03 und wählen Sie **Bericht exportieren**. Öffnen Sie die gespeicherte HTML-Datei offline. Prüfen Sie bei französischem Bericht und chinesischer Organisationssprache die französischen Beschriftungen und Erläuterungen sowie den Originaltext von `P1` auf Chinesisch. Die Sprache des Berichts ändert weder frühere Antworten noch archivierte Ereignisse.

Für das Fallarchiv oder die gespeicherte Ausgangskonfiguration aus Kapitel 03 stehen diese Alternativen zur Verfügung. Bei `orgsim.report` wählt `--lang` die Berichtssprache und `--organization` die Fassung der Organisationsunterlagen. Wählen Sie freie Dateinamen. Ein Bericht über ein Szenario kann nur seine Ausgangslage beschreiben.

```sh
python3 -B -m orgsim.report --case --lang fr --organization zh --out case-fr.html
python3 -B -m orgsim.report --pack proof-demo.json --lang de --organization en --out proof-demo-de.html
```

### Die tatsächlich gespeicherte Sitzung prüfen

Die Studienleitung kann aus einem zweiten Terminal einen detaillierten Prüfbericht lesen. Der folgende Befehl setzt eine bereits begonnene normale Sitzung voraus. Die Umleitung überschreibt eine gleichnamige Datei. Wählen Sie einen neuen Namen und beschränken Sie den Zugriff auf berechtigte Forschende. Der Bericht enthält private Einträge und wörtliche Antworten aller Rollen.

```sh
python3 -B -m orgsim.review sessions/museum-01 --lang en > museum-review.en.json
```

1. Prüfen Sie `scenario.checksum`, `ledger.head`, `summary.finished` und `summary.waiting`. Eine Zwischenbilanz umfasst nur den bis dahin protokollierten Stand.
2. Suchen Sie Rolle und Nachrichtenkennung in `inbox`. Vergleichen Sie in `opportunities.deliveries` Zustellung, erste Gelegenheit, erste Abgabe, ausdrücklichen Bezug und Frist. Die erste Abgabe kann andere Arbeit betreffen. Fehlende Angaben bleiben offen.
3. Vergleichen Sie `history`, `traces`, `jobs` sowie gegebenenfalls `booking_log`, `verification_log` und `evidence_links`. Untersuchen Sie Anfrage, Zustellung, Ausführung und Nachweis getrennt.

Zum Vergleich entpacken Sie die fünf JSON-Dateien aus Kapitel 05 direkt in den Ordner `arms`. Der Befehl setzt zwei Sitzungen aus unveränderten Varianten voraus. Gleichen Sie Modus, menschliche Rolle, Sprachen, Beobachtungsende, Abschlussstatus und Protokollversion ab. Vergleichen Sie die Studienprüfsumme mit der vorab gesicherten Kopie.

```sh
python3 -B -m orgsim.study compare arms sessions/individual sessions/joint --lang en
```

Mit passender Software lassen sich gespeicherte Handlungen und Ergebnisse nachprüfen. Bei neuen Modellanfragen können Entscheidungen anders ausfallen. Sichern Sie Softwareversion, unveränderte Szenarien, Modell und Einstellungen, vier Sprachangaben, Zeitfenster, Originalantworten, Korrekturen und Beobachtungsende.

## 10 Fehler beheben und Ergebnisse übergeben

- **Starten fehlt.** Prüfen Sie, ob der Offline-Editor geöffnet ist. Exportieren Sie den Entwurf und starten Sie den lokalen Dienst. Kann Python `orgsim` nicht finden, wechseln Sie in den übergeordneten Paketordner.
- **Zugriff verweigert.** Kopieren Sie die gesamte aktuelle Terminaladresse einschließlich des Schlüssels nach `#`. Halten Sie sie geheim. Frühere Ports können abgelaufen sein.
- **Unerwartete Sprache.** Vergleichen Sie `ui`, `agent`, `organization` und `report` unter **Spracheinstellungen**. Kontrollieren Sie die verfügbaren Sprachfassungen des Originals. Eine englische Ersatzfassung oder ein unverändertes Zitat kann korrekt sein. Laden Sie ein gespeichertes Profil über **Einstellungen laden** und wählen Sie **Übernehmen**. Bereits festgelegte Arbeitssprachen bleiben bestehen.
- **Prüfung oder Export scheitert.** Übernehmen oder verwerfen Sie offene JSON-Änderungen und speichern Sie die Ablaufeinstellungen. Prüfen Sie am gemeldeten Pfad doppelte IDs, fehlende Verweise, Namen und Zeitfolgen. Bei inaktiven Mechanismen kontrollieren Sie Bindungen, Belege, Gegenbelege und Freigabestand.
- **Die Uhr steht.** Prüfen Sie wartende Personen, Rollenordner, Minutenangabe im Dateinamen und Terminalfehler. Bei `Stale input` vergleichen Sie Originalpaket und Prüfsumme. Bewahren Sie die abgewiesene Antwort auf. Nur die ursprüngliche Rolle korrigiert ihre Entscheidung. Verschieben Sie keine alte Antwort auf eine neue Minute.
- **Akte oder Beleg fehlt.** Prüfen Sie Empfänger, Kanalverzögerung, eigene Kopien, Zugriff, Bestätigung, Rückkehr und Belegzeit. Berücksichtigen Sie die Zeit nach dem letzten Fenster und noch laufende Zustellungen. Im Einzeltest schweigen andere Rollen.
- **Vor der Übergabe.** Importieren Sie eine gesicherte Kopie erneut. Prüfen Sie die Beispielzeiten und den Auswertungsstand. Trennen Sie das freigegebene deidentifizierte Szenario, die geschützte Variantenübersicht und Berichte sowie die private Originalsitzung. Dokumentieren Sie Beobachtungsende, offene Fragen und Grenzen der Wiederholung.
