### 1. Vorbedingungen und Sicherheitsmassnahmen für den Test

**Grundregeln**
- **Reihenfolge ist verbindlich:** Phase 1 (Tisch, ohne Antrieb) → Phase 2 (Netzwerk/System/UI, weiterhin ohne Antrieb) → Phase 3 (Montage und Live-Tests am Tor). Eine Phase beginnt erst, wenn die vorherige vollständig bestanden ist.
- **Abbruchregel:** Bei jedem nicht bestandenen Test gilt: Betrieb stoppen, PB/GND-Trennstelle öffnen, Shelly-Netzteil ziehen, Fehler beheben und den betroffenen Test **sowie alle Tests der gleichen Phase danach** wiederholen.
- Keine Tests an der Torfahrt, solange `DRY_RUN` nicht bewusst auf `false` gesetzt wurde. `DRY_RUN = true` ist der Ausgangszustand.

**Sicherheit am Tor (gilt für alle Tests in Phase 3)**
- Zweite Person nur, wenn diese vorher eingewiesen ist. Die testende Person hat jederzeit **Sichtkontakt** zum Tor. Der Torbereich ist frei von Personen, Kindern, Haustieren und Fahrzeugen.
- Handsender und Notentriegelung sind in Griffweite. Die Notentriegelung wurde vor Testbeginn einmal ausprobiert.
- Montage- und Verdrahtungsarbeiten am HORI nur bei **gezogenem Netzstecker**. Kein Eingriff in 230-V-Teile. Die 24-V-/GND-Zubehörklemmen bleiben unbelegt.
- Die **PB/GND-Trennstelle ist geöffnet**, solange nicht ausdrücklich ein Live-Test an der Torfahrt läuft.
- Testhindernis nur weich und ungefährlich (z. B. Karton oder Schaumstoffblock), nie Personen oder Tiere. Die Vorgaben der HORI-Anleitung zur Prüfung der Kraftabschaltung sind einzuhalten.
- Der Test «PB dauerhaft gebrückt» (T3.23) ist optional und nur zulässig, wenn die HORI-Anleitung nichts Gegenteiliges sagt.

**Messmittel und Material**
Multimeter (Durchgangsprüfer mit Summer), Stoppuhr (Smartphone), Laptop mit `mosquitto-clients`, `nmap`, optional Wireshark, ein fremdes Apple-Gerät ohne Home-Zugang, Testhindernis, Fotoapparat und Protokollvorlage. Der Messwert wird jeweils in die Spalte «Check» eingetragen, z. B. `[x] 0,52 s`.

**Pflichtdaten vor Teststart (aus Gates, zu dokumentieren)**

| ID | Vorbedingung | Wert/Nachweis | Check |
|---|---|---|---|
| V1 | HORI-Anleitung: Impulsdauer, Impulsfolge von PB, Hinweise zu Dauersignal, Garantie (mit Seitenangabe) | Seite/Kapitel: ____ | [ ] |
| V2 | Schriftliche Betriebsregel «Schliessen nur mit Sichtkontakt, nur Eigentümer, kein Home-Hub» liegt vor | Unterschrift/Datum | [ ] |
| V3 | Gate «Fernschliessen/Garantie» geklärt, oder Betriebsregel V2 akzeptiert | Antwort HORI/Fachbetrieb | [ ] |
| V4 | PB/GND im Leerlauf gemessen: keine Fremdspannung, frei, Schliesser-Logik | Messwert: ____ V | [ ] |
| V5 | Torlaufzeit auf und zu mit Stoppuhr gemessen (Basis für `TRAVEL_TIMEOUT_MS`) | Auf ____ s / Zu ____ s | [ ] |
| V6 | **Baseline Hinderniserkennung** (Testhindernis, Schliessen mit Handsender): Tor stoppt und reversiert. Verhalten, Hindernishöhe und Reaktionsweg dokumentiert (Foto/Video) | Beschreibung: ____ | [ ] |
| V7 | **Baseline Handsender-Reichweite** und Funktion am Originalzustand | Reichweite: ____ m | [ ] |
| V8 | Datenblatt des gelieferten Shelly bestätigt die Annahmen: potentialfreies Relais, 2 Eingänge, 12-V-Versorgung, Skript-Engine/MQTT. Klemmenbelegung dokumentiert | Modell/FW-Version: ____ | [ ] |
| V9 | Parameternamen (`in_mode`, `initial_state`, `enable_rpc`, `ssl_ca`, mqttthing-Schlüssel) gegen die installierte Firmware/Plugin-Version geprüft | Versionen: ____ | [ ] |
| V10 | Garagentorart und Positionen der Reed-Kontakte festgelegt | Torart: ____ | [ ] |

