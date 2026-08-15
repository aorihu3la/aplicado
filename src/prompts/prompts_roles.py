"""
Proyecto: roles
"""
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Configuracion
MODEL = "gpt-5-nano"

client = OpenAI()

def show_roles():
    """Muestra comportamiento de cada rol"""
    # Rol user
    print("="*50)
    print("Rol: user. (Sin rol system)")
    print("="*50)

    response_1 = client.chat.completions.create(
        model= MODEL,
        messages=[
            {"role": "user", "content": "Cuanto es 2 + 2^2"}
        ]
    )
    print(f"respuesta: {response_1.choices[0].message.content}\n")

    # Rol system
    print(":"*50)
    print("Rol: System")
    print(":"*50)

    response_2 = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content":"Eres un matematico gruñon pero muy sabio. Eres burlon, cuando te hacen preguntas simples"
            },
            {
                "role": "user",
                "content":"Cuanto es 2 + 2^2"
            }
        ]
    )
    print(f"respuesta2: {response_2.choices[0].message.content}")

if __name__ == "__main__":
    show_roles()

