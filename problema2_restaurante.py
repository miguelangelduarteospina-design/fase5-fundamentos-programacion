# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación 
# Fase 5 - Evaluación Final POA - Problema 2
# Estudiante: Miguel Angel Duarte
# Grupo: 213022A_2204
# ==============================================================================

productos = [
    ["hamburguesa", "rapida", 10000],
    ["sushi", "asiatica", 20000],
    ["hotdog", "rapida", 8000],
    ["pizza", "rapida", 15000],
    ["salchipapa", "rapida", 25000],
    ["ensalada", "dieta", 6000],
]

CATEGORIA_OBJETIVO = "rapida"
UMBRAL = 10000
DESCUENTO = 0.15


def calcular_precio_final(producto):
    categoria = producto[1]
    precio_base = producto[2]
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base - (precio_base * DESCUENTO)
    else:
        return precio_base


def aplicar_promocion(lista_productos):
    print("=== MENÚ DEL RESTAURANTE - PROMOCIÓN 15% ===")
    print(f"Aplica a categoría '{CATEGORIA_OBJETIVO}' con precio mayor a ${UMBRAL:,.0f}\n")

    for producto in lista_productos:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto)

        if precio_final < precio_base:
            estado = "Aplica promoción (-15%)"
        else:
            estado = "Sin descuento"

        print(
            f"Producto: {nombre:<12} | Precio base: ${precio_base:>6,.0f} | Precio final: ${precio_final:>6,.0f} | {estado}"
        )


aplicar_promocion(productos)