---

### 2. Phase 1: Isolierte Tests (Trockenübung, Tisch, kein HORI angeschlossen)

Aufbau: Shelly nur mit 12-V-Netzteil. Am Relaiskontakt hängt nur ein Multimeter im Durchgangsmodus (kein Antrieb). Die Reed-Kontakte werden von Hand simuliert (Magnet oder Drahtbrücke an den Eingängen).

**1A: `DRY_RUN = true`: das Relais darf nie schalten**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T1.1 | Shelly stromlos, dann Netzteil einstecken, Skript startet («Run on startup»). Relaiskontakt beobachten | Kein Durchgang beim Boot. Log: «Garagentor-Skript gestartet, DRY_RUN=true». Zustand wird aus den Reeds abgeleitet | [ ] |
| T1.2 | Reed «GESCHLOSSEN» aktiv, `garage/tor/set = OPEN` per `mosquitto_pub` senden (Testweg vom Laptop mit Homebridge-Benutzer) | Log: «DRY_RUN: Impuls wäre jetzt ausgelöst worden». **Kein Durchgang am Relais** | [ ] |
| T1.3 | Reed «OFFEN» aktiv, Befehl `CLOSED` senden | Wie T1.2: nur Log, kein Durchgang | [ ] |
| T1.4 | Beide Reeds inaktiv (Zwischenstellung), Befehl `OPEN` und `CLOSED` senden | Abgelehnt («Sensorfehler» bzw. «nur aus eindeutig …»). Zustand `STOPPED`. Kein Durchgang | [ ] |
| T1.5 | Beide Reeds gleichzeitig aktiv | `STOPPED` plus Fehler-Flag `true`. Befehle werden abgelehnt | [ ] |
| T1.6 | Unbekannten Befehl senden (z. B. `TOGGLE`, leerer String) | «unbekannter Befehl», kein Durchgang | [ ] |
| T1.7 | Befehl innerhalb der ersten 10 s nach Skriptstart senden (Boot-Schonfrist) | Abgelehnt («Boot-/Reconnect-Schonfrist») | [ ] |

**1B: `DRY_RUN = false`, noch ohne Antrieb: Impulsverhalten des Relais**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T1.8 | `DRY_RUN=false` setzen. Reed «GESCHLOSSEN» aktiv, Befehl `OPEN`. Impulsdauer am Relais mit Oszilloskop oder Videoaufnahme/Summer und Stoppuhr messen | Genau **ein** Impuls. Dauer entspricht `PULSE_S` (0,5 s) und der Vorgabe der HORI-Anleitung. `auto_off_delay` und `PULSE_S` stimmen überein | [ ] |
| T1.9 | Gleiche Prüfung mit Reed «OFFEN» und Befehl `CLOSED` | Ein Impuls, gleiche Dauer | [ ] |
| T1.10 | Befehl `OPEN` bei Reed «OFFEN» (bereits offen) und `CLOSED` bei Reed «GESCHLOSSEN» | Abgelehnt, kein Impuls | [ ] |
| T1.11 | **10× Netzteil ziehen und wieder einstecken** (in den Reed-Stellungen offen, geschlossen, Zwischenstellung) | Beim Boot **nie** Durchgang am Relais (Boot-State = AUS) | [ ] |
| T1.12 | Shelly während des Impulses (innerhalb der 0,5 s) vom Netz trennen | Relais fällt ab. Nach Wiedereinschalten kein weiterer Impuls | [ ] |
| T1.13 | Skript im Shelly stoppen und Gerät neu starten (oder «Run on startup» testweise deaktivieren) | Relais bleibt AUS (Hardware-Config `initial_state: off`). Kein Impuls ohne Skript | [ ] |
| T1.14 | Relais per RPC manuell dauerhaft EIN (`Switch.Set on:true` ohne `toggle_after`) | `auto_off` öffnet nach ca. 0,5 s. Heartbeat-Schutz greift spätestens nach `PULSE_S + 2 s`. Relais ist nie dauerhaft an | [ ] |
| T1.15 | Reed-Kontakte schalten (Eingänge wechseln) bei `in_mode: detached` | Relais schaltet nie durch Eingänge | [ ] |
| T1.16 | Firmware-Update manuell einspielen (Settings › Firmware) und Werksreset mit anschliessender Neukonfiguration | Während Update, Reboot und Reset **kein** Durchgang am Relais | [ ] |
| T1.17 | Eingänge: Ader eines Reeds abziehen (Kabelbruch simulieren) | Eingang inaktiv, niemals «CLOSED»/«OPEN» gemeldet, sondern `STOPPED` mit Fehler-Flag | [ ] |
| T1.18 | Zustand «fehlt der Reed-Kontakt nach Impuls» simulieren: Impuls auslösen, Reeds nicht verändern (Tor «bewegt sich nicht») | Nach `START_CHECK_MS` (6 s): Fehler-Flag `true`, Zustand aus Sensoren, kein weiterer Impuls | [ ] |
| T1.19 | Impuls auslösen, dann den Reed «GESCHLOSSEN» lösen, keinen Endanschlag erreichen (Timeout simulieren) | Nach `TRAVEL_TIMEOUT_MS`: `STOPPED` plus Fehler, nie «CLOSED» | [ ] |
| T1.20 | Simulierte Hinderniswende: Impuls `CLOSED` aus «OFFEN», dann Reed «OFFEN» wieder aktiv statt «GESCHLOSSEN» (Gegen-Anschlag) | Zustand `OPEN` mit Fehler-Flag `true` («Hindernis»), kein weiterer Impuls | [ ] |
| T1.21 | Bewegung ohne Befehl simulieren (Reed «GESCHLOSSEN» wird inaktiv, ohne dass ein Impuls gesendet wurde, wie bei Handsender) | Zustand wechselt auf `OPENING`, Befehle werden während der Fahrt abgelehnt | [ ] |

