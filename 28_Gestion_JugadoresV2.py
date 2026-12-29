# Librerías
from rich.prompt import Prompt, IntPrompt
from rich.console import Console
from rich.table import Table
from rich import print

# Diccionario con 12 jugadores de basket
plantilla_basket = [
    {"Nombre": "Juan","Dorsal":25, "Posicion": "Base", "Edad": 25, "Altura": 1.85, "Puntos": 0},
    {"Nombre": "Pedro","Dorsal":10, "Posicion": "Escolta", "Edad": 28, "Altura": 1.90, "Puntos": 0},
    {"Nombre": "Luis", "Posicion": "Alero", "Edad": 27, "Altura": 1.95, "Puntos": 0},
    {"Nombre": "Carlos","Dorsal":10, "Posicion": "Ala-Pívot", "Edad": 30, "Altura": 2.00, "Puntos": 0},
    {"Nombre": "Miguel","Dorsal":10, "Posicion": "Pívot", "Edad": 29, "Altura": 2.05, "Puntos": 0},
    {"Nombre": "Javier","Dorsal":10, "Posicion": "Base Suplente", "Edad": 24, "Altura": 1.80, "Puntos": 0},
    {"Nombre": "Sergio","Dorsal":10, "Posicion": "Escolta Suplente", "Edad": 26, "Altura": 1.88, "Puntos": 0},
    {"Nombre": "Andrés","Dorsal":10, "Posicion": "Alero Suplente", "Edad": 27, "Altura": 1.92, "Puntos": 0},
    {"Nombre": "Fernando","Dorsal":10, "Posicion": "Ala-Pívot Suplente", "Edad": 31, "Altura": 2.02, "Puntos": 0},
    {"Nombre": "Roberto","Dorsal":10, "Posicion": "Pívot Suplente", "Edad": 28, "Altura": 2.08, "Puntos": 0},
    {"Nombre": "Alberto","Dorsal":10, "Posicion": "Base de Reserva", "Edad": 23, "Altura": 1.82, "Puntos": 0},
    {"Nombre": "Diego","Dorsal":10, "Posicion": "Escolta de Reserva", "Edad": 25, "Altura": 1.89, "Puntos": 0},
]


def anyadir_puntos(jugador, puntos):
    if jugador in range(0,len(plantilla_basket)):
        plantilla_basket[jugador]["Puntos"] += puntos
        nombre = plantilla_basket[jugador]["Nombre"]
        print(f"[green]Se han añadido {puntos} puntos a {nombre}.[/green]")
    else:
        print(f"[red]El jugador {jugador} no está en la plantilla.[/red]")


def menu_anyadir_puntos():
    jugadores_elegibles = [str (i) for i in range(0,len(plantilla_basket))]
    jugador_elegido = Prompt.ask("Elige el número del jugador para añadirle puntos",choices=jugadores_elegibles)
    nombre = plantilla_basket[jugador_elegido]["Nombre"]
    puntos_anotados = IntPrompt.ask(f"¿Cuántos puntos ha anotado {jugador_elegido}?")
    anyadir_puntos(int(jugador_elegido), int(puntos_anotados))


def mostrar_plantilla():
    tabla_jugadores = Table(title="Plantilla")
    tabla_jugadores.add_column("Número")
    tabla_jugadores.add_column("Nombre")
    tabla_jugadores.add_column("Posición")
    tabla_jugadores.add_column("Puntos", justify="right")

    for numero, jugador in plantilla_basket.items():
        tabla_jugadores.add_row(
            numero,
            jugador["Nombre"],
            jugador["Posicion"],
            str(jugador["Puntos"])
        )

    Console().print(tabla_jugadores)


# Programa principal
mostrar_plantilla()

while True:
    menu_anyadir_puntos()
    mostrar_plantilla()

    salir = Prompt.ask("¿Salir del programa?", choices=["si", "no"])
    if salir == "si":
        break
