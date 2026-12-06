# ==========================================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 3: Control de inventario y reabastecimiento
# Estudiante: [JEFFERSON ATEHORTUA LOZADA C.C 9772862]
# Grupo: [213022_285]
# ==========================================================

# ----------------------
# Datos iniciales: Matriz de inventario
# Formato por fila: [Código, Nombre, Stock Actual, Stock Mínimo]
# ----------------------
inventario = [
    ["ART-001", "Cuaderno universitario", 45, 20],
    ["ART-002", "Lápiz HB", 15, 30],
    ["ART-003", "Borrador de nata", 8, 10],
    ["ART-004", "Regla 30 cm", 25, 15],
    ["ART-005", "Resaltador", 5, 12]
]

# ----------------------
# Función: Calcular cantidad a pedir
# ----------------------
def calcular_pedido(stock_actual, stock_minimo):
    """
    Determina la cantidad que se debe solicitar de un artículo.
    Si el stock actual es menor al mínimo, calcula la diferencia.
    Si es mayor o igual, retorna 0 (no se necesita pedir).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# ----------------------
# Programa principal
# ----------------------
def main():
    print("=" * 60)
    print("           SISTEMA DE CONTROL DE INVENTARIO")
    print("=" * 60)
    print(f"{'Artículo':<30} {'Cantidad a pedir':>15} {'Observación':<20}")
    print("-" * 60)
    
    # Recorremos cada artículo en la matriz
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamamos a la función para calcular la cantidad
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        
        # Definimos la observación
        if cantidad_pedir > 0:
            observacion = "⚠️  Reabastecer"
        else:
            observacion = "✅  Stock suficiente"
        
        # Mostramos los resultados
        print(f"{nombre:<30} {cantidad_pedir:>15} {observacion:<20}")
    
    print("-" * 60)
    print("✅ Informe generado con éxito")
    print("=" * 60)

# Ejecutamos el programa
if __name__ == "__main__":
    main()
