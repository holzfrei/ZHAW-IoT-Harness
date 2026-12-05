### 1. Vorbereitende Konfiguration (Trockenübung Indoor)
*Diese Schritte werden im Haus durchgeführt, nicht in der Garage, um physische Risiken auszuschliessen.*
1. **Stromversorgung:** Das Meross MSG100HK über das mitgelieferte USB-Kabel und ein 5V USB-Netzteil an eine Steckdose anschliessen.
2. **Apple HomeKit Kopplung:** 
   - Die Apple "Home" App auf dem iPhone öffnen.
   - Auf "+" > "Gerät hinzufügen" tippen.
   - Den HomeKit-QR-Code auf der Rückseite des Meross-Geräts scannen.
   - Das Gerät als "Garagentor" klassifizieren und dem Raum "Garage" zuweisen.
3. **Sicherheits-Konfiguration 1 (Voice-Authentifizierung):**
   - In der Home-App auf "Einstellungen des Zuhauses" > [Dein Profil] gehen.
   - Die Option "Persönliche Anfragen" aktivieren, aber sicherstellen, dass die Option "Authentifizierung erforderlich" für sichere Geräte (Türen/Tore) eingeschaltet ist. (Dies verhindert den "Siri-Voice-Hack").
4. **Sicherheits-Konfiguration 2 (Cloud-Sperre / Optional):**
   - Im Web-Interface des heimischen WLAN-Routers (z.B. FritzBox, Swisscom Internet-Box) die IP-Adresse des Meross-Geräts suchen.
   - Den Profil-Zugang für dieses Gerät auf "Gesperrt" (Kein Internet) setzen. Das Gerät ist so gezwungen, ausschliesslich lokal über den Apple Home Hub zu kommunizieren.

### 2. Physische Installation & Schaltlogik
*Achtung: HORI Antrieb vorab vom 230V Stromnetz trennen!*
1. **Sensorkabel (Status):** Das mitgelieferte Kabel mit dem Magnetkontakt (Reed-Schalter) an den Sensor-Port des Meross anschliessen. Den Magnetkontakt am Garagentor befestigen (ein Teil ans bewegliche Tor, ein Teil an die Wand). Abstand bei geschlossenem Tor max. 1-2 cm.
2. **Steuerkabel (Aktor):** Die zwei losen Drahtenden des Steuerkabels (Signal & COM) in die vorgesehenen Klemmen für den "Wandschalter" am HORI like it pro 600 einführen und festschrauben. Polarität (welcher Draht links/rechts) spielt bei einem potenziellfreien Schliesserkontakt keine Rolle.

### 3. Logik-Erklärung der Gegenmassnahmen
Das Meross-Gerät verhält sich logisch wie ein dummer Taster. Es kennt von sich aus kein "Auf" oder "Zu", sondern gibt nur einen 1-Sekunden-Impuls (Kurzschluss der beiden Drähte). 
Die gesamte Logik für "Ist das Tor jetzt offen oder zu?" wird ausschliesslich über den physischen Magnetkontakt abgewickelt. Dadurch ist das System resistent gegen "Toggel-Prellen" (mehrfaches Drücken in der App), da die App dank des Magnetkontakts stets auf das tatsächliche Schliessen des Tors wartet, bevor sie einen neuen Status anzeigt.
Zudem erfordert diese Logik keine Änderung am Motor oder an der originalen 433-MHz Fernbedienung (Constraint 1: Keine Zerstörung der bestehenden Anlage).

### 4. Anleitung zur UI-Integration
Das Gerät erscheint in der Apple Home App nativ als Kachel. Ein Tippen darauf löst die Torfahrt aus, das Icon animiert sich entsprechend dem vom Magnetsensor gelieferten Zustand. Zusätzliche Apps oder Widgets werden nicht benötigt. Siri reagiert auf Befehle wie "Garage öffnen" oder "Ist das Garagentor offen?".