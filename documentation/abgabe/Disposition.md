# KI-IoT-Prozess-Framework: Sicherheit vor Halluzination in der Mensch-KI-Zusammenarbeit
**Autor:** [Dein Vor- und Nachname]
**Disposition CAS HAIC Mini-Thesis**

## 1. Problem
**Ausgangslage und Ziele der Betroffenen:** 
Kleine Handwerksbetriebe (wie Torbauer) und technikaffine Hausbesitzer sehen sich zunehmend mit dem Bedürfnis konfrontiert, bestehende mechanische Anlagen in ein modernes Smart-Home-Ökosystem zu integrieren. Ihr Ziel ist es, eine komfortable App- oder Sprachsteuerung (wie Apple HomeKit) für Geräte wie Garagentore bereitzustellen, ohne die Kernfunktion der Anlage zu beeinträchtigen.

**Hindernisse und heutige Praxis:**
Während die rein mechanische Installation zur unangefochtenen Kernkompetenz dieser Zielgruppe gehört, stossen sie bei der digitalen Integration auf massive Hürden. Es fehlen oft das tiefe Wissen und die methodischen Werkzeuge für eine sichere, resiliente Einbindung in IT-Ökosysteme. Handwerker versuchen oft, diese Lücke durch unstrukturierte Nutzung von KI (z. B. ChatGPT) zu schliessen. 

**Relevanz des Problems:**
Der unstrukturierte KI-Einsatz führt oft zu gefährlichen Ergebnissen. Die KI tendiert zu sofortigen Bastelanleitungen und halluziniert Spezifikationen (z. B. inexistente Klemmen). Schwerwiegender ist, dass Sprachmodelle physische Gefahren, wie Quetschgefahr bei Fernsteuerung ohne Sichtkontakt, ignorieren. Der fehlende "Human-in-the-Loop"-Ansatz, der den Nutzer zwingt, Spezifikationen und Gefahren physisch zu validieren, macht diesen KI-Einsatz zu einem massiven Sicherheitsrisiko für Leib und Leben sowie für die Garantieleistungen der Gerätehersteller.

## 2. Lösung
Um das beschriebene Problem zu lösen, entwickeln wir in diesem Projekt ein strukturiertes, agentenbasiertes KI-Orchestrierungs-Framework.

**Projektziel (Das Artefakt):**
Das zu entwickelnde Artefakt ist ein "KI-IoT-Prozess-Framework", das in einem Python-Skript (Coordinator Harness) realisiert wird. Es besteht aus einer Sequenz von acht spezialisierten KI-Agenten-Rollen (Requirements, Research, Architecture, Security, Implementation, Test, Review, Documentation). Im Zentrum steht ein übergeordneter "KI-Koordinator". Dieser steuert den Informationsfluss und errichtet gezielt Blockaden. Der zentrale Mechanismus ist ein "Hard Stop": Die KI verweigert zwingend die weitere Lösungsfindung, bis der Mensch die tatsächlichen Hardware-Daten (wie Hersteller und Modell vom Typenschild) physisch validiert und in das System eingespeist hat.

**Wirkungsziel (Der Nutzen):**
Das Wirkungsziel ist die Erhöhung der Sicherheit bei IoT-Projekten. Durch Zwangskopplung von Security-Rollen zwingt das System den Menschen zu Achtsamkeit. Handwerker erhalten einen sicheren Leitfaden und werden vor gefährlichen Basteleien bewahrt. Das Mittel erreicht die Wirkung, indem es die generische Konversation durch ein stark strukturiertes Meta-Prompting ersetzt, welches Halluzinationen methodisch unterbindet.

## 3. Vorgehen
Das Vorhaben wird als strukturierter Sprint durchgeführt und gliedert sich in vier Arbeitspakete (AP):

**AP1: Entwicklung der Meta-Ebene (Das Prompt-Design)**
* *Tätigkeit/Methode:* Iteratives Prompt-Engineering und System-Design für die acht spezialisierten Agenten-Rollen und den KI-Koordinator. Programmierung des Python-Harness, welches die Kommunikation mit den LLM-APIs (OpenAI, Anthropic) übernimmt.
* *Erwartetes Ergebnis:* Acht getestete Markdown-Prompts sowie das lauffähige Orchestrierungs-Skript (`coordinator_harness.py`).
* *Zeitraum/Ressourcen:* Tag 1 bis 2. Benötigt LLM-API-Schlüssel (OpenAI, Claude) und Python-Entwicklungsumgebung.

