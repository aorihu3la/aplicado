from rich.console import Console
from rich.panel import Panel

from src.prompts.function_calling import run_chat_with_tools
#from src.prompts.json_mode import run_json_mode
#from src.prompts.news_extractor import run_news_extractor

#from src.prompts.json_mode import run_json_mode
#from src.prompts.zero_few_shot import run_zero_few_shot

console = Console()

def main():
    console.print(
        Panel.fit(
            "[bold cyan]Tecnicas de prompting\n"
        )
    )

    #run_zero_few_shot()
    #run_propmt_templates()
    #run_json_mode()
    #run_news_extractor()
    # run_chat_with_tools("Que clima hace en Madrid")
    # run_chat_with_tools("Que clima hace en London")
    run_chat_with_tools("Que clima hace en Urubamba")
    #run_chat_with_tools("Que clima hace en Londres")
    run_chat_with_tools("Que clima hace en Cusco")
    #run_chat_with_tools("Cual es la capital de Nepal")


    console.print("\n[bold green]Ejecución completada\n")

if __name__ == "__main__":
    main()