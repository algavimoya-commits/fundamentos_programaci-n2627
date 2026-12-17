# DATOS DEL USUARIO

nombre = input("Por favor dime tu nombre: ").strip().capitalize().replace(",",".")
altura = float(input("Por favor dime tu altura en metros: ").replace(",","."))
peso = float(input("Por favor dime tu peso en kg: "))

# Calculo del IMC

IMC = peso / (altura ** 2)
print(f"{nombre} este IMC es: {IMC:.2f}")

# DATOS IMC

if IMC < 18.5:
    resultado = f"{nombre} deberías comer mas tu IMC es: {IMC:.2f}"
    print(resultado)
elif 18.5 <= IMC <= 24.9:
    resultado = f"{nombre} sigue así tu IMC ES: {IMC:.2f}"
    print(resultado)
elif 25 <= IMC <= 29.9:
    resultado = f"{nombre} tocará comer avena mas a menudo tu IMC es: {IMC:.2f}"
    print(resultado)
else:
    resultado = f"{nombre} estas gordo avena y ensalada tu  IMC ES: {IMC:.2f}"
    print(resultado)