---

### 3. Phase 2: Netzwerk-, System- und UI-Tests (weiterhin Tisch, kein HORI am PB)

**2A: Netzwerk- und Resilienztests**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T2.1 | WLAN-Router ausschalten, im Zustand «geschlossen» in der Home-App `Öffnen` tippen, Router wieder einschalten | Kachel zeigt «Keine Antwort». **Kein Impuls**, auch nicht nach Wiederverbindung (kein Nachholen) | [ ] |
| T2.2 | Router-Neustart (Strom ziehen), Wiederverbindung abwarten | Shelly verbindet sich innerhalb von 2 Minuten selbständig neu (Zeit: ____ s). Beim Reconnect kein Impuls | [ ] |
| T2.3 | Direkt nach Reconnect (innerhalb von 10 s) Befehl senden | Abgelehnt wegen Schonfrist | [ ] |
| T2.4 | Mosquitto-Broker stoppen, Befehl in der App tippen, Broker starten | Kein Nachholen des Befehls (`retain_available false`, `persistence false`, QoS 0). Kein Impuls | [ ] |
| T2.5 | Homebridge neu starten, anschliessend Kachel beobachten | Kachel kommt mit korrektem Zustand wieder. **Beobachtung:** Da Retain am Broker aus ist, könnte `…/online` nach Homebridge-Neustart fehlen. Falls die Kachel «Keine Antwort» bleibt, bis der Shelly neu verbindet, ist das als Befund zu dokumentieren und zu beheben | [ ] |
| T2.6 | Raspberry Pi stromlos machen und wieder starten | Kachel «Keine Antwort». Beim Pi-Neustart **kein Impuls**. Danach automatische Wiederherstellung (Zeit: ____ s) | [ ] |
| T2.7 | Shelly-Skript beenden (simulierter Absturz), Kachel beobachten | **Bekannte Lücke:** Die Kachel zeigt eventuell weiterhin «online», der Zustand wird aber nicht mehr aktualisiert. Ergebnis dokumentieren, Mitigation: Sichtprüfung nach Updates, optional Heartbeat-Timeout im Pi | [ ] |
| T2.8 | WLAN-Signal am Montageort messen (RSSI) | RSSI ausreichend stabil (Wert: ____ dBm). Keine Reconnect-Schleifen in 1 h | [ ] |

