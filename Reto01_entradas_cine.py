# Entradas de cine

from rich.console import Console
from rich.table import Table


precio_base = 8.0
consola = Console()
consola.print("[bold cyan]Compra de entradas de cine[/bold cyan]")

# Datos de entrada: todas las entradas usan la edad de quien compra.
edad = int(input("Edad de la persona que compra: "))
cantidad_entradas = int(input("Cantidad de entradas que deseas comprar: "))
presupuesto = float(
    input("Presupuesto disponible en EUR: ").replace(",", ".")
)

# Descuento por edad, incluidos los límites de 12 y 65 años.
if edad < 12:
    porcentaje_descuento = 50
elif edad >= 65:
    porcentaje_descuento = 25
else:
    porcentaje_descuento = 0

# Coste de la cantidad solicitada.
descuento_por_entrada = precio_base * porcentaje_descuento / 100
precio_por_entrada = precio_base - descuento_por_entrada
total = precio_por_entrada * cantidad_entradas

# Resumen con los ocho datos solicitados en el enunciado.
tabla = Table(title="Resumen de la compra")
tabla.add_column("Concepto", style="cyan", no_wrap=True)
tabla.add_column("Valor", no_wrap=True)
tabla.add_row("Edad", f"{edad} años")
tabla.add_row("Cantidad de entradas", str(cantidad_entradas))
tabla.add_row("Precio base", f"{precio_base:.2f} EUR")
tabla.add_row("Porcentaje de descuento", f"{porcentaje_descuento} %")
tabla.add_row("Descuento por entrada", f"{descuento_por_entrada:.2f} EUR")
tabla.add_row("Precio final por entrada", f"{precio_por_entrada:.2f} EUR")
tabla.add_row("Presupuesto", f"{presupuesto:.2f} EUR")
tabla.add_row("Total", f"{total:.2f} EUR")
consola.print(tabla)

# El presupuesto exacto también permite comprar todas las entradas.
if presupuesto >= total:
    dinero_sobrante = presupuesto - total
    consola.print(
        f"Presupuesto suficiente. Sobran {dinero_sobrante:.2f} EUR.",
        style="green",
        highlight=False,
    )
else:
    dinero_faltante = total - presupuesto
    consola.print(
        f"Presupuesto insuficiente. Faltan {dinero_faltante:.2f} EUR.",
        style="red",
        highlight=False,
    )
