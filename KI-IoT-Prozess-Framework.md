---
marp: true
theme: default
class: lead
backgroundColor: #ffffff
color: #333333
size: 16:9
paginate: true
style: |
  h1 { color: #0056b3; font-size: 2.2em; }
  h2 { color: #0056b3; font-size: 1.6em; }
  p, li { font-size: 1.2em; line-height: 1.5; }
  .highlight { color: #e63946; font-weight: bold; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
  .box { background: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 5px solid #0056b3; }
  .box-alert { background: #fff0f0; padding: 20px; border-radius: 10px; border-left: 5px solid #e63946; }
---

# KI-IoT-Prozess-Framework
## Sicherheit vor Halluzination in der Mensch-KI-Zusammenarbeit

**ZHAW CAS HAIC – Mini-Thesis**
*Dein Name*

---

# Das Problem: Der "Erklärmodus"

Wenn Laien generische KI für physische Hardware-Projekte nutzen.

<div class="grid-2">
<div class="box-alert">
<strong>Der unstrukturierte Chat</strong><br>
Liefert sofortige Bastelanleitungen, Produktlinks und Schaltpläne.
</div>
<div>
<br>
<ul>
  <li>Gefährliche Annahmen statt Fakten</li>
  <li>Keine Warnung vor Verletzungsgefahr</li>
  <li>Fehlender <em>Human-in-the-Loop</em></li>
</ul>
</div>
</div>

---

# Die Lösung: Der KI-Koordinator

Ein Python-Harness mit 8 spezialisierten Agenten und einem übergeordneten Koordinator.

<div class="box">
<strong>Der "Hard Stop" Mechanismus</strong><br>
Die KI verweigert die Architekturplanung zwingend, bis der Mensch physische Parameter (Hersteller, Typenschild) am Objekt validiert und nachliefert.
</div>

<br>

* **Anti-Halluzination:** Struktur zwingt zu Fakten
* **Traceability:** Physische Gefahren werden in Testprotokolle übersetzt

---

# 1. Technologie-Evaluierung

Der "Hard Stop" funktioniert modellübergreifend, aber Fachwissen variiert massiv.

<br>

* **Phi-4-reasoning:**
  Abbruch in Phase 1 (Latenz und Performance ungenügend)
* **GPT-4o-mini:**
  Scheiterte am "Hornbach Garagentor" (Tiefgreifende Elektrotechnik-Fakten zu Nischenprodukten fehlten)
* **Fazit der Evaluierung:** Für sichere Hardware-Planung braucht es grosskalibrige LLMs (Claude, Gemini Pro).

---

# 2. Artefakt-Validierung: Der Garagentor Use-Case

Gleicher vager Prompt, zwei verschiedene Systeme an dem Use Case: "Garagentor smart machen".

<div class="grid-2">
<div class="box-alert">
<strong>Baseline: Claude Web-UI</strong><br>
Empfiehlt sofort Basteleien (ESP32) <em>ohne</em> nach dem genauen Tor-Modell zu fragen. <span class="highlight">Gefährlich.</span>
</div>
<div class="box">
<strong>Artefakt: Claude im API-Harness</strong><br>
Blockiert (Hard-Stop). Erzwingt Hersteller-Fakten.<br><br>Erkennt 100mA-Limit des Ports.<br>Schreibt FaceID-Sperre in den Testplan. <span class="highlight">Sicher.</span>
</div>
</div>

---

# Fazit

> *"Struktur schlägt rohe Intelligenz."*

<br>

* IoT-Probleme lassen sich durch KI sicher lösen, wenn Konversation durch strukturiertes **Agenten-Prompting** ersetzt wird.
* Die Zwangskopplung von Security-Rollen erzwingt **physische Achtsamkeit** beim Menschen.
* Die Qualität der Lösung hängt final vom Hardware-Fachwissen des **gewählten LLMs** ab.
