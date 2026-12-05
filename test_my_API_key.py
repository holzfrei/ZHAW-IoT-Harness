import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.getenv("AZURE_AI_1_ENDPOINT")
api_key = os.getenv("AZURE_AI_1_API_KEY")

print(f"Endpoint: {endpoint}")

client = OpenAI(
    api_key=api_key,
    base_url=endpoint
)

try:
    response = client.models.list()
    print("Models:", response)
except Exception as e:
    print(f"Error: {e}")
