import json
from src.helpers.ai_client import call_ai

def run_json_mode():
    print("Texto libre")
    print("="*50)
    response_text = call_ai([
        {"role": "user",
         "content": "Dame información sobre Python: año de creacion, creador, usos principales"}
    ])

    print(f"Respuesta: \n{response_text}")