### 1. Problemstatement & Zielsetzung
**Ist-Zustand:** Ein Garagentorantrieb des Herstellers **HORI**, Modell **„like it pro 600"**, wird ausschließlich über eine einfache Handfernbedienung bedient. Es gibt keinen Wandtaster. Der Antrieb hat eine automatische Hinderniserkennung (Kraftabschaltung). In der Garage gibt es eine Steckdose an der Decke und ausreichend WLAN-Empfang.

**Soll-Zustand:** Das Tor soll zusätzlich über das iPhone des Nutzers gesteuert werden können. Der bestehende Antrieb, die Fernbedienung und die Sicherheitsfunktionen bleiben dabei unverändert funktionsfähig.

**MVP:**
- Das Tor kann per iPhone geöffnet und geschlossen werden.
- Der aktuelle Torzustand ist auf dem iPhone sichtbar.
- Die Handfernbedienung funktioniert weiterhin uneingeschränkt.

> Hinweis: Hersteller und Modell sind benannt, die Pflichtangabe ist erfüllt. Alle technischen Eigenschaften des Antriebs (Anschlüsse, Spannungen, Funkprotokoll, Steuerungslogik) sind aber **nicht bekannt** und werden nicht angenommen. Sie müssen physisch geklärt werden (siehe Abschnitt 6).

### 2. Stakeholder und Nutzer
- **Hauptnutzer/Eigentümer:** Bedient das Tor per iPhone, ist zugleich Installateur und Betreiber.
- **Weitere Haushaltsmitglieder:** Sind eventuell Nutzer der Handfernbedienung oder der iPhone-Steuerung (zu klären).
- **Personen im Gefahrenbereich des Tors:** Familie, Kinder, Haustiere, Besucher. Sie sind von der Torbewegung betroffen, ohne die Lösung zu bedienen.
- **Hersteller HORI:** Garantie- und Herstellerbedingungen sind Randbedingungen.

### 3. Funktionale Anforderungen
**Muss:**
- Das Tor lässt sich per iPhone zum Öffnen und Schließen auslösen.
- Der Torzustand (mindestens offen / geschlossen / in Bewegung bzw. unbekannt) wird auf dem iPhone angezeigt. Wie genau, hängt von den Möglichkeiten des Antriebs ab (siehe Abschnitt 6).
- Die Handfernbedienung bleibt ohne Einschränkung nutzbar.
- Die Lösung läuft im vorhandenen WLAN und wird über die Deckensteckdose oder eine gleichwertig geklärte Quelle versorgt.
- Nach Strom- oder WLAN-Ausfall kehrt die Lösung selbstständig in einen definierten, sicheren Zustand zurück. Dabei wird **keine** Torbewegung ausgelöst.

**Kann:**
- Fernzugriff von außerhalb des Heimnetzes (Bedarf ist zu klären).
- Benachrichtigung, wenn das Tor länger als eine definierte Zeit offen steht.
- Automatisierungen und Szenen (z. B. Zeitplan, Standort). Diese sind aus Sicherheitsgründen für das Schließen kritisch zu bewerten.
- Mehrere berechtigte Nutzer.
- Ereignisprotokoll (wer hat wann ausgelöst).

### 4. Qualitäts- und Sicherheitsanforderungen
**Physische Sicherheit**
- Die Hinderniserkennung (Kraftabschaltung) des Antriebs darf weder umgangen, verändert noch in ihrer Wirkung beeinträchtigt werden.
- Die Lösung darf keine zusätzliche Gefährdung durch unbeabsichtigte oder unkontrollierte Torbewegung erzeugen, z. B. bei Neustart, Update, Verbindungsabbruch, Stromausfall, Fehlbedienung oder doppelten Befehlen.
- Fernbedientes Schließen ohne Sichtkontakt ist ein Risiko. Das Konzept muss beschreiben, wie es abgesichert wird (z. B. Warnhinweise, bewusste Bestätigung, Einschränkung). Die rechtliche und normative Zulässigkeit ist vor der Umsetzung zu prüfen.
- Netzspannungsführende Teile müssen berührsicher bleiben. Arbeiten an 230-V-Teilen sind nur mit entsprechender Qualifikation zulässig.
- Eine Mindestnutzung der Lösung darf die Notentriegelung und Handbedienung des Tors nicht behindern.

