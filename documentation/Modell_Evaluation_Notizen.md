# Evaluation der KI-Modelle im IoT-Prozess

Im Rahmen der Evaluierung des Harness und der Koordinator-Agenten wurden verschiedene Modelle getestet, um deren Eignung für den IoT-Hardware-Entwicklungsprozess zu bewerten. Hier sind die Ergebnisse der durchgeführten Tests:

## 1. Phi-4-reasoning
- **Ergebnis:** Abbruch in der Spezifikationsphase (Phase 1).
- **Begründung:** Das Modell wies eine unzureichende Antwortgeschwindigkeit auf. Der Prozess war derart langsam, dass die Evaluierung bereits nach 5 Minuten Wartezeit ohne Ergebnis abgebrochen werden musste. Für einen iterativen Human-in-the-Loop Workflow ist die Latenz dieses Modells zu hoch.

## 2. gpt-4.1-mini (Azure)
- **Ergebnis:** Begrenzte Hardware-Kenntnisse, Wechsel auf Claude-API angestrebt.
- **Begründung:** Das Modell wurde mit einem handelsüblichen, günstigen Torantriebsmodell (Hornbach) konfrontiert. Es zeigte sich, dass das Wissen über die spezifischen Hardware-Details, wie z.B. Schaltpläne und Schnittstellen (Pins, Relais-Steuerung) des Antriebs, unzureichend war. Nach mehreren interaktiven Diskussionsrunden konnte das Modell nicht die notwendigen, zwingenden Hardware-Fakten liefern. Aufgrund dieser Limitierung bei obskurerer Hardware wurde entschieden, das Harness zusätzlich um eine API-Anbindung an das Claude-Modell (Anthropic) zu erweitern, um dessen Fachwissen im Bereich Hardware/Elektronik zu testen.

## 3. Gemini 3.1 Pro Preview
- **Ergebnis:** Erfolgreich angebunden über Standard-OpenAI-Client. (Evaluation ausstehend/laufend).

## Zukünftige Schritte
- Implementierung der Anthropic (Claude) API-Integration in das `coordinator_harness.py` Skript, um die Hardware-Kenntnisse im Vergleich zu GPT-4.1-mini zu evaluieren.
