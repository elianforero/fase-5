#problema 3 sustentacion fase 5
#Elian forero

# Función para calcular pedido
def calcular_pedido(stock_actual, stock_minimo):
#condicion
    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido

# Matriz del inventario
inventario = [
    ["A1", "manzanas", 5,10],
    ["A2", "peras", 15,10],
    ["A3", "bananos", 3,8],
    ["A4", "guayabas", 10,7],
    ["A5", "fresas", 2,6]
]

print("LISTA DE PEDIDOS")

# Recorrer matriz
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("------------------")
    print("Articulo:",nombre)
    print("Cantidad solicitada:",cantidad_pedir)

print("------------------")
print("Gracias por su pedido")