**2B: UI- und Bedientests (Home-App, iPhone)**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T2.9 | Home-App: Kachel «Garagentor» erscheint nach dem Pairing mit selbst gesetztem Code | Zustände offen, geschlossen, öffnet, schliesst werden korrekt angezeigt (mit simulierten Reeds) | [ ] |
| T2.10 | **10× schnelles Mehrfachtippen** (Öffnen/Schliessen/Öffnen) in jedem Reed-Zustand (offen, geschlossen, Zwischenstellung) | Maximal **1 Impuls** pro Sperrzeit (3 s). Kein unkontrolliertes Wechseln. System stürzt nicht ab. Kachel setzt sich auf den realen Zustand zurück | [ ] |
| T2.11 | Befehl während simulierter Fahrt (`OPENING`/`CLOSING`) | Abgelehnt, kein Stopp-Impuls per App, Kachel springt auf den Ist-Zustand zurück | [ ] |
| T2.12 | Anzeige bei `STOPPED` und Fehler-Flag | Home-App zeigt «Gestoppt» plus «Hindernis». **Nie** «Geschlossen» | [ ] |
| T2.13 | iPhone-Sperrbildschirm: «Zugriff bei gesperrtem Gerät › Home» deaktiviert | Garagentor lässt sich bei gesperrtem iPhone nicht bedienen | [ ] |
| T2.14 | Siri-Befehl «Hey Siri, öffne das Garagentor» bei gesperrtem und entsperrtem iPhone | Verhalten dokumentieren (Entsperrung/Bestätigung nötig?). Ohne Schutz: Siri für das Garagentor deaktivieren | [ ] |
| T2.15 | HomePod/Siri: fremde Stimme oder Befehl durchs Fenster (falls vorhanden) | Löst nichts aus. Sonst Siri für das Garagentor am HomePod deaktivieren | [ ] |
| T2.16 | Prüfen: Garagentor nicht in Favoriten, Control Center, Widgets, Apple Watch, CarPlay, und in keiner Szene oder Automation | Alle Listen enthalten das Garagentor nicht | [ ] |
| T2.17 | Zugang prüfen: Nur der Eigentümer ist Verwalter. Kein Home-Hub für das Zubehör eingerichtet | Kein Fernzugriff von ausserhalb des Heimnetzes (Test mit Mobilfunk: Kachel nicht erreichbar) | [ ] |

**2C: Sicherheits- und Zugriffstests (Cybersecurity)**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T2.18 | Fremdes Apple-Gerät im selben WLAN ohne Home-Zugang versucht, das Tor auszulösen oder das Zubehör zu finden | Zugriff nicht möglich. Dokumentiert (Akzeptanzkriterium «Zugriffsschutz») | [ ] |
| T2.19 | `mosquitto_pub` **ohne** Zugangsdaten gegen Port 8883 und 1883 | Verbindung abgelehnt (`allow_anonymous false`) | [ ] |
| T2.20 | `mosquitto_pub` mit Benutzer `shelly` auf `garage/tor/set` | Schreiben verweigert (ACL) | [ ] |
| T2.21 | Port 1883 von einem anderen Rechner im LAN testen | Nicht erreichbar (nur Loopback). Port 8883 nur von der Shelly-IP erreichbar (Firewall) | [ ] |
| T2.22 | TLS-Prüfung: Mitschnitt (Wireshark) zwischen Shelly und Broker oder `openssl s_client -connect IP:8883 -CAfile ca.crt` | Verbindung ist TLS-verschlüsselt, Zertifikat gültig (SAN = Pi-IP). Falls TLS am Shelly nicht funktioniert: Restrisiko dokumentiert (Shelly im IoT-Netz) | [ ] |
| T2.23 | Befehl an `garage-shelly/rpc` bzw. Control-Topics des Shelly senden | Relais schaltet nicht (`enable_rpc:false`, `enable_control:false`) | [ ] |
| T2.24 | `nmap -p- <Shelly-IP>` | Nur notwendige Ports offen. Kein HTTP ohne Authentifizierung | [ ] |
| T2.25 | Shelly-Web-UI/RPC ohne Login aufrufen | Authentifizierung wird verlangt (HTTP 401). Standardpasswort existiert nicht | [ ] |
| T2.26 | Cloud, Bluetooth und Access Point prüfen | Alle drei sind deaktiviert. Keine Hersteller-Cloud-Verbindung (Router-Log) | [ ] |
| T2.27 | Standard-PIN der Homebridge-Bridge (031-45-154) versuchen | Pairing mit Standard-PIN nicht möglich. Homebridge-UI-Passwort geändert. SSH nur mit Schlüssel | [ ] |
| T2.28 | Dateirechte prüfen: `config.json`, `passwd`, `server.key` | Rechte eingeschränkt (z. B. 600). Passwörter nur in den vorgesehenen Dateien | [ ] |
| T2.29 | Wiederherstellung: Dokumentierter Weg bei verlorenem WLAN (AP deaktiviert → Werksreset) einmal durchspielen | Reset-Prozedur funktioniert. Beim Reset kein Impuls | [ ] |

