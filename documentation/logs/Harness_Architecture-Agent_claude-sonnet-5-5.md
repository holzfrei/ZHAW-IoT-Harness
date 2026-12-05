### 1. Architektur-Entscheidung
- **Gewählte Lösung:** Kommerzielles HomeKit-Garagentor-Kit (Ansatz A) mit potentialfreiem Relaiskontakt an **PB/GND** des HORI like it pro 600. Es hat einen eigenen Netzteil-Anschluss an der Deckensteckdose, einen Torzustandssensor und die Bedienung über die native Apple-Home-Kachel „Garagentor".
- **Fallback-Architektur (Plan B):** Shelly (Gen2/Gen3, potentialfreier Kontakt) mit Reed-Kontakt(en), eingebunden über Homebridge. Das wird nur gewählt, wenn eines der Abbruchkriterien (Gates) unten bei Ansatz A greift.
- **Begründung:**
  - **Anforderungen:** Der Antrieb bietet laut Anleitung (vom Nutzer übermittelt) einen Impulseingang PB/GND. Damit genügt ein Relaiskontakt parallel zum Taster. Es ist kein Eingriff in die Antriebselektronik, in die Funkstrecke oder in die Kraftabschaltung nötig. Die Fernbedienung und die Hinderniserkennung bleiben unverändert. Der Rückbau besteht aus dem Lösen von zwei Adern.
  - **KISS-Prinzip:** A ist die einfachste Variante ohne zusätzlichen Server und ohne eigene Firmware. Apple Home zeigt das Tor nativ mit den Zuständen offen, geschlossen, öffnet und schliesst. Die Kommunikation ist lokal, verschlüsselt und per Pairing-Code authentifiziert. Es gibt keinen Portforward und kein eigenes Backend. Das erfüllt die Cybersecurity-Anforderungen mit dem geringsten Eigenaufwand.
  - **Trade-off gegenüber B:** B bietet mehr Kontrolle über Auto-Off und Power-on-Default. Dafür braucht es Homebridge (Dauerbetriebs-Rechner, mehr Wartung) oder eine Matter-Darstellung als Schalter/Sensor, die nicht als „Garagentor" erscheint. Das ist mehr Komplexität für einen Vorteil, der bei A durch Tests nachgewiesen werden kann.
  - **Trade-off gegenüber C (ESP32-DIY):** Höchster Aufwand, hohe Eigenverantwortung für Fail-Safe und Updates (GPIO-Zustand beim Booten). Das widerspricht Regel Nr. 1.
  - **Verworfen:**
    - **D (RF-Klon):** unnötig wegen PB, schwächt womöglich die Rolling-Code-Sicherheit und liefert keinen Statuskanal.
    - **E (HORI-Zubehör):** nicht belegt. Es wird nur als Plan-0-Anfrage bei HORI oder dem Fachhändler geprüft und würde A ersetzen, falls vorhanden.
    - **Smart-Plug-Hack:** ausgeschlossen.
  - **Spannungsversorgung:** Das Kit bekommt ein **separates Steckernetzteil** an der Deckensteckdose. Die 24-V-Klemmen des Antriebs (max. 100 mA, laut Herstellerangabe) werden **nicht** genutzt. Das hält den Antrieb von WLAN-Stromspitzen und möglichen Überlasten frei. Die Kleinspannung am Antrieb wird nur zum Schalten des Impulses benötigt.
  - **Freigabekriterien (Go/No-Go) vor Kauf und Montage.** Ist eines nicht erfüllt, gilt Plan B oder der Abbruch:
    1. **Recht und Normen (Schweiz):** Das Schliessen ohne Sichtkontakt (EN 12453, EN 13241, MaschV) und die Garantie sind mit HORI oder einem Torfachbetrieb geklärt. Ohne diese Klärung gibt es keine Fernschliess-Funktion. Im Zweifel wird nur „Öffnen" freigegeben oder das Projekt abgebrochen.
    2. **PB-Messung:** PB ist frei und potentialfrei schaltbar (Messung im Leerlauf, keine Fremdspannung, Schliesser-Logik).
    3. **PB-Logik:** Die Impulsfolge (Auf/Stopp/Zu) und die Impulsdauer sind aus Anleitung oder Test bekannt.
    4. **Kit-Datenblatt:** Der Relaiskontakt ist potentialfrei und der Relaiszustand nach Boot oder Spannungswiederkehr ist AUS. Das Kit läuft lokal ohne Cloud-Pflicht für den Betrieb. Es gibt keine offenen kritischen CVEs (NVD, Hersteller-Release-Notes), und es ist in der Schweiz verfügbar und HomeKit-fähig.
    5. **Sensorik:** Der Sensor ist für die Torart (noch unbekannt) mechanisch geeignet und zeigt bei Sensorausfall „unbekannt" oder „Fehler" statt „geschlossen". Falls nicht, wird mindestens ein zweiter Sensor (Reed-Kontakt) ergänzt oder auf Plan B gewechselt.

