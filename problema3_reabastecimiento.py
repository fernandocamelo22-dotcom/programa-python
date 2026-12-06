"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 3: Reabastecimiento de inventario.

TABLA DE REQUERIMIENTOS
| Entrada                                          | Proceso                                   | Salida                       |
|--------------------------------------------------|-------------------------------------------|------------------------------|
| Matriz [código, nombre, stock actual, stock mín.]| Si stock < mínimo: pedir mínimo - stock   | Lista: nombre del artículo y |
|                                                  | Si stock >= mínimo: pedir 0               | cantidad exacta a pedir      |
"""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Cantidad exacta a solicitar para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(inventario):
    print("LISTA DE REABASTECIMIENTO")
    print("-" * 40)
    print(f"{'Artículo':<25}{'Cantidad a pedir':>15}")
    print("-" * 40)
    for codigo, nombre, stock, minimo in inventario:
        print(f"{nombre:<25}{calcular_cantidad_a_pedir(stock, minimo):>15}")


# Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 4, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 2, 5],
    ["A004", "Cable HDMI", 20, 20],
    ["A005", "Memoria USB", 7, 12],
    ["A006", "Impresora", 3, 3],
]

mostrar_reabastecimiento(inventario)
