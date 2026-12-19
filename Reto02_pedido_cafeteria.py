# INFORMACION AL CONSUMIDOR

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

table = Table(title = "Información de precios")
table.add_column("Producto", style="cyan", justify="center")
table.add_column("Precio" , style="cyan", justify="center")

table.add_row("CAFE", "1.5 EUR")
table.add_row("BOCADILLO", "3 EUR")
table.add_row("ZUMO", "2 EUR")
Console().print(table)

# LISTA DE PRODUCTOS
productos = ['cafe', 'bocadillo', 'zumo']
precios = [1.50, 3.00, 2.00]
cantidades =[]

# INTERACCIÓN CON EL USUARIO


nombre = Prompt.ask("Dinos tu nombre por favor")
for i in range(len(productos)):
    print(f"{productos[i]}  {precios[i]}")
    cantidades = IntPrompt.ask("¿Que vas a querer?")

cantidades.append(cantidades)