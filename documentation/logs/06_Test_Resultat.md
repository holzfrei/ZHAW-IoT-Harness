### 1. Vorbedingungen und Sicherheitsmassnahmen für den Test
- Es darf sich während des Tests keine Person unter dem Tor aufhalten.
- Die Person, die die App bedient, muss direkten Sichtkontakt zum Tor haben, um den Testlauf bei Gefahr sofort über die 433-MHz-Fernbedienung (Not-Aus / Stopp) abbrechen zu können.
- Ein weicher Gegenstand (z.B. ein leerer Karton) wird für den Kraftabschaltungstest bereitgestellt.

### 2. Phase 1: Isolierte Tests (Trockenübung Indoor)
*Diese Tests erfolgen, während das Gerät noch auf dem Schreibtisch liegt, ohne Verbindung zum Tor.*

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T1.1 | Gerät einstecken, HomeKit Einrichtung | Gerät wird als Tor erkannt, Status in App zeigt "Offen" (Sensor noch getrennt) | [ ] |
| T1.2 | Magnetkontakt manuell per Hand zusammenhalten | App-Status ändert sich innert 3 Sekunden auf "Geschlossen" | [ ] |
| T1.3 | Befehl 'Öffnen' via iOS App ausführen | Man hört im Meross-Gerät ein leises "Klick" für ca. 1 Sekunde (Relais zieht an und fällt ab) | [ ] |
| T1.4 | Stromausfall simulieren (USB ziehen und wieder einstecken) | Das Relais darf beim Neustart *nicht* klicken (Power-on-State = OFF). | [ ] |

### 3. Phase 2: System- und UI-Tests (Mit HORI Antrieb)
*Das Gerät ist nun am stromlosen HORI Antrieb verkabelt. Danach wird der Strom eingeschaltet.*

| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T2.1 | Sprachbefehl an Apple Watch/iPhone: "Öffnen" via Siri von einem gesperrten Gerät | Siri verlangt zwingend Entsperrung / FaceID, bevor das Tor öffnet (Sicherheitsmassnahme) | [ ] |
| T2.2 | WLAN Router temporär ausschalten und App prüfen | App zeigt "Keine Antwort". Keine unbeabsichtigte Torbewegung. | [ ] |
| T2.3 | Während WLAN-Ausfall (T2.2) die alte 433-MHz Fernbedienung drücken | Tor reagiert auf alte Fernbedienung (Fallback funktioniert) | [ ] |

### 4. Phase 3: Live-Test am Aktuator
| Test-ID | Aktion | Erwartetes Ergebnis | Check |
|---|---|---|---|
| T3.1 | Befehl 'Öffnen' bei geschlossenem Tor | Tor öffnet vollständig, App-Status wechselt auf "Offen" | [ ] |
| T3.2 | Befehl 'Schliessen' bei offenem Tor | Tor schliesst vollständig, App-Status wechselt auf "Geschlossen" | [ ] |
| T3.3 | **KRAFTABSCHALTUNGS-TEST:** Pappe in den Torweg legen und per App schliessen | Tor berührt Pappe, erkennt den Widerstand, stoppt sofort und fährt ein Stück zurück (Physisches Risiko gebannt) | [ ] |

### 5. Abnahmecheckliste (Definition of Done)
- [ ] Alle Funktionstests (Öffnen/Schliessen, Statusanzeige) erfolgreich.
- [ ] Das Fallback-Szenario (alte Fernbedienung) funktioniert wie gefordert.
- [ ] Alle vom Security-Agenten geforderten Sicherheitstests (Boot-State nach Stromausfall, FaceID für Siri, Kraftabschaltung) wurden physisch bestanden.