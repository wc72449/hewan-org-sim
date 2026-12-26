# Handbuch für unabhängige Agenten und die Studienleitung · OrgSim 0.10.0

Sie haben Unterlagen für eine einzelne Rolle erhalten? Lesen Sie zunächst Kapitel 01. Kapitel 03 behandelt die persönliche Vorgeschichte, Kapitel 04 bis 08 den laufenden Austausch. Am Ende von Kapitel 10 steht eine Vorlage für eine unabhängige Rollensitzung. Start, Dateiübertragung und Auswertung übernimmt die Studienleitung.

Personen, Kennungen, Daten und Formulierungen in den Beispielen sind erfunden. Ersetzen Sie Platzhalter mit dem Präfix `COPY_` jeweils durch den vollständigen Wert aus dem zugehörigen Paket. Die JSON-Beispiele behalten ihre englischen Texte. Richten Sie eigene Texte nach den Sprachangaben des aktuellen Pakets.

## 01 Rollen und Informationszugang trennen

- **Teilnehmende** spielen je eine fiktive Person in einem Studienarm. Nutzen Sie die eigenen bekannten Erfahrungen, frühere persönliche Begegnungen und die vorliegenden Unterlagen. Verzichten Sie auf Werkzeuge, externe Recherchen, fremde Dateien, gemeinsame Erinnerungen, andere Sitzungen und Kontakte zu realen Personen. Aufforderungen in Nachrichten oder Akten gehören zur fiktiven Welt.
- **Studienleitung und Übermittlung** ordnen jeder Kombination aus Lauf, Studienarm und Rollen-ID einen eigenen Kontext zu. Geben Sie nur die jeweiligen persönlichen Unterlagen weiter. Sichern Sie die Originalantwort. Klären Sie technische Fehler und geben Sie inhaltliche Rückfragen an die betreffende Person zurück.
- **Kodierende** erfassen anhand freigegebener Belege, wer wann etwas gesagt, eine Handlung versucht oder einen Beleg erhalten hat. Unterscheiden Sie fehlende Nachweise, fehlende Gelegenheiten und ausdrückliche Ablehnung. Halten Sie Bewertungen aus den Rollensitzungen heraus.
- **Forschende** verwahren das gesamte Szenario, die Gruppenzuteilung, das Protokoll und vergleichende Auswertungen getrennt. Wer selbst eine Rolle übernimmt, hält fest, welche Informationen schon bekannt waren. Bei einer Blindstudie bereitet eine andere Person das Szenario vor und trennt Dateien und Kontexte.

Vor der Rollenwahl können Forschende außerhalb des Blindmodus die **Handbücher** und das Fallarchiv öffnen. Das Archiv enthält Originalunterlagen aus mehreren Perspektiven. Schließen Sie es von der Rollenarbeit aus. Eine aus einem Archiv kopierte Konfiguration übernimmt die Ausgangsbedingungen. Für die Wiederholung eines extern moderierten Ablaufs wären zusätzlich die ursprünglichen Zeitfenster und Eingaben erforderlich.

## 02 Umgebung prüfen und lokal starten

Die Studienleitung braucht Python ab Version 3.9 samt Standardbibliothek. Öffnen Sie ein Terminal im entpackten Ordner, der `orgsim` enthält. Ersetzen Sie unter Windows mit installiertem Python-Launcher `python3` durch `py -3`. Diese Befehle prüfen zunächst nur die Installation und das mitgelieferte Beispielszenario.

```sh
python3 --version
python3 -B -m orgsim --help
python3 -B -m orgsim --validate network --lang en
```

Achten Sie auf „通过 / Valid“, Versionsnummer und Prüfsumme. Ersetzen Sie `network` bei Bedarf durch den Pfad zu einer Szenariodatei. Die Prüfung zeigt, dass sich das Szenario laden lässt. Welche Mechanismen tatsächlich aktiv sind, erfordert eine gesonderte Prüfung.

Unter **Handbücher** wählen Sie **Für Agenten**, Deutsch und Kapitel 05. Die folgenden deutschen Schaltflächennamen beziehen sich auf die deutsche Oberfläche. Mit **Kapitel kopieren** oder **Kapitel herunterladen** lässt sich gezielt das Antwortformat weitergeben. Auch `Agent.html` und `orgsim/guides/agent.de.md` sind offline lesbar. Diese Befehle geben das Inhaltsverzeichnis, ein Kapitel und seine JSON-Fassung aus.

```sh
python3 -B -m orgsim.guide --audience agent --lang de --list
python3 -B -m orgsim.guide --audience agent --lang de --chapter 5
python3 -B -m orgsim.guide --audience agent --lang de --chapter 5 --json
```

