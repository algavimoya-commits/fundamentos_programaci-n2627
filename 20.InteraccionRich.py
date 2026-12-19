# Ficha de un jugador de baloncesto
# Pedimos nombre, edad, altura y posición
# Usaremos rich

from rich.console import Console
from rich.prompt import Prompt, IntPrompt, FloatPrompt
from rich.table import Table

# Generamos una instancia Console

console = Console()

# Pedir al ususario que introduzca los datos del jugador

nombre = Prompt.ask("Introduce el nombre del jugador")
edad = IntPrompt.ask("Introduce la edad del jugador (en años)" ,default=18)
altura = FloatPrompt.ask("Introduce tu altura en m" ,default=1.75)
posicion = Prompt.ask("Introduce la posicion del jugador", choices=['Base', 'Escolta' ,
                                                                    'Alero' , 'Ala-Pivot' , 'Pivot'])

table = Table(title="Ficha de jugador")
table.add_column("Ficha", justify="center", style="cyan",)
table.add_column("Jugador", justify="center", style="magenta",)

table.add_row("Nombre", nombre )
table.add_row("Nombre", str(edad))
table.add_row("Altura", str(altura))
table.add_row("Posición", posicion)

Console().print(table)