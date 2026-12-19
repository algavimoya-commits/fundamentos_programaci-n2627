# CREAR UNA LISTA
frutas = ['banana','mango','kiwi','piña','manzana','naranjas']

# ACCEDER A UN ELEMENTO

print(frutas)
print(frutas[1])

#modificar un elemento

frutas[1] = 'peras'
print(frutas)

#añadir un nuevo elemento (lo añade al final)

frutas.append('uvas')

#insertar un elemento en la posición x

frutas.insert(1,'platanos')
print(frutas)

#eliminar un elemento

frutas.remove('naranjas')


#longitu de las listas

print(len(frutas))
for i in range(0,len(frutas)):
    print(frutas[i])