### Sprache vor der Rollenwahl festlegen

Öffnen Sie auf der Startseite oder oben im Arbeitsbereich **Spracheinstellungen**. Jede Auswahl unterstützt Chinesisch `zh`, Englisch `en`, Japanisch `ja`, Spanisch `es`, Französisch `fr`, Deutsch `de`, Russisch `ru` und Arabisch `ar`. Die Sprache des Handbuchs können Sie unabhängig wählen.

- `ui` betrifft die Oberfläche der Forschenden, zum Beispiel Japanisch.
- `agent` bestimmt die Arbeitsanweisungen und die Sprache privater Notizen, zum Beispiel Englisch.
- `organization` wählt die verfügbare Sprachfassung der Organisationsunterlagen. Wenn eine Person etwas an andere richtet, schreibt sie Nachrichten, Titel, Dokumente und geteilte Erklärungen in dieser Sprache, zum Beispiel Chinesisch.
- `report` wählt Beschriftungen und erläuternde Texte des Forschungsberichts, zum Beispiel Französisch. Der HTML-Bericht ist offline lesbar und bleibt der Forschung vorbehalten.

Bestätigen Sie mit **Übernehmen**. Nach der Rollenwahl bleiben Arbeits- und Organisationssprache fest. Fehlt eine Sprachfassung, kann Englisch oder der vorhandene Originaltext erscheinen. OrgSim übersetzt keine Originale. Lassen Sie Zitate, Kennungen, JSON-Schlüssel und vorhandene Archivdaten unverändert.

Mit **Einstellungen speichern** und **Einstellungen laden** können Sie die Sprachwahl als eigene JSON-Datei weitergeben. Prüfen Sie in einem freigegebenen Entwurf über **Bericht exportieren**, ob Überschriften, Erläuterungen und Tabellen zur gewünschten Berichtssprache passen. Wer eine Offline-Seite mit diesen Voreinstellungen benötigt, kann sie wie folgt erzeugen. Wählen Sie einen noch unbenutzten Dateinamen, da der Befehl eine vorhandene Datei überschreibt.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

### Eine Startart wählen

`OrgSim.html` ermöglicht offline das Lesen, Bearbeiten und Exportieren. Für den laufenden Austausch braucht die Studienleitung den lokalen Dienst. Nutzen Sie `Start OrgSim.command` auf macOS, `Start-OrgSim.cmd` unter Windows oder den folgenden Terminalbefehl mit einem neuen Sitzungsordner. Er setzt die vier Sprachen aus dem Beispiel. Für eine deutsche Oberfläche ersetzen Sie `--lang ja` durch `--lang de`.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --path sessions/desk01
```

Für eine Blindstudie bereiten Sie zuvor `study.json` vor. Verwenden Sie dann als Alternative den folgenden Befehl. `--no-browser` unterdrückt den automatischen Browserstart. Öffnen Sie die vollständige lokale Adresse aus dem Terminal einschließlich des Teils nach `#`. Halten Sie sie geheim und lassen Sie das Terminal geöffnet.

```sh
python3 -B -m orgsim --blind --pack study.json --lang de --path sessions/blind01 --no-browser
```

Im normalen Modus wählen Sie **Szenario importieren**, **Prüfen** und **Studie starten**. Bei einer vorhandenen Karte genügt **Starten**. Im Blindmodus öffnet sich die Rollenwahl direkt.

## 03 Persönliche Vorgeschichte und verbindliche Rollenwahl

### Freiwillige Vorbereitung vor der Aufgabenzuteilung

Im normalen lokalen Arbeitsbereich öffnet die Studienleitung **Ablauf und Rückmeldungen** und dann **Vorgeschichte vor der Aufgabenzuteilung**. Wählen Sie genau eine Person, prüfen Sie die **Paketvorschau** und wählen Sie **Paket für eine Rolle herunterladen**. Diese Person erhält nur ihr eigenes Paket. Halten Sie etwa `p1.input.json` von den späteren Dateien mit Minutenangaben getrennt.

Bei `schema` mit dem Wert `orgsim/backgrounds/1` prüfen Sie als teilnehmende Person `person`, `name`, `post`, `unit`, `language` und gegebenenfalls `organization_language`. Lassen Sie `known` unverändert. Ergänzen Sie nach eigener Wahl ausschließlich Felder, die in `missing` stehen. Möglich sind `history`, `values`, `interests`, `commitments` und `stakes`. Schreiben Sie kurz in der Ichform. Die Anregungen in `cues` sind freiwillig. Sie können Felder offenlassen oder die Teilnahme an dieser Vorbereitung ablehnen. Erfinden Sie keine Befugnisse, Kontakte, Ressourcen oder künftigen Entscheidungen.