**AP2: Praxis-Durchlauf und Physische Anwendung (Der Use-Case)**
* *Tätigkeit/Methode:* Anwendung des Artefakts auf ein reales Problem: Die Integration eines bestehenden "HORI like it pro 600" Garagentorantriebs in das Apple iOS-Ökosystem. Der Human-in-the-Loop Prozess wird Schritt für Schritt durchlaufen, wobei absichtlich unvollständige Startparameter übergeben werden, um den "Hard Stop" zu testen.
* *Erwartetes Ergebnis:* Die KI-generierte, sichere Architektur-Spezifikation (inkl. Materialliste und Relais-Auswahl) sowie Testprotokolle.
* *Zeitraum/Ressourcen:* Tag 3 bis 4. Benötigt physischen Zugang zum HORI-Garagentorantrieb und Herstellerdokumentationen.

**AP3: Physische Implementation und Systemtests**
* *Tätigkeit/Methode:* Beschaffung der vom Architektur-Agenten definierten Hardware, Verkabelung gemäss KI-Spezifikation und Ausführung des vom Test-Agenten geschriebenen Prüfprotokolls am realen Objekt.
* *Erwartetes Ergebnis:* Ein funktionierender, sicherer und per iPhone steuerbarer Garagentorantrieb.
* *Zeitraum/Ressourcen:* Tag 5 bis 6. (Abhängig von der Lieferzeit der Zubehör-Hardware).

**AP4: Dokumentation und Evaluation**
* *Tätigkeit/Methode:* Durchführung von A/B-Tests mit anderen KI-Modellen. Verfassen des Schlussberichts.
* *Erwartetes Ergebnis:* Die fertige Thesis sowie dokumentierte Prüfbelege im GitHub-Repository.
* *Zeitraum:* Tag 7.

## 4. Evaluation/Validierung
Das Artefakt gilt als validiert, wenn durch objektive Kriterien nachgewiesen wird, dass das Problem der Halluzination verhindert und der Nutzen (Sicherheit) erzielt wurde. Dazu werden zwei Methoden angewendet:

**1. Zuverlässigkeit und Traceability am Use-Case (Physische Validierung):**
Es wird durch einen Testeinsatz geprüft, ob der erstellte Prototyp am Garagentor funktioniert. Zudem muss die "Traceability" (Nachvollziehbarkeit) gegeben sein: Sicherheitskritische KI-Forderungen (wie ein physischer Kraftabschaltungs-Test mit einem Karton oder eine erzwungene FaceID-Sperre für Siri-Sprachbefehle) müssen sich lückenlos in den generierten Testprotokollen wiederfinden. Der Beleg erfolgt durch die vom System generierten Logs und das Abhak-Protokoll am Tor.

**2. A/B-Tests und Technologie-Evaluierung (Modellunabhängigkeit):**
Um zu beweisen, dass die Problemlösung durch das entwickelte Artefakt (und nicht nur durch ein smartes LLM) bedingt ist, wird ein Experiment (A/B-Test) mit dem Modell Claude 3.5 Sonnet durchgeführt. Das Modell wird im unstrukturierten Web-Chat (Baseline) sowie im Harness getestet. Der Erfolg ist gegeben, wenn die Baseline unsichere Annahmen generiert, das Artefakt jedoch blockiert. Zusätzlich wird die Methodik durch Quer-Tests mit kleineren Modellen (Phi-4-reasoning, GPT-4o-mini) evaluiert, um die Leistungsgrenzen und die Resilienz des Systems gegenüber schwächeren Modellen offenzulegen (negative Befunde). Alle Interaktionen werden als Markdown-Logs gesichert.

## Quellenverzeichnis
- ZHAW: "Relevante Forschung & Entwicklung", Projektantragskomponenten.pdf.
- ZHAW: "CAS HAIC - Disposition", thesis-disposition.pdf.
- Open-Source Prompting Guidelines für Security und IoT.
- Montage- und Betriebsanleitung: HORI like it pro 600.
