### 1. Zusammenfassung des Reviews

**Gesamturteil: Der Prototyp ist nicht abnahmefähig und die Implementierung in der vorliegenden Form nicht freigabefähig.** Bisher gibt es ein gutes Konzept und einen Testplan, aber keinen einzigen ausgeführten Test. Alle Checkboxen in Phase 6 sind leer. Der Test-Agent hat einen Testplan geliefert, kein Testprotokoll.

Die Ergänzungen des Nutzers verändern zudem die Grundlage der Phasen 5 und 6:
- Phase 5 baut auf **Shelly Plus Uni, Raspberry Pi, Mosquitto mit TLS und Homebridge**. Vorhanden sind **Shelly 1 Gen3 und kein Raspberry Pi**. Code, Konfiguration und grosse Teile der Security-Umsetzung passen damit nicht mehr zur Hardware.
- Die Sicherheitsfreigabe (Phase 4) bezog sich auf die Phase-3-Architektur. Der Wechsel auf Plan B und danach auf andere Hardware wurde nicht erneut gegen die Gates geprüft.

Positiv: Die Architektur greift nicht in Antrieb, Funkstrecke oder Kraftabschaltung ein. Das Relais ist auf mehreren Ebenen gegen Dauerkontakt und Boot-Impulse abgesichert. Die Agenten haben viele Annahmen offen markiert. Das Konzept ist tragfähig, die Umsetzung muss aber neu aufgesetzt und nachgewiesen werden.

**Hinweis zur Quelle:** Ich kann den Link zu manuals.plus nicht abrufen. Alle Aussagen zum Inhalt der HORI-Anleitung (PB/GND, 24 V, 100 mA) bleiben bis zur Seitenangabe Nutzerangaben und nicht verifiziert.

---

### 2. Anforderungsabdeckung (Traceability)

**Erfüllte Anforderungen** (im Entwurf vorgesehen, noch nicht nachgewiesen):
- **Kein Eingriff in Antrieb und Hinderniserkennung:** Es wird nur der Impulseingang PB/GND parallel genutzt, der Rückbau besteht aus zwei Adern.
- **24-V-Klemmen unbelegt:** Der Shelly hat ein eigenes Netzteil, die Massen sind galvanisch getrennt.
- **Relais-Fail-Safe:** `initial_state: off`, `auto_off`, `toggle_after`, Startroutine, Heartbeat-Überwachung und `detached`-Modus greifen auf mehreren Ebenen.
- **Keine Zweitwege:** Cloud, Bluetooth und Access Point sind aus, MQTT-RPC ist aus.
- **Kein Nachholen von Befehlen:** Kein Retain, keine Persistenz, QoS 0, Schonfrist nach Reconnect.
- **Sperrzeit und Plausibilitätsprüfung:** Öffnen nur aus eindeutig GESCHLOSSEN, Schliessen nur aus eindeutig OFFEN.
- **Keine Schliess-Automationen:** Szenen, Standort und Zeit sind laut Plan ausgeschlossen.
- **Rückverfolgbarkeit der Tests:** Die Testfälle sind den Akzeptanzkriterien aus Phase 1 und den Massnahmen 1–18 zugeordnet. Das ist methodisch sauber.

**Verletzte, ignorierte oder offene Anforderungen:**
- **Nachweis fehlt komplett:** Keines der Akzeptanzkriterien aus Phase 1 (20/20, Latenz, Stromausfall, Hinderniserkennung vorher/nachher und weitere) ist belegt.
- **Fehlerzustände klar anzeigen (Phase 1):** Bei Skript-Absturz oder Sensorausfall kann die Anzeige auf dem letzten Wert stehen bleiben, z. B. «Geschlossen» (siehe Lücke 8).
- **Zustand «unbekannt»:** HomeKit kennt diesen Zustand nicht. «Gestoppt plus Hindernis» ist ein Ersatz, aber nicht das Akzeptanzkriterium. Diese Abweichung wurde nie formal akzeptiert.
- **Gate 1 (Recht, Normen, Garantie):** Die Klärung wurde durch eine Betriebsregel ersetzt (V3 «oder V2»). Die Rechtsfrage selbst (Schweiz, MaschV, EN 12453) bleibt offen. Garantie und Zubehörhinweise (V1) sind offen.
- **Home-Hub (Phase 1, offene Frage):** Ob ein Apple TV oder HomePod vorhanden ist, wurde nie beantwortet. Massnahme 16 («MVP ohne Hub») setzt das als Fakt voraus.
- **Umgebung (Phase 1):** Die Garage ist trocken, im Winter aber nur 3–4 °C wärmer als draussen. Frost ist möglich. Die Betriebstemperaturen von Shelly, Netzteil, Reed-Kontakten und Batterien sind nicht geprüft.
- **Baseline vor der Montage:** V6 (Hinderniserkennung), V7 (Reichweite) und V4 (PB-Messung) sind nicht dokumentiert.

