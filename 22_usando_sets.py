# Colecciones
import numpy as np

lista = [1,2,3,4,5,6,7,8,9,10]

#Creamos np a partir de una lista

datos = np.array(lista)
np.savetxt('datos csv', datos, delimiter=',')

import numpy
