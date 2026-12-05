# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Gestión de inventario y reabastecimiento

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades pedir según el stock actual y el mínimo requerido."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_informe_reabastecimiento(inventario):
    """Muestra el nombre de cada artículo y la cantidad exacta a solicitar."""
    print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===")
    for fila in inventario:
        _, nombre_articulo, stock_actual, stock_minimo = fila
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre_articulo} | Cantidad a pedir: {cantidad_pedir}")


def main():
    # Formato por fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A01", "Teclado mecánico", 4, 10],
        ["A02", "Mouse inalámbrico", 15, 10],
        ["A03", "Cable HDMI", 2, 8],
        ["A04", "Monitor 24 pulgadas", 6, 6],
        ["A05", "Memoria USB 64GB", 5, 12],
        ["A06", "Diadema con micrófono", 3, 9],
    ]

    mostrar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()