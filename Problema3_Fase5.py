# Problema 3 - Inventario y Reabastecimiento

# Matriz de artículos
inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 15, 10],
    ["A103", "Monitor", 2, 5],
    ["A104", "USB", 20, 15],
    ["A105", "Laptop", 1, 3]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Título
print("===== LISTA DE PEDIDOS =====\n")

# Recorrer artículos
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Código:", codigo)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---------------------------")


# Evita que la ventana se cierre
input("\nPresione ENTER para finalizar...")