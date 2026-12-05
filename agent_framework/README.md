# KI-IoT-Prozess Agenten-Framework

## Design-Prinzipien & Abgrenzung (Warum nicht einfach ChatGPT / Claude pur nutzen?)

Standard-Modelle (wie Claude Opus, GPT-4, Gemini) sind im generischen Modus darauf trainiert, dem Nutzer um jeden Preis eine flüssige, kompetent klingende und hilfreiche Antwort zu liefern. Dies führt in physischen (Hardware-)Projekten zu gefährlichen Antipatterns (z. B. Erfinden von Anschlussschemata für nicht definierte Hardware). 

Unser Agenten-Framework zwingt die KI-Modelle durch spezifisches Prompt-Design, diese "Plauder- und Gefälligkeits-Modi" abzustellen. Die Spezialitäten unserer Agenten sind:

### 1. Hard Stop & Arbeitsverweigerung (Anti-Halluzination)
- **Generisches Verhalten:** Wenn ein Standard-Modell nach der Verkabelung eines Garagentors gefragt wird, ohne dass das Modell genannt wird, rät es oft eine gängige Klemme (z.B. "Schliessen Sie es an Klemme 1 und 2 an").
- **Unser Framework:** Die Agenten haben einen eingebauten **Hard Stop**. Fehlen zwingende Angaben (insbesondere Hersteller und Modell der bestehenden Hardware), verweigern sie strikt die weitere Ausarbeitung. Sie geben keine "generischen Beispiele" oder Annahmen aus, sondern stoppen den Prozess und fordern diese Fakten zwingend vom Menschen ("Human-in-the-Loop") ein.

### 2. Trennung von Theorie und Praxis (Objektivität & Reliabilität)
- **Generisches Verhalten:** Das Modell mischt Problemanalyse, Ideensammlung und Code-Generierung in einer einzigen Antwort.
- **Unser Framework:** Strikte Aufgabentrennung (Separation of Concerns). Der *Requirements-Agent* darf keine Architektur entwerfen. Der *Architecture-Agent* darf keinen Code schreiben. Dies erhöht die Reliabilität (ein anderes Modell würde im Architecture-Schritt zur selben Schlussfolgerung kommen, da die Anforderungen bereits fixiert sind) und die Objektivität.

### 3. Physische Resilienz (Fallback-Zwang)
- **Generisches Verhalten:** Standard-Modelle fokussieren sich auf den "Happy Path" (wie etwas im Idealfall funktioniert).
- **Unser Framework (Architecture & Security Agent):** Das Modell wird gezwungen, die physische Realität zu bedenken. Es muss zwingend ein "Fallback"-Szenario (Was passiert bei Strom-/WLAN-Ausfall?) und eine Rückbaustrategie ausweisen.

### 4. Beweispflicht & Quellenbindung
- **Generisches Verhalten:** Modelle fassen Informationen zusammen, ohne zu klären, ob es sich um Herstellerangaben, Foren-Wissen oder eigene Deduktion handelt.
- **Unser Framework:** Der Research-Agent muss strikt angeben, woher er Informationen hat und muss unterscheiden zwischen bewiesenen Fakten (z.B. Datenblatt) und Annahmen (z.B. Community-Erfahrung).

Durch dieses Framework nutzen wir die analytische Stärke der LLMs, unterbinden aber deren Tendenz zu ungesichertem Raten bei physischen Systemen durch kompromisslose Arbeitsverweigerung bei fehlender Datengrundlage.
