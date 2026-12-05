### 1. Gefährdungsanalyse (Threat Model)

- **Physische Risiken:**
  - **Quetschen und Einklemmen beim Schliessen ohne Sichtkontakt.** Die Kraftabschaltung des Antriebs wirkt erst nach Kontakt mit dem Hindernis. Laut Phase 1 gibt es keine Lichtschranke. Kinder, Haustiere oder Besucher im Torbereich sind deshalb nur durch die Kraftbegrenzung geschützt. Mit der Handfernbedienung ist der Bediener in Funkreichweite meist in der Nähe. Mit dem iPhone ist die Distanz unbegrenzt.
  - **Der Impuls ist ein Toggle.** Die Auf-Stopp-Zu-Logik ist unbelegt. Ein Impuls kann je nach Torzustand öffnen, stoppen oder reversieren. Ein falsch angenommener Zustand führt zu einer falschen Bewegung, etwa zu einem Stopp in Halbstellung (Garage unverschlossen) oder zu Öffnen statt Schliessen.
  - **Falscher Zustand nach Hindernisreversierung.** Wenn die Kraftabschaltung das Tor stoppt oder reversiert, ohne dass das Kit davon weiss, kann die Anzeige „schliesst" oder „geschlossen" falsch sein. Der nächste Befehl wäre dann gefährlich.
  - **Klebendes Relais oder Kabelfehler.** PB dauerhaft gebrückt kann je nach Antriebslogik Dauerfahrt, Programmier- oder Lernmodus oder ein Ignorieren des Signals bedeuten. Das ist unbekannt. Ein Kabelbruch oder Quetschschaden an der PB/GND-Leitung kann ungewollte Impulse erzeugen.
  - **Behinderung der Notentriegelung oder Handbedienung** durch Kit, Kabel oder Sensor.
  - **Garagenklima:** Frost, Kondensation und Staub können zu Sensorfehlern, Wackelkontakten oder Reboots führen.
- **Digitale Risiken:**
  - **Unbefugtes Auslösen** durch Nachbarn oder Dritte. Mögliche Wege sind der HomeKit-Setup-Code auf dem Gerät oder im Karton (Foto, Weitergabe), ein Gerätereset mit anschliessendem Neu-Pairing, Siri-Zugriff bei gesperrtem iPhone oder durch das Fenster am HomePod, ein gestohlenes oder entsperrtes iPhone, eine Apple-ID-Übernahme (Phishing) und geteilte Home-Zugänge.
  - **Zusätzliche Hersteller-Cloud und App.** Viele HomeKit-Kits haben einen parallelen Cloud-Steuerweg (z. B. Meross-Account). Das ist ein zweiter Angriffsweg mit eigenem Passwort und eigenem Schwachstellenprofil. Das gilt als zu prüfen, ist nicht belegt.
  - **Firmware:** automatische Updates (nicht kontrollierbar), unbekannte CVEs, spätere Aufgabe der Produktpflege (End of Life).
  - **WLAN:** schwaches WLAN-Passwort oder WPA2-PSK-Weitergabe. Ein Angreifer im Heimnetz könnte offene lokale Dienste des Kits ansprechen, falls vorhanden (HTTP, MQTT). Deauth oder Jamming führt nur zu einem Ausfall und ist bei korrektem Fail-Safe kein Sicherheitsrisiko.
  - **Automationen als Angriffs- oder Fehlfläche:** Standort-Trigger (GPS-Fehler, Spoofing), Szenen wie „Gute Nacht" oder „Ich gehe", die das Tor mitschalten.
  - **Zielkonflikt Home-Hub:** Ein Hub ermöglicht Benachrichtigungen und Detektion (Tor offen), schafft aber auch Fernzugriff und damit Fernschliessen ohne Sichtkontakt. Beides ist nur schwer trennbar.
  - **Physischer Angriff ist nicht neu:** Wer in der Garage ist, kann PB ohnehin brücken. Die Smart-Lösung darf diesen Angriff aber nicht erleichtern. Der Reset-Taster und der Pairing-Code müssen deshalb nicht von aussen erreichbar sein.
