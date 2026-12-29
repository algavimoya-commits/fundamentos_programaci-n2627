# Colecciones
import numpy as np

lista = [1,2,3,4,5,6,7,8,9,10]

#Creamos np a partir de una lista
import numpy
#Dimensiones de datos
lista_columnas = [lista]
print(lista_columnas)
datos = np.array(lista_columnas)

print(datos)
np.savetxt('datos csv', datos,fmt="%.0f" , delimiter=',')