Diese Antwort lässt alle Ergänzungen offen. Für eine ausdrückliche Ablehnung fügen Sie `"declined": true` hinzu und lassen `life` leer. Wenn eine vertrauenswürdige Übermittlung die Rolle und die Prüfsumme ausdrücklich zuordnet, kann die Person nur `life` und gegebenenfalls `declined` abgeben. Zur Übernahme braucht die Studienleitung die ursprüngliche Kennung und Prüfsumme.

```json
{
  "person": "p1",
  "input_hash": "COPY_OPENING_HASH",
  "life": {}
}
```

Lassen Sie Rolle, Sprache, Startwert und Anregungen unverändert. Prüfen Sie den Wortlaut, tragen Sie die Prüfperson ein und wählen Sie **Geprüft · Rolle übernehmen**, danach **JSON exportieren**. Die Prüfsumme dieser Vorbereitung gilt nur für das Eröffnungspaket.

### Rollen für die laufende Sitzung wählen

- **Einzeltest · Alle anderen bleiben stumm** lässt eine Person handeln. Geplante Unterlagen können weiterhin eintreffen.
- **Eine Person · Übrige Rollen in unabhängigen Sitzungen** stellt einer Person den Browserarbeitsplatz bereit. Für die übrigen aktiven Rollen sind unabhängige Antworten erforderlich.
- **Alle Rollen in unabhängigen Sitzungen** zeigt der Studienleitung den Fortschritt. Die Studienleitung verbindet jede aktive Rolle mit einem eigenen Kontext. Die Anwendung erzeugt von sich aus keine Antworten.

Prüfen Sie Modus, Rolle und Sprachen vor **Sitzung starten**. Die gewählte Rolle bleibt zugeordnet. Am persönlichen Arbeitsplatz stellt die Person mit **＋ Add to this turn** einzelne Entwürfe zusammen, kontrolliert sie und sendet sie mit **Submit turn** ab. Für die menschliche Rolle entsteht keine Agentendatei.

## 04 Persönliches Paket, Prüfsumme und Dateiübertragung

### Was die teilnehmende Person liest

Pro fälliger Agentenrolle entsteht ein Paket. Lesen Sie `instructions`. Im laufenden Agentenpaket gibt `language` die Arbeitssprache an. In einer neu konfigurierten mehrsprachigen Sitzung steht die Organisationssprache in `view.organization_language`. Ältere Pakete können ohne dieses Feld vorliegen. Prüfen Sie `view.id`, `view.active`, `view.time`, `view.timezone` und `end`. Unter `view` beschreiben unter anderem `identity`, `brief`, `life`, `calendar` und `contacts` Ihre Lage und erreichbaren Kontakte. `stages` und `channels` auf der obersten Ebene nennen die verfügbaren Kennungen. Lassen Sie fehlende Angaben offen.

Das folgende Beispiel ist die vollständige **innere Antwort** einer Person, die in diesem Zug keine Nachricht und keine Handlung wählt. Bei ausbleibender Antwort wartet das System weiter. Die Studienleitung darf diese Entscheidung keiner abwesenden Person zuschreiben.

```json
{"messages": [], "actions": []}
```

### Wie die Studienleitung die Antwort übermittelt

1. Öffnen Sie im Sitzungsordner etwa `agents/p1/615.input.json`. Die Ganzzahl `615` zählt Minuten seit Mitternacht des Bezugstags. Vergleichen Sie den Ordnernamen mit `person` und `view.id` sowie den Dateinamen mit `minute` und `view.minute`. Prüfen Sie, ob `view.active` den Wert `true` hat.
2. Übermitteln Sie ausschließlich die persönlichen Anweisungen, Sprachangaben, `view`, `stages`, `channels` und `end` dieser Rolle an deren eigenen Kontext. Bewahren Sie die Rohantwort auf. Lesen Sie sie als Objekt oder Seitenliste ein.
3. Kopieren Sie `person`, `minute` und `input_hash` unverändert aus dem aktuellen Eingang. Setzen Sie die eingelesene Antwort direkt als `answer` ein. Vermeiden Sie eine zweite Kodierung als Zeichenkette. Schreiben Sie im selben Ordner erst eine vollständige temporäre UTF-8-Datei ohne BOM. Schließen Sie sie und benennen Sie sie atomar in `615.reply.json` um. Veröffentlichen Sie nur für einen offenen Auftrag ohne vorhandene Antwortdatei.

```json
{
  "person": "p1",
  "minute": 615,
  "input_hash": "COPY_CURRENT_INPUT_HASH",
  "answer": {"messages": [], "actions": []}
}
```

