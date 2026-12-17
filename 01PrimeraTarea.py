# Entradas de cine

# TABLA DE DESUCENTOS

precio_base = 8

print("Muy buenas, esta es nuestra tabla de descuentos")

from rich.console import Console
from rich.table import Table

tabla = Table(title="Tabla de descuentos")
tabla.add_column("Edad", style="cyan", no_wrap=True)
tabla.add_column("Descuento", style="cyan", no_wrap=True)
tabla.add_row("Menores de 12 años", "25% de descuento")
tabla.add_row("Mayores de 65 años", "25% de descuento")

Console().print(tabla)

# DATOS DEL USUSARIO

print("Dame tu nombre, por favor: ")
nombre = input()
print("Dame tu edad, para ver si podemos aplicar algún descuento: ")
edad = int(input())
print("Dame tu presupuesto para ver cuantas entradas podemos sacar, por favor: ")

presupuesto = float(input().replace(",", "."))

# DESCUENTOS POR EDAD

if edad <= 12:
    precio_descuento = precio_base - (precio_base * 25/100)
    print("Los menores de 12 años tienen un 25% de descuento")
elif 12 <= edad <= 65:
    precio_descuento=precio_base
    print("En esta franja de edad no presentamos descuentos, lo sentimos")
else:
    precio_descuento=precio_base - (precio_base* 50/100)
    print("Los mayores de 65 presentan un 50% de descuento")

# ENTRADAS Y DEVOLUCIÓN AL CLIENTE
from rich import print

entradas = int(presupuesto/precio_descuento)
devolucion = float(presupuesto % precio_descuento)

if presupuesto < entradas:
    print("No tiene suficiente dinero para las entradas")
else:
    print(f"Aqui tienes, {nombre} tu(s) {int(entradas)} entrada(s) , y tus vueltas son {devolucion:.2f}")



