### 1. Vorbereitende Konfiguration

**Gewählte Umsetzung (Plan B, günstig):** Shelly Plus Uni (Gen2) mit zwei Reed-Kontakten (offen/geschlossen) und Homebridge mit `homebridge-mqttthing` auf einem Raspberry Pi. Die Sicherheitslogik läuft auf dem Shelly, nicht in der Home-App.

> **Annahmen, vor Kauf am Datenblatt zu verifizieren (Regel Nr. 1):**
> Ich konnte die Datenblätter nicht live abrufen. Das Modell Plus Uni ist meine Wahl, weil es nach meinem Kenntnisstand folgende Eigenschaften hat:
> - potentialfreies Relais,
> - zwei digitale Eingänge,
> - Versorgung mit 12 V DC (SELV, keine 230-V-Verdrahtung),
> - Skript-Engine mit MQTT-Funktionen.
>
> Falls eine dieser Eigenschaften nicht zutrifft, ist das ein Stopp-Kriterium. Klemmenbezeichnungen (Relaisklemmen, Eingänge, Bezugs-GND) müssen aus dem Datenblatt des gelieferten Geräts übernommen werden.

**Schritt 0: Gates (aus Phase 3/4), vor jeder Montage**
1. Anleitung HORI: Impulsdauer und Impulsfolge von PB (Auf/Stopp/Zu) mit Seitenangabe dokumentieren. Garantie und Zubehör klären.
2. PB/GND im Leerlauf messen: keine Fremdspannung, Schliesser-Logik, PB frei.
3. Torlaufzeit (auf und zu) mit Stoppuhr messen, Torart und Montageplätze der Reed-Kontakte festlegen.
4. Baseline der Hinderniserkennung und der Fernbedienungsreichweite dokumentieren.
5. **Betriebsregel (schriftlich):** Schliessen nur mit Sichtkontakt, nur Eigentümer, kein Home-Hub.

**Schritt 1: Raspberry Pi (im Wohnhaus, nicht in der Garage)**
1. Homebridge nach der offiziellen Anleitung installieren (aktuelles Image oder `hb-service`, unterstützte Node-LTS-Version).
2. Homebridge-UI: Passwort ändern. SSH nur mit Schlüssel, Standardbenutzer-Passwort ändern, automatische Sicherheitsupdates des Betriebssystems aktivieren.
3. Im Homebridge-UI das Plugin **homebridge-mqttthing** (aktuelle Version) installieren.
4. **Das Standard-PIN (031-45-154) der Bridge durch einen eigenen Code ersetzen** (Massnahme 9). Den Code nicht fotografieren und nicht teilen.
5. Mosquitto installieren: `sudo apt install mosquitto mosquitto-clients`.

**Schritt 2: MQTT-Broker absichern (Mosquitto)**
1. Benutzer anlegen (starke, einmalige Passwörter, Prompt-Eingabe):
   ```bash
   sudo mosquitto_passwd -c /etc/mosquitto/passwd shelly
   sudo mosquitto_passwd /etc/mosquitto/passwd homebridge
   ```
2. Eigene CA und Serverzertifikat erzeugen. `192.168.X.X` ist die feste Pi-IP (DHCP-Reservierung):
   ```bash
   cd /etc/mosquitto/certs
   sudo openssl genrsa -out ca.key 4096
   sudo openssl req -x509 -new -key ca.key -sha256 -days 1825 -subj "/CN=Garage-IoT-CA" -out ca.crt
   sudo openssl genrsa -out server.key 2048
   sudo openssl req -new -key server.key -subj "/CN=192.168.X.X" -out server.csr
   echo "subjectAltName=IP:192.168.X.X" | sudo tee san.ext
   sudo openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial \
        -out server.crt -days 825 -sha256 -extfile san.ext
   sudo chown mosquitto: server.key && sudo chmod 600 server.key
   ```
3. Die Dateien aus Abschnitt 2.1 und 2.2 ablegen und danach `sudo systemctl restart mosquitto` ausführen.
4. Firewall auf dem Pi: Port 8883 nur von der Shelly-IP erlauben.

