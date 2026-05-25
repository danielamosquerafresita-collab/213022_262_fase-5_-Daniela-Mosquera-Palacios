# Matriz del menú: [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa Especial", "Comida Rápida", 25000],
    ["Pizza Familiar", "Comida Rápida", 42000],
    ["Ensalada César", "Saludable", 18000],
    ["Salmón a la Plancha", "Mariscos", 55000],
    ["Jugo Natural", "Bebidas", 9000],
    ["Pasta Alfredo", "Italiana", 32000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    
    categoria_objetivo = "Comida Rápida"
    umbral_precio = 20000
    
    # Aplicar descuento del 15%
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    
    return precio_final

# Mostrar resultados
print("MENÚ DEL RESTAURANTE\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)
    print("-" * 40)