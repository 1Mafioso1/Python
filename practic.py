from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
import random

console = Console()
history = []
choices = ["Камінь", "Ножиці", "Папір"]

def get_winner(player, computer):
    if player == computer:
        return "Нічия"
    elif (
        (player == "Камінь" and computer == "Ножиці") or
        (player == "Ножиці" and computer == "Папір") or
        (player == "Папір" and computer == "Камінь")
    ):
        return "Перемога"
    else:
        return "Поразка"

def play_game():
    console.print("\n[bold]Оберіть:[/bold]")
    
    player_choice = Prompt.ask(
        "Камінь / Ножиці / Папір",
        choices=["Камінь", "Ножиці", "Папір"]
    )

    computer_choice = random.choice(choices)

    result = get_winner(player_choice, computer_choice)
    if result == "Перемога":
        color = "green"
    elif result == "Поразка":
        color = "red"
    else:
        color = "yellow"

    console.print(f"\nТи: [cyan]{player_choice}[/cyan]")
    console.print(f"ПК: [magenta]{computer_choice}[/magenta]")
    console.print(f"[bold {color}]Результат: {result}[/bold {color}]\n")
    history.append({
        "player": player_choice,
        "computer": computer_choice,
        "result": result
    })


def show_history():
    if not history:
        console.print("[yellow]Історія порожня[/yellow]")
        return

    table = Table(title="Історія ігор")

    table.add_column("№", justify="center")
    table.add_column("Гравець", style="cyan")
    table.add_column("Комп'ютер", style="magenta")
    table.add_column("Результат", justify="center")

    wins = losses = draws = 0

    for i, game in enumerate(history, start=1):
        result = game["result"]
        if result == "Перемога":
            result_colored = "[green]Перемога[/green]"
            wins += 1
        elif result == "Поразка":
            result_colored = "[red]Поразка[/red]"
            losses += 1
        else:
            result_colored = "[yellow]Нічия[/yellow]"
            draws += 1

        table.add_row(
            str(i),
            game["player"],
            game["computer"],
            result_colored
        )

    console.print(table)

    console.print("\n[bold]Статистика:[/bold]")
    console.print(f"[green]Перемоги:[/green] {wins}")
    console.print(f"[red]Поразки:[/red] {losses}")
    console.print(f"[yellow]Нічиї:[/yellow] {draws}\n")

while True:
    console.print(Panel.fit(
        "[bold cyan]ГОЛОВНЕ МЕНЮ[/bold cyan]\n\n"
        "[1] Почати гру\n"
        "[2] Історія ігор\n"
        "[3] Вихід",
        border_style="blue"
    ))

    choice = Prompt.ask(
        "Ваш вибір",
        choices=["1", "2", "3"]
    )

    if choice == "1":
        play_game()
    elif choice == "2":
        show_history()
    elif choice == "3":
        console.print("[bold red]Вихід з програми[/bold red]")
        break