**Schritt 3: Shelly Plus Uni auf dem Tisch einrichten (ohne Antrieb)**
1. Versorgung nur mit einem zertifizierten 12-V-DC-Steckernetzteil laut Datenblatt (nicht mit den 24-V-Klemmen des HORI).
2. Erstanschluss über das Shelly-WLAN, dann das Heim-WLAN (WPA2/WPA3) eintragen. Feste IP per DHCP-Reservierung.
3. In der Web-UI **zuerst die Authentifizierung aktivieren** (Settings › Authentication, starkes Passwort). Der Benutzer heisst bei Gen2 `admin`.
4. Firmware manuell auf den aktuellen Stand bringen (Settings › Firmware). Das Tor ist dabei nicht angeschlossen.
5. Per RPC konfigurieren (Befehle in 2.3, mit `curl --digest`).
6. CA-Zertifikat `ca.crt` als User-CA auf dem Shelly hinterlegen (Web-UI oder RPC `Shelly.PutUserCA`, gemäss Shelly-Knowledge-Base) und `ssl_ca` auf `user_ca.pem` setzen. Ohne funktionierendes TLS gilt als Restrisiko: Shelly nur im IoT-Netz, Zugriff nur auf den Pi, Eintrag in der Dokumentation.
7. Skript aus 2.4 anlegen (Scripts › Create script), einfügen, **„Run on startup"** aktivieren und starten. **`DRY_RUN` bleibt zunächst `true`.**
8. Tischtest (siehe Abschnitt 3, Testplan). Erst danach `DRY_RUN = false`.

**Schritt 4: Verdrahtung (Netzstecker des Antriebs gezogen)**
1. **PB/GND:** Zwei Adern (0,5–1 mm², Aderendhülsen) vom potenzialfreien Relaiskontakt des Shelly (Kanal 1) zu PB und GND des HORI. Die Leitung ist kurz, zugentlastet, fixiert und ausserhalb von Torbewegung, Federn, Ketten und Notentriegelung. **In die Leitung kommt eine schnell lösbare Trennstelle** (Steck-/Schraubklemme, Massnahme 6/7).
2. **Keine** Verbindung zwischen Shelly-Versorgungs-GND und HORI-GND. Die 24-V-/GND-Zubehörklemmen des HORI bleiben unbelegt.
3. **Reed-Kontakt „GESCHLOSSEN"** an Eingang 1 und **Reed-Kontakt „OFFEN"** an Eingang 2 jeweils gegen die im Datenblatt genannte Bezugsklemme. Es gilt:
   - Schliesser-Reed (NO) verwenden, Kontakt geschlossen = Magnet am Reed.
   - Die Reeds haben keinen Bezug zum HORI.
4. Montage: Reeds und Magnete mechanisch fest, Abstand und Position nach Torart. Der Shelly kommt in ein Gehäuse (Feuchte/Staub), hoch montiert, Reset-Taste nicht frei zugänglich. Die Notentriegelung wird nicht behindert.
5. Netzstecker wieder einstecken. Erster Test bei freiem Torbereich und mit Sichtkontakt.

**Schritt 5: Inbetriebnahme**
1. Sensorlogik prüfen (Web-UI › Inputs): Der Zustand `true` bedeutet „Magnet am Reed". Bei invertierter Anzeige `invert` in `Input.SetConfig` umstellen.
2. Gemessene Werte in `CFG` des Skripts eintragen: `PULSE_S` (aus HORI-Anleitung), `TRAVEL_TIMEOUT_MS` (gemessene Laufzeit + ca. 50 % Reserve).
3. `DRY_RUN = false` setzen, speichern, Skript neu starten.
4. Die Pflichttests (Abschnitt 3) durchführen und dokumentieren.

---

### 2. Quellcode / Konfigurations-Dateien

