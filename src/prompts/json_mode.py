import json
from src.helpers.ai_client import call_ai

def run_json_mode():
    print("Texto libre")
    print("="*50)
    # response_text = call_ai([
    #     {"role": "user",
    #      "content": "Dame información sobre Python: año de creacion, creador, usos principales"}
    # ])

    # print(f"Respuesta: \n{response_text}")

    print("\nJSON mode")
    print("*"*50)
    response_json = call_ai([
        {
            "role": "system",
            "content": "Responde siempre en formato json válido",
        },
        {
            "role": "user",
            "content": """Dame informacionsobre python en esta forma exacta:
            {
                "language": "nombre",
                "creation_year": numero,
                "creator": "nombre",
                "principal_uses": ["uso1", "uso2", "uso3"]
            }    
            """
        }
    ],
        1,
        "json_object"
    )
    json_data = json.loads(response_json)
    print(f"\nJson format: {json_data}\n")
    print(f"\nNombre del lenguaje: {json_data['language']}")
    print(f"Año de creación: {json_data['creation_year']}")
    print(f"Creador: {json_data['creator']}")