### 2. Systemarchitektur & Datenfluss
- **Physische Schicht:**
  - HORI like it pro 600, Zubehöranschluss auf der Rückseite mit den Klemmen **PB** und **GND** (Impulseingang, laut Herstellerangabe). Das Kit-Relais wird **parallel zur Fernbedienung** zwischen PB und GND angeschlossen, über ein 2-adriges Kabel. Das Kit schaltet nur den Kontakt und bringt keine Spannung auf die Klemmen.
  - Der Torzustandssensor sitzt am Torblatt oder an der Endlage. Die Art (Neigung, Magnet) hängt von der Torart ab.
  - Die 24-V-DC/GND-Zubehörklemmen des Antriebs bleiben unbelegt.
- **Steuerungsschicht (Edge):** HomeKit-zertifiziertes WLAN-Garagenkit mit potentialfreiem Relais (z. B. Meross MSG100 oder ein gleichwertiges Produkt, nach Prüfung der Freigabekriterien). Das Kit liefert den Impuls (Relais einmal kurz geschlossen, Impulsdauer nach Anleitung), wertet den Sensor aus und hat die Zustandslogik mit Laufzeit-Timer. Die Stromversorgung kommt vom Steckernetzteil an der Deckensteckdose.
- **Netzwerk & Hub:** Lokales WLAN (2,4 GHz, falls vom Kit gefordert). Die Verbindung zum iPhone läuft über HomeKit (lokal, verschlüsselt). Optional: Apple TV/HomePod als Home-Hub für Fernzugriff, Benachrichtigungen und Automationen. Fernzugriff ist damit nur über Apple möglich, ohne Portfreigabe.
- **Bedienung (UI):**
  - Apple Home App auf dem iPhone mit der Kachel „Garagentor" (öffnen/schliessen, Zustand). Siri ist optional und je nach iOS-Version mit Entsperrung.
  - Die bestehende Handfernbedienung bleibt unverändert.
  - **Sicherheitskonfiguration in Apple Home:** keine Automationen, die das Tor schliessen. Standort- und Zeitautomationen für „Schliessen" sind deaktiviert. „Öffnen" per Automation wird nur nach Prüfung freigegeben. Ein Hinweisschild in der Garage verweist auf die Sichtkontakt-Pflicht beim Schliessen.
  - Zugriff nur für ausdrücklich eingeladene Personen.
- **Datenfluss:**
  1. **Befehl:** iPhone (Home App) → HomeKit lokal verschlüsselt über das WLAN → Kit (Befehl „öffnen" oder „schliessen").
  2. **Impuls:** Das Kit prüft den aktuellen Zustand und die Entprellung (kein zweiter Befehl innerhalb der Sperrzeit). Danach schliesst das Relais kurz zwischen PB und GND.
  3. **Antrieb:** Der Antrieb wertet den Impuls wie einen Tastendruck aus und startet nach seiner eigenen Logik. Kraftabschaltung und Hinderniserkennung bleiben beim Antrieb und werden vom Kit nicht beeinflusst.
  4. **Rückmeldung:** Der Sensor meldet die Lage ans Kit, das Kit meldet den Zustand per HomeKit an das iPhone. Zustände: offen, geschlossen, öffnet, schliesst. Bei fehlender Sensormeldung nach Ablauf der Laufzeit oder bei Sensorausfall wird „unbekannt" oder „Fehler" gemeldet, nie „geschlossen".
  5. **Parallelweg:** Handfernbedienung → Funkempfänger des Antriebs → Antrieb. Dieser Weg ist unabhängig vom Kit. Das Kit bemerkt die Bewegung nur über den Sensor.