#### 2.1 `/etc/mosquitto/conf.d/garage.conf`
```conf
# --- Globale Sicherheit ---
allow_anonymous false                 # Kein anonymer Zugriff
password_file /etc/mosquitto/passwd
acl_file /etc/mosquitto/acl
persistence false                     # Keine gespeicherten Nachrichten/Sessions
retain_available false                # SICHERHEIT: keine Retained-Messages, damit nie ein
                                      # alter "Öffnen"-Befehl nach Reconnect ausgeführt wird

# --- Listener 1: nur lokal für Homebridge (läuft auf demselben Pi) ---
listener 1883 127.0.0.1

# --- Listener 2: TLS für den Shelly ---
listener 8883
cafile   /etc/mosquitto/certs/ca.crt
certfile /etc/mosquitto/certs/server.crt
keyfile  /etc/mosquitto/certs/server.key
tls_version tlsv1.2
```
Falls die Hauptdatei `mosquitto.conf` schon `persistence`, `allow_anonymous` oder `listener` setzt, doppelte Einträge entfernen.

#### 2.2 `/etc/mosquitto/acl` (minimale Rechte)
```conf
# Shelly: darf nur Befehl lesen und Status/Online schreiben
user shelly
topic read  garage/tor/set
topic write garage/tor/state
topic write garage/tor/target
topic write garage/tor/fault
topic write garage-shelly/online

# Homebridge: darf Befehl senden und Status lesen
user homebridge
topic write garage/tor/set
topic read  garage/tor/state
topic read  garage/tor/target
topic read  garage/tor/fault
topic read  garage-shelly/online
```

#### 2.3 Shelly-Konfiguration per RPC
Ausführen nach aktivierter Authentifizierung. `IP` und `PASS` anpassen.
```bash
IP=192.168.X.Y ; AUTH="admin:PASS"

# Relais: Standardzustand nach Boot/Spannungswiederkehr = AUS, Hardware-Auto-Off als 2. Schutzebene,
# Relais ist von den Eingängen abgekoppelt ("detached") -> Reed-Kontakte können das Relais nie schalten
curl --digest -u $AUTH -d '{"id":0,"config":{"name":"Impuls Tor PB","in_mode":"detached","initial_state":"off","auto_off":true,"auto_off_delay":0.5}}' http://$IP/rpc/Switch.SetConfig

# Eingänge als Schalter (Reed-Kontakte)
curl --digest -u $AUTH -d '{"id":0,"config":{"name":"Reed GESCHLOSSEN","type":"switch","invert":false}}' http://$IP/rpc/Input.SetConfig
curl --digest -u $AUTH -d '{"id":1,"config":{"name":"Reed OFFEN","type":"switch","invert":false}}'        http://$IP/rpc/Input.SetConfig

# Cloud, Bluetooth, Access-Point aus (Massnahme 10/11: keine Zweitwege, keine Auto-Updates)
curl --digest -u $AUTH -d '{"config":{"enable":false}}'            http://$IP/rpc/Cloud.SetConfig
curl --digest -u $AUTH -d '{"config":{"enable":false}}'            http://$IP/rpc/BLE.SetConfig
curl --digest -u $AUTH -d '{"config":{"ap":{"enable":false}}}'     http://$IP/rpc/Wifi.SetConfig

# MQTT: TLS, KEIN RPC/Control über MQTT (sonst könnte jeder mit Broker-Zugang das Relais direkt schalten)
curl --digest -u $AUTH -d '{"config":{"enable":true,"server":"192.168.X.X:8883","user":"shelly","pass":"MQTT_PASSWORT","ssl_ca":"user_ca.pem","topic_prefix":"garage-shelly","rpc_ntf":false,"status_ntf":false,"enable_rpc":false,"enable_control":false}}' http://$IP/rpc/MQTT.SetConfig

curl --digest -u $AUTH -X POST http://$IP/rpc/Shelly.Reboot
```
Hinweise:
- Parameternamen und Werte (`in_mode`, `initial_state`, `enable_rpc`, `ssl_ca`) sind in der Shelly-Gen2-API-Dokumentation der installierten Firmware zu prüfen.
- Der Eintrag `auto_off_delay` muss zu `PULSE_S` passen.
- Ist der Access-Point deaktiviert, hilft bei verlorenem WLAN nur ein Werksreset an der Geräte-Reset-Taste.

