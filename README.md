# KI-IoT-Prozess-Framework (Coordinator Harness)

Dieses Repository enthält den Quellcode, die Agenten-Prompts (das Artefakt) und die Dokumentation für die CAS HAIC Mini-Thesis an der ZHAW. 

## 🎯 Über das Projekt
Handwerksbetriebe (z. B. Tor- und Gartenbauer) und Hausbesitzer stehen zunehmend vor der Herausforderung, bestehende physische Anlagen (wie Garagentore) in Smart-Home-Ökosysteme zu integrieren. Die unstrukturierte Nutzung von KI (z. B. ChatGPT) zur Lösungsfindung führt oft zu gefährlichen Ergebnissen: Die KI halluziniert Hardware-Fakten, übersieht physische Sicherheitsrisiken und liefert unsichere Architekturen.

Dieses Projekt adressiert das Problem durch ein **"KI-IoT-Prozess-Framework"**. Es besteht aus einer Sequenz von acht spezialisierten KI-Rollen, orchestriert von einem übergeordneten KI-Koordinator in einem Python-Harness (`coordinator_harness.py`). 

Der Kerngedanke: Ein systemischer **"Hard Stop"** zwingt den Nutzer (*Human-in-the-Loop*), physische Gegebenheiten (wie Typenschilder) verbindlich zu prüfen. Das System blockiert die Architekturentscheidung, bis alle zwingenden Hersteller-Fakten vorliegen.

## ⚙️ Technische Architektur
- **8 Agenten-Rollen:** Abgebildet als strikte Meta-Prompts (im Ordner `/agent_framework`).
- **Coordinator Harness:** Ein interaktives Python-CLI-Skript (`coordinator_harness.py`), das LLM-agnostisch arbeitet (unterstützt Azure OpenAI, OpenAI, Google Gemini, Anthropic Claude via OpenAI-Kompatibilität). Es injiziert die Prompts dynamisch und führt den Nutzer Schritt für Schritt durch die Phasen.
- **Security-by-Design:** Der Koordinator überwacht die Agenten auf Halluzinationen und errichtet "Go/No-Go-Gates".

## 🚀 Nutzung des Harness

### Voraussetzungen
1. Python 3.10+
2. Benötigte Pakete installieren:
   ```bash
   pip install openai python-dotenv
   ```
3. Kopiere die Datei `.env EXAMPLE` zu `.env` und trage deine API-Schlüssel ein.

### Start
Starte den interaktiven Assistenten im Terminal:
```bash
python coordinator_harness.py
```
Das System wird dich nach einem initialen Problem fragen (z. B. *"Ich will mein Tor per iOS steuern"*) und dich dann sicher durch den 8-Phasen-Prozess führen.

## 📂 Struktur des Repositories
* `/agent_framework/` - Die 8 System-Prompts (das Artefakt) für die spezialisierten KI-Rollen.
* `/documentation/abgabe/` - Die Abgabedokumente der Thesis (`Disposition.pdf` & `Schlussbericht.pdf`).
* `/documentation/logs/` - Prüfbelege, A/B-Tests und Ausgaben der KI-Modelle aus den Validierungsläufen (Google Gemini, GPT-4o-mini, Anthropic Claude).
* `coordinator_harness.py` - Das ausführbare Orchestrierungs-Skript.

## 🧪 Evaluation & Ergebnisse
Das Framework wurde anhand des Use-Cases "Garagentorantrieb HORI like it pro 600" validiert. Ein A/B-Test mit *Claude 3.5 Sonnet* bewies:
- In einer unstrukturierten Web-UI empfiehlt das Modell sofort Basteleien, ohne nach der Hardware zu fragen.
- Im Harness (Artefakt) blockiert das System sofort und erzwingt das Ablesen des Typenschilds. Erst nach Freigabe der Fakten liefert das System eine ausfallsichere, professionelle Architektur inklusive Rechts- und Normenprüfung.
