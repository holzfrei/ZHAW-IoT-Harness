### 1. Zusammenfassung des State of the Art

**Machbarkeit:** Die Aufgabe ist technisch gut lösbar. Nach deinen Angaben aus der Anleitung hat der HORI like it pro 600 einen Impulseingang (PB/GND) für externe Taster und eine 24-V-DC-Zubehörversorgung (max. 100 mA). Damit kann ein WLAN-Gerät mit **potentialfreiem Relaiskontakt** den Taster elektrisch nachbilden. Das ist das Standardprinzip fast aller Smart-Garage-Lösungen für Apple Home.

**Wichtige Einschränkungen:**
1. **Torzustand:** Aus den bisher bekannten Angaben gibt es **keinen Statusausgang**. Die Rückmeldung (offen/geschlossen) muss deshalb mit **externen Sensoren** erfasst werden, z. B. Reed-Kontakt oder Neigungssensor. Ob die Anleitung doch einen Ausgang nennt (Endlagen-/Statusrelais), ist eine **Recherche-Lücke**.
2. **Impulsbetrieb:** Ob PB als Auf-Stopp-Zu-Folge arbeitet oder getrennte Befehle kennt, ist **nicht belegt**. Das beeinflusst die Zustandslogik und die Sicherheit (siehe Abschnitt 4).
3. **Fernschliessen ohne Sichtkontakt:** Das ist normativ und rechtlich heikel (Schweiz, Maschinenrecht, EN 12453). Es ist **nicht abschliessend geprüft** und muss vor der Architekturentscheidung geklärt werden.
4. **Funk-Klon der Fernbedienung:** Wahrscheinlich ungeeignet. Das Funkverfahren ist unbekannt (Recherche-Lücke), und bei Rolling-Code gefährdet es die Sicherheit der Fernbedienung.

**Methodischer Hinweis (Regel Nr. 1):** Ich konnte die HORI-Anleitung nicht selbst einsehen. **Alle HORI-spezifischen Fakten stammen aus deinen Angaben** und sind in Abschnitt 4 als "vom Nutzer aus Herstellerdokument übermittelt" markiert. Angaben zu Drittprodukten (Shelly, Meross usw.) stammen aus meinem Kenntnisstand ohne Live-Abruf der Datenblätter. Sie sind als **vor Kauf zu verifizieren** gekennzeichnet. Hardware-Eckdaten, die ich nicht sicher kenne, nenne ich bewusst nicht.

---

### 2. Evaluierte Lösungsansätze

#### Ansatz A: Kommerzielles HomeKit-Garagentor-Kit (Beispiele: Meross MSG100, Tailwind iQ3)
- **Beschreibung:** Fertiges WLAN-Gerät mit potentialfreiem Relaisausgang, der parallel zum Wandtaster-Eingang angeschlossen wird. Meist ist ein Torzustandssensor (z. B. Neigungs- oder Magnetsensor) im Lieferumfang. Die Geräte erscheinen in Apple Home nativ als "Garagentor" mit Zuständen wie offen/geschlossen/öffnet/schliesst.
- **Voraussetzungen:**
  - Der Relaiskontakt wird an **PB/GND** angeschlossen. Dazu muss geprüft werden, ob PB gegen GND schaltet und welche Leerlaufspannung anliegt (messen, nicht annehmen).
  - Stromversorgung des Geräts: Steckernetzteil an der Deckensteckdose, oder 24 V DC vom Antrieb, **nur wenn** das Datenblatt dies zulässt (Spannungsbereich und Stromaufnahme ≤ 100 mA inkl. Spitzen). Bei vielen Kits ist ein USB-/5-V-Netzteil vorgesehen.
  - Verfügbarkeit in der Schweiz und HomeKit-Zertifizierung sind pro Produkt zu prüfen.
