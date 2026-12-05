### 1. Architektur-Entscheidung
- **Gewählte Lösung:** Ansatz A (Kommerzielle Retrofit-Lösung: z.B. Meross MSG100HK)
- **Begründung:** Diese Lösung wurde bevorzugt, da sie die funktionale Anforderung "Öffnen/Schliessen über iOS" ohne Zwischenschritte wie zusätzliche Apps (Shelly App) oder Firmware-Hacks (Mongoose OS) direkt über natives Apple HomeKit ("HK"-Version) erfüllt. Zudem beinhaltet sie "Out-of-the-box" einen kabelgebundenen Magnetsensor zur sicheren Statuserkennung (Kann-Kriterium 1: Statusmeldung). Der Eingriff beschränkt sich auf den Anschluss an die optionalen Wandschalter-Klemmen des "HORI like it pro 600", wodurch die Garantie erhalten bleibt.

### 2. Systemarchitektur & Datenfluss
- **Physische Schicht:** 
  - **Aktor:** Ein zweipoliges Kabel verbindet das Meross-Gerät mit den dedizierten Wandschalter-Klemmen (Schliesser-Kontakt) des HORI-Antriebs. Das Meross-Gerät gibt hierüber bei Auslösung einen 1-Sekunden-Kurzschluss (Impuls) aus, als würde jemand einen Taster drücken.
  - **Sensor:** Ein kabelgebundener Reed-Schalter (Magnetkontakt) wird am Garagentor und am festen Rahmen befestigt. Er ist mit dem Sensor-Eingang des Meross-Geräts verbunden.
- **Steuerungsschicht (Edge):** Meross MSG100HK (Microcontroller mit integriertem Relais und WLAN).
- **Netzwerk & Hub:** 2,4 GHz WLAN -> Lokaler Router -> Apple Home Hub (z.B. Apple TV, HomePod oder iPad).
- **Bedienung (UI):** Apple Home App auf dem iOS-Gerät (und/oder Siri-Sprachsteuerung).
- **Datenfluss:** 
  1. iOS (Home App) sendet Befehl via WLAN.
  2. Meross empfängt Befehl, Relais klickt für 1 Sekunde (Impuls).
  3. HORI-Antrieb registriert den Impuls am Wandschalter-Eingang und startet den Motor.
  4. Tor bewegt sich; Magnetkontakt trennt sich. Meross meldet Zustand "Wird geöffnet" via WLAN an iOS zurück.

### 3. Risikoanalyse & Fallback (Resilienz)
- **Stromausfall:** Der HORI-Antrieb und der Meross-Controller sind spannungslos (Tor steht still). Bei Rückkehr der Stromversorgung bootet der Meross-Controller. **Auswirkung:** Das interne Relais des Meross ist standardmässig als "Power-On State: OFF" konfiguriert (es gibt keinen Impuls ab). Das Tor bleibt sicher in seiner aktuellen Position.
- **Netzwerkabbruch:** Der Meross-Controller verliert die WLAN-Verbindung. iOS zeigt das Tor als "Keine Antwort / Offline" an. **Auswirkung:** Eine Bedienung über das iPhone ist temporär nicht möglich.
- **Steuerungsdefekt:** Das Relais im Meross-Controller verklebt oder geht defekt. **Auswirkung:** Schlimmstenfalls blockiert der Wandschalter-Eingang dauerhaft.
- **Fallback / Rückbau:** In allen Fehlerfällen (Netzwerk, Strom, Defekt) bleibt die originale HORI 433-MHz-Fernbedienung des Torantriebs voll funktionsfähig, da sie komplett unabhängig vom Wandschalter-Eingang arbeitet. Bei einem Hardware-Ausfall des Meross-Geräts können die zwei Klemmen am Antrieb werkzeuglos in 1 Minute entfernt werden; das System ist dann im 100%igen Ursprungszustand.

### 4. Stückliste (Bill of Materials - BoM)
- 1x Meross MSG100HK (HomeKit-Version), inkl. USB-Stromkabel und Sensor-Kabel
- 1x USB-Steckernetzteil (5V, mind. 1A, meist im Lieferumfang)
- (Bauseits vorhanden) "HORI like it pro 600" Torantrieb
- (Bauseits vorhanden) Lokales 2,4 GHz WLAN-Netzwerk mit ausreichendem Empfang in der Garage
- (Bauseits vorhanden) 230V Steckdose in der Nähe des Antriebs (für das USB-Netzteil)

### 5. Grober Implementierungsplan
1. **Trockentest (Indoor):** Meross an einer Steckdose im Haus anschliessen. In die Apple Home App einbinden. Prüfen, ob das Gerät als Garagentor angezeigt wird und das "Klicken" des Relais beim Auslösen in der App hörbar ist.
2. **Netzwerktest (Garage):** Das eingerichtete Gerät in die Garage bringen (noch ohne Anschluss an das Tor) und prüfen, ob es im dortigen WLAN in der Home App erreichbar bleibt.
3. **Physische Installation (Stromlos):** 
   - Netzstecker des HORI-Antriebs ziehen.
   - Steuerkabel des Meross an den Wandschalter-Klemmen des HORI anschliessen.
   - Magnet-Sensor montieren und Kabel sicher verlegen (weg von beweglichen Antriebsteilen).
4. **Inbetriebnahme & Test:** Strom wiederherstellen, Testfahrt gemäss Test-Agent-Plan durchführen.