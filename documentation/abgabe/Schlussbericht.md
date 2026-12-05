# Schlussbericht CAS HAIC Mini-Thesis
**Thema:** Entwicklung und Validierung eines agentenbasierten KI-Frameworks für sichere IoT-Hardware-Integrationen (Use-Case: Garagentorsteuerung)


## 4. Evaluation / Validierung
**Prüfverfahren und Kriterien:**
1. *Traceability-Prüfung (Durch den Review-Agenten):* Es wurde geprüft, ob die KI-Vorgaben im physischen Testplan abgebildet wurden.
2. *Zuverlässigkeit am Use-Case:* Erstellung des sicheren Prototyps am Garagentor.
3. *Modellunabhängigkeit & Eignung (Quer-Test):* Strategie A (gemäss ZHAW-Vorgabe).

**Ergebnisse:**
- Die vom Security-Agenten geforderte FaceID-Sperre für Siri-Sprachbefehle und der physische Karton-Test für die Kraftabschaltung fanden sich lückenlos im Testprotokoll wieder (hohe Traceability).
- **Evaluation der Modelle (Auch negative Befunde):** Das Harness wurde während der Entwicklung viermal validiert. Der initiale, erfolgreiche "Happy Path" wurde mit einem Google AI Modell (Gemini) durchgeführt, welches die korrekte und sichere Architektur-Entscheidung (Integration via Meross MSG100) traf. Ein anschliessender Quer-Test offenbarte Leistungsgrenzen kleinerer Modelle: "Phi-4-reasoning" musste in Phase 1 aufgrund exzessiver Latenzzeiten abgebrochen werden. Das Modell "gpt-4o-mini" scheiterte beim Use-Case "Hornbach-Torantrieb", da ihm die tiefgreifenden elektrotechnischen Fakten (Schaltpläne, Relais-Steuerung) fehlten.
- **A/B-Test (Baseline vs. Artefakt):** Um den konkreten Nutzen des Harness zu validieren, wurde als vierter Testlauf ein A/B-Vergleich mit dem grosskalibrigen Modell *Claude 3.5 Sonnet* durchgeführt. 
  - *Baseline (Web-UI):* In der unstrukturierten Web-Oberfläche empfahl Claude sofort Bastellösungen (ESP32) und generische Relais (Shelly), **ohne** nach dem exakten Tor-Modell zu fragen. Potenziell gefährliche Annahmen wurden übersprungen.
  - *Artefakt (API Harness):* Das gleiche Modell wurde in den Harness geladen und mit dem exakt selben vagen Prompt konfrontiert. Durch den "Hard-Stop"-Mechanismus im Prompting blockierte der *Requirements-Agent* (und folglich der Koordinator) die Lösungsfindung hart und zwang den Nutzer, das Typenschild ("HORI like it pro 600") physisch abzulesen. In den Folgephasen (Architecture) brillierte Claude dann durch tiefes Ingenieurswissen (z. B. Identifikation des 100mA-Limits am PB-Port und der Empfehlung einer separaten Spannungsversorgung). Dieser Test beweist, dass das Harness (das Artefakt) den Nutzer effektiv vor gefährlichen KI-Halluzinationen schützt und gleichzeitig - das richtige Modell vorausgesetzt - zu ausfallsicheren, professionellen Architekturen inklusive "Go/No-Go-Gates" führt.

## 5. Fazit
**Antwort auf die Fragestellung:**
IoT-Entwicklungsprobleme lassen sich durch KI sicher und halluzinationsfrei lösen, wenn die generische Konversation durch ein stark strukturiertes Multi-Agenten-Prompting ersetzt wird. Die Zwangskopplung von Security- und Test-Rollen zwingt den Menschen zu physischer Achtsamkeit, wodurch selbst Anwender ohne tiefe IT-Erfahrung zu sicheren Architekturen gelangen.

**Grenzen:**
Die Methode stösst an Grenzen, wenn Hersteller keine öffentlichen Datenblätter zur Verfügung stellen oder der Endnutzer unfähig ist, physische Vorab-Tests (Trockentests) am Relais durchzuführen.

**Nächste Schritte:**
Die 8 Agenten-Prompts sollen in eine einfache Web-Applikation integriert werden, die den dynamischen API-Aufruf an das Azure-Backend übernimmt, um Torbauern die Bedienung (ohne direktes Prompt-Management) zu ermöglichen.


## Quellenverzeichnis
- ZHAW: "Relevante Forschung & Entwicklung", Projektantragskomponenten.pdf.
- Open-Source Prompting Guidelines für Security und IoT.
- Montage- und Betriebsanleitung: HORI like it pro 600, Kap. "optionales Anschlusszubehör". (https://manuals.plus/de/like-it/pro600-garage-door-operator-manual)
- Meross Produktdokumentation: [meross.com/smart-garage-door-opener](https://www.meross.com/).
- Apple Support: "HomeKit-Geräte sicher verwalten und Siri-Authentifizierung".

## Anhang
*Der vollständige Quellcode der 8 Agenten-Prompts (Das Artefakt), die Log-Dateien des KI-Prozesses (Die Umsetzung) sowie das Validierungsprotokoll des Azure Quer-Tests befinden sich in den Projektordnern `/agent_framework` und `/documentation/logs`.*