---

### 4. Phase 3: Live-Test am Aktuator (Montage und Tor, unter Aufsicht)

**3A: Montage und passive Prüfung (Tor fährt nicht)**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T3.1 | Montage bei gezogenem HORI-Netzstecker: Reeds, Gehäuse, PB/GND-Leitung mit Trennstelle. Die Trennstelle bleibt **offen** | Sichtprüfung: Leitung ausserhalb von Torbewegung, Federn, Ketten und Notentriegelung. Kein Zug an den Klemmen. Shelly-GND nicht mit HORI-GND verbunden. 24-V-Klemmen unbelegt. Fotos | [ ] |
| T3.2 | Notentriegelung und Handbedienung nach der Montage betätigen | Funktioniert ohne Behinderung | [ ] |
| T3.3 | Multimeter an Trennstelle: Relaiskontakt galvanisch getrennt vom HORI | Kein Potential auf der Leitung, keine Verbindung zu Netzteil-GND | [ ] |
| T3.4 | HORI einstecken, Reed-Zustände in der Home-App mit der echten Torposition vergleichen (Tor von Hand/Handsender bewegen, Trennstelle offen) | Anzeige stimmt mit Torposition überein. In Zwischenstellung `STOPPED` | [ ] |
| T3.5 | Handsender nach der Montage: Funktion und Reichweite | Funktion und Reichweite wie in der Baseline V7 | [ ] |
| T3.6 | Trennstelle **schliessen**, `DRY_RUN = true` | Befehle in der App lösen keine Torbewegung aus (nur Log). Kein Durchgang an PB/GND | [ ] |
| T3.7 | Trennstelle geschlossen, `DRY_RUN = true`: Shelly-Netzteil ziehen und einstecken | Keine Torbewegung beim Boot des Shelly | [ ] |

**3B: Funktionstests am Tor (`DRY_RUN = false`, Sichtkontakt, Torbereich frei)**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T3.8 | **Erster Impuls:** PB-Verhalten bei kurzem Impuls dokumentieren (Tor geschlossen, Befehl «Öffnen» per App). Hand an Handsender | Tor öffnet vollständig. Anzeige: `OPENING` → `OPEN`. Impuls genau einer, Laufzeit stimmt mit V5 (Zeit: ____ s) | [ ] |
| T3.9 | Befehl «Schliessen» bei offenem Tor (freier Bereich, Sichtkontakt) | Tor schliesst vollständig. Anzeige: `CLOSING` → `CLOSED`, kein Fehler-Flag | [ ] |
| T3.10 | **Funktionstest 20×** abwechselnd Öffnen/Schliessen (10 Zyklen). Pro Versuch protokollieren: Befehl korrekt ausgeführt? Anzeige korrekt? | **20/20** korrekt. Statusanzeige entspricht in allen 20 Versuchen dem realen Zustand | [ ] |
| T3.11 | Latenz: Zeit von Tippen bis Torbewegung (Stoppuhr, mindestens 20 Messungen) | Beginn der Bewegung in ≥ 95 % der Versuche innerhalb 3 s (Messwerte: ____) | [ ] |
| T3.12 | Befehl «Öffnen» bei bereits offenem Tor, «Schliessen» bei geschlossenem Tor | Abgelehnt, kein Impuls, Tor bewegt sich nicht | [ ] |
| T3.13 | **Befehl während der Fahrt** (Toggle-Logik): App-Befehl, während das Tor fährt | Kein zweiter Impuls (kein Stopp per App). Tor fährt unverändert weiter. Anzeige bleibt `OPENING`/`CLOSING` | [ ] |
| T3.14 | **Stopp per Handsender** mitten in der Fahrt. Danach App-Befehle versuchen | Tor stoppt. Anzeige `STOPPED` bzw. nach Timeout mit Fehler-Flag. App-Befehle werden abgelehnt (Zwischenstellung). Tor wird per Handsender wieder in Endlage gebracht | [ ] |
| T3.15 | Tor per **Handsender** öffnen und schliessen, während die App offen ist | Anzeige folgt der Fahrt (`OPENING`/`CLOSING` → Endlage) | [ ] |
| T3.16 | **Doppelte Befehle:** Mehrfaches schnelles Tippen am echten Tor (Öffnen, Schliessen, Öffnen in schneller Folge) | Nur ein Impuls pro Sperrzeit. Keine Wechselfahrt, kein Stopp in Halbstellung | [ ] |
| T3.17 | **Hinderniserkennung nachher** (gleiche Prüfung und Testhindernis wie V6): Tor per App schliessen und am Hindernis stoppen lassen | Tor stoppt und reversiert **wie in der Baseline V6**. Anzeige endet in `OPEN` mit Fehler-Flag «Hindernis». Kein weiterer Impuls. Nächster Befehl nur aus eindeutig offenem Zustand | [ ] |
| T3.18 | Reed-Kontakt abklemmen (Kabelbruch) bei offenem und bei geschlossenem Tor | Anzeige `STOPPED` mit Fehler, **nie** «Geschlossen». App-Befehle werden abgelehnt | [ ] |

