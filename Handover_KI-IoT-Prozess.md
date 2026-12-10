# Handover: Agentenbasierte Vorgehensweise für IoT-Lösungen

## 1. Ziel des Projekts

Die Mini-Thesis entwickelt keine lediglich technische Garagentorsteuerung. Im Zentrum steht eine dokumentierte, wiederholbare Vorgehensweise zur Entwicklung einer IoT-Lösung mit einer Gruppe spezialisierter KI-Agenten.

Die Vorgehensweise wird anschliessend praktisch auf einen Garagentoröffner angewendet. Der Nachweis erfolgt nicht nur durch eine Beschreibung, sondern durch den ausführbaren und getesteten Prototyp sowie durch die dokumentierte Entscheidungsfolge.

## 2. Leitende Fragestellung

Wie lässt sich ein IoT-Entwicklungsproblem mit einer mehragentigen, KI-gestützten Vorgehensweise systematisch lösen, sodass der Prozess nachvollziehbar, sicher und wiederholbar ist?

## 3. Fallbeispiel

Der konkrete Anwendungsfall ist die mobile Steuerung eines Garagentors.

- Aktuell: Das Tor wird mit einer dedizierten Fernbedienung geöffnet.
- Gewünschtes Artefakt: Öffnen und Schliessen über iOS.
- Optional: Statusmeldung sowie Stopp-/Abbruchfunktion.
- Keine Pflicht zu Multi-Faktor-Authentifizierung oder Offline-Betrieb.
- Möglich: bestehender Hue-Hub als Teil der Architektur.
- Einschränkung: Keine dauerhafte Veränderung des bestehenden Torantriebs.

Die genaue Torart, der Antrieb und die Fernbedienung werden erst im Verlauf ermittelt. Bis dahin dürfen keine Annahmen als Fakten behandelt werden.

## 4. Projektergebnis

Das Projekt besteht aus zwei verbundenen Ergebnissen:

1. **Vorgehensmodell**
   - Phasen des Entwicklungsprozesses
   - Zuständigkeiten und Rollen der KI-Agenten
   - Promptvorlagen für jede Phase
   - Menschliche Freigabepunkte
   - Regeln für Quellen, Annahmen, Sicherheit und Eskalation
   - Entscheidungs- und Prüfprotokoll

2. **Praktischer Nachweis**
   - Recherchierte und bewertete Lösungsmöglichkeiten
   - Gewählte Architektur
   - Funktionsfähiger iOS-basierter Toröffner-Prototyp
   - Dokumentierte Tests von Öffnen und Schliessen
   - Beleg dafür, dass die Vorgehensweise zum überprüfbaren Resultat führt


## 5. Theorie und Problemannahme

Die theoretische Grundlage ist die Annahme, dass die Entwicklung von IoT-Lösungen eine komplexe Aufgabe ist. Verschiedene Aspekte müssen gleichzeitig berücksichtigt werden:

- technische Schnittstellen,
- bestehende Geräte und Kompatibilität,
- physische Sicherheit,
- Cybersecurity,
- Berechtigungen,
- Nutzerfreundlichkeit,
- Kosten,
- Wartbarkeit,
- Zuverlässigkeit,
- lokale Vorschriften und Herstellerangaben.

Unstrukturierte KI-Nutzung kann diese Komplexität zwar bearbeiten, führt aber leicht zu unvollständigen Anforderungen, ungesicherten Annahmen, widersprüchlichen Entscheidungen oder nicht überprüfbaren Empfehlungen.

### State of the Art (Stand der Technik)
Obwohl es bereits leistungsfähige Multi-Agenten-Frameworks (z. B. AutoGen, CrewAI, MetaGPT) und immer intelligentere Basis-Modelle gibt, adressieren diese oft generische Software-Probleme. Die physische Realität eines IoT-Projekts (z. B. Hardware-Limitationen, Sicherheitsrisiken bei physischen Aktuatoren wie Toren) erfordert einen stark strukturierten "Human-in-the-Loop"-Ansatz, der in reinen Software-Frameworks nicht standardmässig abgebildet ist. Die Wertschöpfung dieser Arbeit liegt in der systematischen Dokumentation, Gegenüberstellung alternativer Lösungsansätze (inklusive deren Vor- und Nachteile) und der Schaffung einer nachvollziehbaren Brücke zwischen KI-Output und physischer Hardware-Interaktion. Alle verwendeten Quellen, bestehenden Lösungsansätze und Modelle werden strikt gesammelt und im Quellenverzeichnis dokumentiert.

