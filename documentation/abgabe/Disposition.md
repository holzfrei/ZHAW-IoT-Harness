# Disposition CAS HAIC Mini-Thesis
**Thema:** Entwicklung und Validierung eines agentenbasierten KI-Frameworks für sichere IoT-Hardware-Integrationen am Beispiel einer Garagentorsteuerung

## 1. Problem
**Ausgangslage und Problemrelevanz:** 
KMUs im Handwerk (z. B. Tor- und Gartenbauer) sowie technikaffine Hausbesitzer sehen sich zunehmend mit Kundenwünschen nach Smart-Home-Integrationen konfrontiert. Während die rein mechanische Installation zur Kernkompetenz dieser Zielgruppe gehört, fehlen oft das Wissen und die Methoden für eine sichere, resiliente Einbindung in moderne IT-Ökosysteme (z. B. Netzwerksicherheit, Cloud-Abhängigkeiten, smarte Aktuatoren). 
Die unstrukturierte Nutzung von generativen KI-Modellen (z. B. ChatGPT) als Lösungshelfer führt in der Praxis oft zu gefährlichen Ergebnissen: Die KI halluziniert Hardware-Spezifikationen, ignoriert physische Gefahren (z. B. fehlende Hinderniserkennung bei Fernsteuerung) und liefert voreilige Code-Snippets, ohne das Gesamtsystem abzusichern.

**Bestehende Ansätze:**
Zwar existieren Multi-Agenten-Frameworks (z. B. AutoGen, CrewAI), diese fokussieren jedoch primär auf reine Software-Entwicklung. Für die Schnittstelle zwischen physischer Hardware und IT fehlt ein strukturierter "Human-in-the-Loop"-Ansatz, der erzwingt, dass Annahmen geprüft und Sicherheitsrisiken physischer Aktuatoren zwingend mitigiert werden.

**Zielsetzung und Fragestellung:**
Das Ziel ist die Schaffung eines KI-basierten Vorgehensmodells, das diese Lücke schliesst und eine sichere und nachvollziehbare Lösungsfindung ermöglicht.
*Leitende Fragestellung:* Wie lässt sich ein IoT-Entwicklungsproblem mit einer mehragentigen, KI-gestützten Vorgehensweise systematisch lösen, sodass der Prozess nachvollziehbar, sicher und für Anwender ohne tiefe IT-Expertise wiederholbar ist?

## 2. Lösung
**Geplantes Artefakt:** 
Das Hauptartefakt ist ein "KI-IoT-Prozess-Framework". Es besteht aus einer Sequenz von acht spezialisierten KI-Agenten-Rollen (Requirements, Research, Architecture, Security, Implementation, Test, Review, Documentation) sowie einem übergeordneten "KI-Koordinator". Dieser interaktive Koordinator steuert den "Human-in-the-Loop"-Ansatz: Die Agenten kommunizieren nicht frei, sondern unterliegen strikten System-Prompts. Der Koordinator analysiert die Ergebnisse und errichtet gezielt Blockaden (z.B. einen "Hard Stop" im Requirements-Prozess), falls der Mensch notwendige Hardware-Daten nicht physisch validiert hat.

**Anforderungen an das Artefakt:**
- *Anti-Halluzination:* Das Modell darf keine technischen Daten erfinden.
- *Traceability:* Sicherheitsrisiken müssen nachweisbar in physische Testprotokolle übersetzt werden.
- *Modellunabhängigkeit:* Die Prompts müssen auf verschiedenen LLMs zu sicheren Resultaten führen.

**Erwarteter Nutzen:**
Handwerker und Bastler erhalten einen Leitfaden, der sie davor bewahrt, unsichere Bastellösungen (z.B. Cloud-Abhängigkeiten, ungesicherte Relais) zu verbauen, und stattdessen durch den strengen Koordinator zu einer professionellen, rückbaubaren Architektur geführt werden.

## 3. Umsetzung
**Methoden und Vorgehen:**
Die Thesis wird als einwöchiger Sprint strukturiert.
1. *Meta-Ebene:* Entwicklung der System-Prompts für die acht Agenten.
2. *Praxis-Ebene (Use-Case):* Anwendung des Frameworks auf ein reales Problem: Die Integration eines "HORI like it pro 600" Garagentorantriebs in das Apple iOS-Ökosystem ohne Garantieverlust.
3. *Dokumentation:* Strikte Trennung von Roheingaben (Prompts) und KI-Ausgaben (Logs) zur Sicherstellung der Reliabilität.

**Ressourcen und Zeitplan:**
- LLM-Zugänge (GPT-4, Claude).
- Hardware: "HORI like it pro 600" Antrieb, iOS-Gerät.
- Tag 1-2: Artefakt-Entwicklung (Prompt-Design).
- Tag 3-4: Praxis-Durchlauf (Phase 1-4).
- Tag 5-6: Implementation & Prüfung.
- Tag 7: Verfassen des Schlussberichts.

## 4. Evaluation / Validierung
**Kriterien und Prüfmethode:**
Das Framework gilt als validiert, wenn zwei Nachweise erbracht sind:
1. *Nachweis der physischen Funktion & Sicherheit (Use-Case):* Ein physischer Prototyp am Garagentor, der die vom KI-System erstellten Sicherheitstests (z. B. automatischer Stopp bei Widerstand, FaceID-Pflicht für Voice-Control) erfolgreich besteht.
2. *Nachweis der Modellunabhängigkeit (Strategie A):* Der "Hard-Stop"-Mechanismus der Methodik wird durch einen Quer-Test mit einem zweiten, unabhängigen LLM evaluiert, um die Reliabilität des Prompts zu beweisen.

**Benötigte Belege:**
- Generierte Log-Dateien des KI-Prozesses.
- Prüfprotokoll des Garagentor-Tests (Checkliste).
- Log-Beweis des Validierungs-Tests mit dem zweiten LLM.




## 5. Quellenverzeichnis
- ZHAW: "Relevante Forschung & Entwicklung", Projektantragskomponenten.pdf.
- Open-Source Prompting Guidelines für Security und IoT.
- Montage- und Betriebsanleitung: HORI like it pro 600.