- **Vor- und Nachteile:**
  - (+) Geringer Aufwand, native Apple-Home-Integration, Sensor oft dabei, keine Programmierung.
  - (+) Kein Eingriff in den Antrieb ausser zwei Klemmen. Der Rückbau ist trivial.
  - (−) Wenig Kontrolle über Sicherheitsverhalten (Impulsdauer, Verhalten bei Neustart, Update-Politik).
  - (−) Teilweise Cloud-/Account-Pflicht bei der Einrichtung. Das Verhalten der Firmware-Updates ist schwer prüfbar.
  - (−) Die mitgelieferten Sensoren sind für andere Torarten (Sektionaltor/Schwingtor) ausgelegt. Die Eignung für das HORI-Tor ist **nicht belegt**.
  - (−) Bekannte Schwachstellen: **Recherche-Lücke**. Vor Kauf in der CVE-Datenbank (NVD) und beim Hersteller prüfen.

#### Ansatz B: Shelly (WLAN-Relais mit potentialfreiem Kontakt) + Apple Home (Matter oder Homebridge)
- **Beschreibung:** Ein Shelly-Gerät der Gen2/Gen3-Reihe (z. B. Plus 1, 1 Gen3 oder die Mini-Varianten) schaltet als Impuls-Relais PB↔GND. Der Torzustand wird über einen separaten Sensor erfasst, z. B. Shelly BLU Door/Window (Bluetooth) oder ein verdrahteter Reed-Kontakt am Schaltereingang des Shelly. Die Einbindung in Apple Home erfolgt über:
  - **Matter** (Firmware-Unterstützung je nach Modell/Version zu prüfen). Nach meinem Kenntnisstand erscheint das Gerät in Apple Home dann eher als Schalter/Sensor statt als "Garagentor". Das ist **zu verifizieren**.
  - **Homebridge** (Raspberry Pi/Server im Heimnetz) mit Shelly-Plugin, das einen echten "Garage Door Opener" in HomeKit abbildet. Dazu ist ein zusätzlicher Dauerbetriebs-Rechner nötig.
- **Voraussetzungen:**
  - Das Datenblatt des konkreten Shelly-Modells ist zu prüfen: Eingangsspannungsbereich (falls Versorgung mit 24 V DC geplant), Stromaufnahme, ob der Relaisausgang tatsächlich potentialfrei ist, und die Relais-Auto-Off-Funktion.
  - Es müssen **Auto-Off (Impulsdauer)** und **Standardzustand nach Spannungswiederkehr = AUS** konfiguriert sein, damit das Relais nicht dauerhaft PB schliesst und beim Neustart keine Torbewegung auslöst.
  - Home-Hub (Apple TV/HomePod) für Fernzugriff und Automationen, falls gewünscht.
- **Vor- und Nachteile:**
  - (+) Hohe Konfigurierbarkeit der Sicherheitslogik (Auto-Off, Power-on-Default, Authentifizierung, Firmware-Update-Steuerung).
  - (+) Lokale Steuerung möglich, keine Cloud-Pflicht (je nach Konfiguration). Modular erweiterbar (Sensoren).
  - (+) Kein Eingriff in den Antrieb ausser PB/GND. Der Rückbau ist einfach.
  - (−) Der Torzustand ist die Schwachstelle: Mit einem einzelnen Sensor ist nur "geschlossen / nicht geschlossen" sauber erfassbar. Für "offen" und "in Bewegung" braucht es zwei Sensoren oder eine Logik mit Laufzeit-Timer.
  - (−) Die native "Garagentor"-Darstellung in Apple Home erfordert evtl. Homebridge (zusätzlicher Wartungsaufwand).
  - (−) Bekannte Schwachstellen und Authentifizierungsdefaults sind pro Modell und Firmware zu prüfen (frühere Shelly-Generationen hatten Authentifizierung standardmässig deaktiviert; **aktuelle Lage für das Zielmodell: Recherche-Lücke**).