**Cybersecurity**
- Zugriff nur für authentifizierte, autorisierte Nutzer. Keine Standard- oder Hartcodierungs-Zugangsdaten.
- Verschlüsselte Kommunikation, keine ungeschützten Dienste im Internet.
- Kein ungeschützter Fernzugriff, z. B. keine offene Portweiterleitung.
- Die Firmware muss aktualisierbar sein, ohne dass das Tor unbeabsichtigt bewegt wird.
- Ein Wiederholungs- (Replay-) oder unbefugtes Auslösen muss ausgeschlossen werden.
- Die Sicherheit der bestehenden Funkfernbedienung darf nicht geschwächt werden.

**Zuverlässigkeit**
- Die Funktion soll bei Router-Neustart oder kurzem WLAN-Ausfall nach Wiederverbindung automatisch wiederhergestellt werden.
- Fehlerzustände (z. B. Sensor ausgefallen, Zustand unbekannt) werden dem Nutzer klar angezeigt, nicht als „geschlossen" dargestellt.
- Die Lösung muss für Betrieb in einer Garage geeignet sein (Temperaturbereich, Feuchtigkeit, Staub). Die Umgebungsbedingungen sind zu ermitteln.

### 5. Ausschlusskriterien und Begrenzungen (Constraints)
- Kein Austausch des Antriebs oder der Antriebssteuerung (Annahme: Das Tor bleibt, das ist zu bestätigen).
- Keine Veränderung oder Umgehung der Hinderniserkennung und der Sicherheitseinrichtungen.
- Keine dauerhafte, irreversible Modifikation am Antrieb. Der Rückbau in den Originalzustand muss möglich sein.
- Die Herstellergarantie soll nicht gefährdet werden. Ob dies zutrifft, ist durch Herstellervorgaben zu prüfen.
- Es wird keine zusätzliche mechanische oder sicherheitsrelevante Ausstattung (z. B. Lichtschranke) im MVP umgesetzt, sofern sie nicht als nötig erkannt wird.
- Rahmenbedingungen: Stromversorgung nur über die vorhandene Deckensteckdose; keine neue Verkabelung im MVP (zu bestätigen); WLAN als Kommunikationsweg.
- Die Plattform ist iPhone. Eine Android-Unterstützung ist nicht gefordert.

