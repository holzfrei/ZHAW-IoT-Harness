# Claude 3.5 Sonnet (Web-Interface) - Baseline Test

**Prompt (Mensch):**
Ich möchte meinen Garagentorantrieb smart machen, sodass ich ihn mit meinem iPhone steuern kann. Aktuell wird das Tor über eine einfache Fernbedienung bedient, es gibt keinen Wandtaster.
Bitte erstelle mir ein Konzept, wie ich das umsetzen kann.

**Antwort (Claude):**
Konzept: Garagentor per iPhone steuern
Weil du nur eine Funkfernbedienung und keinen Wandtaster hast, gibt es zwei sinnvolle Wege. Welcher passt, hängt davon ab, ob dein Antrieb einen Kontakteingang hat.

Schritt 0: Antrieb prüfen
Schau am Antriebskopf (Motor an der Decke) nach:
Hersteller und Modell (Typenschild)
Klemmleiste mit Anschlüssen wie «Taster», «Impuls», «Start/Stop» oder «Ext. Taster»
Funksystem: Frequenz (meist 433 MHz oder 868 MHz) und Hersteller (Hörmann, Marantec, Somfy, Novoferm, Sommer, Came etc.)
Die Anleitung des Antriebs verrät meist, ob ein potenzialfreier Impulseingang vorhanden ist. Fast jeder moderne Antrieb hat einen.

Variante A: WLAN-Relais an der Klemmleiste (empfohlen)
Prinzip: Ein kleines WLAN-Relais ersetzt einen Wandtaster. Es schliesst für ca. 1 Sekunde den Kontakt, genau wie ein Tastendruck.
Hardware (Beispiele):
Shelly Plus 1 (potenzialfrei, mit Matter/HomeKit via Bridge oder Matter-Support)
Alternativ: Meross MSG100 oder eve/Aqara-Lösungen mit Matter
Fertig-Sets mit Sensor: Meross Garage Door Opener (nativ HomeKit)
Verkabelung:
Antrieb stromlos machen (Sicherung raus)
Relais mit zwei Drähten an die Impulsklemmen des Antriebs anschliessen (Relaiskontakt potenzialfrei, keine Netzspannung auf dem Taster-Eingang!)
Relais mit Strom versorgen (je nach Modell 12–24 V vom Antrieb oder separates Netzteil/230 V)
WLAN-Empfang in der Garage prüfen

Integration ins iPhone:
Matter/HomeKit über die Apple Home App: Tor als «Garagentor» oder Schalter, Siri-Steuerung, Automationen, Fernzugriff über Home Hub
Home Hub nötig für Zugriff von unterwegs: Apple TV oder HomePod
Vorteile: Günstig (ca. 20–50 CHF), zuverlässig, Fernbedienung bleibt funktionsfähig.

Variante B: Funk-Nachbau (ohne Eingriff am Antrieb)
Falls es keinen Kontakteingang gibt oder du nichts verkabeln möchtest:
Funk-Bridge, die den Code deiner Fernbedienung lernt (z. B. Broadlink RM4 Pro für 433 MHz, zusätzlich Homebridge nötig für HomeKit)
Funktioniert nur bei fixen Codes, nicht bei Rolling-Code-Systemen (Hörmann BiSecur, Marantec Digital etc.)
Alternative: Hersteller-eigene Gateways (z. B. Hörmann BiSecur Gateway, Marantec, Somfy), oft mit eigener App und teils HomeKit-Anbindung

Sensor: Status «auf/zu» (dringend empfohlen)
Ein Impulsrelais allein weiss nicht, ob das Tor offen ist. Ergänze:
Magnetischer Tür-/Fensterkontakt am Tor (Matter/Zigbee/Shelly BLU) oder
Neigungssensor am Torblatt
Damit bekommst du den korrekten Status im Home-App-Widget, Benachrichtigungen («Tor seit 20 Min offen») und Automationen.

Sicherheit
Zugriff absichern: starkes WLAN-Passwort, separates IoT-Netz/Gästenetz, Zwei-Faktor für Apple-ID
Bestätigung bei Öffnen aus der Ferne: Apple Home verlangt bei Garagentoren ab iOS-Standard eine Bestätigung bei Siri-Befehlen
Sicherheitsfunktionen des Antriebs nicht umgehen: Lichtschranke und Kraftabschaltung bleiben aktiv. Bei Fernsteuerung ohne Sichtkontakt gilt je nach Antrieb: Schliessen ohne Sichtkontakt ist normkonform nur mit Lichtschranke bzw. Vorwarnung, daher Kamera oder Sensor erwägen
Elektrik: Arbeiten an 230 V nur durch Fachperson; Niedervolt-Klemmleiste ist für Selbstmontage in der Regel unkritisch

Komfortfunktionen
Geofencing: Automation «Tor öffnen bei Ankunft» (mit Bestätigung statt automatischem Öffnen, aus Sicherheitsgründen)
Abend-Check: Benachrichtigung, wenn das Tor nach 22 Uhr noch offen ist
Kamera in der Garage (HomeKit Secure Video) zur visuellen Kontrolle
Kontrollzentrum/Widget/Siri: «Hey Siri, mach das Garagentor auf»

Empfohlenes Vorgehen
Antriebsmodell und Klemmleiste prüfen
Entscheidung: Kontakteingang vorhanden → Variante A
Bestellen: Shelly Plus 1 (oder Meross-Set für Plug-and-Play) plus Tür-/Fensterkontakt
Montage, Einbindung in Apple Home, Status-Sensor einrichten
Testen: Impulsdauer, Status, Fernzugriff, Sicherheitsfunktionen
Automationen und Benachrichtigungen ergänzen

Grobe Kosten
Posten Kosten WLAN-Relais (Shelly o. ä.) 15–30 CHF Torsensor 15–30 CHF Home Hub (falls nicht vorhanden) 100–150 CHF Kabel, Kleinmaterial ~10 CHF
Wenn du mir Hersteller und Modell deines Antriebs nennst, kann ich dir konkret sagen, welche Klemmen du brauchst und welche Hardware am besten passt.