---

### 3. Identifizierte Widersprüche und Lücken

- **Lücke 1: Hardware-Drift (Shelly 1 Gen3 statt Plus Uni).**
  - Das Skript braucht zwei Eingänge (Reed «geschlossen» und Reed «offen»). Der Shelly 1 Gen3 hat nach meinem Kenntnisstand nur **einen** Schalteingang.
  - Ein zweiter Sensor wäre über das Add-on oder einen BLU-Sensor möglich. Das verschiebt aber die Fail-Safe-Eigenschaften: Bluetooth war per Konfiguration deaktiviert, Batteriesensoren bei Frost, und kein Heartbeat des Sensors.
  - Mit nur einem Reed ist «nicht geschlossen» nicht gleich «offen». Das widerspricht Massnahme 5 (zweiter Sensor empfohlen).
  - Die Versorgungsvariante ist zu prüfen. Für den Shelly 1 Gen3 sind nach meinem Kenntnisstand auch 230-V-AC-Varianten üblich. Das wäre ein Verstoss gegen den Constraint «keine 230-V-Arbeiten, nur Steckernetzteil». Es muss ein 12-V-DC-Betrieb laut Datenblatt sein.
  - Das Relais eines Netzspannungs-Schaltgeräts schaltet bei PB mit sehr kleinem Strom. Die Mindestlast laut Datenblatt ist zu prüfen. Das Risiko sind Kontaktprobleme und unzuverlässige Impulse im Dauerbetrieb.

- **Lücke 2: Kein Raspberry Pi.**
  - Mosquitto, TLS-Zertifikate, ACL, Firewall und Homebridge-Child-Bridge der Phase 5 entfallen oder müssen neu gedacht werden.
  - Die Cybersecurity-Massnahmen 9, 10 und 12 müssen neu bewertet werden. Die Phase-4-Freigabe gilt dafür nicht mehr.
  - Die Alternativen sind Matter direkt am Shelly, Homebridge auf vorhandener Dauerbetrieb-Hardware (Mac, NAS, Docker) oder ein beschaffter Pi. Das ist eine Architekturentscheidung, keine Implementierungsdetail.

- **Lücke 3: Skriptlogik kann umgangen werden.**
  - Alle Sicherheitsprüfungen (Sperrzeit, Plausibilität, Boot-Schonfrist) liegen im Skript und im MQTT-Pfad.
  - Bei einer Matter-Einbindung erscheint das Relais in Apple Home voraussichtlich als **Schalter**. Ein Tipp schaltet dann das Relais direkt, ohne Prüfung. Es bleibt nur das Hardware-Auto-Off.
  - Das gilt auch für jeden anderen Pfad ausser MQTT (lokale HTTP-RPC mit Login, Matter, Skript-Fehler). Ob und wie sich das im Zielmodell verhindern lässt, ist **nicht belegt**.

- **Lücke 4: Race Condition zwischen Handsender und App (Toggle-Logik).**
  - Der Handsender startet das Tor. Der Reed meldet erst nach Verlassen der Endlage (Sektionaltor, 1–2 s Verzug) eine Bewegung.
  - Ein App-Befehl in diesem Fenster sieht noch «GESCHLOSSEN» und sendet einen zweiten Impuls, der als **Stopp** wirkt. Die Sperrzeit schützt nicht, weil sie nur eigene Impulse zählt.
  - Kein Testfall deckt «Handsender und App gleichzeitig oder kurz nacheinander» ab.

- **Lücke 5: Zustandsmodell bei Hindernis und Reversierung.**
  - Bei Reversierung beim Schliessen zeigt das Skript bis zum Gegen-Anschlag weiter «schliesst» an. Das Tor fährt aber auf.
  - Stoppt das Tor beim Öffnen am Hindernis, bleibt «öffnet» bis zum Timeout stehen. Der Default-Timeout beträgt **60 s**, die Schliesszeit ist **ca. 15 s**. Die Anzeige ist also bis zu 45 s falsch.
  - Der Fehler-Flag kann nach einem Sensorfehler dauerhaft stehen bleiben, weil er nur bei erwarteter Fahrt zurückgesetzt wird.
  - Vibrationen eines Sektionaltors an der Endlage können den Reed kurz öffnen. Das Skript interpretiert das als Bewegung ohne Befehl.
  - Der Nutzer sagt, die Hinderniserkennung «spiele keine Rolle». **Das stimmt nur teilweise:** Die Kraftabschaltung selbst bleibt unverändert. Die Zustandsanzeige, die Befehlslogik nach dem Hindernis und der Vorher-Nachher-Test (V6, T3.17) hängen aber direkt davon ab. Der Test bleibt ein Pflichtkriterium aus Phase 1.

