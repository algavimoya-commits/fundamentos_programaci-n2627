# Libreias
from rich import console
from rich.prompt import Prompt, IntPrompt, FloatPrompt, Confirm
from rich.table import Table
from rich.console import Console

import numpy as np

#Lista de expedientes

expedientes_alumnos = []

# Bucle infinito pidiendo expediente

while True:
    nombre = Prompt.ask("Introduce el nombre del alumno")
    edad = IntPrompt.ask("Introduce la edad en años", default=18)
    califificacion_ciencias = FloatPrompt.ask("Introduce la calificación en el area"
                                              "científica [0-10]", default=5.0)
    califificacion_humanidades = FloatPrompt.ask("Introduce la calificación en el area"
                                                 "humanidades [0-10]", default=5.0)
    califificacion_artistico = FloatPrompt.ask("Introduce la calificación en el area"
                                               "artística [0-10]", default=5.0)
    # Genera un expediente

    expediente = {
        "nombre": nombre,
        "edad": edad,
        "calificacion_ciencias": califificacion_ciencias,
        "califificacion_humanidades": califificacion_humanidades,
        "calificacion_artistico": califificacion_artistico,
        "promedio": (califificacion_humanidades + califificacion_artistico + califificacion_humanidades) / 3
    }
    #Anyadimos a la lista

    expedientes_alumnos.append(expediente)

    #Solicitar continuar

    continuar = Confirm.ask("Quieres registrar otro expediente", default=True)
    if not continuar:
        break

console = Console()
table = Table(show_header=True, header_style="bold green", title="Expedientes alumnos")
table.add_column("Nombre", justify="center")
table.add_column("Edad", justify="center")
table.add_column("Calificacion ciencitifica", justify="center")
table.add_column("Calificacion humanidades", justify="center")
table.add_column("Calificacion artística", justify="center")
table.add_column("Pomedio", justify="center")
for expediente in expedientes_alumnos:
    table.add_row(expediente["nombre"],
                  str(expediente ["edad"]),
                  str(expediente ["calificacion_ciencias"]),
                  str(expediente ["califificacion_humanidades"]),
                  str(expediente ["calificacion_artistico"]),
                  str(round(expediente["promedio"],2)))
    console.print(table)

#Guardar valores

valores_expedientes_alumnos = []
for expediente in expedientes_alumnos:
    valores_expedientes_alumnos.append([
        expediente,["nombre"],
        expediente["edad"],
        expediente["calificacion_ciencias"],
        expediente["califificacion_humanidades"],
        expediente["calificacion_artistico"],
        expediente["promedio"]
    ])

datos_expediente_alumnos = np.array(valores_expedientes_alumnos)
np.savetxt("expedientes_alumnos.csv",
           datos_expediente_alumnos,
           delimiter=",",
           header="Nombre, Edad, Calf Cientifica, Calf, humanidades, Calf Artistico, Promedio",
           fmt="%s",
           encoding ="utf-8")