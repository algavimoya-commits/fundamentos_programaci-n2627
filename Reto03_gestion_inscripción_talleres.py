# Librerias
from faker import Faker
import os
import pandas as pd
from rich import print
from rich.prompt import Prompt, IntPrompt

# Definir una primera funcion para generar inscripciones iniciales

def generar_inscrpciones (num_inscripciones):
    # Generamos los alumnos con Fake
    fake = Faker("es_ES")
    inscripciones = []
    for i in range(num_inscripciones):
        inscripcion = {
            'id': i + 1,
            "Nombre": fake.first_name(),
            "Apellido": fake.last_name(),
            "Python": fake.random_int(1, 10),  # Mates
            "Robótica": fake.random_int(1, 10),  # Fisica y Quimica
            "Impresion 3D": fake.random_int(1, 10),  # Tecnologia
        }
        inscripciones.append(inscripcion)
    return inscripciones


# Generamos un menu de usuario
# 1.- Añadir un nuevo alumno
# 2.- Buscar un/os alumno/s por calificacion minima
# 3.- Guardar en CSV
# 4.- Salir del programa
def menu(df_alumnos):
    while True:
        print("[bold blue]Menú de opciones[/]")
        print("[bold green]1.- Listar[/]")
        print("[bold green]2.- Añadir[/]")
        print("[bold green]3.- Filtar[/]")
        print("[bold green]4.- Dar de baja un artículo[/]")
        print("[bold green]5.- Guardar [/]")
        print("[bold green]6.- Recuperar[/]")
        print("[bold green]0.- Salir[/]")

        opcion = int(Prompt.ask("Elige opcion", choices=[str(i) for i in range(0, 6)]))

        # Opciones del usuario

        else:
            print(f"[red] ELECCION INCORRECTA[/]")


# Bloque principal
if __name__ == "__main__":
    # Preguntamos al usuario cuantos alumnos desea generar
    generar_inscripciones = IntPrompt.ask("Dame un numero de inscrpciones a generar")
    alumnos = generar_alumnos(int(generar_inscripciones))
    # Creamos el dataFrame
    df = pd.DataFrame(inscrpciones)
    menu(df)