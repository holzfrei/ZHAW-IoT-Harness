# Schlussbericht CAS HAIC Mini-Thesis
**Thema:** Entwicklung und Validierung eines agentenbasierten KI-Frameworks für sichere IoT-Hardware-Integrationen (Use-Case: Garagentorsteuerung)

---
## Kurzfassung
Diese Arbeit adressiert die Risiken (Halluzinationen, unsichere Hardware-Annahmen), die entstehen, wenn generische KI-Modelle unstrukturiert für physische IoT-Projekte eingesetzt werden. Zielgruppe sind kleine Handwerksunternehmen (z.B. Torbauer) und Hausbesitzer. Als Artefakt wurde ein "KI-IoT-Prozess-Framework" entwickelt, das aus 8 spezialisierten, durch Meta-Prompts gesteuerten KI-Rollen besteht. Diese Agenten zwingen den menschlichen Nutzer zur physischen Validierung (Hard Stop bei fehlenden Herstellerdaten) und garantieren eine sichere Architektur. Angewendet wurde das Framework erfolgreich auf den Use-Case eines "HORI like it pro 600" Torantriebs, der via Meross MSG100 und Apple HomeKit sicher in iOS integriert wurde, ohne die Original-Fernbedienung zu deaktivieren. Ein Quer-Test mit GPT-4o-mini in Azure bestätigte zudem die Modellunabhängigkeit und Validität des Ansatzes.

---
## 1. Problem
**Ausgangslage und Zielgruppe:**
KMUs im Handwerk (Torbauer, Gärtner) werden zunehmend gebeten, ihre mechanischen Systeme in Smart-Homes zu integrieren. Während das elektromechanische Wissen vorhanden ist, fehlt das Know-how für sichere IT-Architekturen (Cloud vs. Lokal, Netzwerksicherheit). 
Der Versuch, diese Wissenslücke durch Chats mit generischen KI-Modellen (z.B. ChatGPT) zu schliessen, führt oft zu gefährlichen Ergebnissen: Die KI neigt dazu, fehlende Hardware-Spezifikationen zu halluzinieren, generische Code-Beispiele auszugeben und die physische Gefährdung (z.B. Quetschgefahr bei Toren) zu ignorieren.

**Bestehende Ansätze & Fragestellung:**
Bestehende Multi-Agenten-Frameworks fokussieren sich auf Software-Entwicklung. Für Aktuatoren fehlt ein Modell, das den "Human-in-the-Loop" zwingend einfordert. 
*Leitende Fragestellung:* Wie lässt sich ein IoT-Entwicklungsproblem mit einer mehragentigen KI-Struktur so lösen, dass der Prozess sicher, nachvollziehbar und vor allem frei von Hardware-Halluzinationen ist?

---
## 2. Lösung
**Das Artefakt (KI-IoT-Prozess-Framework):**
Das entwickelte Artefakt ist kein Software-Code, sondern eine validierte Vorgehensmethode, abgebildet in 8 strikten System-Prompts (Meta-Regeln).
- *Phase 1-3 (Analyse):* Requirements-, Research- und Architecture-Agent.
- *Phase 4-6 (Sicherheit & Umsetzung):* Security-, Implementation- und Test-Agent.
- *Phase 7-8 (Abschluss):* Review- und Documentation-Agent.

**Begründung der Architekturentscheidungen (Meta-Ebene):**
Die Kerninnovation des Frameworks ist der systemische **Hard Stop**. Der Requirements-Agent verweigert jede Ausgabe, solange der Mensch nicht Hersteller und Modell der physischen Anlage nachweist. Weiterhin wird der Implementation-Agent gezwungen, die vom Security-Agenten festgestellten Risiken in konkrete Gegenmassnahmen umzusetzen.

---
## 3. Umsetzung
**Vorgehen (Use-Case Garagentor):**
Das Framework wurde sequenziell auf den Use-Case "HORI like it pro 600" (Ziel: iOS-Steuerung) angewandt. 
Der Prozess offenbarte kritische Lücken und zwang den Nutzer, die physischen Gegebenheiten (Wandschalter-Anschluss, Kraftabschaltung) im Hersteller-Datenblatt zu verifizieren. Resultat war die Entscheidung für ein Meross MSG100HK Relais, welches lokal via Apple HomeKit kommuniziert und die originale 433-MHz-Fernbedienung als Fallback intakt lässt.

