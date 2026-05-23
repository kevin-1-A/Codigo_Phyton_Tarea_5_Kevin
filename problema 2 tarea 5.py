# Problema 2: Codigo con errores
# Autor: Kevin Alejandro Espitia Aranzales
# Fecha: 1/05/2026
# Grupo: 213022_406
# Programa academico: Ingenieria Multimedia
# Codigo fuente: autoria propia

menu = [
    ["Bandeja Paisa", "Plato Fuerte", 35000],
    ["Arroz con Pollo", "Plato Fuerte", 28000],
    ["Limonada", "Bebida", 2000],
    ["CocaCola", "Bebida", 8000],
    ["Flan", "Postre", 11000],
    ["Brownie", "Postre", 10000],
]


def mostrar_menu():
    print("Menu del Restaurante:")
    for item in menu:
        print(f"{item[0]} - {item[1]} - ${item[2]}")


def calcular_precio_total(categoria, precio_base):
    if categoria == "Plato Fuerte" and precio_base > 30000:
        return precio_base * 0.85
    else:
        return precio_base


mostrar_menu()
print("=======================================================")
print("           PRECIOS CON DESCUENTO APLIICADO             ")
print("=======================================================")
for item in menu:
    nombre, categoria, precio_base = item
    precio_final = calcular_precio_total(categoria, precio_base)

    print(f"Producto: {nombre}  |  Categoria: {categoria}")
    print(f"Precio Base: ${precio_base}, Precio Final: ${precio_final:.2f}")
    print("-" * 60)