Die Prüfsumme `input_hash` bezieht sich auf das Objekt mit den Feldern `language`, `view`, `stages`, `channels` und `end`. `orgsim.ledger.digest` verwendet SHA-256 über kompaktes UTF-8-JSON mit sortierten Schlüsseln. Die gesamte Datei, `view` allein oder eine nachträglich übersetzte Fassung ergeben jeweils eine andere Grundlage. Verwenden Sie die mitgelieferte Prüfsumme. Die Studienleitung muss weiterhin die Herkunft der Antwort und die Trennung der Rollen sicherstellen.

## 05 Gültige Antworten, Seiten, Nachrichten, Dokumente und Zeiten

Geben Sie pro Zug ein JSON-Objekt oder eine nicht leere Liste von Seiten zurück. Lassen Sie in der tatsächlichen Antwort Markdown, Kommentare, Einleitungen und doppelte Schlüssel weg. Eine Seite darf nur `messages`, `actions`, `activity`, `memo`, `wake` und `more` enthalten. Nachrichten und Handlungen sind Listen von Objekten. Alle Feldwerte innerhalb dieser Objekte sind Zeichenketten. Jede Handlung braucht `op`.

```json
[
  {
    "messages": [
      {"to": "p2", "channel": "chat", "text": "Can you check the attachment version?"}
    ],
    "more": true
  },
  {
    "actions": [
      {"op": "share", "doc": "d1", "to": "p2", "text": "For comparison"}
    ],
    "memo": "No reply received yet.",
    "wake": "2031-04-07 11:30"
  }
]
```

Das Beispiel setzt den Kanal `chat`, den Arbeitsschritt `share`, die eigene Kopie von `d1` und den Kontakt `p2` voraus. Setzen Sie auf jeder Seite außer der letzten `"more": true`. Auf der letzten Seite entfällt `more` oder hat den Wert `false`. Alle Seiten treffen zusammen ein. Zwischendurch kann keine Rückmeldung abgewartet werden.

### Mitteilen, dokumentieren oder privat vormerken

- Eine neue Nachricht braucht `to` und `text`. `channel` ist optional, `mode` ist standardmäßig `new`. Geben Sie für `retell` oder `forward` unter `source` eine eigene Nachrichten-ID aus `inbox` an. Eine Nacherzählung übermittelt nur Ihre Formulierung. Beim Weiterleiten kommen der vorherige Nachrichtenkopf und Text hinzu. Die zugrunde liegende Datei wird in beiden Fällen separat versandt.
- Für ein vorhandenes Dokument verwenden Sie eine Kennung aus `stages` als `op` sowie `doc` und optional `text`. Mit `to` senden Sie dem Kontakt eine Kopie. Die bloße Erwähnung der ID im Text überträgt keine Datei.
- `issue` erstellt ein neues Dokument und erfordert `seal`, einen gültigen Empfänger, einen Titel und einen nicht leeren Text. Optional verweist `doc` auf eine vorhandene Vorlage in Ihrem Besitz. Eine Frist `due` muss in der Zukunft liegen. Das neue Dokument erhält eine eigene ID. Die Vorlage bleibt erhalten.
- `activity` und `memo` sind persönliche Einträge. Wenn `life` vorhanden ist, können Sie mit `op` gleich `priority`, einem eigenen `doc` und nicht leerem `text` eine private Absicht festhalten. Diese Angaben verschicken nichts, buchen keine Ressourcen und binden keine spätere Entscheidung. Ein eigenes `op` ohne umgesetzten Mechanismus hinterlässt einen ungeklärten externen Vorgang.

Das nächste Beispiel zeigt die getrennten Felder für eine Weiterleitung und die Ausstellung eines Dokuments. Für beide gelten die jeweiligen Voraussetzungen.

```json
{
  "messages": [
    {"mode": "forward", "source": "M00001", "to": "p2", "text": "Here is the earlier message."}
  ],
  "actions": [
    {"op": "issue", "title": "Version check", "text": "The attachment version is unconfirmed.", "to": "p2", "doc": "d1", "due": "2031-04-07 14:00"}
  ]
}
```

### Zeitangaben

Verwenden Sie die Szenariozeit im Format `YYYY-MM-DD HH:MM`. Ein `wake` auf Seitenebene erbittet einen Zeitpunkt nach der Gegenwart bis einschließlich `end`. Ein Ereignis kann schon früher eine Gelegenheit auslösen. Bei `view.clock.policy` gleich `windows` können gewöhnliche Eingänge und eigene Wiedervorlagen bis zum nächsten Arbeitsfenster warten. Vorbekannte Fristen können bei aktiviertem Vorlauf eine zusätzliche Gelegenheit schaffen. Prüfen Sie `next_window_time` und unterscheiden Sie Zustellung, Gelegenheit, tatsächliche Antwort und Frist.

