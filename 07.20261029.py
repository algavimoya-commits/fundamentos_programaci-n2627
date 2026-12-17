from PYTHON.Lib.test.test_profiling.test_sampling_profiler.mocks import MockTaskInfo

print("Hola mundo")
#Valores de str
comilla_triple = """Esto es un parrafo"""
print(comilla_triple)

#Formateo

edad = 27
mensaje = "Hola mi nombre es {}".format(edad)
print(mensaje)

#Concatenación

#nombre = "Alvaro"
nombre = input("Ingresa tu nombre: ").strip().capitalize()
apellidos =input("Ingresa tu apellidos: ")
nombre_completo = nombre +" "+  apellidos
print(nombre_completo)

# Formateo V1

edad = 27
mensaje = "Hola, mi nombre es {} y tengo {} años" .format(nombre_completo,edad)
print(mensaje)

#Formate f-string

mensaje_f_string = f"Hola, mi nombre es {nombre_completo} y tengo {edad} años"
print(mensaje_f_string)