- **Lücke 6: «Stopp per App» ist gesperrt, der Nutzer nutzt Stopp aber regelmässig.**
  - Das Skript verwirft Befehle während der Fahrt. Phase 4 liess beides zu.
  - Wer mit dem iPhone schliesst und eine Person im Torbereich sieht, kann nur per Handsender stoppen. Das ist ein Sicherheitsargument für einen Stopp-Pfad, aber auch ein Risiko (Zwischenstellung, nächster Impuls fährt zurück).
  - Das ist eine nicht entschiedene neue Anforderung. Der Nutzer muss das bewusst entscheiden und die Logik daran anpassen.

- **Lücke 7: Impulsdauer als Fakt behandelt.**
  - `PULSE_S = 0.5` ist ein Platzhalter. Die Checkliste schreibt trotzdem «Impuls begrenzt (0,5 s, laut HORI-Anleitung)». Das ist eine Annahme, die als belegt dargestellt wird.
  - Die vorgeschlagene Messung (T1.8: Stoppuhr, Summer) ist für 0,5 s zu ungenau.
  - Es fehlt ein Test, der das zuverlässige Fenster am Tor ermittelt (zu kurz: kein Start, zu lang: Doppelwirkung oder Lernfunktion).

- **Lücke 8: Skript-Absturz ist als Restrisiko bekannt, aber nicht gelöst.**
  - Homebridge und mqttthing zeigen nach meinem Kenntnisstand den letzten Wert weiter an. Bleibt «Geschlossen» eingefroren, ist das ein direkter Verstoss gegen Phase 1.
  - T2.7 dokumentiert die Lücke nur. Eine Behebung (Heartbeat-Timeout) ist nur «später» vorgesehen.

- **Lücke 9: Home-Hub und Fernzugriff.**
  - Ein Home-Hub gilt in Apple Home für das ganze Zuhause, nicht pro Zubehör. Ist bereits ein Apple TV oder HomePod vorhanden, ist **Fernzugriff automatisch aktiv**.
  - Das widerspricht der Massnahme «kein Fernzugriff» und der Betriebsregel «Schliessen nur mit Sichtkontakt». Dieser Test (T2.17) steht erst spät im Plan und müsste Vorbedingung sein.
  - Auch Matter kann je nach Geräteart einen Hub verlangen. Das ist zu verifizieren.

- **Lücke 10: Schliessen ohne Sichtkontakt ist nur organisatorisch begrenzt.**
  - Im Heim-WLAN lässt sich das Tor auch aus dem Haus schliessen. Es gibt weder Lichtschranke noch Vorwarnung.
  - Ob der HORI eine Vorwarnphase, einen Warnleuchten-Ausgang oder einen Lichtschrankenanschluss hat, steht nicht in den Unterlagen. Das ist in der Anleitung zu prüfen.
  - Mein Hinweis ist keine Rechtsberatung. Die Frage nach MaschV, EN 12453 und EN 13241 bleibt ungeklärt.

- **Lücke 11: PB-Terminologie und Dauerbrücken-Test.**
  - Der Nutzer schreibt «PB Kurzschluss». Gemeint ist offenbar kurzes Überbrücken (Impuls), nicht ein elektrischer Kurzschluss. Der Begriff muss sauber getrennt werden: PB nur mit GND überbrücken, **nie** mit den 24-V-Klemmen.
  - Das Dauerbrücken-Verhalten (T3.23) bleibt unbekannt. Es ist nicht ableitbar und sollte primär aus der Anleitung geklärt werden.

- **Lücke 12: Nicht-Hersteller-Quelle und Modellzuordnung.**
  - manuals.plus ist ein Dokumentenverzeichnis, keine Herstellerquelle. Dort ist die Marke «like-it» genannt, im Prozess «HORI like it pro 600». Der Abgleich mit dem Typenschild fehlt (Phase 1).

---

### 4. Kritische Annahmen

Folgende Annahmen sind nicht physisch oder per Datenblatt validiert:

