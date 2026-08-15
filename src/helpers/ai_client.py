"""Helper para crear y ejecutar el cliente"""
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

# Configuracion
MODEL = "gpt-5-nano"

def call_ai(messages: list, temperature: float = 1) -> str:
    """Función que ejecuta el cliente"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature
    )

    return response.choices[0].message.content