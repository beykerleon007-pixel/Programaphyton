# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Estudiante: Beyker Daniel Leon Fonseca
# Grupo: 213022A_2204
# Problema 3: Gestión y reabastecimiento de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a solicitar para un artículo
    según su stock actual y su stock mínimo requerido.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario utilizando una estructura de repetición
    e imprime el informe de reabastecimiento.
    """
    print("=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>18}")
    print("-" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>12} unid.")

    print("=" * 55)


def main():
    # Matriz con 6 artículos (cumple el requisito de al menos 5 artículos):
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico RGB", 8, 15],
        ["ART-02", "Mouse Inalámbrico", 25, 20],
        ["ART-03", "Monitor 24 Pulgadas", 4, 10],
        ["ART-04", "Cable HDMI 2.1", 30, 30],
        ["ART-05", "Memoria USB 64GB", 12, 25],
        ["ART-06", "Audífonos Diadema", 18, 10]
    ]

    # Ejecución del módulo principal de reporte
    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()