### 3. Risikoanalyse & Fallback (Resilienz)
- **Stromausfall:**
  - Beim Ausfall oder bei Wiederkehr der Netzspannung darf das Kit **keinen Impuls** auslösen (Relais-Standard AUS). Das wird im Trockentest und im Abnahmetest geprüft (10 Netztrennungen bei offenem, geschlossenem und halb offenem Tor).
  - Das Verhalten des Antriebs bei Stromausfall richtet sich nach HORI. Die Notentriegelung und Handbedienung bleiben unverändert verfügbar und werden von Kit und Kabel nicht behindert.
  - Nach der Rückkehr zeigt das Kit den Zustand nur anhand des Sensors an oder „unbekannt".
- **Netzwerkabbruch:**
  - Bei WLAN- oder Router-Ausfall löst das Kit keine Befehle aus. Befehle werden nicht zwischengespeichert und nach Wiederverbindung nicht nachgeholt.
  - Das Kit verbindet sich selbstständig neu (Ziel: innerhalb von 2 Minuten). Die Handfernbedienung funktioniert weiter.
  - In Apple Home erscheint das Zubehör als „keine Antwort". Der letzte bekannte Zustand wird nicht als gesichert behandelt.
- **Steuerungsdefekt:**
  - *Kit tot:* PB bleibt offen, der Antrieb arbeitet wie vorher über die Fernbedienung.
  - *Relais klebt (Kontakt verschweisst, PB dauerhaft geschlossen):* Das Wegnehmen der Stromversorgung öffnet das Relais nicht. Folge ist je nach Antriebslogik unbekannt (Test mit gezielt gebrückter PB/GND unter Aufsicht). Gegenmassnahme: Die Adern an PB/GND lassen sich ohne Werkzeug-Aufwand abklemmen, und die Anleitung zur Rückbau-Sofortmassnahme steht in der Dokumentation und am Gerät.
  - *Sensor ausgefallen oder verschoben:* Zustand „unbekannt" statt „geschlossen". Wenn das Kit das nicht kann, ist dies ein Abbruchkriterium (siehe Freigabekriterium 5).
  - *Firmware-Update:* Updates werden nur manuell, bei Sichtkontakt und mit geschlossenem Tor eingespielt, nicht automatisch. Nach jedem Update erfolgt ein Kurztest (kein Impuls beim Neustart).
  - *Doppelte Befehle:* Entprellung am Kit und ein Impuls pro Befehl. Das Verhalten der Auf-Stopp-Zu-Folge ist beim Test zu dokumentieren, da ein zweiter Impuls während der Fahrt als Stopp wirken kann.
- **Fallback / Rückbau:**
  - Die Fernbedienung bleibt jederzeit aktiv und ist der Haupt-Fallback.
  - Rückbau: Kit-Adern von PB/GND lösen, Netzteil ziehen, Sensor entfernen. Am Antrieb bleiben keine Bohrungen, Lötstellen oder Änderungen zurück. Optional kann die Kit-Konfiguration beim Rückbau auf Werkseinstellungen zurückgesetzt werden und der Home-Eintrag gelöscht werden.
  - Der Rückbau wird einmal getestet und fotografisch dokumentiert.
  - Wird ein Freigabekriterium nicht erfüllt (z. B. Rechts- oder Sensorfrage), erfolgt ein Wechsel auf Plan B oder die Beschränkung auf „Öffnen" oder der Abbruch. Eine Eigenbau-Lösung ohne Klärung der Norm- und Rechtslage wird nicht umgesetzt.
  - Sicherheitsrelevante Änderungen (z. B. Lichtschranke, Warnleuchte) sind nicht Teil des MVP. Sie werden nur ergänzt, wenn die Klärung der Normfrage es verlangt.

