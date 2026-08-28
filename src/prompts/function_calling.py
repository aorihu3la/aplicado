import json
from src.helpers.ai_client import call_ai_tools
from src.services.clima_service import WeatherService
# from src.services.weather_service import WeatherService

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Obtiene el clima actual de una ciudad. Usar cuando el usuario pregunta por el tiempo o clima",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "El nombre de la ciudad, ej: 'Madrid' o 'Mexico City'"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Unidad de temperatura"
                    }
                },
                "required": ["city"]  # Campos obligatorios
            }
        }
    }
]


def get_weather(city: str, unit: str = "celsius") -> dict: # devuelve un json
    """Obtener clima"""

    # simulated_data = {
    #     "madrid": {"temperature": 18, "wind_speed": 10.2},
    #     "mexico city": {"temperature": 22, "wind_speed": 1.0},
    #     "london": {"temperature": 12, "wind_speed": 2.0},
    # }

    # city_lower = city.lower()
    # weather_data = simulated_data.get(city_lower, {"temperature": 36, "wind_speed": 12.3})

    clima_servicio = WeatherService()
    clima = clima_servicio.get_current_weather_by_city(city)
    print(clima["temperature"])


    temp = clima["temperature"]    
    if unit == "fahrenheit":
        temp = (temp * 9/5) +32

    return {
        "city": city,
        "temperature": f"{temp}°{'C' if unit == 'celsius' else 'F'}",
        "wind_speed": f"{clima.get('windspeed', 0)} Km/h"
    }

def execute_tool(name: str, arguments: dict) -> str:
    available_functions = {
        "get_weather": get_weather
    }

    if name not in available_functions:
        return json.dumps({"error": f"Function '{name}' no encontrada"})

    result = available_functions[name](**arguments) # ejecución de la funcion con sus parametros

    return json.dumps(result, ensure_ascii=False)

def run_chat_with_tools(user_message: str) -> str:
    messages = [
        {"role": "system", "content":"Eres un asistente util con acceso a herramientas"},
        {"role": "user", "content":user_message}
    ]
    print(f"\nUsuario: {user_message}")
    message_ia = call_ai_tools(messages, 1, "text", TOOLS, "auto")

    if message_ia.tool_calls:
        print(f"IA decide usar herramientas") 
        messages.append(message_ia)

        for tool_call in message_ia.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            result =  execute_tool(function_name, arguments)
            print(f"\nResultado: {result}")
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

        final_response = call_ai_tools(messages, 1, "text", TOOLS)
    else:
        final_response = message_ia

    print("-"*50)
    print(f"IA: {final_response.content}")
    return final_response.content

