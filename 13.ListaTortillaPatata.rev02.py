# INGREDIENTES
hay_patatas = False
hay_sal = False
hay_huevos = False
hay_aceite = False
# Lista de la compra

lista_compra = []

#Preguntas ingredientes

pregunta = "Tienes patatas (s/n):"
if input(pregunta).lower() == "s":
    hay_patatas = True
else:
    hay_patatas = False
    lista_compra.append("patatas")
pregunta = "Tienes sal (s/n):"
if input(pregunta).lower() == "s":
    hay_sal = True
else:
    hay_sal = False
    lista_compra.append("sal")
pregunta = "Tienes huevos (s/n):"
if input(pregunta).lower() == "s":
    hay_huevos = True
else:
    hay_huevos = False
    lista_compra.append("huevos")
pregunta = "Tienes aceite (s/n):"
if input(pregunta).lower() == "s":
    hay_aceite = True
else:
    hay_aceite = False
    lista_compra.append("aceite")

if hay_patatas and hay_sal and hay_huevos and hay_aceite:
    print("A hacer la tortilla")
else:
    print("No hay tortilla")
    print(lista_compra)