#### 2.4 Shelly-Skript (mJS) „Garagentor-Logik"
```javascript
// =====================================================================
// Garagentor-Logik für HORI like it pro 600 (Impulseingang PB/GND)
// Hardware: Shelly Plus Uni | Relais 0 = PB-Impuls | Input 0 = Reed GESCHLOSSEN | Input 1 = Reed OFFEN
// Grundsatz: Das Relais wird NUR auf einen gültigen, plausiblen Befehl kurz geschlossen.
//            Im Zweifel (unbekannter Zustand, Fahrt läuft, Neustart, Sperrzeit) passiert NICHTS.
// Hinweis: Shelly-Skripte haben eine Grössenbeschränkung. Bei Fehler "zu gross" Kommentare kürzen.
// =====================================================================
let CFG = {
  DRY_RUN: true,            // true = Relais wird NIE geschaltet (nur Log). Für Tischtest! Erst nach Abnahme auf false
  ALLOW_OPEN: true,
  ALLOW_CLOSE: true,        // Nur mit Sichtkontakt benutzen (Betriebsregel). Auf false = Schliessen gesperrt
  RELAY_ID: 0,
  IN_CLOSED_ID: 0,          // Reed "Tor geschlossen"
  IN_OPEN_ID: 1,            // Reed "Tor offen"
  PULSE_S: 0.5,             // Impulsdauer in s -> aus HORI-Anleitung/Test übernehmen!
  LOCKOUT_MS: 3000,         // Sperrzeit nach jedem Impuls
  START_CHECK_MS: 6000,     // Tor muss nach Impuls innerhalb dieser Zeit den Anschlag verlassen
  TRAVEL_TIMEOUT_MS: 60000, // gemessene Laufzeit + Reserve -> sonst Zustand "unbekannt" + Fehler
  BOOT_GRACE_MS: 10000,     // nach Skriptstart/MQTT-Reconnect werden Befehle ignoriert
  HEARTBEAT_MS: 5000,       // Zustand regelmässig senden (Retain ist am Broker deaktiviert)
  DEBOUNCE_MS: 300,         // Entprellung der Reed-Kontakte
  T_CMD: "garage/tor/set",
  T_STATE: "garage/tor/state",
  T_TARGET: "garage/tor/target",
  T_FAULT: "garage/tor/fault"
};

let closedActive = false;   // true = Magnet am Reed "geschlossen"
let openActive = false;     // true = Magnet am Reed "offen"
let sensorsValid = false;
let state = "STOPPED";      // OPEN | CLOSED | OPENING | CLOSING | STOPPED (= unbekannt/Zwischenstellung)
let lastTarget = "CLOSED";
let fault = false;          // wird in HomeKit als "Hindernis/Fehler" angezeigt
let moveDir = "";           // "" | "OPENING" | "CLOSING"
let awaitingStart = false;  // Impuls gesendet, Tor hat Anschlag noch nicht verlassen
let moveTimer = null, startTimer = null, debTimer = null;
let lastPulseAt = -100000;
let armedAt = Shelly.getUptimeMs();
let wasConnected = false;

function now() { return Shelly.getUptimeMs(); }

function stopMove() {
  if (moveTimer !== null) { Timer.clear(moveTimer); moveTimer = null; }
  if (startTimer !== null) { Timer.clear(startTimer); startTimer = null; }
  moveDir = ""; awaitingStart = false;
}

function startMove(dir) {
  if (moveTimer !== null) Timer.clear(moveTimer);
  moveDir = dir;
  moveTimer = Timer.set(CFG.TRAVEL_TIMEOUT_MS, false, function () {
    // Tor hat nicht rechtzeitig einen Anschlag erreicht -> "unbekannt" + Fehler, NIE "geschlossen"
    moveTimer = null; moveDir = ""; awaitingStart = false; fault = true;
    compute(); publishAll();
  });
}

function readSensors() {
  let c = Shelly.getComponentStatus("input:" + CFG.IN_CLOSED_ID);
  let o = Shelly.getComponentStatus("input:" + CFG.IN_OPEN_ID);
  if (c === null || o === null || typeof c.state !== "boolean" || typeof o.state !== "boolean") {
    sensorsValid = false; return;
  }
  closedActive = c.state; openActive = o.state; sensorsValid = true;
}

// Zustand ausschliesslich aus Sensoren + laufender Fahrt ableiten.
// Fail-Safe: Kabelbruch an einem Reed => Reed "inaktiv" => nie "geschlossen"/"offen" gemeldet.
function compute() {
  if (!sensorsValid || (closedActive && openActive)) {   // ungültig oder physikalisch unmöglich
    stopMove(); state = "STOPPED"; fault = true; return;
  }
  if (closedActive || openActive) {                      // Tor steht an einem Anschlag
    let endState = closedActive ? "CLOSED" : "OPEN";
    if (awaitingStart) { state = moveDir; return; }      // Impuls läuft an, Anschlag noch nicht verlassen
    let expected = (moveDir === "OPENING") ? "OPEN" : ((moveDir === "CLOSING") ? "CLOSED" : "");
    stopMove(); state = endState;
    if (expected !== "") fault = (expected !== endState);   // Gegenrichtung erreicht = Reversierung/Hindernis
    return;
  }
  // Kein Anschlag aktiv
  awaitingStart = false;
  if (startTimer !== null) { Timer.clear(startTimer); startTimer = null; }
  if (moveDir === "") {                                  // Bewegung ohne unseren Befehl (z.B. Handsender)
    if (state === "CLOSED") startMove("OPENING");
    else if (state === "OPEN") startMove("CLOSING");
  }
  state = (moveDir !== "") ? moveDir : "STOPPED";        // sonst Zwischenstellung/unbekannt
}

function publishAll() {
  if (!MQTT.isConnected()) return;
  if (state === "OPEN" || state === "OPENING") lastTarget = "OPEN";
  else if (state === "CLOSED" || state === "CLOSING") lastTarget = "CLOSED";
  MQTT.publish(CFG.T_STATE, state, 0, false);
  MQTT.publish(CFG.T_TARGET, lastTarget, 0, false);
  MQTT.publish(CFG.T_FAULT, fault ? "true" : "false", 0, false);
}

function relayOffSafe() {
  Shelly.call("Switch.Set", { id: CFG.RELAY_ID, on: false }, function () {});
}

function handleCommand(cmd) {
  let t = now();
  let want = (cmd === "OPEN") ? "OPENING" : ((cmd === "CLOSED") ? "CLOSING" : "");
  let reason = "";
  if (want === "") reason = "unbekannter Befehl";
  else if (t - armedAt < CFG.BOOT_GRACE_MS) reason = "Boot-/Reconnect-Schonfrist";
  else if (t - lastPulseAt < CFG.LOCKOUT_MS) reason = "Sperrzeit (Entprellung)";
  else if (moveDir !== "" || state === "OPENING" || state === "CLOSING") reason = "Tor in Fahrt (kein Stopp per App)";
  else if (!sensorsValid) reason = "Sensorfehler";
  else if (want === "OPENING" && !(CFG.ALLOW_OPEN && state === "CLOSED")) reason = "Öffnen nur aus eindeutig GESCHLOSSEN";
  else if (want === "CLOSING" && !(CFG.ALLOW_CLOSE && state === "OPEN")) reason = "Schliessen nur aus eindeutig OFFEN";

  if (reason !== "") { print("Befehl abgelehnt: " + reason); publishAll(); return; }  // HomeKit-Kachel zurücksetzen
  if (CFG.DRY_RUN) { print("DRY_RUN: Impuls wäre jetzt ausgelöst worden (" + want + ")"); publishAll(); return; }

  lastPulseAt = t;
  startMove(want); awaitingStart = true; state = want;
  startTimer = Timer.set(CFG.START_CHECK_MS, false, function () {
    startTimer = null;
    if (awaitingStart) {                                 // Tor hat sich nicht bewegt -> Fehler, Zustand aus Sensoren
      stopMove(); fault = true; compute(); publishAll();
    }
  });
  // Genau EIN kurzer Impuls; toggle_after öffnet das Relais in der Firmware selbst wieder
  Shelly.call("Switch.Set", { id: CFG.RELAY_ID, on: true, toggle_after: CFG.PULSE_S }, function (res, ec) {
    if (ec !== 0) { stopMove(); fault = true; compute(); publishAll(); }
  });
  publishAll();
}

MQTT.subscribe(CFG.T_CMD, function (topic, msg) { handleCommand(msg); });

// Sensoränderung mit Entprellung auswerten
Shelly.addStatusHandler(function (s) {
  if (s.component === "input:" + CFG.IN_CLOSED_ID || s.component === "input:" + CFG.IN_OPEN_ID) {
    if (debTimer !== null) Timer.clear(debTimer);
    debTimer = Timer.set(CFG.DEBOUNCE_MS, false, function () {
      debTimer = null; readSensors(); compute(); publishAll();
    });
  }
});

// Heartbeat: Zustand senden, Reconnect erkennen, Relais-Überwachung
Timer.set(CFG.HEARTBEAT_MS, true, function () {
  let conn = MQTT.isConnected();
  if (conn && !wasConnected) armedAt = now();            // nach Reconnect: Schonfrist neu starten
  wasConnected = conn;
  readSensors(); compute(); publishAll();
  let r = Shelly.getComponentStatus("switch:" + CFG.RELAY_ID);
  if (r !== null && r.output === true && (now() - lastPulseAt) > (CFG.PULSE_S * 1000 + 2000)) {
    relayOffSafe();                                      // Relais darf nie dauerhaft an sein
  }
});

// Start: Relais sicher AUS, Sensoren lesen
relayOffSafe();
readSensors(); compute();
print("Garagentor-Skript gestartet, DRY_RUN=" + CFG.DRY_RUN + ", Zustand=" + state);
```