## 6. Lösungsansatz

Die Lösung ist ein mehrphasiges und mehragentiges Vorgehensmodell. Die KI wird nicht als einzelner allzuständiger Berater eingesetzt, sondern in klar abgegrenzten Rollen.

Jede Rolle liefert ein überprüfbares Zwischenartefakt. Menschliche Freigaben sind erforderlich, bevor aus Annahmen Entscheidungen oder aus Entscheidungen Implementierungsschritte werden.

### Vorgesehene Agenten

| Agent | Hauptaufgabe | Pflichtresultat |
|---|---|---|
| Requirements-Agent | Problem, Nutzer, Ziele und Grenzen erfassen | Anforderungsliste und Ausschlusskriterien |
| Research-Agent | Lösungen, Quellen und Herstellerangaben recherchieren | Quellierte Vergleichsmatrix |
| Architecture-Agent | Architekturvarianten bewerten | Empfehlung mit Vor- und Nachteilen |
| Security-Agent | Risiken, Berechtigungen und Fehlbedienungen prüfen | Gefährdungsanalyse und Gegenmassnahmen |
| Implementation-Agent | Konfiguration und Code entwickeln | ausführbarer Prototyp |
| Test-Agent | Prüffälle und Akzeptanzkriterien erstellen | Testprotokoll und Abnahmecheckliste |
| Review-Agent | Annahmen, Widersprüche und Lücken prüfen | Prüfbericht und offene Fragen |
| Documentation-Agent | Entscheidungen und Ergebnisse festhalten | konsistente Projektdokumentation |

Nicht jede Rolle muss als eigenständiger technischer Dienst implementiert werden. Für den Prototyp können die Agenten auch als dokumentierte Prompt-Rollen in einem strukturierten Chatprozess umgesetzt werden. Entscheidend ist die klare Trennung der Aufgaben und die Nachvollziehbarkeit der Ergebnisse.

## 7. Vorgehensmodell

### Phase 1: Problem und Kontext

- Ausgangslage beschreiben
- Betroffene Personen bestimmen
- Zielzustand formulieren
- Problemrelevanz begründen
- Begrenzungen festhalten
- Offene technische Fakten kennzeichnen

Ergebnis:

- Problemstatement
- Zielsetzung
- Stakeholder und Nutzungsszenarien
- offene Fragen

### Phase 2: Anforderungen

- funktionale Anforderungen formulieren
- Qualitätsanforderungen festlegen
- Sicherheitsanforderungen festlegen
- nicht geforderte Eigenschaften explizit ausschliessen
- Akzeptanzkriterien definieren

Ergebnis:

- priorisierte Anforderungsliste
- Definition of Done
- Prüfkriterien

### Phase 3: Recherche und State of the Art

- bestehende Herstellerlösungen untersuchen
- kompatible IoT-Hubs und Schnittstellen vergleichen
- Sicherheits- und Datenschutzaspekte erfassen
- Quellen nach Aktualität und Verlässlichkeit bewerten
- Annahmen von Fakten trennen

Ergebnis:

- Vergleichsmatrix
- Quellenverzeichnis
- Quellierte Annahmenliste

### Phase 4: Architekturentscheidung

- mehrere Lösungskonzepte erstellen
- Kosten, Aufwand, Sicherheit und Abhängigkeiten bewerten
- Risiken dokumentieren
- eine Lösung begründet auswählen
- Rückbau- und Fallback-Strategie festlegen

Ergebnis:

- Architekturübersicht
- begründete Entscheidung
- Risikoanalyse
- Implementierungsplan

### Phase 5: Implementation

