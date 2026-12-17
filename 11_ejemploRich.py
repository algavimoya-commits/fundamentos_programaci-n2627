#Importar las funcion de print desde la libreria rich

from rich import print

print("[bold magenta]""Buenos días" "[/bold magenta]")

# Tablas sin morir en el intento

from rich.console import Console
from rich.table import Table

tabla = Table(title="Lista de la compra")
tabla.add_column("Product", style="cyan")
tabla.add_column("Cantidad", justify="right")
tabla.add_row("Huevos", "6")
tabla.add_row("Patatas", "5")
Console().print(tabla)