#### 2.5 Homebridge `config.json` (Ausschnitt, Eintrag unter `accessories`)
```json
{
  "accessory": "mqttthing",
  "type": "garageDoorOpener",
  "name": "Garagentor",
  "url": "mqtt://127.0.0.1:1883",
  "username": "homebridge",
  "password": "HOMEBRIDGE_MQTT_PASSWORT",
  "topics": {
    "getOnline": "garage-shelly/online",
    "setTargetDoorState": "garage/tor/set",
    "getTargetDoorState": "garage/tor/target",
    "getCurrentDoorState": "garage/tor/state",
    "getObstructionDetected": "garage/tor/fault"
  },
  "onlineValue": "true",
  "offlineValue": "false",
  "doorTargetValues": ["OPEN", "CLOSED"],
  "doorCurrentValues": ["OPEN", "CLOSED", "OPENING", "CLOSING", "STOPPED"],
  "mqttPubOptions": { "retain": false, "qos": 0 }
}
```
Die Schlüsselnamen (`doorCurrentValues`, `mqttPubOptions`, `getOnline`) gegen die README der installierten mqttthing-Version prüfen. Das Passwort steht nur in dieser Datei. Dateirechte der `config.json` einschränken. In Homebridge-UI den Eintrag als **Child Bridge** betreiben.

