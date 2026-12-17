# INGREDIENTES
hay_patatas = False
hay_sal = False
hay_huevos = False
hay_aceite = False

#Preguntas ingredientes

pregunta = "Tienes patatas (s/n):"
if input(pregunta).lower() == "s":
    hay_patatas = True
pregunta = "Tienes sal (s/n):"
if input(pregunta).lower() == "s":
    hay_sal = True
pregunta = "Tienes huevos (s/n):"
if input(pregunta).lower() == "s":
    hay_huevos = True
pregunta = "Tienes aceite (s/n):"
if input(pregunta).lower() == "s":
    hay_aceite = True

if hay_patatas and hay_sal and hay_huevos and hay_aceite:
    print("A hacer la tortilla")
else:
    print("No hay tortilla")
