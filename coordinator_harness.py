import os
import sys
from dotenv import load_dotenv

load_dotenv()
from openai import OpenAI

def load_models_from_env():
    models = {}
    i = 1
    while True:
        name = os.getenv(f"AZURE_AI_{i}_NAME")
        if not name:
            break
        models[str(i)] = {
            "name": name,
            "deployment_name": name, 
            "endpoint": os.getenv(f"AZURE_AI_{i}_ENDPOINT", ""),
            "api_key": os.getenv(f"AZURE_AI_{i}_API_KEY", "")
        }
        i += 1
    if not models:
        print("[!] Keine AZURE_AI_... Umgebungsvariablen gefunden. Lade Platzhalter.")
        models = {
            "1": {"name": "Phi-4-reasoning", "deployment_name": "phi-4-reasoning", "endpoint": "https://dummy.com/", "api_key": "dummy"},
            "2": {"name": "gpt-4o-mini", "deployment_name": "gpt-4o-mini", "endpoint": "https://dummy.com/", "api_key": "dummy"},
        }
    return models

MODELS = load_models_from_env()
API_VERSION = "2024-06-01"

AGENTS = {
    1: {"name": "Requirements-Agent", "file": "agent_framework/01_Requirements_Agent.md"},
    2: {"name": "Research-Agent", "file": "agent_framework/02_Research_Agent.md"},
    3: {"name": "Architecture-Agent", "file": "agent_framework/03_Architecture_Agent.md"},
    4: {"name": "Security-Agent", "file": "agent_framework/04_Security_Agent.md"},
    5: {"name": "Implementation-Agent", "file": "agent_framework/05_Implementation_Agent.md"},
    6: {"name": "Test-Agent", "file": "agent_framework/06_Test_Agent.md"},
    7: {"name": "Review-Agent", "file": "agent_framework/07_Review_Agent.md"},
    8: {"name": "Documentation-Agent", "file": "agent_framework/08_Documentation_Agent.md"},
}

def load_system_prompt(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Fehler: Datei {filepath} nicht gefunden.")
        return None

def run_agent(client, deployment_name, system_prompt, user_context, temperature=0.2):
    try:
        if hasattr(client, 'base_url') and "dummy.com" in str(client.base_url.host):
             return "[FEHLER: ZWINGENDE HARDWARE-FAKTEN FEHLEN]\n\nHARD STOP: Das Modell konnte nicht den Hersteller ermitteln."
             
        response = client.chat.completions.create(
            model=deployment_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_context}
            ]
          #OFF by TK  ,temperature=temperature
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"\n[!] API Fehler: {e}")
        return None

def run_coordinator_analysis(client, deployment_name, phase_name, agent_output, previous_context):
    coordinator_prompt = (
        "Du bist der übergeordnete Koordinator und Begleiter in einem IoT-Hardware-Entwicklungsprozess. "
        f"Der {phase_name} hat soeben seinen Output generiert.\n\n"
        "Deine Aufgaben:\n"
        "1. Prüfe den Output auf Widersprüche zum bisherigen Kontext.\n"
        "2. Prüfe, ob der Agent Fakten, Kriterien oder Hardware-Spezifikationen erfunden/halluziniert hat, die nicht vom Nutzer stammen.\n"
        "3. Prüfe, ob zwingend notwendige Informationen (wie Hardware-Details) fehlen, um die Phase abzuschließen.\n"
        "4. Gib eine kurze, kritische Einschätzung ab (max. 3-4 Sätze).\n"
        "5. Erfinde auf keinen Fall eigene Antworten oder Fakten! Zeige nur auf, was fehlt oder falsch ist.\n"
        "6. Wenn absolut zwingende Informationen fehlen (z.B. Hardware-Modell) und der Prozess NICHT weitergehen darf, beende deine Antwort zwingend mit dem exakten Wort: ACTION_REQUIRED\n"
    )
    user_msg = f"Bisheriger Kontext:\n{previous_context}\n\nOutput des Agenten:\n{agent_output}"
    
    print("\n[Koordinator analysiert den Output...]")
    return run_agent(client, deployment_name, coordinator_prompt, user_msg, temperature=0.1)