- **PB ist ein potentialfreier Schliesser-Eingang.** Die Nutzerangabe bestätigt nur, dass kurzes Überbrücken auslöst. Offen: Leerlaufspannung, Kontaktstrom, Mindest- und Maximaldauer.
- **Auf-Stopp-Gegenrichtung-Folge.** Nutzerangabe, aber unbelegt für mehrere Zyklen (z. B. Zu → Stopp → Auf → Stopp → Zu?).
- **Shelly 1 Gen3:** potentialfreier Kontakt, Eingangszahl, Versorgungsvarianten, Mindestlast, Betriebstemperatur, Matter-Darstellung in Apple Home. Alles Kenntnisstand, nicht verifiziert.
- **Plus Uni (Phase 5):** Eigenschaften nie bestätigt. Jetzt hinfällig, aber noch im Code.
- **Zeitwerte:** `TRAVEL_TIMEOUT_MS = 60000`, `START_CHECK_MS = 6000` und `LOCKOUT_MS = 3000` sind nicht aus Messungen abgeleitet. Die Öffnungszeit liegt nicht vor (im Nutzertext fehlt die Zahl).
- **Reed-Kontakte am Sektionaltor:** Abstand, Position, Vibrationsverhalten und Hysterese sind nicht getestet.
- **Homebridge/mqttthing:** Schlüsselnamen, Verhalten bei Offline und Cached-State sind nicht geprüft. Der Code selbst ist komplett ungetestet (Parameternamen in Shelly-API, `ssl_ca`, `toggle_after`).
- **Apple Home:** Siri-Entsperrung, Sperrbildschirm, Hub-Verhalten und Favoriten-Verhalten (T2.13–T2.17) sind iOS-abhängig und ungetestet.
- **Ausfallverhalten des HORI:** Stromausfall in Zwischenstellung (Referenzfahrt, Positionsverlust) ist unbekannt.
- **Deckensteckdose:** Dauerspannung, Mehrfachbelegung und Platz sind nicht geklärt.
- **WLAN:** «Signal reicht» ist eine Nutzerangabe, RSSI nicht gemessen.
- **Garantie:** nicht geklärt.

---

### 5. Zwingende Korrekturen (Blocker)

1. **Architektur-Entscheid neu treffen und dokumentieren.** Vor dem Weiterbau muss feststehen, welche Variante gilt:
   - Shelly 1 Gen3 mit Matter,
   - Shelly 1 Gen3 mit Homebridge auf vorhandener Hardware,
   - Pi beschaffen (mit Plus Uni oder Gen3 plus Zusatzsensor),
   - Rückkehr zu Ansatz A (Kit).
   Danach müssen Security-Agent (Massnahmen 9, 10, 12, 16) und Implementation-Agent neu laufen. Die Gates aus Phase 3 gelten unverändert.
2. **Datenblatt des Shelly 1 Gen3 prüfen** (Eingänge, Versorgung nur 12 V DC, potentialfreier Kontakt, Mindestlast, Betriebstemperatur, Add-on, Matter-Verhalten). Bei Nichterfüllung ist das Gerät ungeeignet oder die Sensorik muss ergänzt werden.
3. **Zweiten Sensor lösen oder das Risiko bewusst akzeptieren.** Entweder zwei kabelgebundene Eingänge, oder ein zweiter Sensor mit dokumentiertem Fail-Safe. Ein einzelner Reed reicht für «offen» nicht aus.
4. **Skriptlogik gegen Umgehung absichern.** Das Relais darf nicht über einen Schalter in Apple Home ohne Prüfung schaltbar sein. Das ist nachzuweisen (Test über alle Steuerpfade).
5. **Skript-Absturz und Offline-Anzeige beheben:** Der Zustand darf bei fehlendem Heartbeat nie auf «Geschlossen» stehen bleiben. Das ist ein Muss, kein späteres Restrisiko.
6. **Zustandsmodell korrigieren und mit Messwerten parametrieren.** Timeout aus gemessener Öffnungs- und Schliesszeit (nicht 60 s), Reaktion bei Reversierung und Stopp, Reset des Fehler-Flags, Reed-Prellen und Vibration.
7. **Race-Test Handsender gegen App** ergänzen und eine Lösung entwerfen. Mögliche Ansätze: App-Befehle nur nach stabilem Endzustand, oder zusätzliche Sperrzeit nach Zustandswechsel.
8. **Entscheid zu «Stopp per App»:** Ja oder nein, mit Anpassung von Logik und Tests, und schriftlicher Betriebsregel.
9. **Impulsdauer aus der Anleitung belegen** (Seite angeben), dann am Tor eine Testreihe durchführen (siehe unten). `0,5 s` darf nicht als belegt gelten, bis das geschehen ist.
10. **Home-Hub-Frage beantworten**, bevor irgendetwas montiert wird. Falls ein Hub vorhanden ist, ist Fernzugriff zu bewerten und die Betriebsregel anzupassen.
11. **Gate 1 formal abschliessen:** Rückmeldung von HORI oder Torfachbetrieb zu Garantie, Zubehör, Vorwarnung und Fernschliessen. Alternativ schriftliche Entscheidung, nur «Öffnen» zu aktivieren.
12. **Phase 6 tatsächlich ausführen und protokollieren.** Ohne ausgefüllte Messwerte (V1–V10, T1–T3) gibt es keine Abnahme. Die Ergebnisse müssen zurück an den Review-Agent.
13. **Zusatzfälle in den Testplan:** Handsender kontra App, Reed-Vibration, Mindestlast-Zuverlässigkeit, Stromausfall des HORI in Zwischenstellung (Referenzfahrt), Hub-Fernzugriff. Das Multimeter ist für die Impulsmessung zu ungenau, besser Videoaufnahme mit hoher Bildrate oder Logik-Analysator.