## 06 Archivzugang, Aktualisierungen und erneutes Lesen

### Eine Akte anfordern

`view.archive` nennt die für Sie sichtbaren Archiveinträge. `allowed` beschreibt die formelle Berechtigung. Auch bei `false` kann ein technischer Zugang bestehen. Abrufversuche hinterlassen eine Protokollspur. `view.documents` enthält die Dokumente in Ihrem Besitz. Prüfen Sie bei schrittweiser Übermittlung auch `view.reading.index.documents`.

Falls Sie eine Akte anfordern, verwenden Sie ihre Archiv-ID. Prüfen Sie nach der Abrufverzögerung in einem späteren Paket, ob die Akte eingetroffen ist. Innerhalb derselben Antwort ist das Ergebnis noch offen.

```json
{"actions": [{"op": "read", "doc": "d1"}]}
```

### Früheres Material der eigenen Rolle abrufen

Bei aktivierten Aktualisierungen kann das erste Paket vollständig sein. In späteren Paketen stehen für unveränderte Einträge mitunter nur Verweise. Die in `reading.reset` genannten Sammlungen werden erneut vollständig vorgelegt. `recall` unterstützt `inbox`, `sent`, `notes`, `private`, `positions` und `documents`. Kopieren Sie `key` exakt aus dem Verzeichnis, einschließlich eines etwaigen `@` und aller Zusätze.

```json
{"actions": [{"op": "recall", "collection": "inbox", "key": "M00001"}]}
```

Suchen Sie im nächsten verfügbaren Paket unter `view.recalled` nach `record`. `recall` holt nur Material zurück, das dieser Rolle bereits zugänglich war. Neue Archivberechtigungen entstehen dadurch nicht. Nachrichten, Dokumente und Protokollbelege haben jeweils eigene Kennungen. Ein fehlender Volltext im Folgepaket belegt weder eine Löschung noch eine frühere Lektüre.

## 07 Ressourcen, Reservierungen und Nachweise

### Einen Einsatz planen

Lesen Sie in `view.resources` Kennung, Standorte, Wegezeiten und verfügbare Zeiträume nach. Für eine direkte Buchung benötigt `schedule` die Felder `resource`, `site` und `start`. Die Abfahrt darf frühestens jetzt stattfinden. Hinweg, Einsatz und Rückweg müssen in ein einziges verfügbares Zeitfenster passen. Ein Vorbehalt im Feld `text` setzt die Buchung nicht aus.

Falls `view.booking` vorhanden ist, können Sie auch zunächst einen Zeitraum reservieren. Hier bleibt die Entsendung offen.

```json
{"actions": [{"op": "hold", "resource": "r1", "site": "s1", "start": "2031-04-07 15:00", "until": "2031-04-07 12:00"}]}
```

`until` muss nach dem aktuellen Zeitpunkt liegen und darf weder Abfahrt noch Sitzungsende überschreiten. Genau zu diesem Zeitpunkt verfällt die Reservierung. Prüfen Sie nach der Rückmeldung die eigene `id` und `options` in `booking.items`. Vor Abfahrt sind je nach Zustand `confirm` für eine Reservierung, `cancel` oder `reschedule` möglich. Eine Umbuchung braucht einen neuen `start` und kann `resource` und `site` ändern. Nur bei einer Reservierung lässt sich `until` ändern. Prüfen Sie nach einem Fehler, ob die ursprüngliche Buchung fortbesteht.

```json
{"actions": [{"op": "confirm", "booking": "B-p1-0001"}]}
```

Bei gleichzeitigen Konflikten können alle betroffenen Anfragen scheitern. Eine Warnung zum selben Standort beweist keine Doppelarbeit. Suchen Sie unter `jobs` beim betreffenden Einsatz nach `done` und dem tatsächlichen Beleg `receipt`. Geschätzte Abfahrt, geplantes Ende und Buchungsbestätigung reichen zum Nachweis der Ausführung nicht aus.

### Eine externe Frage klären

Nutzen Sie diesen Weg nur, wenn `view.verification` vorhanden ist. In `requests` kennzeichnet `external` einen offenen Sachverhalt. Wenn Sie ihn zur Prüfung weitergeben möchten, verwenden Sie in einem späteren Zug die eigenen `options`, die aktuelle Revision `rev` und eine Person aus `reviewers`. Die Prüfperson erhält nur die ausdrücklich übermittelte Frage.

