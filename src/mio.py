"""Librerias de OpenAI"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError, PermissionDeniedError


# Localiza el archivo .env en la raíz del proyecto
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Recupera la configuración
miModel = os.getenv("OPENAI_MODEL")
maxTokens = int(os.getenv("MAX_TOKENS"))

if not miModel:
    raise ValueError("No se encontró OPENAI_MODEL en el archivo .env")

load_dotenv()

def call_ai (question: str) -> str:
    client = OpenAI()
    try:
        response = client.chat.completions.create(
            model=miModel, 
                messages=[
                    {
                    "role": "user",
                    "content": question
                }
            ],
            max_completion_tokens=maxTokens,
            temperature= 1 #0: Muy consistente, 1: Bastante creativo, 2.0: Muy impredecible
        )
        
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

        return response.choices[0].message.content
    
    except AuthenticationError:
        print("ERROR: La API key no es válida o no está configurada.")
        raise SystemExit(1)

    except PermissionDeniedError:
        print("ERROR: No tienes permisos para utilizar este recurso o modelo.")

    except RateLimitError:
        print("ERROR: Se alcanzó el límite de uso de la API. Intenta nuevamente.")
        raise

    except APIConnectionError as e:
        print("ERROR: No fue posible conectarse con OpenAI.")
        print(f"Detalle: {e.__cause__}")

    except Exception as e:
        print(f"ERROR: No esperado: {type(e).__name__}: {e}")
        raise


if __name__ == "__main__":
    respuesta = call_ai("Define arquitectura")
    print(f"AI: {respuesta}")