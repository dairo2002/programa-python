"""
Problema 2: Se gestionan los precios de un menú de restaurante. El
menú se representa como una matriz: [Nombre del Producto, Categoría,
Precio Base].
Se requiere una funcionalidad para aplicar una promoción a productos
específicos.
Requisitos de Desarrollo
- Matriz: Crear una matriz con al menos 6 productos de diversas
categorías.
- Módulos: Se requiere un módulo (función) para calcular el precio
final de un producto.
- Lógica de Negocio:
✓ Aplicar un 15% de descuento si el producto cumple con la
categoría objetivo, específica y su precio base es mayor a
un umbral definido.
✓ Mantener el precio base si no se cumplen las condiciones.
- Salida: Mostrar cada producto, su precio base y el precio final con
la promoción aplicada.
"""

# Matriz base del menú: [Nombre del Producto, Categoría, Precio Base]
menu = [
    ["Hamburguesa Especial", "Plato Fuerte", 15000],
    ["Papas Fritas", "Entrada", 5000],
    ["Limonada Cerezada", "Bebida", 6500],
    ["Lasaña de Pollo", "Plato Fuerte", 18000],
    ["Filete de Mero", "Plato Fuerte", 25000],
    ["Helado de Vainilla", "Postre", 4500]
]

# --- MÓDULOS (FUNCIONES) ---

def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral_precio):
    """
    Lógica de Negocio:
    Calcula el precio aplicando 15% de descuento si cumple la categoría y supera el umbral.
    """
    DESCUENTO = 0.15
    
    # Comprobar si cumple AMBAS condiciones
    if categoria_producto == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - DESCUENTO)
        return precio_final
    else:
        # Mantiene el precio base si no cumple
        return precio_base


def procesar_promociones(matriz_menu, categoria_objetivo, umbral_precio):
    """
    Módulo encargado de recorrer la matriz y generar la salida en pantalla.
    """
    print(f"\n--- APLICANDO PROMOCIÓN (Categoría: '{categoria_objetivo}' e Importe > ${umbral_precio:,}) ---")
    print(f"{'Producto':<22} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final':<12}")
    print("-" * 70)
    
    # Recorrido de la matriz fila por fila
    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Llamada al módulo de cálculo
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio)
        
        # --- SALIDA ---
        print(f"{nombre:<22} | {categoria:<15} | ${precio_base:<11,.0f} | ${precio_final:<11,.0f}")

# --- EJECUCIÓN DEL EJERCICIO ---

# Definimos las variables solicitadas para la lógica
CATEGORIA_PROMO = "Plato Fuerte"
UMBRAL = 16000

# Ejecutar el proceso principal
procesar_promociones(menu, CATEGORIA_PROMO, UMBRAL)