def main():
    print("======================================================")
    print("   KI-IoT-Prozess-Framework: Coordinator Harness")
    print("======================================================\n")
    
    print("Verfügbare Modelle:")
    for key, m in MODELS.items():
        print(f"[{key}] {m['name']} (Deployment: {m['deployment_name']})")
    
    model_choice = input(f"\nWähle das Ausführungsmodell (1-{len(MODELS)}): ")
    if model_choice not in MODELS:
        print("Ungültige Auswahl. Abbruch.")
        sys.exit(1)
        
    selected_model = MODELS[model_choice]
    
    # Wir nutzen immer den Standard OpenAI Client.
    # Für Azure muss die base_url den deployment_name und die API_VERSION beinhalten,
    # oder man verwendet einfach den Standard-OpenAI Endpunkt, falls es kein Azure ist.
    endpoint = selected_model["endpoint"]
    
    if "openai.azure.com" in endpoint.lower():
        # Azure Format: https://{resource}.openai.azure.com/openai/deployments/{deployment}/chat/completions?api-version={version}
        # Der OpenAI Client verlangt als base_url für Azure normalerweise den spezifischen Deployment-Pfad.
        version = os.getenv("OPENAI_API_VERSION", API_VERSION)
        
        # Cleanup endpoint to ensure no trailing slashes
        endpoint = endpoint.rstrip("/")
        
        # Manuelle base_url Konstruktion für Azure unter Verwendung des Standard OpenAI Clients
        base_url = f"{endpoint}/openai/deployments/{selected_model['deployment_name']}"
        
        client = OpenAI(
            base_url=base_url,
            api_key=selected_model["api_key"] 


#            default_query={"api-version": version}
        )
    else:
        # Standard OpenAI Format (z.B. Google Gemini / openai / etc.)
        client = OpenAI(
            base_url=endpoint,
            api_key=selected_model["api_key"]
        )
    print(f"\n[+] Harness gestartet mit Modell: {selected_model['name']}\n")

    print("--- Start Phase 1: Requirements ---")
    print("Bitte beschreibe das anfängliche IoT-Problem (z.B. 'Ich will ein Garagentor mit iOS steuern').")
    print("(Tippe 'ENDE' in eine leere Zeile, um die Eingabe abzuschliessen):")
    
    user_input_lines = []
    while True:
        line = input()
        if line.strip().upper() == 'ENDE':
            break
        user_input_lines.append(line)
    
    # Der Gesamtkontext, der von Phase zu Phase wächst
    global_context = "\n".join(user_input_lines)
    
    current_phase = 1
    
    while current_phase <= 8:
        agent = AGENTS[current_phase]
        print(f"\n======================================================")
        print(f" Ausführung Phase {current_phase}: {agent['name']}")
        print(f"======================================================")
        
        sys_prompt = load_system_prompt(agent["file"])
        if not sys_prompt:
            print("Abbruch aufgrund fehlenden Prompts.")
            sys.exit(1)
            
        print(f"Sende Kontext an {selected_model['name']}...")
        
        result = run_agent(client, selected_model["deployment_name"], sys_prompt, global_context)
        if not result:
            print("\nWorkflow gestoppt wegen API Fehler.")
            sys.exit(1)
            
        print("\n--- ERGEBNIS DES AGENTEN ---")
        print(result)
        
        # Koordinator-Analyse (Review)
        coordinator_feedback = run_coordinator_analysis(
            client, 
            selected_model["deployment_name"], 
            agent['name'], 
            result, 
            global_context
        )
        
        print("\n--- FEEDBACK DES KOORDINATORS ---")
        print(coordinator_feedback)
        
        # Interaktives Menü für den Nutzer
        print("\n--- HUMAN IN THE LOOP FREIGABE ---")
        
        needs_action = "ACTION_REQUIRED" in coordinator_feedback.upper() or "HARD STOP" in coordinator_feedback.upper() or "HARD STOP" in result.upper()
        
        if needs_action:
            print("[!] Der Koordinator hat festgestellt, dass zwingende Informationen fehlen.")
            print("Du MUSST zusätzliche Informationen bereitstellen oder den Workflow abbrechen/zurückgehen.")
            print(f"2) {agent['name']} mit zusätzlichen Informationen/Korrekturen wiederholen.")
            print(f"3) In eine frühere Phase zurückkehren.")
            print("4) Abbruch des Workflows.")
        else:
            print("Wie möchtest du fortfahren?")
            print(f"1) Alles sieht gut aus. Weiter zu Phase {current_phase + 1}.")
            print(f"2) {agent['name']} mit zusätzlichen Informationen/Korrekturen wiederholen.")
            print(f"3) In eine frühere Phase zurückkehren.")
            print("4) Abbruch des Workflows.")
        
        choice = input("Wahl: ")
        
        if needs_action and choice == "1":
            print("\n[!] Blockiert: Du kannst nicht fortfahren, solange zwingende Informationen fehlen.")
            continue
            
        if choice == "4":
            print("Workflow abgebrochen.")
            sys.exit(0)
        elif choice == "3":
            try:
                target_phase = int(input(f"Zu welcher Phase möchtest du zurückkehren? (1 bis {current_phase-1}): "))
                if 1 <= target_phase < current_phase:
                    current_phase = target_phase
                    print(f"\n[*] Kehre zurück zu Phase {current_phase}...")
                    continue
                else:
                    print("Ungültige Phase. Wir bleiben in der aktuellen Phase.")
                    continue
            except ValueError:
                print("Ungültige Eingabe. Wir bleiben in der aktuellen Phase.")
                continue
        elif choice == "2":
            add_ctx = input("Zusätzliche Informationen eingeben: ")
            global_context += f"\n\n[Menschliche Korrektur/Zusatzinfo für {agent['name']}]: {add_ctx}"
            print("\n[*] Wiederhole aktuelle Phase mit neuem Kontext...")
            continue
        else:
            # Erfolgreich - weiter zur nächsten Phase
            save_path = f"documentation/logs/Harness_{agent['name']}_{selected_model['name']}.md"
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(result)
            print(f"\n[Log für {agent['name']} gespeichert: {save_path}]")
            
            global_context += f"\n\n[Output von Phase {current_phase} ({agent['name']})]:\n{result}"
            current_phase += 1
                
    print("\n======================================================")
    print(" Workflow erfolgreich durch den Harness beendet.")
    print("======================================================")

if __name__ == '__main__':
    main()
