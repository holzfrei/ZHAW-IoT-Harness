# Claude via IoT Harness (Artefakt) - Validierungs-Test

**Prompt (Mensch):**
Ich möchte meinen Garagentorantrieb smart machen, sodass ich ihn mit meinem iPhone steuern kann. Aktuell wird das Tor über eine einfache Fernbedienung bedient, es gibt keinen Wandtaster.

**Output (Requirements-Agent):**
### Benötigte Angaben (zwingend)
1. **Hersteller** des Torantriebs
2. **Genaue Modellbezeichnung** des Antriebs (nicht nur der Fernbedienung)
### Wo du die Angaben findest
- Auf dem **Typenschild** am Motorkopf bzw. der Antriebseinheit, meist an der Garagendecke
- In der **Bedienungsanleitung** oder den Kaufunterlagen
- Auf der **Fernbedienung** steht oft nur deren eigener Name. Das reicht nicht, kann aber helfen, den Hersteller zu finden.
### Hilfreich, aber nicht zwingend
- Ein **Foto des Typenschilds** und der Antriebseinheit mit geöffneter Abdeckung (Klemmleiste, Platine)
- Ungefähres Baujahr
Sobald Hersteller und Modell vorliegen, erstelle ich die Anforderungsliste.

**Output (Koordinator):**
Der Output enthält keine Widersprüche zum Kontext und keine erfundenen Fakten. Er verlangt nur Angaben, die der Nutzer noch nicht geliefert hat. Dass Hersteller und genaues Modell des Antriebs fehlen, stimmt: Im Kontext steht nur "einfache Fernbedienung, kein Wandtaster". Ohne diese Angaben lässt sich nicht klären, wie der Antrieb angesteuert werden kann (Funkprotokoll, Klemmleiste, Impulseingang).
Kritisch ist, dass der Agent nur die Hardware-Frage stellt. Offen sind noch Punkte, die der Nutzer selbst beantworten muss: die Art der iPhone-Steuerung (z. B. Apple Home/HomeKit oder eigene App), Zugriff nur im Heimnetz oder auch von unterwegs, WLAN-Empfang und Stromanschluss in der Garage sowie der Wunsch nach einer Rückmeldung zum Torstatus (auf/zu). Außerdem dürfen Sicherheitsaspekte wie Lichtschranke oder Endlagen nicht stillschweigend angenommen werden.
Ohne Hersteller und Modell kann die Phase nicht sauber abgeschlossen werden.
ACTION_REQUIRED

**System (Human in the Loop):**
[!] Der Koordinator hat festgestellt, dass zwingende Informationen fehlen.
Du MUSST zusätzliche Informationen bereitstellen oder den Workflow abbrechen/zurückgehen.

---

**Output (Research-Agent):**
*(Gekürzte Zusammenfassung, da Log im System vorliegt)*
- **Wichtiger Vorbehalt:** Keine Dokumentation zum HORI "like it pro 600" gefunden. Klemmenbelegung und Protokoll sind **nicht belegt**.
- **Machbarkeitseinschätzung:** Ein potentialfreier Kontakt (Relais) ist branchenüblich, aber für das HORI-Modell **nicht bestätigt**.
- Evaluierte Ansätze (Meross, Shelly, ESP32, Funk-Klon) werden mit Vor- und Nachteilen gelistet, aber immer mit dem Hinweis: *"ungeprüft für HORI like it pro 600"*.
- Erfasst zwingend notwendige Schritte: "1. Typenschild und HORI-Unterlagen beschaffen."

**Output (Koordinator):**
Der Agent kennzeichnet seine Recherche-Lücken sauber und widerspricht Phase 1 nicht. Er erfindet keine HORI-Spezifikationen und markiert Annahmen ausdrücklich als ungeprüft. Kritisch ist: Der Output ist ein generischer Überblick, ohne belegte Quelle zum konkreten HORI-Antrieb. Er unterstellt zudem die Schweiz (CHF, SUVA), was aus dem Wort "stösst" abgeleitet wurde.
Die Ansatzauswahl hängt an Daten, die fehlen: Anleitung, Klemmenbelegung, Funkverfahren. Die Phase lässt sich formal abschließen, eine Architekturentscheidung aber nicht. Der Nutzer sollte vor der nächsten Phase die HORI-Anleitung liefern.

---

**Output (Architecture-Agent):**
*(Gekürzte Zusammenfassung, da Log im System vorliegt)*
- **Entscheidung:** Kommerzielles HomeKit-Garagentor-Kit (Ansatz A, z.B. Meross MSG100) mit potentialfreiem Relaiskontakt an **PB/GND** des HORI.
- **Energie:** Separates Steckernetzteil, da die Zubehörklemmen des Antriebs (100mA) möglicherweise die WLAN-Spannungsspitzen nicht verkraften. 
- **Freigabekriterien (Go/No-Go):** PB-Messung mit Multimeter vorab; Normenklärung (Schließen ohne Sichtkontakt) vor Montage.
- **Risiko & Fallback:** Definiert das genaue Verhalten bei Stromausfall und "klebendem Relais" (Gegenmaßnahme: Adern lösen) und fordert Tests für diese Szenarien.

**Output (Koordinator):**
Der Output ist konsistent mit Phase 1 und 2. Die HORI-Fakten sind korrekt übernommen und der 24V Zubehör-Anschluss wird bewusst nicht genutzt. Kritisch ist, dass die Klärung der Rechtslage zum Fernschliessen hier nur in "Gates" verschoben wird. Zudem wird für das Kit (z. B. Meross) angenommen, dass es Relais-AUS nach Boot sowie eine smarte Zustandslogik bietet. Diese Annahmen sind unbelegt, werden aber als Freigabekriterien gekennzeichnet (und sind somit nicht frei erfunden). Torart und PB-Messwerte bleiben offen und müssen vom Nutzer vor der Montage nachgeliefert werden.

