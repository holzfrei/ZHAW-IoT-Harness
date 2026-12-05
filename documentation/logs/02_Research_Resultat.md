### 1. Zusammenfassung des State of the Art
Basierend auf den Nutzerangaben gemäss der "Montage- und Betriebsanleitung des HORI like it pro 600" verfügt der Garagentorantrieb über zwei wesentliche, dokumentierte Schnittstellen, die für ein nicht-invasives IoT-Retrofit genutzt werden können:
1. Einen physischen Anschluss für einen Wandschalter (Kabelgebunden, typischerweise ein potentialfreier Schliesserkontakt / Impuls-Eingang).
2. Eine 433-MHz-Funkschnittstelle (kabellos).

Der aktuelle Markt (State of the Art) bietet für diese Schnittstellen drei etablierte Kategorien von Lösungsansätzen, um das Tor mit iOS zu steuern, ohne den Antrieb dauerhaft zu verändern.

### 2. Evaluierte Lösungsansätze

#### Ansatz A: Kommerzielle Retrofit-Lösung (z.B. Meross MSG100 / MSG200)
- **Beschreibung:** Ein kommerzieller Smart-Home-Garagentoröffner, der parallel zum Wandschalter an die Klemmen des HORI-Antriebs angeschlossen wird. Er verfügt über einen eigenen, verkabelten Magnetkontakt zur Erfassung des Tor-Status (Offen/Geschlossen).
- **Voraussetzungen:** 230V Steckdose, WLAN-Empfang in der Garage, Nutzung der Wandschalter-Klemmen am Antrieb.
- **Vor- und Nachteile:** 
  - *Vorteile:* Native Apple HomeKit-Zertifizierung (direkt in iOS integrierbar), inkludiert einen verlässlichen Status-Sensor, sehr einfache Einrichtung.
  - *Nachteile:* Relativ teuer (~40-50 CHF/EUR), Abhängigkeit von der Hersteller-Cloud (bei Firmware-Updates).

#### Ansatz B: WLAN-Relais / Microcontroller (z.B. Shelly 1 Gen3 oder Shelly Plus 1)
- **Beschreibung:** Ein kompaktes Smart-Relais, das als "smarter Wandschalter" agiert. Das Relais schliesst den Stromkreis am Wandschalter-Eingang des HORI-Antriebs für ca. 1 Sekunde (Impuls).
- **Voraussetzungen:** 230V, 12V oder 24V Stromversorgung (muss im HORI-Handbuch geprüft werden, ob der Antrieb 24V DC ausgibt, sonst 230V Anschluss nötig), WLAN in der Garage.
- **Vor- und Nachteile:**
  - *Vorteile:* Sehr günstig (~15 CHF/EUR), extrem klein, arbeitet zu 100% lokal (keine Cloud-Pflicht), lässt sich über Homebridge oder alternative Firmware (z.B. von *mongoose-os-apps*) direkt in Apple HomeKit einbinden.
  - *Nachteile:* Status-Erkennung (Offen/Zu) erfordert den zusätzlichen Anschluss eines Reed-Schalters (Shelly Add-on) oder einen separaten Sensor; erfordert elektrotechnisches Basiswissen (Verkabelung).

#### Ansatz C: 433-MHz Smart Bridge (z.B. Broadlink RM4 pro oder Sonoff RF)
- **Beschreibung:** Ein Smart-Hub, der das 433-MHz-Funksignal der Originalfernbedienung oder des optionalen Funk-Wandtasters lernt (klont) und über das WLAN an das iOS-Gerät weiterreicht.
- **Voraussetzungen:** WLAN, 5V USB-Stromversorgung, kompatibles 433-MHz-Protokoll (kein strenger Rolling-Code, der externe Hubs aussperrt).
- **Vor- und Nachteile:**
  - *Vorteile:* Absolut kein Eingriff in die Verkabelung nötig (100% kontaktlos), in wenigen Minuten eingerichtet.
  - *Nachteile:* Hohes Risiko der Inkompatibilität (viele moderne Torantriebe wie der HORI nutzen wechselnde Verschlüsselungen / Rolling Code auf 433 MHz, was das Klonen durch einfache Bridges verhindert). *Keinerlei* Status-Rückmeldung möglich (man weiss in der App nicht, ob das Tor offen oder zu ist).

### 3. Vergleichsmatrix (Kriterien basierend auf Anforderungen)

| Lösungsansatz | Kosten | Aufwand | Eingriff in Hardware | Sicherheit / Resilienz | Eignung für Ziel |
|---|---|---|---|---|---|
| **A: Meross MSG100** | Mittel (~45€) | Niedrig | Minimal (2 Drähte an Wandschalter-Klemme) | Hoch (nativer Apple Home Support, lokal & sicher) | Sehr hoch (MVP+ Status erfüllt) |
| **B: Shelly 1 Plus** | Sehr tief (~15€) | Mittel (Kabel konfektionieren) | Minimal (2 Drähte an Wandschalter-Klemme) | Hoch (100% lokal steuerbar, keine Cloud nötig) | Hoch (Statusanzeige erfordert Add-on) |
| **C: 433-MHz Bridge**| Mittel (~30€) | Sehr niedrig | Keiner | Niedrig (Sicherheitsrisiko durch Replay-Attacken, potenziell inkompatibel wegen Rolling Code) | Gering (Fehlender Status, oft instabil) |

### 4. Quellierte Fakten und Annahmen
- **Fakt 1:** Der HORI like it pro 600 unterstützt einen physischen Wandschalter (Quelle: Nutzerangabe gemäss Montage- und Betriebsanleitung). Dies ist der Industriestandard für einen potentialfreien Schliesserkontakt.
- **Fakt 2:** Der HORI like it pro 600 arbeitet mit 433 MHz Funk (Quelle: Nutzerangabe).
- **Annahme 1 (muss validiert werden):** Es liegt in der Garage ausreichendes WLAN-Signal für die iOS-Kommunikation vor.
- **Annahme 2 (Risiko für Ansatz C):** Es wird angenommen, dass der 433 MHz Funk des HORI mit einem "Rolling Code" gesichert ist, was gängige RF-Bridges unbrauchbar macht (Standard bei Antrieben ab ca. 2010).

### 5. Quellenverzeichnis
1. Nutzerangabe (Bezugnahme auf Montage- und Betriebsanleitung HORI like it pro 600, Kap. "optionales Anschlusszubehör").
2. Meross Produktdokumentation: [meross.com/smart-garage-door-opener](https://www.meross.com/)
3. Shelly Plus 1 Spezifikationen (potentialfreies Relais): [shelly.com/shelly-plus-1](https://shelly.com/)