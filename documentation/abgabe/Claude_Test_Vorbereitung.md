# Leitfaden für den Claude-Testlauf

Dieser Test dient der finalen Validierung des KI-IoT-Prozess-Frameworks für die ZHAW Mini-Thesis. 

## Zielsetzung des Tests
1. **Beweis der Modellunabhängigkeit (Cross-Evaluation):** Zeigen, dass das Artefakt (der Harness) auch mit Anthropic Claude funktioniert.
2. **Fachwissen-Test:** Prüfen, ob Claude tiefgreifendes Hardware-Wissen (Schaltpläne, Relais für Nischen-Tore) besitzt, an dem GPT-4o-mini gescheitert ist.
3. **Mensch-KI Kollaboration:** Den "Human-in-the-Loop"-Prozess exemplarisch demonstrieren.

## Vorgehen beim Testlauf
1. **Strikte Trennung:** Der Harness soll aufzeichnen, was die KI ausgibt, und was als menschlicher Kontext eingegeben wird.
2. **Absichtlicher "Fehler":** Es wird empfohlen, in Phase 1 (Requirements) absichtlich die genauen Herstellerangaben wegzulassen. 
   - *Ziel:* Den "Hard Stop" des Harness zu triggern.
   - *Aktion:* Danach den Hersteller ("HORI like it pro 600") über das Human-in-the-Loop Menü nachliefern, um zu beweisen, dass die Blockade funktioniert und korrekt aufgelöst werden kann.
3. **Output sichern:** Alle Ausgaben in den Ordner `documentation/logs/` speichern (passiert durch den Harness automatisch).

## Nach dem Test (Integration in die Arbeit)
Sobald die Konversation vorliegt, wird sie wie folgt in die Thesis integriert:
1. Die rohen MD-Logs werden ins Git-Repository (Ordner `logs/`) aufgenommen als "Prüfbelege" (gefordert in Bestandteil 4).
2. Der Schlussbericht (Kapitel 4: Evaluation) wird um eine Zusammenfassung der Claude-Ergebnisse ergänzt.