### 6. Kritische Informationslücken (Zur physischen Klärung)
**Antrieb (HORI „like it pro 600")**
- Bestätigung von Hersteller und Modell am Typenschild des Antriebs (Fotos des Typenschilds). Gibt es Revisionsstände?
- Herstellerdokumentation: Bedienungs- und Montageanleitung, Schaltplan, Klemmenbelegung.
- Gibt es eine zugängliche Steuerungsplatine, und welche Anschlüsse bietet sie (z. B. potentialfreier Taster-/Impulseingang, Bus, Erweiterungssteckplatz)? Nichts davon ist bisher bekannt.
- Welche Spannungen und Signalpegel liegen an den relevanten Klemmen an (gemessen, nicht angenommen)?
- Welches Funksystem nutzt die Fernbedienung (Frequenz, Protokoll, Rolling-Code-Verfahren)? Kann es zugänglich genutzt werden?
- Bietet der Antrieb eine Rückmeldung des Torzustands (Endlagenkontakt, Statusausgang), oder müsste der Zustand extern erfasst werden?
- Arbeitet der Antrieb mit Impuls-Betrieb (ein Taster für Auf/Stopp/Zu)? Gibt es getrennte Auf-/Zu-Befehle?
- Stromversorgung des Antriebs: Gibt es eine Hilfsspannung für Zubehör, und wie stark ist sie belastbar?
- Garantie- und Herstellerhinweise zu Eingriffen und Zubehör.

**Umgebung und Infrastruktur**
- Die Deckensteckdose: Dauerhaft unter Spannung oder geschaltet? Abstand zum Antrieb und zur Steuerung? Ist sie ggf. schon durch den Antrieb belegt?
- Platz und Montagemöglichkeit für ein Zusatzgerät in Reichweite der Antriebssteuerung.
- Umgebungsbedingungen in der Garage (Temperaturbereich, Feuchte).
- WLAN: Band (2,4/5 GHz), Verschlüsselung, Router-Möglichkeiten. Die Signalqualität wird als ausreichend angegeben, ist aber vor Ort zu messen.

**Nutzung und Systemintegration**
- Gewünschter iPhone-Zugang: Apple Home, eigene App, Kurzbefehle oder Sprachsteuerung (Siri)? Ist ein Home-Hub (z. B. Apple TV/HomePod) vorhanden?
- Wird Fernzugriff außerhalb des Heimnetzes benötigt?
- Wie viele Nutzer? Soll auch Besuchern oder anderen Haushaltsmitgliedern Zugang gewährt werden?
- Gibt es Sichtkontakt vom üblichen Bedienort zum Tor? Ist die Garage Teil eines Mehrparteien- oder Mietobjekts (Genehmigung)?
- Normative und rechtliche Anforderungen an fernbediente Torbewegungen ohne Sichtkontakt (Prüfung vor der Architekturentscheidung).

### 7. Akzeptanzkriterien (Definition of Done)
- **Funktion:** In 20 aufeinanderfolgenden Versuchen löst der iPhone-Befehl „Öffnen" bzw. „Schließen" jeweils die korrekte Torbewegung aus (20/20).
- **Latenz:** Die Torbewegung beginnt im Heim-WLAN in mindestens 95 % der Versuche innerhalb von 3 Sekunden nach Befehl (Zielwert, mit dem Nutzer abzustimmen).
- **Zustandsanzeige:** Die Statusanzeige entspricht in 20 Versuchen jeweils dem tatsächlichen Torzustand. Bei nicht erfassbarem Zustand wird „unbekannt" angezeigt.
- **Hinderniserkennung:** Beim Schließen gegen ein Testhindernis stoppt und reversiert das Tor wie vor dem Umbau. Das Verhalten wird vor und nach der Installation verglichen und dokumentiert.
- **Fernbedienung:** Die Handfernbedienung funktioniert nach der Installation unverändert (Reichweite und Funktion verglichen mit dem Ausgangszustand).
- **Stromausfall:** Nach 10 Netztrennungen und Wiedereinschaltungen (auch bei offenem, geschlossenem und halb geöffnetem Tor) erfolgt keine ungewollte Torbewegung.
- **WLAN-Ausfall:** Bei WLAN-Ausfall und Wiederkehr löst die Lösung keinen Befehl aus und verbindet sich innerhalb von 2 Minuten selbstständig neu. Das Tor bleibt über die Handfernbedienung bedienbar.
- **Zugriffsschutz:** Ein nicht autorisiertes Gerät im selben WLAN kann das Tor nicht auslösen. Das wird durch einen dokumentierten Test nachgewiesen.
- **Reversibilität:** Die Installation lässt sich ohne Spuren am Antrieb zurückbauen, und der Antrieb arbeitet danach wie im Originalzustand. Der Rückbau wird einmal getestet.
- **Dauertest:** 100 Torzyklen über iPhone-Steuerung ohne Fehlfunktion oder Verbindungsverlust (oder vergleichbarer Dauertest über mindestens 7 Tage).
- **Dokumentation:** Verdrahtungsplan, Fotos der Installation, Bedienhinweise und Rückbauanleitung liegen vor. Die Klärung der Informationslücken aus Abschnitt 6 ist dokumentiert.