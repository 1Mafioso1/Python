# import cowsay

# # cowsay.cow("Hello world!")

# print(cowsay.char_names)

# cowsay.beavis("he he he he")

# import art

# art.tprint("Hello!")

from rich.console import Console
from rich.table import Table

console = Console()

table = Table(title="Список студентів")

table.add_column("І&#1084;'я", style='cyan')
table.add_column("Проєкт", style='magenta')

table.add_row('Антон', 'Гра')
table.add_row('Анастасія', 'Чат-бот')

console.print(table)