- **Nutzer-Risiken:**
  - **Mehrfaches schnelles Tippen** auf „Öffnen/Schliessen" (Toggeln): öffnen, schliessen, stoppen, wieder öffnen. Oder ein Befehl während der Fahrt, der als Stopp wirkt.
  - **Unbeabsichtigtes Auslösen** durch Hosentasche, Siri-Fehlerkennung („Hey Siri"), Apple Watch, Control Center oder Widget auf dem Sperrbildschirm, Kinder mit Zugriff auf das iPhone, CarPlay.
  - **Blindes Vertrauen in die Anzeige:** „Geschlossen" wird angezeigt, obwohl das Tor offen ist (leere Sensorbatterie, verrutschter Sensor, Kit-Abbruch).
  - **Falsche Erwartung,** das Tor schliesse aus der Ferne sicher.
  - **Fehlbedienung beim Rückbau oder bei der Wartung:** Arbeiten am Antrieb unter Spannung, Eingriff in die 230-V-Teile.
  - **Falsche Selbsteinschätzung bei der Konformität:** Bei wesentlicher Änderung der Anlage kann der Betreiber haftungsrechtlich in die Herstellerrolle rutschen. Das ist nicht abschliessend geprüft und muss fachlich geklärt werden.

### 2. Bewertung der Architektur

Die Architektur (Ansatz A, Relaiskontakt an PB/GND, separates Netzteil, Sensor, native Apple-Home-Kachel) ist **grundsätzlich sicher umsetzbar, aber nur bedingt freigabefähig**.

**Stärken:**
- Es gibt keinen Eingriff in die Antriebselektronik, die Funkstrecke oder die Kraftabschaltung.
- Der Rückbau besteht nur aus zwei Adern.
- Die 24-V-Klemmen werden nicht belastet.
- HomeKit ist lokal, verschlüsselt und per Pairing-Code authentifiziert.
- Es gibt keinen Portforward.
- Das Fail-Safe-Verhalten ist als Gate definiert (Relais AUS beim Boot, „unbekannt" bei Sensorausfall).

**Schwächen, die in den Gates noch nicht ausreichend abgedeckt sind:**
1. **Die Sicherheit hängt an der Kit-Firmware, die wir nicht kontrollieren.** Impulsdauer, Entprellung, Sperrzeit während der Fahrt, Boot-Verhalten, Auto-Update und Cloud-Anbindung sind bei einem Kaufprodukt meist nicht konfigurierbar. Sie müssen deshalb **vor Kauf per Datenblatt und nach Kauf per Test** nachgewiesen werden. Wird eine Anforderung nicht erfüllt, ist das ein Abbruchkriterium und kein „später konfigurieren".
2. **Toggle-Logik und Zustandsmodell sind die Hauptgefahr.** Ein Kit, das den Zustand nur aus Befehl plus Timer ableitet, kann bei Hinderniserkennung, Handfernbedienung oder Stopp falsch liegen. Mit nur einem Sensor sind „offen" und „in Halbstellung" nicht unterscheidbar. Hinzu kommt, dass die Torart unbekannt ist und die mitgelieferten Sensoren für andere Torarten gedacht sein können.
3. **Das Fernschliessen ohne Lichtschranke ist sicherheitstechnisch der kritischste Punkt.** Die Constraint „keine Lichtschranke im MVP" steht in Spannung zum Wunsch nach Fernschliessen. Aus Sicherheitssicht gilt: Ohne zusätzliche Schutzeinrichtung (Lichtschranke) und ohne Vorwarnung (Warnton oder Warnleuchte) ist **Schliessen ohne Sichtkontakt nicht zu empfehlen**, unabhängig vom Ergebnis der juristischen Klärung. Ob das normativ zwingend ist, entscheidet HORI oder ein Torfachbetrieb. Das ist hier nicht abschliessend bewertet, und die Normen EN 12453 und EN 13241 werden nicht als zitierte Anforderung herangezogen.
4. **Die Architektur sieht den Home-Hub als „optional" vor.** Er ist aber eine Sicherheitsentscheidung (Fernzugriff, Fernschliessen, Automationen). Er muss bewusst und nicht nebenbei entschieden werden.
5. **Hardware-Fehlerfall „klebendes Relais"** ist nur mit organisatorischen Massnahmen abgedeckt. Das Verhalten des Antriebs bei dauerhaft gebrücktem PB ist unbekannt, und der geplante Test ist selbst riskant. Er darf nur unter Aufsicht, mit freiem Torbereich und mit Handnotentriegelung in Reichweite erfolgen.

**Fazit:** Ansatz A ist als MVP vertretbar, wenn die unten stehenden Massnahmen zwingend erfüllt werden. Die Funktion „Fernschliessen" bleibt bis zur Klärung gesperrt. Im Zweifel gilt „Öffnen/Zustand ansehen" oder Plan B.

### 3. Zwingende Gegenmassnahmen (Security Requirements)

**A. Physische Sicherheit**

- **Massnahme 1 (Sichtkontakt/Fernschliessen, Gate):**
  - Die Funktion „Schliessen" wird nur freigegeben, wenn Hersteller oder Torfachbetrieb (Schweiz) die Zulässigkeit bestätigt hat.
  - Sonst gilt: **kein Schliessen per iPhone ohne Sichtkontakt**, und der Eigentümer akzeptiert das schriftlich als Betriebsregel.
  - Ohne Lichtschranke oder Vorwarnung (Warnton/Warnleuchte) wird **Fernschliessen aus der Ferne nicht aktiviert**.
  - Falls die Klärung eine Lichtschranke oder Vorwarnung verlangt, wird sie ergänzt, auch wenn sie bisher nicht im MVP war. Das ist ein Blocker, kein „Nice to have".
- **Massnahme 2 (Kraftabschaltung unangetastet):**
  - Es gibt keinen Eingriff in Sicherheitseinrichtungen und keine Änderung an Kraft- oder Lerneinstellungen des Antriebs.
  - Die Hinderniserkennung wird **vor und nach der Montage** mit Testhindernis geprüft und dokumentiert. Der Test erfolgt mit gleichem Vorgehen und gleicher Einstellung.
- **Massnahme 3 (Relais-Fail-Safe, Impulsbegrenzung):**
  - Das Kit muss das Relais **nach Boot, Update, Reset und Spannungswiederkehr in AUS** halten, also **keinen Impuls** auslösen. Das gilt auch beim Pairing und bei einem Firmware-Update.
  - Die Impulsdauer muss **begrenzt** sein (kurzer Impuls laut HORI-Anleitung, Dauerkontakt unmöglich). Ein längeres PB-Signal kann je nach Antrieb als Lern- oder Programmierfunktion gelten, deshalb zuerst in der Anleitung nachsehen.
  - Das Kit-Datenblatt oder ein Test (Multimeter im Durchgangsmodus) muss das belegen. Sonst wird das Kit nicht gekauft oder zurückgegeben.
- **Massnahme 4 (Toggle-/Prellschutz):**
  - Pro Befehl höchstens ein Impuls.
  - Eine Sperrzeit nach jedem Impuls (Richtwert mindestens 2 s, genauer Wert aus dem PB-Test mit der Laufzeit).
  - Während der Fahrt werden weitere iPhone-Befehle **nicht als zusätzlicher Impuls** weitergegeben. Ein Stopp erfolgt über die Fernbedienung oder bewusst über die Home-App, falls das Kit das sauber unterstützt.
  - Der Test lautet: 10× schnelles Mehrfachtippen (Öffnen/Schliessen/Öffnen) in jedem Torzustand. Kein unkontrolliertes Wechseln oder Stoppen. Das Ergebnis wird dokumentiert.
  - Kann das Kit das nicht, ist es ein Abbruchkriterium und es wird auf Plan B gewechselt.
- **Massnahme 5 (Zustandserfassung, „unbekannt" statt „geschlossen"):**
  - Der Sensor muss zum Tor passen. Bei Sensorausfall, Batterie leer, Kabelbruch oder Timeout meldet das Kit „unbekannt" oder „Fehler", **nie „geschlossen"**.
  - Es wird mindestens „geschlossen" (Reed-Kontakt am Tor oder an der Endlage) sicher erfasst. Für „offen" und für Halbstellung wird ein zweiter Sensor empfohlen, damit „nicht geschlossen" nicht mit „offen" gleichgesetzt wird.
  - Nach Hinderniserkennung muss die Anzeige zum Sensorzustand passen. Das wird getestet (Testhindernis, danach Anzeige prüfen).
  - Ein Befehl **„Schliessen"** wird nur ausgelöst, wenn der Zustand eindeutig ist (offen). Bei „unbekannt" oder Halbstellung wird er nicht blind abgesetzt, sofern das Kit das erlaubt. Sonst ist es ein Risiko, das im Test dokumentiert wird.
- **Massnahme 6 (Verkabelung):**
  - Die PB/GND-Leitung wird so kurz wie möglich geführt, ohne Zug auf die Klemmen, mit Aderendhülsen, fixiert, **ausserhalb von Torbewegung, Federn, Ketten und Notentriegelung**.
  - Eine steckbare oder schnell lösbare Trennstelle (z. B. Steck- oder Schraubklemme) gehört in die Leitung.
  - Das Kit-Relais muss **galvanisch getrennt (potentialfrei)** sein, und das Netzteil-GND darf nicht mit dem Antriebs-GND verbunden werden.
  - Die 24-V-Klemmen bleiben unbelegt. Arbeiten am Antrieb erfolgen nur bei gezogenem Netzstecker, und es gibt keinen Eingriff in 230-V-Teile.
- **Massnahme 7 (Notfallbetrieb):**
  - Die Notentriegelung und die Handbedienung dürfen nicht behindert werden und werden nach der Montage getestet.
  - Die Sofortmassnahme bei klebendem Relais oder Fehlverhalten lautet: Netzteil des Kits ziehen, PB/GND-Trennstelle öffnen, danach Handsender oder Notentriegelung nutzen. Sie wird als Aushang in der Garage und in der Dokumentation hinterlegt.
  - Der „PB dauerhaft gebrückt"-Test erfolgt nur unter Aufsicht, bei freiem Torbereich und mit Notentriegelung in Griffweite. Er wird nur gemacht, wenn er für die Risikobewertung nötig ist.
- **Massnahme 8 (Umgebung):**
  - Das Kit muss für den Garagen-Temperaturbereich (Frost, Hitze) und Feuchte ausgelegt sein. Sonst wird es in ein geeignetes Gehäuse eingebaut und geprüft.
  - Der Sensor wird mechanisch fest montiert. Batterien werden bei batteriebetriebenen Sensoren regelmässig kontrolliert, und der Batteriezustand muss in Apple Home sichtbar sein oder in einem Wartungsplan stehen.

**B. Cybersecurity**

- **Massnahme 9 (Pairing und Zugang):**
  - Der HomeKit-Setup-Code und der QR-Code werden nach dem Pairing **vom Gerät und aus der Verpackung entfernt, unkenntlich gemacht und sicher aufbewahrt**. Kein Foto davon in geteilten Chats oder Clouds.
  - Der Reset-Taster ist nicht von aussen zugänglich. Das Gerät wird in der Garage nicht frei zugänglich montiert (z. B. hoch oder in einer Box).
  - Es gibt keine Standardzugangsdaten. Das Setup-Pairing erfolgt nur im Heimnetz.
- **Massnahme 10 (Cloud und Zweitzugang):**
  - Das Kit muss den Betrieb **ohne Hersteller-Cloud** erlauben. Ein Hersteller-Account wird, wenn er nötig ist, mit starkem, einmaligem Passwort und 2FA angelegt. Sonst wird er nach der Einrichtung gelöscht oder nie angelegt.
  - Zusätzliche Fernsteuerungswege (Hersteller-App, Alexa/Google-Anbindung, IFTTT) werden **deaktiviert**.
  - Es werden keine offenen lokalen Dienste (HTTP, MQTT, Telnet) akzeptiert. Das wird per Netzwerkscan geprüft (z. B. nmap gegen die Kit-IP).
- **Massnahme 11 (Firmware):**
  - **Automatische Updates sind deaktiviert**, sofern das Kit das erlaubt. Das ist ein Muss-Kriterium im Datenblatt. Updates erfolgen manuell, bei Sichtkontakt, mit geschlossenem Tor und freiem Torbereich. Danach folgen der Kurztest „kein Impuls beim Neustart" und ein Funktionstest.
  - Vor dem Kauf und danach vierteljährlich werden NVD und Hersteller-Release-Notes geprüft. Gibt es offene kritische CVEs oder keine Produktpflege mehr, wird das Kit ersetzt.
- **Massnahme 12 (Netzwerk):**
  - WPA2 oder WPA3 mit starkem, nicht geteiltem Passwort. Router-Firmware aktuell.
  - Das Kit kommt nach Möglichkeit in ein separates IoT-Netz oder Gast-VLAN, soweit HomeKit (mDNS/Bonjour) damit funktioniert. Ist das nicht möglich, wird darauf verzichtet und das Restrisiko vermerkt.
  - Kein UPnP und kein Portforward für das Kit. Das Gerät erhält eine feste Zuordnung (DHCP-Reservierung) und wird im Router überwacht.
  - Es wird ein Test durchgeführt: Ein fremdes Gerät im selben WLAN darf das Tor nicht auslösen können (Phase-1-Akzeptanzkriterium). Dazu gehört ein Versuch mit fremdem Apple-Gerät ohne Home-Zugang.
- **Massnahme 13 (Apple-ID und Home-Zugänge):**
  - Die Apple-ID des Eigentümers hat 2FA und einen starken Code. Ein Passcode (mindestens 6 Stellen) ist am iPhone gesetzt.
  - Home-Zugang nur für ausdrücklich eingeladene Personen, regelmässig überprüft (z. B. alle 6 Monate). Bei Verlust eines iPhones wird der Home-Zugang sofort entzogen und das Gerät per „Wo ist?" gesperrt.
  - Nur der Eigentümer hat Verwalterrechte. Weitere Mitglieder haben Nutzerrechte, und für Gäste oder Kinder wird kein Garagentorzugang vergeben.

**C. Konfiguration der Apple-Home-Bedienung (Usability Security)**

- **Massnahme 14 (Sperrbildschirm, Siri, Watch):**
  - Auf dem iPhone wird der Zugriff auf Home-Steuerung **bei gesperrtem Gerät deaktiviert** (Einstellungen › Face ID & Code › Zugriff bei gesperrtem Gerät).
  - Siri-Garagentorbefehle müssen eine Entsperrung oder Bestätigung verlangen. Das wird in der aktuellen iOS-Version geprüft und ist hier **nicht belegt**.
  - Am HomePod wird „Persönliche Anfragen" mit Stimmerkennung geprüft. Es gilt der Test „Fremde Stimme oder Anruf durchs Fenster löst nichts aus". Gelingt er nicht, wird Siri für das Garagentor am HomePod deaktiviert.
  - Das Garagentor wird **nicht in Favoriten, Control Center, Widgets, Apple Watch oder CarPlay** hinterlegt, wenn dort ein unbeabsichtigtes Auslösen mit einem Tipp möglich ist. Falls doch gewünscht, nur mit Bestätigungsdialog.
- **Massnahme 15 (Keine Automationen oder Szenen für Schliessen):**
  - Das Garagentor ist in keiner Szene („Gute Nacht", „Ich gehe", „Alles aus") und in keiner Zeit- oder Standort-Automation, die das Tor schliesst.
  - „Öffnen per Standort" ist **nicht Teil des MVP**. Es wird nur nach separater Bewertung freigegeben (GPS-Ungenauigkeit, Trigger durch Mitbewohner, Einbruchrisiko).
  - Das wird nach jeder Home-Änderung und jedem iOS-Update geprüft (Szenen- und Automationsliste).
- **Massnahme 16 (Home-Hub und Fernzugriff, bewusste Entscheidung):**
  - **MVP ohne Home-Hub für das Garagentor-Zubehör**, solange die Rechtslage nicht geklärt ist. Damit gibt es keinen Fernzugriff und keine Automationen.
  - Wird später ein Hub genutzt, gilt: Fernschliessen nur nach positiver Klärung (Massnahme 1). Zusätzlich wird eine **Benachrichtigung bei Öffnen** und **bei offen > definierter Zeit** (z. B. 10 min) aktiviert, falls verfügbar.
  - Für weitere Personen wird „Fernzugriff" ausgeschaltet. Das ist als Konfiguration zu prüfen, nicht angenommen.
- **Massnahme 17 (Hinweise und Nutzerregeln):**
  - Ein Hinweisschild in der Garage und an der Zufahrt lautet: „Tor kann ferngesteuert fahren – Sichtkontakt beim Schliessen".
  - Betriebsregel: Das Tor wird nur geschlossen, wenn der Torbereich frei einsehbar ist, und nur vom Eigentümer bedient.
  - Alle Haushaltsmitglieder werden über das Verhalten bei „unbekannt" und bei „keine Antwort" eingewiesen. Bei „keine Antwort" gilt der letzte Zustand **nicht** als gesichert. Es wird mit Sichtkontakt oder Handsender gearbeitet.

**D. Verifikation (Pflichttests, ergänzend zur Definition of Done)**

- **Massnahme 18 (Sicherheitstests vor Abnahme):**
  1. 10× Netztrennung und Router-Neustart in den Zuständen offen, geschlossen und halb offen. **Kein Impuls** (Durchgangsprüfer am Relais, danach am Tor).
  2. Update, Reset und Re-Pairing: Kein Impuls.
  3. 10× schnelles Mehrfachtippen in jedem Zustand: Verhalten dokumentiert, keine unkontrollierte Wechselfahrt.
  4. WLAN weg während Befehl: kein verzögertes „Nachholen" des Befehls nach Wiederverbindung.
  5. Sensor abgeklemmt oder Batterie leer: Anzeige „unbekannt" oder „Fehler", nie „geschlossen".
  6. Hinderniserkennung vorher und nachher gleich. Handsender-Reichweite unverändert.
  7. Netzwerkscan des Kits: keine unnötigen offenen Ports.
  8. Siri- und Sperrbildschirmtest (Massnahme 14).
  9. Rückbau-Test inklusive Wiederherstellung des Originalzustands.
  - Bei jedem nicht bestandenen Test gilt: Betrieb stoppen, Kit abklemmen, Fehler beheben oder Plan B.

### 4. Freigabeempfehlung

**Bedingte Freigabe (gestufte Freigabe):**

- **Freigegeben ist sofort:** die Gates 1 bis 4 des Implementierungsplans, also **Klärung (Recht, Garantie, Anleitung mit Seitenverweisen), Baseline des Originalzustands, PB-Messung/-Funktionstest und Beschaffung mit Datenblattprüfung**. Dabei wird noch nichts am Antrieb montiert, und der PB-Test erfolgt nur mit Sichtkontakt und freiem Torbereich. Ebenfalls freigegeben ist der **Trockentest am Tisch** (Massnahme 3, 4, 12 und 18 Punkte 1, 2, 7).
- **Zusätzlich vor Montage und Kauf zu belegen:**
  - Das Kit erfüllt die Muss-Kriterien aus Massnahme 3, 4, 5, 10 und 11. Dazu gehören Relais AUS bei Boot, begrenzte Impulsdauer, Entprellung und Sperrzeit, „unbekannt" bei Sensorausfall, Betrieb ohne Cloud und abschaltbare Auto-Updates.
  - Die PB-Messung ergibt: PB ist frei, potentialfrei schaltbar und die Impulslogik ist bekannt.
  - Ist eines davon nicht erfüllt, wird **Plan B (Shelly) geprüft oder das Projekt abgebrochen**. Eine Eigenbau-Lösung ohne dokumentiertes Fail-Safe wird nicht umgesetzt.
- **Nicht freigegeben ist:**
  - **Die Funktion „Fernschliessen ohne Sichtkontakt"** und der Fernzugriff über Home-Hub, bis Hersteller oder Torfachbetrieb die Zulässigkeit schriftlich bestätigt hat und die Frage nach Lichtschranke oder Vorwarnung beantwortet ist. Bis dahin gilt: Bedienung nur im Heimnetz mit Sichtkontakt, Automationen und Szenen für Schliessen sind aus.
  - Jede Montage am Antrieb vor Abschluss der Gates. Die Montage erfolgt nur bei gezogenem Netzstecker.
- **Gesamturteil:** Die Implementierung kann **mit den Massnahmen 1 bis 18 gestartet werden**, zunächst als Klärungs- und Testphase. Die produktive Inbetriebnahme folgt erst nach bestandenem Abnahmetest. Das Restrisiko (Kit-Firmware als Blackbox, Toggle-Logik, Fernschliessen ohne Lichtschranke) ist nur dann vertretbar, wenn diese Bedingungen schriftlich erfüllt und die Tests dokumentiert sind. Eine verbindliche rechtliche oder normative Aussage kann dieser Bericht nicht ersetzen, sie ist beim Hersteller oder einem Torfachbetrieb einzuholen.