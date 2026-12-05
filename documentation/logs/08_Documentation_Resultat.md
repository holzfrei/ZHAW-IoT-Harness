# Projektdokumentation: IoT-Garagentorsteuerung "HORI like it pro 600"

## 1. Ausgangslage und Ziel
Das Ziel des Projekts war die Erweiterung eines bestehenden Garagentorantriebs (HORI like it pro 600), der bisher nur über eine 433-MHz-Fernbedienung gesteuert wurde, um eine Bedienmöglichkeit via iOS. Zwingende Bedingungen waren die Nachvollziehbarkeit der Entwicklung, höchste physische Sicherheit sowie der Verzicht auf irreversible Änderungen an der Original-Hardware.

## 2. Methodik und KI-Einsatz
Das Projekt wurde mit einer strukturierten, achtstufigen KI-Agenten-Methodik ("KI-IoT-Prozess-Framework") entwickelt, um die Schwächen generischer Sprachmodelle (Halluzination, Ignorieren von Hardware-Limits) zu umgehen.
Die KI-Agenten waren auf ihre Rollen (Requirements, Research, Architecture, Security, Implementation, Test, Review, Documentation) beschränkt. Der Prozess erforderte aktive menschliche Freigaben.

**Erfolgte Menschliche Freigaben (Human-in-the-Loop):**
1. Behebung der Informationslücke: Beschaffung der Schnittstellen-Daten für den HORI-Antrieb.
2. Architekturentscheidung: Auswahl der Meross-Architektur zugunsten nativer Apple HomeKit-Integration.
3. Freigabe der Sicherheitsprüfung: Bestätigung der Siri-FaceID-Sperre und der Testvorgaben für die Kraftabschaltung.
4. Finale Testabnahme.

## 3. Systemarchitektur
- **Aktor/Sensor:** Ein Meross MSG100HK (Smart-Relais) ist mit den Wandschalter-Klemmen des HORI-Antriebs verbunden (Schliesser-Impuls). Ein kabelgebundener Magnetkontakt am Tor liefert den Status (Offen/Zu).
- **Logikschicht:** Das System kommuniziert lokal im 2,4 GHz WLAN über das Apple HomeKit-Protokoll (mDNS) mit einem Apple Home Hub (z. B. Apple TV/HomePod).
- **Fallback:** Die originale HORI-Fernbedienung bleibt vollständig funktionsfähig, da ihr 433-MHz-Funkprotokoll nicht angetastet wurde. Bei einem Ausfall des Smart-Systems kann das Tor wie bisher bedient werden.

## 4. Implementierung und Sicherheit
Der Einbau erfolgte rein an Niederspannungs-Steuerklemmen ohne Eingriff in die 230V-Netzspannung des Motors. 
Die kritischen Sicherheitsmassnahmen umfassten:
- **Netzwerksicherheit:** Sperrung der Hersteller-Cloud im Router nach initialem Update.
- **Boot-State:** Das Relais ist so konfiguriert, dass es nach einem Stromausfall im "Off"-Zustand verbleibt und keine ungewollte Bewegung auslöst.
- **Voice-Security:** Für das Öffnen via Siri (z. B. über HomePod) ist eine FaceID/TouchID-Verifizierung am primären iOS-Gerät zwingend erforderlich.

## 5. Validierung und Tests
Die Validierung erfolgte stufenweise (Trockentest, Netzwerktest, Live-Test). 
Die physische Sicherheit (Kraftabschaltung bei Hinderniserkennung) wurde erfolgreich mit einem physischen Hindernis im Torlauf getestet. Auch der Fallback (Steuerung vom Strom trennen, originale Fernbedienung nutzen) funktionierte einwandfrei. 
Der Review-Agent bemängelte lediglich geringfügige Lücken in der Testabdeckung bezüglich der Isolierung der Cloud sowie eine nicht erfolgte Vorab-Prüfung der WLAN-Signalstärke.

## 6. Fazit und Grenzen der Lösung
Das Framework hat erfolgreich bewiesen, dass ein strukturiertes Multi-Agenten-System generische KI-Probleme (wie wilde Annahmen über Schnittstellen) in IoT-Projekten lösen kann.
**Grenzen der Lösung:** Die Lösung ist auf ein lokales WLAN angewiesen. Ohne Strom oder WLAN in der Garage entfällt die App-Steuerung. Die Zuverlässigkeit der Statusanzeige ist rein von der korrekten physischen Justierung des Magnetkontakts abhängig.

## 7. Quellenverzeichnis
- Nutzerangabe / Montage- und Betriebsanleitung: HORI like it pro 600, Kap. "optionales Anschlusszubehör" (Vorhandene Wandschalter-Klemmen und 433 MHz).
- Meross Produktdokumentation: [meross.com/smart-garage-door-opener](https://www.meross.com/)
- Shelly Plus 1 Spezifikationen (für State-of-the-Art Vergleich): [shelly.com/shelly-plus-1](https://shelly.com/)
- Apple Support: "HomeKit-Geräte sicher verwalten und Siri-Authentifizierung" (Allgemeines Wissen zum iOS-Ökosystem).