#### Ansatz C: DIY-Mikrocontroller (ESP32 mit Relais/Optokoppler und Sensoren)
- **Beschreibung:** ESP32 mit nativem HomeKit (z. B. Bibliothek HomeSpan) oder mit ESPHome plus Home Assistant (HomeKit Bridge). Ausgang über Relais oder Optokoppler an PB/GND. Zustandserfassung über Reed-Kontakte (offen und geschlossen), Neigungs-/Beschleunigungssensor am Tor oder Abstandssensor (ToF) an der Decke.
- **Voraussetzungen:**
  - Elektronik- und Programmierkenntnisse, geeignetes Gehäuse (Garage: Feuchte/Staub).
  - **Stromversorgung bevorzugt über ein separates, zertifiziertes Steckernetzteil** (Deckensteckdose), nicht über die 24-V-Zubehörklemmen. Begründung: Ein ESP32 hat beim WLAN-Senden Stromspitzen, und 100 mA bei 24 V (= 2,4 W) sind je nach Wandler knapp. **Das ist eine Annahme, die durch Messung validiert werden muss.**
  - Der Impulskontakt sollte galvanisch getrennt erfolgen (Relais/Optokoppler), damit keine Masseverbindung zwischen Antrieb und Steuerung entsteht.
- **Vor- und Nachteile:**
  - (+) Maximale Kontrolle: Zwei Endlagensensoren, Timeout-Logik, Fehlerzustand "unbekannt", Benachrichtigungen, Protokollierung.
  - (+) Geringste Hardwarekosten.
  - (−) Höchster Aufwand und höchste Eigenverantwortung (OTA-Updates, Sicherheit, Wartung, Fail-Safe-Verhalten).
  - (−) Ohne sauberes Design (Watchdog, Relais-Default AUS beim Booten) besteht das Risiko ungewollter Impulse (z. B. beim Flashen oder Neustart, GPIO-Zustand beim Booten).
  - (−) Sicherheit ist selbst zu gewährleisten (keine Standardpasswörter, Pairing-Code, keine offenen Ports).

#### Ansatz D: Funk-Bridge (Klonen oder Nachbilden der HORI-Fernbedienung per RF/Sub-GHz)
- **Beschreibung:** Ein Funkmodul (z. B. ESP32 mit CC1101) oder eine universelle RF-Bridge sendet das Funktelegramm der Fernbedienung.
- **Voraussetzungen:** Funkfrequenz, Protokoll und Rolling-Code-Verfahren der HORI-Fernbedienung (**Recherche-Lücke, nicht belegt**).
- **Vor- und Nachteile:**
  - (−) Bei Rolling-Code ist ein einfaches Klonen/Replay nicht möglich. Eine zusätzliche Fernbedienung muss mit dem Empfänger angelernt werden. Ob und wie der Antrieb das erlaubt, steht in der Anleitung (**zu prüfen**).
  - (−) Gefahr, die Sicherheit der Funkfernbedienung zu schwächen (Constraint aus Phase 1).
  - (−) Kein Statuskanal.
  - (+) Kein Eingriff an den Klemmen.
  - **Bewertung:** Wegen des vorhandenen PB-Eingangs (Impulseingang) nicht nötig. Nicht empfohlen.

#### Ansatz E: Hersteller-eigenes Zubehör von HORI
- **Beschreibung:** Offizielles Smart-Home-/WLAN-/Bluetooth-Modul oder App-Zubehör von HORI für diese Antriebsreihe.
- **Status:** **Recherche-Lücke.** Ich konnte keine belegte Information zu einem solchen Zubehör für den "like it pro 600" liefern. Vor einer Entscheidung ist beim Hersteller/Fachhändler (und im Zubehörkapitel der Anleitung) nachzufragen. Ein offizielles Modul wäre garantietechnisch der sicherste Weg, ist aber nicht belegt, und die Apple-Home-Kompatibilität wäre zusätzlich zu prüfen.

#### Ausgeschlossen: "Smart-Plug-Hack" (Antrieb über schaltbare Steckdose steuern)
- Der Antrieb reagiert auf **Impulse**, nicht auf Netzspannung. Das Trennen der Versorgung löst keine kontrollierte Torfahrt aus und kann Positions-/Kraftlernwerte oder Sicherheitsfunktionen beeinflussen. Dies widerspricht den Sicherheitsanforderungen aus Phase 1. Nicht weiter verfolgt.

---

### 3. Vergleichsmatrix (Kriterien basierend auf Anforderungen)

