# Librerías
import os

from faker import Faker
import pandas as pd
from rich import print
from rich.prompt import IntPrompt, Prompt


COLUMNAS = ["id", "nombre", "apellido", "Correo electronico", "M", "F", "T"]


def generar_alumnos(num_alumnos):
    fake = Faker("es_ES")
    alumnos = []

    for i in range(num_alumnos):
        alumno = {
            "id": i + 1,
            "nombre": fake.first_name(),
            "apellido": fake.last_name(),
            "Correo electronico": fake.email(),
            "M": fake.random_int(1, 10),
            "F": fake.random_int(1, 10),
            "T": fake.random_int(1, 10),
        }
        alumnos.append(alumno)

    return alumnos


def menu(df_alumnos):
    while True:
        print("\n[bold blue]Menú de opciones[/]")
        print("[bold green]1.- Añadir nuevo alumno[/]")
        print("[bold green]2.- Buscar por calificación mínima[/]")
        print("[bold green]3.- Guardar registros[/]")
        print("[bold green]4.- Salir[/]")

        opcion = Prompt.ask("Elige opción", choices=["1", "2", "3", "4"])

        if opcion == "1":
            nombre = Prompt.ask("Introduce el nombre del alumno")
            apellidos = Prompt.ask("Introduce los apellidos del alumno")
            email = Prompt.ask("Introduce el correo del alumno")

            calf_mates = IntPrompt.ask("Introduce la nota de Matemáticas")
            calf_fis_qui = IntPrompt.ask("Introduce la nota de Física y Química")
            calf_tecno = IntPrompt.ask("Introduce la nota de Tecnología")

            nuevo_id = 1 if df_alumnos.empty else int(df_alumnos["id"].max()) + 1

            nuevo_alumno = {
                "id": nuevo_id,
                "nombre": nombre,
                "apellido": apellidos,
                "Correo electronico": email,
                "M": calf_mates,
                "F": calf_fis_qui,
                "T": calf_tecno,
            }

            df_alumnos = pd.concat(
                [df_alumnos, pd.DataFrame([nuevo_alumno])],
                ignore_index=True,
            )

            print("[green]Alumno añadido correctamente.[/]")

        elif opcion == "2":
            asignatura = Prompt.ask(
                "Elige asignatura",
                choices=["M", "F", "T"],
            )

            calificacion_minima = IntPrompt.ask(
                "Introduce la calificación mínima"
            )

            df_filtrado = df_alumnos[
                df_alumnos[asignatura] >= calificacion_minima
            ]

            if df_filtrado.empty:
                print("[yellow]No hay alumnos que cumplan esa condición.[/]")
            else:
                print(df_filtrado)

        elif opcion == "3":
            try:
                carpeta_script = os.path.dirname(os.path.abspath(__file__))
                carpeta_datos = os.path.join(carpeta_script, "datos_csv")
                os.makedirs(carpeta_datos, exist_ok=True)

                ruta = os.path.join(
                    carpeta_datos,
                    "alumnos_universidad.csv",
                )

                df_alumnos.to_csv(
                    ruta,
                    index=False,
                    encoding="utf-8-sig",
                )

                print(f"[green]Archivo guardado correctamente en: {ruta}[/]")

            except Exception as error:
                print(f"[red]Error al guardar el CSV: {error}[/]")

        elif opcion == "4":
            print("[red]Saliendo del programa.[/]")
            break

    return df_alumnos


# Bloque principal
if __name__ == "__main__":
    while True:
        num_alumnos = IntPrompt.ask(
            "Número de alumnos que quieres generar"
        )

        if num_alumnos >= 0:
            break

        print("[red]El número de alumnos debe ser cero o mayor.[/]")

    alumnos = generar_alumnos(num_alumnos)
    df = pd.DataFrame(alumnos, columns=COLUMNAS)
    df = menu(df)