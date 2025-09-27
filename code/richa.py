from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich import print as rprint
from rich.prompt import Prompt, IntPrompt

first_name = Prompt.ask("Введіть ім'я")
last_name = Prompt.ask("Введіть прізвище")
group = Prompt.ask("Введіть групу", choices=["Кб-101","Кб-102","Кб-103"])
variant = IntPrompt.ask("Введіть варіант")
user_name = Prompt.ask("Введіть ім'я ")
user_password = Prompt.ask("Введіть пароль", password=True)
print("Пароль", user_password)

first_name = Text(first_name, style="bold magenta")
last_name = Text(last_name, style="italic red")
group = Text(group, style="bold #000087")
variant = Text(f"{variant}", style="underline rgb(175, 135, 0)")
rprint(first_name)
rprint(last_name)
rprint(group)
rprint(variant)
console = Console()

text = Text("Інормація про студента", style="bold bright_red")

table = Table(title=text, header_style="Bold bright_green")
table.add_column("Im'я  ", style="Bold magenta", justify="left", no_wrap=True)
table.add_column("Прізвище  ", style="italic red", justify="left")
table.add_column("Група  ", style="bold #000087", justify="center")
table.add_column("Варіант  ", style="rgb(175,135,0)", justify="center")

table.add_row(first_name, last_name, group, f"{variant}")
console.print(table, justify="center")