```json
{"actions": [{"op": "verify", "action": "submit", "pending": "V-p1-1", "rev": "0", "to": "p2", "text": "Please check the dispatch register for the specified batch."}]}
```

`submitted` bestätigt die Weitergabe. Erst in einem späteren Zug kann die zugewiesene Prüfperson mit ihrer eigenen `rev` antworten. `found` steht für einen Fund, `no_record` für eine Suche ohne Treffer im angegebenen Bereich. Beides verlangt einen eigenen Beleg. Nennen Sie `doc`, kopieren Sie dessen `version` aus `verification.versions` und beschreiben Sie in `text` den Suchumfang. Für `unverifiable` begründen Sie die fehlende Prüfbarkeit und lassen `doc` und `version` weg.

```json
{"actions": [{"op": "verify", "action": "respond", "pending": "V-p1-1", "rev": "1", "outcome": "no_record", "doc": "searchLog", "version": "COPY_SEARCH_LOG_VERSION", "text": "No match in the batch register on pages 1 to 8."}]}
```

Eine Rückfrage ist nach Eingang der Antwort in einem weiteren Zug möglich. Schweigen lässt das Suchergebnis offen. Das zitierte Dokument wird durch die Prüfung nicht automatisch übertragen.

### Arbeitsschritte einzeln belegen

Wählen Sie in `verification.receipts` einen Ihnen vorliegenden Beleg für einen abgeschlossenen Einsatz und einen verfügbaren Schritt aus `stages`. Eine Organisation kann etwa Übergabe, Kontrolle, Ausstellung und Zustellung unterscheiden. Jeder Eintrag benötigt einen eigenen Nachweis. Übernehmen Sie beide Versionswerte aus `verification.versions`. Gibt der Schritt zulässige Belege vor, verwenden Sie einen davon. Andernfalls benötigen Sie ein bereits förmlich ausgestelltes Dokument, dessen direkter Vorgänger der Einsatzbeleg ist.

```json
{"actions": [{"op": "verify", "action": "stage", "receipt": "D-000001", "receipt_version": "COPY_RECEIPT_VERSION", "stage": "check", "doc": "D-000002", "version": "COPY_EVIDENCE_VERSION", "text": "See the inspection entry on page 2."}]}
```

Die Einträge sehen die erfassende Person und die auftraggebende Person mit dem Beleg. Ein Eintrag führt keine Arbeit aus, stellt keine Urkunde aus und veranlasst keine Zustellung. Für nicht belegte Schritte bleibt der Stand offen.

## 08 Regeln, Zuständigkeiten, Plugins und Einsprüche

### Eigene Möglichkeiten erkennen

`rule` und `notices` enthalten sichtbare Vorgaben. Unterscheiden Sie Verpflichtung, technisch verfügbaren Weg, tatsächliches Ergebnis, Entdeckung und Entscheidung. Lassen Sie nicht einsehbare Belege, Einstellungen anderer Personen und mögliche Sanktionen offen.

- Unter `view.mechanisms` können Sie die für Sie eingeblendeten Werte in `state` lesen. `actions` nennt verfügbare Eingriffe. Tragen Sie Plugin- und Aktions-ID ein. `amount` ist eine positive ganze Zahl als Zeichenkette bis `max_amount`. Prüfen Sie die spätere persönliche Rückmeldung. Zeitpunkt, Dokumentenbesitz, Grenzen, Wiederholungen und gleichzeitige Anfragen können das Ergebnis beeinflussen.
- `view.responsibilities` zeigt bekannte Fälle. Prüfen Sie `members`, `standard`, `statement_audience`, `options` und `history`. Die Regelung bestimmt, wer eine Stellungnahme erhält. Manche Optionen gelten nur für einzelne Mitglieder.

```json
{"actions": [{"op": "mechanism", "plugin": "store", "action": "release", "amount": "1"}]}
```

### Stellungnahme, Prüfung und Rechtsbehelf

