"""Librerias de OpenAI"""



import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


# Localiza el archivo .env en la raíz del proyecto
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Recupera la configuración
miModel = os.getenv("OPENAI_MODEL")

if not miModel:
    raise ValueError("No se encontró OPENAI_MODEL en el archivo .env")

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
    model=miModel, 
        messages=[
            {
            "role": "user",
            "content": "Explica que es una API en una oracion."
        }
    ]
)
text = response.choices[0].message.content
print(text)

print(response.choices[0].message.content)

print("\n--Uso de tokens--")
print(f"Tokens de entrada: {response.usage.prompt_tokens}")
print(f"Tokens de salida: {response.usage.completion_tokens}")
print(f"Total Tokens: {response.usage.total_tokens}")

cost_input = (response.usage.prompt_tokens / 1_000_000) * 0.05
# 500 / 1_000_000 = 0.0005
cost_output = (response.usage.completion_tokens / 1_000_000) * 0.40
total_cost = cost_input + cost_output

print(f"\nCosto estimado: ${total_cost:.6f} USD")

print(f"\nID de la respuesta: {response.id}")
print(f"Modelo usado: {response.model}")