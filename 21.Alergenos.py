# A partir de una lista de alergenos
# Decidir si tiene alergenos
from rich import print
from rich.prompt import Prompt

alergenos = ('gluten', 'crustraceos', 'sulfitos', 'huevo','frutos secos')

# Incrementales de la lista

print("[bold magenta] Lista de alergenos")
for alergenos in alergenos:
    print(f"[bold cyan]{alergenos}[/bold cyan]")

# Preguntar al ussuario su plato favorito

plato_favorito = Prompt.ask("[bold cyan] Introduce tu plato favorito[/bold cyan]")
ingredientes = []

#Preguntar al usuario por los ingredintes

while True:
    ingrediente = Prompt.ask(f"[bold green] Introduce los ingredientes de tu {plato_favorito}"
                             ".Introduce , fin,  para finalizar[/bold green].")
    if ingrediente.lower() == 'fin':
        break
    ingredientes.append(ingrediente)

# COMRPOBAR SI TENEMOS ALGUN ALERGENO

alergenos_encontrados = False
for ingrediente in ingredientes:
    if ingrediente.lower() in alergenos:
        print(f"[bold red]¡CUIDADO!{plato_favorito} contiene el alergeno {ingrediente}[/bold red] ")
        alergenos_encontrados = True
    else:
        print(f"[bold green] El {ingrediente} no es alergenos[/bold green]")


