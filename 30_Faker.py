from faker import Faker
import pandas as pd

#Configuración de idioma

fake = Faker ("es_ES")

#Lista de alumnos

alumnos= []

for _ in range(100):
    alumno = {
        "Nombre": fake.first_name(),
        "Apellido": fake.last_name(),
        "Edad": fake.random_int(18,100),
        "Correo electronico": fake.email(),
        "Direccion": fake.address(),
        "Telefono": fake.phone_number(),
    }
    alumnos.append(alumno)

# Crear un Dataframe

df = pd.DataFrame(alumnos)
print(df)

#Guardar la info en disco duro (try siempre para ver si hay algún error

try:
    df.to_csv("alumnos.csv", index=False, encoding="utf-8")
    print("Archivo guardado exitosamente")
except Exception as e:
    print("Error al guardar el CSV)")