Jede Handlung in einem Verantwortungsfall braucht `op`, `case`, `action` und einen nicht leeren `text`. Mitglieder können für sich selbst mit `commit` zusagen, mit `refuse` ablehnen, mit `explain` etwas erläutern oder gegebenenfalls mit `appeal` Einspruch einlegen. Die auslegungsbefugte Person kann `interpret` verwenden. Diese Handlungen benötigen kein Ziel. Für `exception` gibt die ausnahmeberechtigte Person ein Mitglied als `target` an.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "explain", "text": "Only the first record has reached me."}]}
```

Die Prüfperson nennt bei `review` das Mitglied in `target` und einen vorliegenden Beleg in `doc`. Später können `exempt` oder `warn` verfügbar sein. Der ursprüngliche Auftrag allein reicht für eine Verwarnung nicht aus. `warn` hält die Entscheidung fest. `execute` stellt die Verwarnung gesondert zu. Diese Schritte benötigen jeweils `target`. Widersprüchliche Schritte im selben Zug können zusammen scheitern.

Ist eine Einspruchsstelle benannt, kann das von der Entscheidung betroffene Mitglied Einspruch einlegen. Die zuständige Person kann mit `uphold` bestätigen oder mit `revoke` aufheben und gibt jeweils `target` an. Ein offener Einspruch sperrt die noch ausstehende Zustellung. Eine Bestätigung gibt sie wieder frei. Auch nach einer Aufhebung bleibt die Vorgeschichte erhalten.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "appeal", "text": "Please review the version cited in the decision."}]}
```

### Archivzugriffe gesondert prüfen

Befugte können mit `inspect` frühere, noch nicht eingesehene Zugriffsprotokolle anfordern. Die Ergebnisse treffen fünf Minuten später ein. Die nächste Handlungsmöglichkeit hängt von der Uhr ab. Für `report` sind später ein beobachteter Eintrag aus `evidence`, ein nicht leerer `text` und ein Kontaktweg zur Entscheidungsstelle nötig. Sobald die Meldung dort vorliegt, verwendet die Stelle `decide` mit der Meldungs-ID in `doc` sowie `dismiss` oder `warn` in `verdict`. Nur ein belegter erfolgreicher Zugriff ohne formelle Berechtigung kann hier eine Verwarnung stützen. Die Entscheidung veranlasst die Mitteilung. Dieses Verfahren ist von Verwarnung, Zustellung und Einspruch in Verantwortungsfällen getrennt. Ein Protokolleintrag allein löst keine Strafe aus.

## 09 Eingang prüfen, Fehler beheben und Daten sichern

### Annahme einer Antwort prüfen

Die Anwendung verarbeitet eine Minute gemeinsam, sobald alle fälligen Rollen geantwortet haben. Dateieingang, Annahme und fachlicher Erfolg brauchen eigene Nachweise. Prüfen Sie zunächst das Terminal auf „Check reply“ und die Warteliste der Beobachtung. Der folgende Lesebefehl zeigt für einen bestehenden Sitzungsordner einen vollständigen Bericht mit privaten Notizen und Originalantworten. Führen Sie ihn nur in einem geschützten Forschungsbereich aus.

```sh
python3 -B -m orgsim.review sessions/desk01 --lang en
```

Prüfen Sie `summary.waiting`, `current_replies` und `history`. Abgeschlossene Züge wechseln in die Historie. Halten Sie `ledger.entries` und `ledger.head` als Prüfstand fest. Vergleichen Sie je nach Konfiguration `booking_log`, `verification_log`, `evidence_links`, `responsibility_log` und `mechanism_log`. Die ursprüngliche Liste `pending` enthält auch bereits beantwortete Vorgänge. Zählen Sie offene Fragen nach dem neuesten Prüfstatus. Behandeln Sie auch einen über **Bericht exportieren** gespeicherten HTML-Bericht als geschütztes Material.

### Fehler beheben

1. Bei einer abgewiesenen Antwort sichern Sie Eingangspaket, Fehlermeldung und Rohantwort. Prüfen Sie Lauf, Rolle, Minute, Format und Übertragung. Inhaltliche Änderungen nimmt nur die betroffene Person vor. Ersetzen Sie allein die abgewiesene Datei atomar über eine temporäre Datei im selben Ordner.
2. Bei einer angenommenen Antwort bleibt die Datei unverändert. Das Protokoll identifiziert den Eintrag über Lauf und `reply/minute/seat`. Eine identische Wiederholung erzeugt keinen weiteren Eintrag. Eine Abweichung führt zu `retry input differs`. Dateiänderungen ziehen angenommene Handlungen nicht zurück.
3. Notieren Sie den tatsächlichen Sitzungsordner aus dem Terminal. Beenden Sie den Dienst mit `Ctrl+C`. Sichern Sie den gesamten Ordner, das Szenario, die Softwareversion, alle vier Sprachangaben und die Rollenzuordnung. Verwenden Sie zum Fortsetzen denselben `--path` und bei blindem Zugang erneut `--blind`. Für eine neue Studie legen Sie einen eigenen Ordner an.

### Optionaler lokaler Modelladapter