**Technische Architektur der Framework-Bereitstellung ("Security-by-Design"):**
Für den praktischen Einsatz in Unternehmen wird eine Architektur empfohlen, bei der **neutrale KI-Modelle (z.B. GPT-4o-mini via Azure OpenAI)** deployt werden. Da ein LLM-Endpunkt auf API-Ebene komplett "nackt" und gedächtnislos ist, liegt die Intelligenz und Sicherheit zu 100 % in der eigens entwickelten Orchestrierungs-Applikation (dem `coordinator_harness.py`). 
Dieser Harness übernimmt die zentrale Steuerung des Workflows: Er ermöglicht dem Nutzer die Modellauswahl beim Start, lädt je nach Prozessschritt dynamisch die "System Message" (den Meta-Prompt des jeweiligen Agenten) in den JSON-Payload und übergibt den Output einer Phase als Kontext an die nächste. 
Zwei kritische Sicherheitsmechanismen werden so automatisiert: Erstens wird durch die dynamische Injektion garantiert, dass das LLM niemals im "offenen Chatbot-Modus" agiert. Zweitens erkennt der Harness automatisch "Hard Stops" im LLM-Output und zwingt den Nutzer via "Human-in-the-Loop"-Abfrage zur Fakten-Nachlieferung, bevor die nächste Phase starten darf. Dies minimiert zudem Serverkosten drastisch, da nur Basis-Deployments anstelle von 8 separaten Instanzen betrieben werden müssen.

---
## 4. Evaluation / Validierung
**Prüfverfahren und Kriterien:**
1. *Traceability-Prüfung (Durch den Review-Agenten):* Es wurde geprüft, ob die KI-Vorgaben im physischen Testplan abgebildet wurden.
2. *Zuverlässigkeit am Use-Case:* Erstellung des sicheren Prototyps am Garagentor.
3. *Modellunabhängigkeit (Quer-Test):* Strategie A (gemäss ZHAW-Vorgabe).

**Ergebnisse:**
- Die vom Security-Agenten geforderte FaceID-Sperre für Siri-Sprachbefehle und der physische Karton-Test für die Kraftabschaltung fanden sich lückenlos im Testprotokoll wieder (hohe Traceability).
- Der Quer-Test mit GPT-4o-mini (Azure) bewies, dass der "Hard-Stop"-Prompt auch auf einem anderen, kleineren LLM bei fehlenden Fakten exakt gleich anschlägt und die Lösungsfindung blockiert, womit die Objektivität und Reliabilität bewiesen ist.

---
## 5. Fazit
**Antwort auf die Fragestellung:**
IoT-Entwicklungsprobleme lassen sich durch KI sicher und halluzinationsfrei lösen, wenn die generische Konversation durch ein stark strukturiertes Multi-Agenten-Prompting ersetzt wird. Die Zwangskopplung von Security- und Test-Rollen zwingt den Menschen zu physischer Achtsamkeit, wodurch selbst Anwender ohne tiefe IT-Erfahrung zu sicheren Architekturen gelangen.

**Grenzen:**
Die Methode stösst an Grenzen, wenn Hersteller keine öffentlichen Datenblätter zur Verfügung stellen oder der Endnutzer unfähig ist, physische Vorab-Tests (Trockentests) am Relais durchzuführen.

**Nächste Schritte:**
Die 8 Agenten-Prompts sollen in eine einfache Web-Applikation integriert werden, die den dynamischen API-Aufruf an das Azure-Backend übernimmt, um Torbauern die Bedienung (ohne direktes Prompt-Management) zu ermöglichen.

---
## Quellenverzeichnis
- ZHAW: "Relevante Forschung & Entwicklung", Projektantragskomponenten.pdf.
- Open-Source Prompting Guidelines für Security und IoT.
- Montage- und Betriebsanleitung: HORI like it pro 600, Kap. "optionales Anschlusszubehör".
- Meross Produktdokumentation: [meross.com/smart-garage-door-opener](https://www.meross.com/).
- Apple Support: "HomeKit-Geräte sicher verwalten und Siri-Authentifizierung".

## Anhang
*Der vollständige Quellcode der 8 Agenten-Prompts (Das Artefakt), die Log-Dateien des KI-Prozesses (Die Umsetzung) sowie das Validierungsprotokoll des Azure Quer-Tests befinden sich in den Projektordnern `/agent_framework` und `/documentation/logs`.*