# Librerias
from faker import Faker
import os
import pandas as pd
from rich import print
from rich.prompt import Prompt, IntPrompt, Confirm
from rich.table import Table




#GUARDAR DATOS
RUTA_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)),"datos_csv","talleres.csv",)

# Definir una primera funcion para generar inscripciones iniciales

def generar_inscripciones(num_inscripciones):
    # Generamos los alumnos con Fake
    fake = Faker("es_ES")
    inscripciones = []
    for i in range(num_inscripciones):
        inscripcion = {
            'id': i + 1,
            "nombre": fake.name(),
            "email": fake.email(),
            "taller": fake.random_element(["Python", "Robótica", "Impresión 3D"])
        }
        inscripciones.append(inscripcion)
    return inscripciones


# Generamos la función para mostrar las inscrpciones
# Muestra las inscripciones y el número de registros

def mostrar_inscripciones(datos):
    if datos.empty:
        print("[yellow]No hay inscripciones (0 registros).[/]")
        return

    tabla = Table(title="Inscripciones a talleres")
    tabla.add_column("ID", justify="right")
    tabla.add_column("Nombre y apellidos")
    tabla.add_column("Email")
    tabla.add_column("Taller")

    for _, inscripcion in datos.iterrows():
        tabla.add_row(
            str(inscripcion["id"]),
            inscripcion["nombre"],
            inscripcion["email"],
            inscripcion["taller"],
        )

    print(tabla)
    print(f"Total de inscripciones: {len(datos)}")


# Validamos inscpripciones

def anadir_inscripcion(datos):
    nombre = Prompt.ask("Introduce nombre y apellidos").strip()
    while nombre == "":
        print("[red] El nombre no puede estar vacío.[/]")
        nombre = Prompt.ask("Introduce nombre y apellidos").strip()

    email = Prompt.ask("Introduce email").strip()
    while email == "":
        print("[red] El correo no puede estar vacío.[/]")
        email = Prompt.ask("Introduce tu correo electrónico").strip()

    taller = Prompt.ask("Que taller quieres realizar", choices=['Python', 'Robótica', 'Impresión 3D']).strip()

    if datos.empty:
        nuevo_id = 1
    else:
        nuevo_id = int(datos["id"].max()) + 1
    nueva_inscripcion = [
        {"id": nuevo_id,
         "nombre": nombre,
         "email": email,
         "taller": taller, }]
    datos = pd.concat([datos, pd.DataFrame(nueva_inscripcion)], ignore_index=True, )
    print("[green]Inscripción añadida correctamente. [/]")
    return datos


def filtrar_taller(datos, taller):
    filtrados = datos[datos["taller"] == taller]
    return filtrados


def eliminar_inscripcion(datos, identificador):
    if identificador in datos["id"].values:
        datos = datos[datos["id"] != identificador]
        print("[green]Inscripción eliminada correctamente.[/]")
    else:
        print("[yellow]No existe una inscripción con este ID [/]")

    return datos


#3. # Guarda las inscripciones en el archivo CSV.

def guardar_datos(datos, ruta):
    try:
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        datos.to_csv(ruta, index=False, encoding="utf-8-sig")
        print(f"[green]Archivo guardado correctamente en {ruta}[/]")
        return True
    except Exception as error:
        print(f"[red]Error al guardar el CSV: {error}[/]")
        return False

#Función para cargar datos

def cargar_datos(ruta):
    try:
        datos = pd.read_csv(ruta, encoding="utf-8-sig")
        columnas = ["id", "nombre", "email", "taller"]
        if list(datos.columns) != columnas:
            print("[red]Las columnas del CSV no son correctas.[/]")
            return None
        if datos["id"].duplicated().any():
            print("[red]El CSV contiene IDs repetidos.[/]")
            return None
        if datos["id"].isna().any():
            print("[red]El CSV contiene IDs vacíos.[/]")
            return None
        if (datos["id"] <= 0).any():
            print("[red]Los IDs deben ser mayores que cero.[/]")
            return None
        if datos["id"].dtype == bool or (datos["id"] % 1 != 0).any():
            print("[red]Los IDs deben ser números enteros.[/]")
            return None

        datos["id"] = datos["id"].map(int)
        for campo in ["nombre", "email"]:
            if datos[campo].isna().any():
                print(f"[red]Hay valores vacíos en {campo}.[/]")
                return None

            datos[campo] = datos[campo].map(str).str.strip()

            if (datos[campo] == "").any():
                print(f"[red]Hay valores vacíos en {campo}.[/]")
                return None
        talleres = ["Python", "Robótica", "Impresión 3D"]

        if not datos["taller"].isin(talleres).all():
            print("[red]El CSV contiene talleres no permitidos.[/]")
            return None

        return datos
    except Exception as error:
        print(f"[red]Error al leer el CSV: {error}[/]")
        return None

def main():
    if os.path.exists(RUTA_CSV):
        datos = cargar_datos(RUTA_CSV)

        if datos is None:
            return
    else:
        inscripciones = generar_inscripciones(5)
        datos = pd.DataFrame(inscripciones)

    mostrar_inscripciones(datos)

    while True:
        opcion = menu()

        if opcion == 1:
            mostrar_inscripciones(datos)
        elif opcion == 2:
            datos = anadir_inscripcion(datos)
        elif opcion == 0:
            if Confirm.ask("¿Quieres guardar antes de salir?", default=True):
                if guardar_datos(datos, RUTA_CSV):
                    break
            else:
                break
        elif opcion == 3:
            taller = Prompt.ask("Elige un taller",choices=["Python", "Robótica", "Impresión 3D"],)
            filtrados = filtrar_taller(datos, taller)
            mostrar_inscripciones(filtrados)
        elif opcion == 4:
            identificador = IntPrompt.ask("ID de la inscripción a eliminar")
            datos = eliminar_inscripcion(datos, identificador)
        elif opcion == 5:
            guardar_datos(datos, RUTA_CSV)
        elif opcion == 6:
            if Confirm.ask("¿Quieres recuperar el CSV y sustituir los datos actuales?",default=False,):
                recuperados = cargar_datos(RUTA_CSV)

                if recuperados is not None:
                    datos = recuperados
                    print("[green]Datos recuperados correctamente.[/]")
                else:
                    print("[yellow]Se mantienen los datos actuales.[/]")
            else:
                print("[yellow]Recuperación cancelada.[/]")




# Generamos un menu de usuario
def menu():
    print("[bold blue]Menú de opciones[/]")
    print("[bold green]1.- Listar[/]")
    print("[bold green]2.- Añadir[/]")
    print("[bold green]3.- Filtrar[/]")
    print("[bold green]4.- Eliminar una inscripcion[/]")
    print("[bold green]5.- Guardar [/]")
    print("[bold green]6.- Recuperar[/]")
    print("[bold green]0.- Salir[/]")

    opcion = int(Prompt.ask("Elige opcion", choices=[str(i) for i in range(0, 7)]))

    return opcion
        # Opciones del usuario




# Bloque principal
if __name__ == "__main__":
    main()