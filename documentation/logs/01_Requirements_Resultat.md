### 1. Problemstatement & Zielsetzung
**Ist-Zustand:** Das bestehende Garagentor (Antrieb: HORI like it pro 600) wird derzeit manuell über eine klassische Funk-Fernbedienung gesteuert.  
**Soll-Zustand (MVP):** Der Nutzer kann das Garagentor zusätzlich über ein iOS-Gerät (iPhone) öffnen und schliessen. 

### 2. Stakeholder und Nutzer
- **Hauptnutzer:** Der Besitzer/Bewohner mit Zugang zum iOS-Gerät.
- **Weitere Nutzer:** Möglicherweise weitere Haushaltsmitglieder, die die bestehende Funk-Fernbedienung weiter nutzen möchten.

### 3. Funktionale Anforderungen
- **Muss-Kriterium 1:** Das Tor muss über eine iOS-Schnittstelle (z.B. Apple Home App, Kurzbefehle, Hersteller-App) bedient werden können.
- **Muss-Kriterium 2:** Das Öffnen und Schliessen muss das Signal am Garagentorantrieb ("HORI like it pro 600") zuverlässig auslösen.
- **Kann-Kriterium 1:** Rückmeldung des Torstatus (Offen/Geschlossen) in der iOS-App.

### 4. Qualitäts- und Sicherheitsanforderungen
- **Sicherheitsanforderung 1 (Zugriffsschutz):** Die Steuerung über iOS darf nur für autorisierte Nutzer möglich sein (z.B. im gesicherten lokalen Netzwerk oder via sicherer Cloud-Authentifizierung).
- **Sicherheitsanforderung 2 (Physisch):** Die Steuerung (Relais/Mikrocontroller) darf nicht unbeabsichtigt auslösen (z.B. nach einem Stromausfall oder Neustart).
- **Zuverlässigkeitsanforderung 1:** Der Torantrieb muss auch bei einem Ausfall der iOS-Steuerung weiterhin über die originale Funk-Fernbedienung nutzbar sein.

### 5. Ausschlusskriterien und Begrenzungen (Constraints)
- **Constraint 1:** Keine dauerhafte Veränderung (z.B. Löten an der Originalplatine) am bestehenden Torantrieb "HORI like it pro 600" oder an der Originalfernbedienung.
- **Constraint 2:** Die bestehende Garantie oder Betriebserlaubnis des Antriebs darf durch die Integration nicht erlöschen (z.B. Nutzung vorhandener Zubehör-Schnittstellen anstatt illegaler Eingriffe).

### 6. Kritische Informationslücken (Zur physischen Klärung)
*Die folgenden Informationen fehlen und müssen durch den Menschen oder den Research-Agenten zwingend beschafft werden, bevor eine Architektur entworfen werden kann:*
1. **Schnittstellen am HORI like it pro 600:** Verfügt dieser Antrieb über einen physischen Anschluss für externe Taster (z.B. einen potentialfreien Relais-Kontakt / Wandtaster-Anschluss)? 
2. **Stromversorgung:** Gibt der Antrieb eine geeignete Hilfsspannung (z.B. 24V DC) für externe Module aus, oder wird ein separates Netzteil (z.B. 230V oder 5V USB) benötigt?
3. **Physische Hinderniserkennung:** Verfügt die bestehende Anlage über Lichtschranken oder eine verlässliche automatische Kraftabschaltung? (Wichtig für unbeaufsichtigtes Schliessen via Smartphone).
4. **Gewünschtes Ökosystem:** Soll die Lösung zwingend in Apple HomeKit integriert werden, oder reicht ein iOS-Kurzbefehl (Siri Shortcut) bzw. eine Drittanbieter-App (z.B. Shelly App)?

### 7. Akzeptanzkriterien (Definition of Done)
- **Kriterium 1:** Ein verifizierter Befehl über das iOS-Gerät löst eine Torfahrt aus.
- **Kriterium 2:** Die originale Funk-Fernbedienung funktioniert weiterhin einwandfrei.
- **Kriterium 3:** Es wurde nachgewiesen, dass ein Stromausfall der Smart-Home-Komponente keine ungewollte Torfahrt auslöst (Trockentest).
- **Kriterium 4:** Der Eingriff am Antrieb "HORI like it pro 600" erfolgte vollständig reversibel.