---

### 3. Logik-Erklärung

**Aufteilung:** Der Shelly entscheidet und schaltet, Homebridge übersetzt nur zwischen HomeKit und MQTT. Fällt Homebridge oder der Pi aus, zeigt die Home-App „keine Antwort". Der Shelly und das Tor bleiben unverändert funktionsfähig, und die Handfernbedienung läuft weiter.

**Wo welche Sicherheitsmassnahme umgesetzt ist:**

| Massnahme | Umsetzung |
|---|---|
| **3 Relais-Fail-Safe** | `initial_state: off` (Hardware-Config), `Switch.Set` mit `toggle_after` (Impuls begrenzt), `auto_off` als zweite Ebene, Skript setzt das Relais beim Start auf AUS, der Heartbeat schaltet ein zu lange aktives Relais ab. `in_mode: detached`: Eingänge können das Relais nie schalten. |
| **4 Toggle-/Prellschutz** | Pro Befehl genau ein Impuls. `LOCKOUT_MS` nach jedem Impuls. Befehle während der Fahrt werden verworfen (kein Stopp per App, Stopp per Handsender). `BOOT_GRACE_MS` nach Skriptstart und MQTT-Reconnect. |
| **Kein Nachholen von Befehlen** | `retain_available false` und `persistence false` am Broker, QoS 0, Homebridge sendet ohne Retain. Ein Befehl während einer Verbindungsunterbrechung geht verloren und wird nie nachgeholt. |
| **5 Zustandserfassung** | Zwei Reeds. „CLOSED"/„OPEN" nur bei aktivem Reed. Kabelbruch macht den Reed inaktiv, also nie „geschlossen". Ungültige Sensoren, beide Reeds aktiv, Timeout oder kein Start: `STOPPED` plus Fehler-Flag (in HomeKit „Hindernis"). `STOPPED` wird nie als geschlossen dargestellt. |
| **Befehls-Plausibilität** | Öffnen nur aus eindeutig `CLOSED`, Schliessen nur aus eindeutig `OPEN`. Bei „unbekannt" oder Zwischenstellung wird kein Impuls gegeben, da die Auf-Stopp-Zu-Folge unbelegt ist. |
| **Hinderniserkennung/Reversierung** | Die Kraftabschaltung bleibt beim HORI. Das Skript erkennt die Reversierung am Erreichen des Gegen-Anschlags (Fahrt „CLOSING" endet in „OPEN") und setzt das Fehler-Flag. Bewegungen per Handsender werden an den Reeds erkannt. |
| **WLAN-/Broker-Ausfall** | Keine Befehle möglich. Die Kachel wird über Last-Will (`…/online=false`) zu „keine Antwort". Die Schonfrist verhindert Sofortbefehle nach der Wiederverbindung. |
| **10 Cloud/Zweitwege** | Cloud, Bluetooth, AP aus, MQTT-RPC/Control aus, Authentifizierung ein. Keine offenen HTTP-Dienste ohne Passwort. |
| **11 Firmware** | Cloud aus, daher keine automatischen Updates. Updates manuell bei geschlossenem Tor und Sichtkontakt, danach Kurztest. |
| **12 Netzwerk** | TLS zum Shelly, Broker-ACL mit minimalen Rechten, Homebridge nur über Loopback. Der Shelly braucht keine mDNS-Sichtbarkeit und kann in ein IoT-Netz mit Zugriff nur auf den Pi. |
| **9 Pairing** | Standard-PIN der Bridge ersetzen, Pairing-Code nicht teilen. |
| **Inbetriebnahme-Sicherung** | `DRY_RUN = true` als Standard. Ein Impuls ist erst nach bewusster Umstellung möglich. |

