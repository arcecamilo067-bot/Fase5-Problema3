# Matriz de artículos
articulos = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 12, 10],
    [103, "Monitor", 3, 8],
    [104, "USB", 20, 15],
    [105, "Audifonos", 2, 6]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar resultados
print("LISTA DE PEDIDOS\n")

for articulo in articulos:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("----------------------")