| Lösungsansatz | Kosten | Aufwand | Eingriff in Hardware | Sicherheit | Eignung für Ziel |
|---|---|---|---|---|---|
| A: Kommerzielles HomeKit-Kit (z. B. Meross/Tailwind) | Niedrig bis mittel (Richtwert, vor Kauf prüfen) | Niedrig | 2 Klemmen (PB/GND), reversibel | Mittel: wenig Einfluss auf Firmware/Update-Verhalten, Sensoreignung offen | Hoch für MVP, wenn Sensor passt |
| B: Shelly + Apple Home (Matter/Homebridge) | Niedrig bis mittel | Mittel | 2 Klemmen (PB/GND) + externe Sensoren, reversibel | Mittel bis hoch bei sauberer Konfiguration (Auto-Off, Auth) | Hoch, v. a. bei Wunsch nach Kontrolle |
| C: DIY ESP32 | Niedrig | Hoch | 2 Klemmen (PB/GND) + Sensoren, reversibel | Abhängig von Eigenleistung (hoch möglich, aber fehleranfällig) | Hoch, wenn Know-how vorhanden |
| D: Funk-Bridge / RF-Klon | Mittel | Hoch, Machbarkeit unklar | Keiner an Klemmen, aber ggf. Anlernen am Empfänger | Niedrig bis mittel (Rolling-Code-/Replay-Risiko) | Niedrig (unnötig, da PB vorhanden) |
| E: HORI-Zubehör | Unbekannt | Unbekannt | Unbekannt | Unbekannt | **Recherche-Lücke** |
| Smart-Plug-Hack | Niedrig | Niedrig | Keiner | Sehr niedrig, funktional ungeeignet | Ausgeschlossen |

Kostenangaben sind qualitative Einschätzungen ohne aktuelle Preisrecherche.

**Gemeinsamer Engpass aller Ansätze A–C: die Zustandserfassung.** Mögliche Sensorik (alle ohne Eingriff in die Antriebselektronik):
- Reed-/Magnetkontakt "geschlossen" und optional "offen".
- Neigungs-/Beschleunigungssensor am Torblatt (besonders bei Sektionaltoren geeignet).
- ToF-Abstandssensor an der Decke.
- "In Bewegung" lässt sich ableiten aus Befehl plus Laufzeit-Timer plus Sensorwechsel. Ist die Laufzeit unbekannt oder gestört, wird "unbekannt" angezeigt (Anforderung aus Phase 1).

Die Torart (Sektionaltor, Schwingtor, Rolltor) ist **nicht bekannt** und beeinflusst die Sensorwahl. Das ist zu klären.

---

### 4. Quellierte Fakten und Annahmen

**Fakten (vom Nutzer aus der HORI-Anleitung übermittelt; Seitenangabe/Wortlaut noch zu belegen):**
- Der HORI like it pro 600 hat auf der Rückseite einen Anschluss für externes Zubehör mit 2 Klemmen "PB" und "GND" (Impulseingang für Taster).
- Es gibt Klemmen für 24 V DC und GND zur Versorgung von Zubehör, maximale Zubehörstromaufnahme 100 mA.
- Standort: Schweiz (Nutzerangabe).
- Zuverlässigkeit: Herstellerhandbuch, aber über den Nutzer vermittelt. Empfehlung: Seite/Kapitel und Foto der Klemmenbelegung in die Dokumentation aufnehmen.

**Offene Recherche-Lücken (HORI-spezifisch, nicht belegt, nicht angenommen):**
- Elektrische Eigenschaften von PB: Leerlaufspannung, Strom beim Schliessen, Mindest-/Maximal-Impulsdauer. Ist PB als Schliesser (NO) ausgelegt?
- Funktionslogik von PB: Auf-Stopp-Zu-Folge oder andere Logik? Gibt es getrennte Auf-/Zu-Eingänge?
- Gibt es einen Statusausgang, Endlagenkontakt, Lampen-/Warnlichtausgang, Busschnittstelle oder Erweiterungssteckplatz?
- Ist PB bereits belegt (z. B. durch einen Taster oder anderes Zubehör)?
- Funkfrequenz und Protokoll der Fernbedienung (Rolling-Code?).
- Verhalten der Hinderniserkennung bei fremden Impulsen (z. B. Impuls während der Fahrt = Stopp?).
- Garantiebedingungen für Zubehör und Eingriffe, offizielles HORI-Smart-Zubehör.
- Torart, Montagesituation, Platz an der Steuerung, Versorgung der Deckensteckdose (dauerhaft/geschaltet).
- Umgebungsbedingungen in der Garage (Temperaturbereich, Feuchte).