---

#### Ergänzung: Antworten auf deine Fragen

**Können wir den Shelly 1 Gen3 verwenden?** Vielleicht, aber nicht ohne Neubewertung. Er passt gut zum Konzept (Skripte, Matter, kleine Bauform). Es gibt aber drei offene Punkte: nur ein Eingang, die Versorgungsvariante (nur 12-V-DC-Betrieb zulässig) und ob Matter-Schalter die Plausibilitätslogik umgehen. Falls die Sensorfrage nicht sauber lösbar ist, bleibt das Plus Uni mit zwei Eingängen die sicherere Wahl.

**Hinderniserkennung:** Sie bleibt unverändert, und das ist gut. Sie muss trotzdem vor und nach der Montage getestet werden, weil die Zustandsanzeige und die Befehlslogik davon abhängen.

**Impulszeit testen oder wie sonst?**
1. Zuerst in der Anleitung nachsehen: Mindest- und Maximaldauer, Hinweise zu Dauersignal und Programmiermodus. Seite und Kapitel angeben.
2. Dann am Tor testen, bei Sichtkontakt und freiem Bereich. Mehrere Dauern (z. B. 0,2 / 0,3 / 0,5 / 0,8 / 1 s), je 10×. Kriterium: genau eine Aktion pro Impuls.
3. Einen Wert in der Mitte des zuverlässigen Bereichs wählen, nicht am Rand, und deutlich unter jeder in der Anleitung genannten Lern- oder Programmierdauer.
4. Die Dauer mit Video oder Logik-Analysator nachmessen, nicht mit Stoppuhr oder Summer.

**Welche Angaben fehlen noch?**
- **Öffnungszeit in Sekunden.** Im Text kam nur «isSekunden» an, die Zahl fehlt. Bitte als «Öffnungszeit: … s» erneut angeben.
- **Aus der Anleitung (mit Seite):** Impulsdauer, Hinweise zu Dauersignal und Programmierung, Vorwarnzeit, Warnleuchte, Lichtschranke, Folge Auf/Stopp/Zu über mehrere Zyklen.
- **Typenschild:** Foto oder Text mit Modell und Revision. Ist die Garantie noch aktiv?
- **PB/GND:** Leerlaufspannung (Multimeter), Bestätigung, dass PB frei ist.
- **Apple-Seite:** Gibt es ein Apple TV oder einen HomePod? Welche iOS-Version? Wer soll das Tor bedienen?
- **Homebridge-Hardware:** Gibt es einen Mac, ein NAS oder einen Server im Dauerbetrieb, oder soll der Matter-Weg geprüft werden?
- **Shelly 1 Gen3:** genaue Variante mit Versorgungsspannung laut Typenschild, Firmware-Version, ob ein Add-on oder BLU-Sensoren und wie viele Reed-Kontakte vorhanden sind.
- **Deckensteckdose:** Dauerspannung? Gleichzeitig vom Antrieb belegt? Platz für ein Netzteil?
- **Klima:** Tiefste zu erwartende Aussentemperatur am Standort.
- **Betrieb:** Soll Stopp per App möglich sein? Kommt Fernzugriff in Frage? Gibt es Sichtkontakt vom Bedienort zum Tor?

**Zur Eingabe:** Schreib die Werte einfach als Liste im Chat, z. B. «Öffnungszeit: 14 s», «Typenschild: …». Fotos kannst du beschreiben oder die Werte abtippen.