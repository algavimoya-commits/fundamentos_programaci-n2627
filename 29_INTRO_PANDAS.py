import pandas as pd


# Crear un dataFrame a paritr de un diccionario
data = {
    "Nombre": ["Paco", "Juan", "Ana", "Luis", "Alberto", "Jorge", "Miguel"],
    "Edad": [25,10,23,15,16,18,30]
}

df = pd.DataFrame(data)

print(df)