- minimale, überprüfbare Lösung umsetzen
- keine dauerhafte Veränderung des Torantriebs
- iOS-Bedienung implementieren
- Berechtigungen und Schutzmechanismen umsetzen
- Fehlerfälle sichtbar machen

Ergebnis:

- funktionsfähiger Prototyp
- Konfiguration
- Quellcode
- Nutzungsanleitung

### Phase 6: Prüfung

- Öffnen, Schliessen und Stopp prüfen
- Berechtigungsfälle prüfen
- Ausfall- und Fehlbedienungsfälle prüfen
- Ergebnisse protokollieren
- Abweichungen und Korrekturen erfassen

Ergebnis:

- Testprotokoll
- Belegvideos oder Screenshots
- Fehlerliste
- Prüfergebnis

### Phase 7: Review und Abschluss

- Anforderungen gegen Ergebnisse prüfen
- Sicherheit erneut bewerten
- Prozesslücken bestimmen
- Verbesserungen vorschlagen
- Grenzen des Ergebnisses offenlegen

Ergebnis:

- Fazit
- Grenzen
- nächste Schritte
- wiederholbare Prozessbeschreibung

## 8. Menschliche Freigaben

KI-Ausgaben dürfen keine unbeprüfte Umsetzung auslösen. Menschliche Freigaben sind mindestens vorgesehen für:

1. bestätigte Problem- und Anforderungsdefinition,
2. Auswahl der Lösungskategorie,
3. Eingriffe oder Käufe mit realer Auswirkung,
4. Änderungen an Torantrieb oder physischer Installation,
5. Freigabe zur ersten echten Torbewegung,
6. Abschluss der Validierung.

## 9. Dokumentationspflicht

Für jeden relevanten Entscheidungspunkt werden festgehalten:

- Aufgabe und Kontext,
- verwendeter Prompt,
- Rolle des Agenten,
- Annahmen,
- Quellen,
- Optionen,
- Entscheidung,
- Begründung,
- Risiko,
- menschliche Freigabe,
- Prüfergebnis,
- bei Bedarf Korrektur.

**Strikte Trennung von Daten und Protokoll:**
Um Objektivität und Reliabilität zu gewährleisten (die bei LLMs naturgemäss schwanken), werden alle Roheingaben (Prompts) und Rohausgaben (KI-Antworten) in separaten Dateien (z. B. als JSON-Logs oder Markdown-Transkripte) abgelegt. Die Hauptdokumentation referenziert diese Logs, fasst sie zusammen und ist ausreichend präzise zu halten, damit ein Dritter den Prozess nachvollziehen kann. Quellen werden strikt und lückenlos gesammelt und am Ende der Arbeit in einem zentralen Quellenverzeichnis ausgewiesen.

## 10. Validierung des Gesamtansatzes

Die Vorgehensweise gilt als demonstriert, wenn sie am realen oder sicher isolierten Toröffner zu einem überprüften Ergebnis führt.

Um die Reliabilität und die Modellunabhängigkeit zu beweisen, wird die Validierung verschärft. Als Beweis für die Tragfähigkeit des Ansatzes wird eine der beiden folgenden Strategien angewandt:
- **Strategie A (Fokus Modelle):** Der Agenten-Prozess wird zur Lösung des Garagentor-Problems parallel oder sequenziell mit zwei unterschiedlichen LLM-Modellen (z. B. GPT-4 und Claude Sonnet 5.5) durchgespielt, um zu prüfen, ob der Prozess robust genug ist, in beiden Fällen ein valides Resultat zu liefern.
- **Strategie B (Fokus Anwendungsfälle):** Der Prozess wird genutzt, um neben dem Garagentor-Öffner noch eine zweite, unterschiedliche IoT-Aufgabe (z. B. Sensorauswertung) methodisch zu bearbeiten.

Zu prüfende Qualitätsmerkmale sind:

- **Funktion:** Öffnen und Schliessen gelingen reproduzierbar.
- **Sicherheit:** Keine unbeabsichtigte oder unberechtigte Bewegung.
- **Nachvollziehbarkeit:** Entscheidungen können auf Anforderungen, Quellen und Tests zurückgeführt werden.
- **Nutzbarkeit:** Eine berechtigte Person kann die iOS-Bedienung verstehen und erfolgreich anwenden.
- **Wiederholbarkeit:** Die dokumentierten Agentenrollen und Prompts führen bei einer erneuten Anwendung zu einem vergleichbaren Ablauf (überprüft durch Strategie A oder B).
- **Wirtschaftlichkeit:** Material-, Zeit- und Installationsaufwand sind transparent.

Ein negatives oder eingeschränktes Testergebnis bleibt gültig, sofern es nachweisbar dokumentiert und aus dem Prozess begründet wird.

## 11. Zeitplan und Ressourcen (1-Wochen-Sprint)

Da die finale Abgabe in zwei Wochen erfolgt, ist die Umsetzung als straffer Ein-Wochen-Sprint geplant. Dabei wird streng zwischen der Schaffung des generischen Frameworks (Meta-Ebene) und dessen Anwendung (Praxis-Ebene) getrennt.

- **Tag 1-2: Artefakt-Entwicklung (Das generische Vorgehensmodell)**
  - Definition der allgemeinen Phasen für KI-gestützte IoT-Projekte.
  - Ausarbeitung der KI-Agenten-Rollen, der modellunabhängigen Prompt-Vorlagen und der menschlichen Freigabeprozesse.
  - Aufsetzen der Dokumentationsstruktur (Trennung von Logs und Bericht).
- **Tag 3-4: Anwendung des Modells (Garagentor-Use-Case, Phase 1-4)**
  - Erprobung des entwickelten Modells am konkreten Fall.
  - Durchlauf der Agenten für Kontext, Anforderungen, Recherche und Architektur (inkl. State-of-the-Art-Vergleich).
  - Strikte Protokollierung der Eingaben und KI-Ausgaben.
- **Tag 5: Prototyping & Implementierung (Garagentor-Use-Case, Phase 5)**
  - Praktischer Aufbau und Konfiguration des Garagentor-Prototyps basierend auf den KI-Entscheidungen (ohne dauerhafte Tor-Veränderung).
- **Tag 6: Prüfung & Validierung (Phase 6)**
  - Systemtest und Validierung der in Kapitel 10 definierten Strategie (z. B. Überprüfung mit einem zweiten Modell oder Use Case).
- **Tag 7: Evaluation & Abschlussbericht (Phase 7)**
  - Kritische Evaluation: Hat das Framework das Problem gelöst?
  - Zusammenführung der Dokumentationen, Finalisierung des Quellenverzeichnisses und Formatierung gemäss ZHAW-Vorgaben (Disposition/Schlussbericht).

Ressourcen:
- LLM-Zugänge (z.B. OpenAI, Anthropic).
- Vorhandene Hardware (Tor, bestehender Antrieb, iOS-Gerät, ggf. Hue-Hub).
- Lokale Testumgebung für sichere Simulation vor dem Live-Test.

## 11. Nächstes Arbeitspaket

Die nächste Arbeitphase ist die technische Ausgangserfassung.

Zu ermitteln sind:

- Torart,
- Torantriebsmodell,
- vorhandene Fernbedienung,
- Frequenz oder verwendetes Funksystem,
- vorhandene Schnittstellen am Torantrieb,
- vorhandene Not-Aus- und Stop-Funktionen,
- bestehende Hue-Umgebung,
- gewünschte iOS-Bedienungsmöglichkeiten,
- sichere Testmethode.

Anschliessend werden Anforderungs-Prompt, Research-Prompt und Architecture-Prompt konkret ausgearbeitet. Danach beginnt die Lösungsmatrix und die Auswahl der IoT-Architektur.

## 12. Aktueller Projektstatus

- Problemrahmen bestätigt
- Einzelfall: Garagentorsteuerung
- Hauptartefakt: wiederholbare Agenten-Vorgehensweise
- Praxisnachweis: iOS-basierter Toröffner-Prototyp
- Validierung: praktische Anwendung und dokumentierte Prüfung
- Noch offen: Torart, Antrieb, Fernbedienung, Schnittstellen und konkrete Architektur
