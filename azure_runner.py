import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# KONFIGURATION: Hier deine Azure-Daten eintragen
# ==========================================
AZURE_ENDPOINT = os.getenv("AZURE_AI_4_ENDPOINT", "https://<DEIN-RESOURCE-NAME>.openai.azure.com/")
AZURE_API_KEY = os.getenv("AZURE_AI_4_API_KEY", "<DEIN-API-KEY>")
DEPLOYMENT_NAME = "gpt-4o-mini" # Der Name deines Deployments in Azure
API_VERSION = "2024-06-01" # Aktuelle Azure API Version

# ==========================================
# AGENTEN DEFINITION
# ==========================================
AGENTS = {
    "1": {"name": "Requirements-Agent", "file": "agent_framework/01_Requirements_Agent.md"},
    "2": {"name": "Research-Agent", "file": "agent_framework/02_Research_Agent.md"},
    "3": {"name": "Architecture-Agent", "file": "agent_framework/03_Architecture_Agent.md"},
    "4": {"name": "Security-Agent", "file": "agent_framework/04_Security_Agent.md"},
    "5": {"name": "Implementation-Agent", "file": "agent_framework/05_Implementation_Agent.md"},
    "6": {"name": "Test-Agent", "file": "agent_framework/06_Test_Agent.md"},
    "7": {"name": "Review-Agent", "file": "agent_framework/07_Review_Agent.md"},
    "8": {"name": "Documentation-Agent", "file": "agent_framework/08_Documentation_Agent.md"},
}

def load_system_prompt(filepath):
    """Lädt den Meta-Prompt des jeweiligen Agenten aus der Datei."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Fehler: Datei {filepath} nicht gefunden.")
        return None

def main():
    print("=== KI-IoT-Prozess-Framework (Azure API Runner) ===")
    
    # 1. Agent auswählen
    print("\nWelchen Agenten möchtest du starten?")
    for key, agent in AGENTS.items():
        print(f"[{key}] {agent['name']}")
    
    choice = input("Auswahl (1-8): ")
    if choice not in AGENTS:
        print("Ungültige Auswahl.")
        return

    agent = AGENTS[choice]
    system_prompt = load_system_prompt(agent["file"])
    if not system_prompt:
        return

    print(f"\n--- {agent['name']} gestartet ---")
    
    # 2. User Input abfragen
    print("Gib deinen Input / das bisherige Wissen ein (Tippe 'ENDE' in eine leere Zeile zum Abschliessen):")
    user_input_lines = []
    while True:
        line = input()
        if line.strip().upper() == 'ENDE':
            break
        user_input_lines.append(line)
    user_prompt = "\n".join(user_input_lines)

    # 3. Azure OpenAI Client initialisieren
    print("\nSende Anfrage an Azure OpenAI...")
    try:
        endpoint = AZURE_ENDPOINT.rstrip("/")
        base_url = f"{endpoint}/openai/deployments/{DEPLOYMENT_NAME}"
        
        client = OpenAI(
            base_url=base_url,
            api_key=AZURE_API_KEY,
            default_query={"api-version": API_VERSION}
        )

        # 4. Dynamischer API-Aufruf (Variante 2)
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2 # Niedrige Temperatur für weniger Halluzination
        )

        result = response.choices[0].message.content

        # 5. Ergebnis ausgeben und speichern
        print("\n=== ERGEBNIS VOM AGENTEN ===\n")
        print(result)
        
        save_path = f"documentation/logs/AzureRun_{agent['name']}.md"
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"\n[Das Ergebnis wurde unter {save_path} gespeichert]")

    except Exception as e:
        print(f"\nEin Fehler ist bei der Azure-Kommunikation aufgetreten:\n{e}")
        print("Hast du den Endpoint und API-Key im Skript (oder als Umgebungsvariable) konfiguriert?")

if __name__ == "__main__":
    main()