**Annahmen, die validiert werden müssen:**
- *Potentialfreier Kontakt genügt für PB:* Begründung: Die Beschreibung "Impulseingang für Taster" mit GND-Bezug spricht dafür. **Messung nötig** (Spannung an PB gegen GND im Leerlauf).
- *24-V-Versorgung ist für ein WLAN-Gerät nutzbar:* Der Spannungs-/Stromrahmen (100 mA) ist belegt, die Eignung hängt aber von Datenblatt, Einschaltstrom und WLAN-Spitzenstrom ab. **Empfehlung: Versorgung über ein separates Steckernetzteil**, bis das Gegenteil belegt ist. Ein Kurzschluss oder Überlast am 24-V-Ausgang könnte die Antriebssteuerung beeinträchtigen.
- *Fernbedienung bleibt voll funktionsfähig:* Das gilt, wenn PB parallel verwendet wird und nicht belegt ist (siehe Lücken).
- *Shelly-Relais ist potentialfrei, Auto-Off und Power-on-Default sind konfigurierbar:* aus meinem Kenntnisstand, **vor Kauf am Datenblatt des konkreten Modells prüfen**.
- *Matter-Darstellung in Apple Home als Garagentor:* nicht sicher. Nach meinem Kenntnisstand ist die native Garagentor-Darstellung über Matter nicht zuverlässig gegeben (**zu verifizieren**, abhängig von iOS-Version und Gerätetyp).
- *Apple Home verlangt bei Garagentoren erhöhte Bestätigung (Entsperren des iPhones für Siri, Bestätigung bei Automationen):* nach meinem Kenntnisstand so, **in der aktuellen iOS-Version zu prüfen**. Das wäre positiv für die Sicherheitsanforderung "bewusste Bestätigung".

**Sicherheit/Normen/Recht (Schweiz) – zu prüfen, nicht abschliessend bewertet:**
- Kraftbetätigte Tore unterliegen u. a. EN 13241 (Produktnorm) und EN 12453 (Nutzungssicherheit) sowie dem Maschinenrecht (in der Schweiz die Maschinenverordnung, MaschV). Diese Normen stellen Anforderungen an Schliessen ohne Sichtkontakt, Kraftbegrenzung und Zusatz-Sicherheitseinrichtungen (z. B. Lichtschranke). **Offene Frage:** Wird durch das Nachrüsten einer fernbedienten Steuerung die ursprüngliche Konformität des Tors beeinträchtigt, und wird der Nutzer dadurch rechtlich zum "Hersteller" einer wesentlich veränderten Anlage? Das ist mit dem Hersteller oder einem Torfachbetrieb zu klären.
- Elektrik: Die Arbeiten betreffen 24-V-DC-Kleinspannung am Zubehöranschluss, die Netzseite besteht nur aus einem Steckernetzteil. Eingriffe an 230-V-Teilen im Antrieb sind ausgeschlossen (Anforderung Phase 1). Die Einordnung nach Schweizer NIV ist bei Unsicherheit mit einer Elektrofachperson zu klären.
- **Designempfehlungen aus der Recherche, die die Sicherheitsanforderungen unterstützen:**
  - Relais mit Auto-Off (kurzer Impuls, nicht dauerhaft geschlossen).
  - Relais-Standardzustand nach Boot oder Spannungswiederkehr = AUS.
  - Befehls-Entprellung gegen doppelte Impulse.
  - Zustand "unbekannt" bei Sensorausfall.
  - Schliessen ggf. nur mit Bestätigung oder Sichtkontakt-Hinweis.
  - Keine Cloud-/Port-Freigabe, Fernzugriff nur über den Apple-Home-Hub.

