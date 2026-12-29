# Librerías
from rich.prompt import Prompt, IntPrompt
from rich.console import Console
from rich.table import Table
from rich import print

# Diccionario con 12 jugadores de basket
plantilla_basket = {
    "1": {"Nombre": "Juan", "Posicion": "Base", "Edad": 25, "Altura": 1.85, "Puntos": 0},
    "2": {"Nombre": "Pedro", "Posicion": "Escolta", "Edad": 28, "Altura": 1.90, "Puntos": 0},
    "3": {"Nombre": "Luis", "Posicion": "Alero", "Edad": 27, "Altura": 1.95, "Puntos": 0},
    "4": {"Nombre": "Carlos", "Posicion": "Ala-Pívot", "Edad": 30, "Altura": 2.00, "Puntos": 0},
    "5": {"Nombre": "Miguel", "Posicion": "Pívot", "Edad": 29, "Altura": 2.05, "Puntos": 0},
    "6": {"Nombre": "Javier", "Posicion": "Base Suplente", "Edad": 24, "Altura": 1.80, "Puntos": 0},
    "7": {"Nombre": "Sergio", "Posicion": "Escolta Suplente", "Edad": 26, "Altura": 1.88, "Puntos": 0},
    "8": {"Nombre": "Andrés", "Posicion": "Alero Suplente", "Edad": 27, "Altura": 1.92, "Puntos": 0},
    "9": {"Nombre": "Fernando", "Posicion": "Ala-Pívot Suplente", "Edad": 31, "Altura": 2.02, "Puntos": 0},
    "10": {"Nombre": "Roberto", "Posicion": "Pívot Suplente", "Edad": 28, "Altura": 2.08, "Puntos": 0},
    "11": {"Nombre": "Alberto", "Posicion": "Base de Reserva", "Edad": 23, "Altura": 1.82, "Puntos": 0},
    "12": {"Nombre": "Diego", "Posicion": "Escolta de Reserva", "Edad": 25, "Altura": 1.89, "Puntos": 0},
}


def anyadir_puntos(jugador, puntos):
    if jugador in plantilla_basket:
        plantilla_basket[jugador]["Puntos"] += puntos
        nombre = plantilla_basket[jugador]["Nombre"]
        print(f"[green]Se han añadido {puntos} puntos a {nombre}.[/green]")
    else:
        print(f"[red]El jugador {jugador} no está en la plantilla.[/red]")


def menu_anyadir_puntos():
    jugadores_elegibles = list(plantilla_basket.keys())

    jugador_elegido = Prompt.ask(
        "Elige el número del jugador para añadirle puntos",
        choices=jugadores_elegibles
    )

    nombre = plantilla_basket[jugador_elegido]["Nombre"]
    puntos_anotados = IntPrompt.ask(f"¿Cuántos puntos ha anotado {nombre}?")

    anyadir_puntos(jugador_elegido, puntos_anotados)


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