**Bewusste Einschränkungen:**
- HomeKit kennt keinen Zustand „unbekannt". Er wird als „Gestoppt" plus „Hindernis" angezeigt. Das ist für die Nutzer eine Einweisungsfrage (Massnahme 17).
- Schliessen aus „Zwischenstellung" ist per App gesperrt (bewusst konservativ).
- Der Shelly-Skriptweg bietet keine Überwachung des Skripts selbst. Bei einem Skriptabsturz fehlt der Heartbeat, die Kachel zeigt aber weiterhin „online". Sichtprüfung nach Updates ist Pflicht. Erweiterung später: Heartbeat-Timeout im Pi.

**Testplan (Massnahme 18), Ergebnisse dokumentieren:**
1. **Tisch, `DRY_RUN=true`:** Befehle in allen Zuständen (Reeds von Hand simulieren). Das Log zeigt Ablehnung oder „DRY_RUN". Das Relais darf nie schalten (Durchgangsprüfer an den Relaisklemmen).
2. **Tisch, `DRY_RUN=false`, ohne Antrieb:** Durchgangsprüfer am Relais.
   - Dauer des Impulses messen und mit der HORI-Anleitung vergleichen.
   - 10× Netztrennung: kein Impuls.
   - Router-Neustart, Broker-Neustart, Homebridge-Neustart, Firmware-Update, Reset und Re-Pairing: kein Impuls.
   - 10× schnelles Mehrfachtippen: maximal 1 Impuls pro Sperrzeit.
   - WLAN trennen, Befehl tippen, WLAN wieder verbinden: kein Nachholen.