**Cybersecurity-Aspekte der Komponenten:**
- Bekannte Schwachstellen konkreter Modelle (Shelly, Meross, Tailwind, HomeSpan/ESPHome) werden **nicht aus dem Gedächtnis behauptet**: **Recherche-Lücke.** Vor Kauf prüfen in: NVD (nvd.nist.gov), Herstellersicherheitsseiten und Release-Notes.
- Generell zu prüfen: Authentifizierung standardmässig aktiv, Passwort-/Pairing-Schutz, Firmware-Update-Prozess (keine Torbewegung beim Update), Cloud-Abhängigkeit, lokale offene Dienste (HTTP-API ohne Auth), Zeitraum der Herstellerunterstützung.
- HomeKit/Matter nutzen verschlüsselte, authentifizierte lokale Kommunikation (Pairing-Code). Das ist ein Vorteil gegenüber ungeschützten HTTP-/MQTT-Schnittstellen. Details sind je Gerät zu verifizieren.

---

### 5. Quellenverzeichnis

*Hinweis: Die folgenden URLs sind Domain-Verweise. Konkrete Deeplinks zu Datenblättern wurden in dieser Recherche nicht live verifiziert und sind vom Nutzer bzw. im nächsten Schritt zu ergänzen.*

1. **HORI like it pro 600 – Bedienungs-/Montageanleitung** (Nutzer hat sie gefunden): Primärquelle für PB/GND und 24 V/100 mA. *Zuverlässigkeit: hoch (Hersteller), Seitenangabe und Dokumentversion fehlen. Bitte Link/Datei und Kapitel dokumentieren.* Hersteller: https://www.hori.de
2. **Shelly-Produktdokumentation (Datenblätter, Knowledge Base, Matter-Hinweise)**: https://www.shelly.com / https://kb.shelly.cloud. *Zuverlässigkeit: hoch (Hersteller), vor Kauf modellspezifisch prüfen.*
3. **Meross (MSG100, Garagentoröffner mit HomeKit)**: https://www.meross.com. *Zuverlässigkeit: hoch (Hersteller), Verfügbarkeit/Eignung prüfen.*
4. **Tailwind (iQ3, HomeKit-Garagentorsteuerung)**: https://gotailwind.com. *Zuverlässigkeit: hoch (Hersteller).*
5. **Homebridge (Shelly-Plugins, Garage Door Opener)**: https://homebridge.io. *Zuverlässigkeit: mittel (Community-Projekt).*
6. **HomeSpan (ESP32-HomeKit-Bibliothek)**: https://github.com/HomeSpan/HomeSpan. *Zuverlässigkeit: mittel bis hoch (aktiv gepflegtes Open-Source-Projekt).*
7. **ESPHome**: https://esphome.io. *Zuverlässigkeit: mittel bis hoch (Open Source, Dokumentation).*
8. **Apple Support – Home-App, Garagentor-Zubehör, Home-Hub**: https://support.apple.com. *Zuverlässigkeit: hoch (Hersteller).*
9. **Schwachstellen-Datenbank NVD**: https://nvd.nist.gov. *Zuverlässigkeit: hoch, zur Recherche je Modell nutzen.*
10. **Schweizer Rechtsgrundlagen (Maschinenverordnung, NIV)**: https://www.fedlex.admin.ch. *Zuverlässigkeit: hoch (amtlich), Anwendbarkeit juristisch/fachlich prüfen.*
11. **Normen EN 13241, EN 12453** (kostenpflichtig, über SNV: https://www.snv.ch). *Zuverlässigkeit: hoch (Normtext), Inhalt in dieser Recherche nur als Themenhinweis, nicht als zitierte Anforderung.*

---

**Empfohlene nächste Klärungsschritte (vor Architekturentscheid):**
1. Anleitung auf PB-Logik (Impulsfolge), Impulsdauer, Statusausgänge, Zubehörhinweise und Garantie prüfen und Seitenverweise liefern.
2. PB/GND im Leerlauf mit Multimeter messen (Spannung) und prüfen, ob PB frei ist.
3. Torart klären (Sensorwahl) und Montageplatz für Zusatzgerät und Sensor prüfen.
4. HORI oder einen Torfachbetrieb zu Zubehör, Garantie und Fernschliessen ohne Sichtkontakt anfragen.
5. Entscheiden: Soll Apple Home ein natives "Garagentor" zeigen (spricht für A oder B mit Homebridge/C), oder genügt eine Schalter-/Sensor-Darstellung (B mit Matter)?