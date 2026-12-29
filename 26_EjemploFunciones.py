# Funciones y parametros

def saludar():
    print("Bienvenido a matrix")


def saludar_persona(nombre):
    print(f"Hola, {nombre} Bienvenido a matris")


def sumar(a, b):
    print(a + b)


def sumar_con_respuesta(a, b):
    return a + b


def cuadrados(a):
    resultados = []
    resultados.append(a * a)
    resultados.append(a * a * a)
    resultados.append(a * a * a * a)
    return resultados



#Funcion paso por valor

def modificar_numero(numero):
    numero = numero * 2
    print(numero)

#Funciones importa el lugar. Si se altera el orden de definición de variables tenemos que definir a que
# es igual cada resultado
def mostrar_datos_alumno(nombre,edad, nacionalidad="Española"):
    print(f"Nombre: {nombre} Edad: {edad}, nacionalidad {nacionalidad}")

mostrar_datos_alumno("Alvaro",27)
mostrar_datos_alumno("Jorge", 23,"Aleman")

# Uso de funciones
numero=1.8
saludar()
saludar_persona("Paco")
sumar(5, 6)
resultado = sumar_con_respuesta(5, 6)
print(resultado)