### 4. Stückliste (Bill of Materials - BoM)
- HomeKit-fähiges WLAN-Garagenkit mit potentialfreiem Relais (Kandidat: Meross MSG100 oder gleichwertig). Modell, Firmware und CVE-Status sind vor Kauf zu prüfen.
- Torzustandssensor (im Kit enthalten oder separater Reed-/Magnetkontakt oder Neigungssensor, passend zur Torart). Ein zweiter Sensor für „offen" ist optional.
- Steckernetzteil (zertifiziert, laut Kit-Datenblatt) für die Deckensteckdose.
- 2-adriges Kleinspannungskabel (ca. 0,5–1 mm²) mit Aderendhülsen für PB/GND.
- Befestigungsmaterial (Kabelbinder, Klebe- oder Schraubbefestigung, kein Bohren am Antrieb).
- Optional: Gehäuse oder Schutzbox, falls Feuchte und Staub in der Garage das nötig machen.
- Optional: Home-Hub (Apple TV/HomePod), falls noch nicht vorhanden und Fernzugriff, Benachrichtigung oder Automationen gewünscht sind.
- Hinweisschild „Tor kann ferngesteuert fahren, Sichtkontakt beim Schliessen".
- Werkzeug und Dokumentation: Multimeter, Kamera, Ausdruck der HORI-Klemmenbelegung mit Seitenangabe.
- Plan B (nur bei Bedarf): Shelly-Relais (Gen2/Gen3), Reed-Kontakt(e), Raspberry Pi mit Homebridge.

### 5. Grober Implementierungsplan
1. **Klärung und Freigabe (Gate 1):** Die HORI-Anleitung wird mit Seitenangabe dokumentiert (PB/GND, 24 V/100 mA, Impulsfolge, Zubehör, Garantie). Anfrage an HORI oder einen Torfachbetrieb zu Garantie, Zubehör (Ansatz E) und Schliessen ohne Sichtkontakt (Schweiz). Das Ergebnis entscheidet über den Funktionsumfang (öffnen und schliessen oder nur öffnen) oder den Abbruch.
2. **Baseline des Originalzustands:** Fotos des Typenschilds und der Klemmen. Test und Dokumentation der Hinderniserkennung (Testhindernis), der Fernbedienungsreichweite und der Torfahrt. Torart, Montageplatz, Steckdosenstatus (dauerhaft unter Spannung?) und WLAN-Signal am Montageort prüfen.
3. **Messung und Funktionstest an PB (Gate 2):** Leerlaufspannung PB/GND mit dem Multimeter messen. Prüfen, ob PB frei ist. Bei Sichtkontakt und freiem Torbereich das Verhalten bei einem kurzen Impuls dokumentieren (Folge, Impulsdauer, Impuls während der Fahrt). Das Vorgehen richtet sich nach der Anleitung.
4. **Beschaffung mit Prüfung (Gate 3):** Datenblatt, NVD/CVE, Cloud-Pflicht, Relaisverhalten bei Boot, Zustandsanzeige bei Sensorausfall, Schweizer Verfügbarkeit. Bei Nichterfüllung Wechsel auf Plan B.
5. **Trockentest am Tisch:** Kit nur mit Netzteil, ohne Antrieb. Pairing mit Apple Home (Setup-Code, lokal, Standardzugangsdaten ändern), Firmware aktualisieren und Relaiskontakt mit dem Multimeter prüfen (Durchgang nur bei Befehl, Impulsdauer). 10× Netztrennung: kein Impuls. Router-Neustart: kein Impuls. Entprellung testen.
6. **Physische Montage am stromlosen Antrieb:** Netzstecker des Antriebs ziehen. Sensor montieren und Kabel PB/GND mit Aderendhülsen anschliessen. Das Kit wird im Berührschutz und ohne Zug auf den Klemmen montiert und die Kit-Spannungsversorgung an die Deckensteckdose angeschlossen. Netzstecker des Antriebs wieder einstecken.
7. **Inbetriebnahme und Konfiguration:** Laufzeit, Impulsdauer und Sensorkalibrierung einstellen, Home-Einstellungen vornehmen (Nutzer, keine Schliess-Automationen, Benachrichtigungen, Hinweisschild). Fernzugriff nur über den Home-Hub und nur bei geklärter Rechtslage.
8. **Abnahme nach Definition of Done:** 20/20 Befehle, Latenz, Zustandsanzeige inklusive „unbekannt", Hinderniserkennung im Vorher-Nachher-Vergleich, Fernbedienung unverändert, 10× Stromausfall in jedem Torzustand, WLAN-Ausfall, Zugriffsschutz gegen ein unbefugtes Gerät, Dauertest (100 Zyklen oder 7 Tage).
9. **Dokumentation und Rückbau:** Verdrahtungsplan, Installationsfotos, Bedienhinweise und Rückbauanleitung (inklusive Sofortmassnahme bei klebendem Relais) erstellen. Einmal zurückbauen und den Originalzustand verifizieren, danach wieder aufbauen.