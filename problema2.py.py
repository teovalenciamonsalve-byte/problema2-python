# Fase 5 - Evaluación Final POA
# Problema 2
# Fundamentos de Programación
# MATRIZ
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Jugo Natural", "Bebida", 12000],
    ["Pasta", "Italiana", 28000],
    ["Lasagna", "Italiana", 35000]
]

# FUNCIÓN
def calcular_precio_final(categoria, precio):

    # CONDICIÓN
    if categoria == "Italiana" and precio > 25000:

        # DESCUENTO
        descuento = precio * 0.15

        # PRECIO FINAL
        precio_final = precio - descuento

    else:
        precio_final = precio

    return precio_final

# RECORRER MATRIZ
for producto in menu:

    # SACAR DATOS
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    # LLAMAR FUNCIÓN
    precio_final = calcular_precio_final(categoria, precio)

    # MOSTRAR
    print("----------------")
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base:", precio)
    print("Precio final:", precio_final)