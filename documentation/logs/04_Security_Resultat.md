### 1. Gefährdungsanalyse (Threat Model)
- **Physische Risiken:** 
  - **Quetsch- und Stossgefahr:** Das Tor schliesst unbeaufsichtigt (z.B. aus der Ferne über die App), während sich eine Person oder ein Fahrzeug im Torbereich befindet, und die Hinderniserkennung des "HORI like it pro 600" löst zu spät oder gar nicht aus.
  - **Unbeabsichtigte Torfahrt beim Booten:** Der Microcontroller löst nach einem Stromausfall ungewollt das Relais aus (Tor öffnet bei Strom-Wiederkehr).
- **Digitale Risiken (Cybersecurity):** 
  - **Lokaler Netzwerkzugriff:** Ein unbefugter Dritter verschafft sich Zugang zum 2,4 GHz WLAN und löst das unverschlüsselte lokale Protokoll des Meross aus.
  - **Cloud-Abhängigkeit (Firmware):** Schwachstellen in der Meross-Infrastruktur könnten im Worst-Case eine Fremdsteuerung ermöglichen, falls das Gerät nicht rein lokal betrieben wird.
- **Nutzer-Risiken (Usability Security):** 
  - **Siri-Voice-Hack:** Jemand ruft von ausserhalb des Hauses (z.B. durch ein offenes Fenster) "Hey Siri, öffne das Garagentor" an einen HomePod im Haus.
  - **Pocket-Dialing (Hosentaschen-Bedienung):** Der Nutzer drückt aus Versehen in der Apple Home App auf das Tor-Icon, ohne Sichtkontakt zum Tor zu haben.
  - **Toggel-Prellen:** Ein ungeduldiger Nutzer drückt mehrfach schnell hintereinander auf "Öffnen", was den Antrieb verwirrt.

### 2. Bewertung der Architektur
Die vorgeschlagene Architektur (Meross MSG100HK + HORI Wandschalter-Eingang) ist grundlegend sicher umsetzbar. Die direkte Apple HomeKit-Integration ermöglicht eine starke lokale Verschlüsselung und Nutzkontrolle. Der hardwareseitige Magnetkontakt verhindert, dass die App bei schnellem Mehrfachdrücken (Prellen) "blind" schaltet, da das System immer den physischen Torzustand abwartet. Das Hauptrisiko bleibt das *unbeaufsichtigte Schliessen* ohne zusätzliche physische Lichtschranke am HORI-Antrieb.

### 3. Zwingende Gegenmassnahmen (Security Requirements)
- **Massnahme 1 (Voice-Authentifizierung erzwingen):** In den iOS-Einstellungen für HomeKit ist die Option "Persönliche Anfragen auf dem HomePod" bzw. die Bedienung von sicherheitsrelevanten Geräten (wie Türen/Tore) zwingend so zu konfigurieren, dass für das *Öffnen* via Sprachbefehl eine Authentifizierung (FaceID/TouchID am iPhone) erforderlich ist. 
- **Massnahme 2 (Netzwerkisolation - optional aber empfohlen):** Das Meross-Gerät sollte in einem dedizierten 2,4 GHz IoT-Gast-WLAN betrieben werden, das vom Hauptnetzwerk (Laptops, Handys) isoliert ist, aber vom Apple Home Hub erreicht werden kann (mDNS Forwarding / Bonjour).
- **Massnahme 3 (Cloud-Blockade):** Nach dem initialen Firmware-Update über die Meross-App sollte (sofern der Router dies unterstützt) dem MSG100HK der direkte Zugriff auf das Internet (WAN) gesperrt werden. Dank HomeKit kommuniziert das Gerät lokal mit dem Apple Hub (Apple TV/HomePod), wodurch die Steuerung von aussen weiterhin über die verschlüsselte Apple-Cloud möglich bleibt, die unsichere Hersteller-Cloud jedoch ausgeschlossen wird.
- **Massnahme 4 (Hinderniserkennung prüfen):** Vor der aktiven Nutzung *muss* physisch getestet werden, ob der HORI-Antrieb bei einem Hindernis (z.B. einem weichen Pappkarton) die Kraftabschaltung auslöst, da das Schliessen via App nun ohne Sichtkontakt erfolgen kann.

### 4. Freigabeempfehlung
Die Architektur wird hiermit unter der strikten Bedingung freigegeben, dass **Massnahme 1 (Apple HomeKit Sicherheitsfreigabe für Tore)** und **Massnahme 4 (Physischer Kraftabschaltungs-Test)** vor dem regulären Betrieb im Rahmen des Testplans geprüft und dokumentiert werden. Die Implementierung (Phase 5) kann sicher gestartet werden.