**3C: Sicherheits- und Resilienztests am Tor**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T3.19 | **Stromausfall (nur Shelly):** Netzteil des Shelly 10× ziehen und einstecken, mindestens 3× je Zustand offen, geschlossen, halb offen | Tor bewegt sich **nie**. Nach der Rückkehr zeigt die Kachel den Zustand korrekt oder `STOPPED` | [ ] |
| T3.20 | **Stromausfall (HORI plus Shelly):** Deckensteckdose abschalten/Netz trennen und wieder einschalten (offen, geschlossen, halb offen) | Keine ungewollte Torbewegung durch den Shelly. Verhalten des HORI nach Wiederkehr dokumentieren. Handsender und Notentriegelung bleiben nutzbar | [ ] |
| T3.21 | **WLAN-/Router-Ausfall am Tor:** Router aus, in der App Befehl tippen, Router an | Kein Nachholen. Wiederverbindung innerhalb von 2 Minuten. Handsender funktioniert während des Ausfalls | [ ] |
| T3.22 | Ausfall von Pi/Homebridge bei offenem Tor | Kachel «Keine Antwort». Tor und Handsender unverändert funktionsfähig. Keine Bewegung beim Wiederanlauf | [ ] |
| T3.23 | *(Optional, nur bei Bedarf für die Risikobewertung)* PB/GND kurzzeitig brücken, um das Verhalten bei Dauersignal zu kennen. Notentriegelung in Griffweite | Verhalten dokumentiert. Bei Lern-/Programmiermodus oder Dauerfahrt: sofort trennen. Ergebnis ins Risikoregister | [ ] |
| T3.24 | **Notfallprozedur** trainieren: Shelly-Netzteil ziehen → PB/GND-Trennstelle öffnen → Handsender/Notentriegelung | Tor ist ohne Werkzeug wieder rein manuell/per Handsender bedienbar. Aushang hängt in der Garage | [ ] |
| T3.25 | Firmware-Update des Shelly bei geschlossenem Tor und Sichtkontakt, danach Kurztest | Beim Update und Neustart kein Impuls. Nach dem Update Funktionstest bestanden | [ ] |

**3D: Dauer, Rückbau und Dokumentation**

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T3.26 | **Dauertest:** 100 Torzyklen per iPhone (oder mindestens 7 Tage Betrieb mit Alltagsnutzung) | Keine Fehlfunktion, keine ungewollte Fahrt, kein Verbindungsverlust. Auffälligkeiten protokolliert | [ ] |
| T3.27 | Nach dem Dauertest: Hinderniserkennung und Handsender-Reichweite erneut prüfen | Unverändert gegenüber Baseline | [ ] |
| T3.28 | **Rückbau:** PB/GND lösen, Shelly, Reeds und Netzteil entfernen. Fotodokumentation | Kein Spur am HORI. Antrieb arbeitet wie im Originalzustand (Handsender, Hinderniserkennung). Danach Wiederaufbau und Funktionsprüfung | [ ] |
| T3.29 | Dokumentation prüfen | Verdrahtungsplan, Installationsfotos, Bedienhinweise, Rückbau- und Notfallanleitung (inkl. klebendes Relais), Wartungsplan, Betriebsregel und Testprotokoll liegen vor | [ ] |

