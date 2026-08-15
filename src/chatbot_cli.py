"""
Proyecto: CLI Chatbot
"""
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Configuracion
MODEL = "gpt-5-nano"

SYSTEM_PROMPT = """Eres un asistente técnico experto en Python e IA.
Eres directo, usas ejemplos de código cuando es relevante,
y respondes en el mismo idioma que el usuario.
Si no sabes algo, lo dices honestamente."""

# Costos de la API en USD
INPUT_COST = 0.05
OUTPUT_COST = 0.40

class ChatBot:
    def __init__(self, system_prompt: str = SYSTEM_PROMPT):
        self.client = OpenAI()
        self.model = MODEL
        self.history: list[dict] = [
            {"role": "system", "content": "system_prompt"}
        ]
        self.total_tokens = 0
        self.total_cost = 0.0

    def chat(self, user_message: str) -> str:
        self.history.append({
            "role": "user",
            "content": user_message
        })

        response = self.client.chat.completions.create(
            model = self.model,
            messages = self.history,
            max_completion_tokens=2000,
            temperature= 1
        )

        respuesta = response.choices[0].message.content
        self.history.append({
            "role": "assistant",
            "content": respuesta
        })
        self._update_cost(response.usage)

        return respuesta

    def _update_cost(self, usage) -> None:
        input_cost = (usage.prompt_tokens / 1_000_000) * INPUT_COST
        output_cost = (usage.completion_tokens / 1_000_000) * OUTPUT_COST

        self.total_tokens += usage.total_tokens
        self.total_cost += input_cost + output_cost

    def _show_stats(self) -> None:
        print(f"\n{'-'*40}")
        print("Sesion terminada")
        print(f" Tokens usados: {self.total_tokens}")
        print(f" Costo total: ${self.total_cost:.4f} US$")
        print(f" Turnos: {len(self.history) // 2}")
        print(f"\n{'-'*40}")



def main():
    """Función principal"""
    print("╔══════════════════════════════════════╗")
    print("║      Python IA Aplicada - Chatbot    ║")
    print("║  Escribe 'quit' o Ctrl+C para salir  ║")
    print("╚══════════════════════════════════════╝\n")

    bot = ChatBot()

    try:
        while True:
            try:
                user_input = input("Tu: ").strip()              
            except EOFError:
                break
            if not user_input:
                continue
            if user_input.lower() in ("quit", "exit", "salir", "bye"):
                break
            if user_input.lower() == "/stats":
                bot._show_stats()
                continue
            if user_input.lower() == "/reset":
                bot.history = [bot.history[0]]
                print("historial borrado. New conversacion \n")
                continue
            print("\nAI: ", end="", flush=True)

            try:
                rpta = bot.chat(user_input)
                print(rpta)
                print(f"\nTokens acumulados: {bot.total_tokens} | Costo: ${bot.total_cost:-4f}US$\n")

            except Exception as e:
                #print(f"Error: {e}\n")
                print(f"Error inesperado: {type(e).__name__}: {e}")
                raise
              
    except KeyboardInterrupt:
        print("\n")
    finally:
        bot._show_stats()
        print("\nHasta pronto!")


if __name__ == "__main__":
    main()