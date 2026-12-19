lista_numeros = range(10)
print(lista_numeros)

for numeros in lista_numeros:
    print(numeros)
    print(10*"-")

# Ejemplo de range con step

for i in range(1,5,1):
    print(i)
    print(10*"-")
for i in range(1,10,2):
    print(i)


#Suma de los 100 primeros pares

suma = 0
for i in range(2,101,2):
    suma = suma + i
print(suma)