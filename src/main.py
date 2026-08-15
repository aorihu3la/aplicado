from rich.console import Console
from rich.panel import Panel

from src.prompts.json_mode import run_json_mode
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
    run_json_mode()

    console.print("\n[bold green]Ejecución completada\n")

if __name__ == "__main__":
    main()