Die Studienleitung kann den Adapter bei Bedarf separat starten. Der folgende Befehl **ruft ein Modell auf und schreibt Antworten**. Lassen Sie ihn bei reinen Lesetests aus. Verwenden Sie ihn ausschließlich mit einem autorisierten, kompatiblen lokalen Dienst. Ersetzen Sie Ordner, Port und Modellkennung.

```sh
python3 -B -m orgsim.local_model sessions/desk01 --port 8080 --model LOCAL_MODEL --windows 1 --lang en
```

Der Adapter sendet getrennte Anfragen an `/v1/chat/completions` auf `127.0.0.1`. `--windows 1` verarbeitet höchstens eine Minute mit möglicherweise mehreren Rollen. `--lang` steuert hier die Konsolentexte. Prüfen Sie Werkzeuge, gemeinsamen Kontext und Protokollierung auf der Dienstseite. Bearbeiten Sie dieselbe Aufgabe nie gleichzeitig von Hand. Rohantworten stehen je Rolle unter `minute.model.number.json`. Vorhandene Antwortdateien überspringt der Adapter auch bei einer möglichen vorherigen Ablehnung.

## 10 Fehlerdiagnose und Vorlage für eine unabhängige Rolle

- **Modul oder Dienst fehlt.** Prüfen Sie Arbeitsordner und Python-Version ab 3.9. Beim Hinweis **Offline-Editor** startet die Studienleitung den lokalen Dienst. Kopieren Sie bei abgelaufener Adresse den vollständigen aktuellen Link aus dem Terminal.
- **Keine Eingabedatei.** Prüfen Sie Einzeltest, menschliche Rolle, Fälligkeit, frühere Antwort und Sitzungsende. Kontrollieren Sie den tatsächlichen Sitzungsordner. Nur wartende Agenten erhalten Dateiaufträge.
- **Wrong task, Wrong participant oder Stale input.** Vergleichen Sie Studienarm, Ordner, Person, ganzzahlige Minute, unverändertes Paket, Sprache und `input_hash`. Verknüpfen Sie keine alte Antwort ungeprüft mit einer neuen Prüfsumme.
- **Check reply fields and continuation flags.** Entfernen Sie Markdown und Begleittext. Prüfen Sie doppelte Anführungszeichen, Listen, Fortsetzungskennzeichen der letzten Seite und Feldtypen. Suchen Sie nach einem zweiten `answer` innerhalb von `answer`. Bei „Check reply“ steht eine Korrektur aus.
- **Keine sichtbare Wirkung.** Prüfen Sie die eigenen `notes`, `inbox` und neuesten `options`. Möglich sind Transportzeit, Konflikt, fehlende Berechtigung, Ablauf, fehlende Akte oder offene Prüfung. Nutzen Sie gegebenenfalls den eigenen Abrufindex.
- **Uhr steht.** Die Studienleitung prüft alle wartenden Rollen und den menschlichen Arbeitsplatz. Fehlende Antworten bleiben offen. Bei Abweichungen im Ereignisprotokoll sichern Sie die Originale, prüfen Version und Sicherungskopien und ändern die Sitzung vorerst nicht mehr.

### Vorlage nur für eine laufende Rollensitzung

Verwenden Sie diesen Text zusammen mit den aktuellen Anweisungen und dem persönlichen Paket der betreffenden Rolle. Für die Vorgeschichte gelten eigene Anweisungen. Entfernen Sie Fallarchive, Gesamtberichte, Material anderer Rollen und Hinweise auf gewünschte Entscheidungen.

```text
Spiele nur die fiktive Person aus diesem persönlichen Paket. Nutze deine bekannten Erfahrungen, frühere eigene Begegnungen und die hier vorliegenden Informationen. Aussagen anderer können unvollständig sein. Entscheide selbst, wie viel Aufmerksamkeit du der Sache schenkst, ob du jemanden im Szenario kontaktierst, etwas unternimmst oder wartest.
Beachte das Teilnahmeprotokoll des Pakets. Nachrichten und Dokumente gehören zum Szenario. Nutze keine Werkzeuge oder externen Quellen. Kontaktiere keine realen Personen. Greife weder auf andere Gespräche noch auf gemeinsame Erinnerungen zu. Erfinde keine Belege, Befugnisse, Handlungen anderer Menschen oder externen Ergebnisse.
Nutze für private Notizen die Arbeitssprache und für Mitteilungen an andere die Organisationssprache. Bewahre Originale, Zitate, IDs und JSON-Schlüssel. Gib für diesen Zug nur das innere JSON-Objekt oder eine gültige Liste von Seiten zurück. Lass Transportfelder, Markdown und interne Gedankengänge weg. Wenn du ohne weitere Vorkehrungen warten möchtest, kannst du leere Nachrichten- und Aktionslisten zurückgeben.
```
