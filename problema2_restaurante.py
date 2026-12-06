# Problema 2 - Promocion de productos de un restaurante

# Fundamentos de Programacion - UNAD

# Grupo: 4208

 

# Cada producto se almacena como:

# [nombre del producto, categoria, precio base]

menu = [

    ["Brownie con helado", "Postres", 28000],

    ["Torta de chocolate", "Postres", 32000],

    ["Cheesecake", "Postres", 24000],

    ["Hamburguesa especial", "Platos fuertes", 35000],

    ["Pasta Alfredo", "Platos fuertes", 29000],

    ["Limonada natural", "Bebidas", 12000],

    ["Cafe capuchino", "Bebidas", 16000],

    ["Empanadas", "Entradas", 10000]

]

 

CATEGORIA_OBJETIVO = "Postres"

UMBRAL = 25000

PORCENTAJE_DESCUENTO = 0.15

 

 

def calcular_precio_final(categoria, precio_base):

    """Calcula el precio final aplicando la promocion cuando corresponde."""

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:

        return round(precio_base * (1 - PORCENTAJE_DESCUENTO))

    return precio_base

 

 

def mostrar_menu_con_promocion(matriz_menu):

    """Muestra nombre, precio base y precio final de cada producto."""

    print("\nPROMOCION DEL RESTAURANTE")

    print("Descuento del 15% en Postres con precio base mayor a $25.000")

    print("-" * 72)

    print(f"{'Producto':25} {'Precio base':>15} {'Precio final':>15}")

    print("-" * 72)

 

    for producto in matriz_menu:

        nombre = producto[0]

        categoria = producto[1]

        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

 

        print(f"{nombre:25} ${precio_base:>14,} ${precio_final:>14,}")

 

    print("-" * 72)

 

 

# Programa principal

mostrar_menu_con_promocion(menu)