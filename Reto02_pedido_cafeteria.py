# INFORMACION AL CONSUMIDOR

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

table = Table(title = "Información de precios")
table.add_column("Producto", style="cyan", justify="center")
table.add_column("Precio" , style="cyan", justify="center")

table.add_row("CAFE", "1.5 €")
table.add_row("BOCADILLO", "3 €")
table.add_row("ZUMO", "2 €")
Console().print(table)

# LISTA DE PRODUCTOS
productos = ['cafe', 'bocadillo', 'zumo']
precios = [1.50, 3.00, 2.00]
cantidades =[]

# INTERACCIÓN CON EL USUARIO


nombre = Prompt.ask("Dinos tu nombre por favor")
for i in range(len(productos)):
    print(f"{productos[i]}  {precios[i]:.2f} €")
    cantidad = IntPrompt.ask("¿Cuantos vas a querer?")
    cantidades.append(cantidad)


#4. Usa otro bucle para calcular el importe de cada producto (precio * cantidad) y acumularlo en una variable subtotal,
#inicialmente igual a cero.

subtotal = 0.0
for i in range(len(cantidades)):
    importe = precios[i] * cantidades[i]
    subtotal= subtotal + importe

# 5. Decide el porcentaje de descuento con if / else y calcula:

if subtotal >= 10:
    porcentaje_descuento = 10
else:
    porcentaje_descuento = 0

descuento = subtotal * porcentaje_descuento/100
total = subtotal - descuento

# 6. Presenta con Rich una tabla con las columnas «Producto», «Precio», «Cantidad» e «Importe».
# Incluye los tres productos, aunque alguno tenga cantidad cero.

# A la hora de traducir los datos a una tabla Rich los valores numericos de tipo int y float deben convertirse en str
#para que los interprete como texto

table = Table(title = "INFORMACIÓN DE PEDIDO")
table.add_column("PRODUCTO", style="cyan", justify="center")
table.add_column("PRECIO" , style="cyan", justify="center")
table.add_column("CANTIDAD" , style="cyan", justify="center")
table.add_column("IMPORTE" , style="cyan", justify="center")

for i in range(len(productos)):
    importe = precios[i] * cantidades[i]

    table.add_row(
        productos[i],
        f"{precios[i]:.2f} €",
        str(cantidades[i]),
        f"{importe:.2f} €")

Console().print(table)


table = Table(title= "TICKET FINAL")
table.add_column("CONCEPTO", style="cyan", justify="center")
table.add_column("DATO", style="cyan", justify="center")

table.add_row("Cliente" , f"{nombre}")
table.add_row("Subtotal" , f"{subtotal:.2f} €")
table.add_row("Descuento", f"{porcentaje_descuento} %")
table.add_row("Descuento aplicado (€)" , f"{descuento:.2f} €")
table.add_row("Precio final (€)" , f"{total:.2f} €")
Console().print(table)

#8. Añade un mensaje con color según el resultado
if subtotal == 0 :
    Console().print("Debe seleccionar productos", style=" bold yellow")
elif subtotal < 10:
    Console().print("El descuento se aplica a partir de 10 €", style=" bold cyan")
else:
    Console().print("Tiene un 10 % de descuento", style=" bold green")