---

### 5. Abnahmecheckliste (Definition of Done)

**Funktion**
- [ ] 20/20 Befehle «Öffnen»/«Schliessen» lösen die korrekte Torbewegung aus (T3.10)
- [ ] Latenz: ≥ 95 % der Bewegungsstarts innerhalb von 3 s (T3.11)
- [ ] Statusanzeige entspricht in 20/20 Versuchen dem realen Zustand. Bei nicht erfassbarem Zustand wird «Gestoppt»/Fehler statt «Geschlossen» angezeigt (T3.10, T3.18)
- [ ] Befehle bei offenem/geschlossenem Zielzustand und während der Fahrt werden abgelehnt (T3.12, T3.13)
- [ ] Handsender-Bedienung wird korrekt in der Anzeige abgebildet (T3.14, T3.15)

**Sicherheit und Resilienz**
- [ ] Boot-State = AUS: kein Impuls bei Netztrennung (10×, alle Zustände), Router-/Broker-/Homebridge-/Pi-Neustart, Update, Reset und Re-Pairing (T1.11 bis T1.16, T2.2, T2.6, T3.19 bis T3.25)
- [ ] Impuls begrenzt (0,5 s, laut HORI-Anleitung), Relais nie dauerhaft an (T1.8, T1.14)
- [ ] Mehrfachtippen: höchstens 1 Impuls pro Sperrzeit, keine Wechselfahrt (T2.10, T3.16)
- [ ] Kein Nachholen von Befehlen nach WLAN-/Broker-Ausfall (T2.1, T2.4, T3.21)
- [ ] Wiederverbindung nach WLAN-Ausfall innerhalb von 2 Minuten, Handsender bleibt bedienbar (T2.2, T3.21)
- [ ] Sensorausfall, Timeout oder Reversierung führen zu `STOPPED`/Fehler, nie zu «Geschlossen» (T1.17 bis T1.20, T3.17, T3.18)
- [ ] **Hinderniserkennung nachher gleich wie vorher** (V6 gegen T3.17, T3.27)
- [ ] Handsender-Reichweite und Funktion unverändert (V7 gegen T3.5)
- [ ] Notentriegelung und Handbedienung nicht behindert, Notfallprozedur trainiert (T3.2, T3.24)

**Cybersecurity und Bedienung**
- [ ] Unbefugtes Gerät im WLAN kann das Tor nicht auslösen (T2.18)
- [ ] Broker: kein anonymer Zugriff, ACL wirksam, Port 1883 nur lokal, TLS aktiv oder Restrisiko dokumentiert (T2.19 bis T2.22)
- [ ] Shelly: Authentifizierung ein, Cloud/BLE/AP aus, kein RPC über MQTT, `nmap` ohne unnötige Ports (T2.23 bis T2.26)
- [ ] Bridge-PIN geändert, UI- und SSH-Zugang abgesichert (T2.27, T2.28)
- [ ] Kein Zugriff bei gesperrtem iPhone, Siri/HomePod geprüft, Garagentor nicht in Favoriten, Control Center, Watch, Szenen oder Automationen (T2.13 bis T2.16)
- [ ] Kein Home-Hub, kein Fernzugriff von aussen (T2.17)

**Dauer, Rückbau, Dokumentation**
- [ ] Dauertest: 100 Zyklen oder 7 Tage ohne Fehlfunktion (T3.26)
- [ ] Rückbau einmal getestet, Originalzustand nachgewiesen (T3.28)
- [ ] Dokumentation vollständig (T3.29), Gates V1 bis V10 abgeschlossen
- [ ] Offene Befunde (z. B. T2.5 Retain/Online-Status, T2.7 Skript-Absturz ohne Heartbeat-Überwachung) mit Entscheid «behoben» oder «Restrisiko akzeptiert» dokumentiert

**Abnahmeentscheid:** Der Prototyp gilt nur als «Erfolgreich», wenn **alle** Punkte erfüllt sind. Ein einziger nicht bestandener Sicherheitstest bedeutet «nicht abgenommen». Der Betrieb bleibt in diesem Fall mit geöffneter PB/GND-Trennstelle ausgesetzt.

Datum: ________ Tester: ________ Ergebnis: [ ] Abgenommen [ ] Nicht abgenommen