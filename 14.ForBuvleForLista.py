lista_alumnos =['Ana' , 'Rocio', 'Abrham', 'Carlos']

#Bucle sobre nombres de alumnos
for nombre in lista_alumnos:
    print(nombre.upper())

#Lista de temperaturas ejemplo break

temperaturas = [10,20,13,-4,25,36]
temperaturas_inf_20=0
for temperatura in temperaturas:
    print(temperatura)
    if temperatura <=0:
        print("ERROR EN LA TEMPERATURA")
        break
print(temperaturas)

#Lista de numeros ejemplo continue

numeros = [1,2,-3,-4,5,-6,7,8,9,10]
positivos = []
for n in numeros:
    if n<0:
        continue
    else:
        positivos.append(n)
print(positivos)