3. **Reeds:** Eine Ader abziehen: Anzeige „Gestoppt"/Fehler, nie „geschlossen". Beide Reeds gleichzeitig aktivieren: Fehler.
4. **Am Tor (Sichtkontakt, freier Bereich, Netzstecker wieder eingesteckt):**
   - 20/20 Befehle korrekt, Latenz ≤ 3 s.
   - Stromausfall in den Zuständen offen, geschlossen, halb offen.
   - Handsender während der Fahrt: Anzeige folgt.
   - Hinderniserkennung vorher/nachher gleich (Testhindernis), Anzeige danach prüfen.
   - Reichweite des Handsenders unverändert.
   - Notentriegelung funktioniert.
5. **Netzwerk:** `nmap` gegen Shelly-IP (nur nötige Ports), Test mit fremdem Apple-Gerät ohne Home-Zugang, Test der Broker-ACL (`mosquitto_pub` mit `shelly`-Benutzer darf nicht auf `garage/tor/set` schreiben).
6. **Dauertest:** 100 Zyklen oder 7 Tage. **Rückbau-Test:** einmal durchführen.
7. Jeder nicht bestandene Test bedeutet: Betrieb stoppen, PB-Trennstelle öffnen und Fehler beheben.

---

### 4. Anleitung zur UI-Integration

1. **Home-App:** Homebridge-UI öffnet den QR-Code der (Child-)Bridge. Im Home-App: „+" › „Gerät hinzufügen" › QR-Code scannen oder den **selbst gesetzten** Code eingeben. Das Zubehör „Garagentor" erscheint mit den Zuständen offen, geschlossen, öffnet, schliesst.
2. **Zugang:** Nur der Eigentümer hat Verwalterrechte. Weitere Mitglieder nur bei Bedarf, ohne Garagentor-Zugang für Gäste oder Kinder. Home-Zugänge alle 6 Monate prüfen.
3. **Kein Home-Hub für dieses Zubehör (Massnahme 16):**
   - Es gibt dadurch keinen Fernzugriff und keine Automationen von aussen.
   - Das Tor ist nur im Heim-WLAN bedienbar, was zur Betriebsregel „Schliessen nur mit Sichtkontakt" passt.
   - Die Entscheidung für einen Hub später nur nach separater Bewertung.
4. **Keine Automationen/Szenen:** Das Garagentor in keiner Szene („Gute Nacht", „Ich gehe") und in keiner Zeit-/Standortautomation verwenden. Nach jedem iOS-Update und jeder Home-Änderung prüfen.
5. **Unbeabsichtigtes Auslösen verhindern (Massnahme 14):**
   - iPhone: Einstellungen › Face ID & Code › „Zugriff bei gesperrtem Gerät" › Home aus.
   - Garagentor nicht in Favoriten, Control Center, Widgets, Apple Watch oder CarPlay aufnehmen.
   - Siri-Verhalten (Entsperrung nötig?) in der aktuellen iOS-Version testen. Bei HomePod „Persönliche Anfragen" aktivieren und den Fremdstimmen-Test machen, sonst Siri für das Garagentor deaktivieren.
6. **Bedeutung der Anzeige (Nutzereinweisung):**
   - „Offen"/„Geschlossen": Beide Reeds eindeutig.
   - „Gestoppt" oder „Hindernis": Zustand unbekannt, Fehler, Hindernis/Reversierung oder Timeout. Tor mit Sichtkontakt prüfen, per Handsender bedienen.
   - „Keine Antwort": Der letzte Zustand gilt nicht als gesichert.
7. **Aushang in der Garage:** „Tor kann ferngesteuert fahren, Sichtkontakt beim Schliessen". Dazu die Sofortmassnahme bei Fehlverhalten:
   - Shelly-Netzteil ziehen.
   - PB/GND-Trennstelle öffnen.
   - Danach Handsender oder Notentriegelung nutzen.
8. **Wartung:** Vierteljährlich NVD und Release-Notes für Shelly, Homebridge, mqttthing und Mosquitto prüfen. Updates manuell bei geschlossenem Tor und Sichtkontakt einspielen. Nach jedem Update den Kurztest „kein Impuls beim Neustart" wiederholen. Zertifikatsablauf (CA ca. 5 Jahre, Server ca. 825 Tage) im Kalender vermerken.