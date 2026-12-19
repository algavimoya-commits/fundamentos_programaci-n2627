while True:
    edad = int(input("Dime su edad: "))
    if edad < 0:
        print("La edad no puede ser negativa")

    break
print(f"Edad registrada  {edad}")
