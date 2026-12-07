# ============================================================
# PROYECTO FINAL: SISTEMA DE CONTROL DE GASTOS PERSONALES
# Curso: Lógica y Algoritmos
# Descripción: Registra gastos por día y categoría, calcula
# indicadores y permite consultar la información registrada.
# ============================================================

def leer_float_positivo(mensaje, permitir_cero=False):
    """Solicita un número válido y controla valores negativos."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0 or (valor == 0 and not permitir_cero):
                print("Error: ingrese un valor " +
                      ("mayor o igual que cero." if permitir_cero else "mayor que cero."))
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un valor numérico.")


def leer_entero_positivo(mensaje):
    """Solicita un entero mayor que cero."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor <= 0:
                print("Error: el valor debe ser mayor que cero.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un número entero.")


def mostrar_dinero(valor):
    """Devuelve un monto con dos decimales."""
    return f"₡{valor:,.2f}"


def calcular_resumen(matriz_gastos, categorias, presupuesto):
    """Calcula totales diarios, por categoría y generales."""
    cantidad_dias = len(matriz_gastos)
    cantidad_categorias = len(categorias)

    totales_dias = []
    for fila in matriz_gastos:
        totales_dias.append(sum(fila))

    totales_categorias = []
    for columna in range(cantidad_categorias):
        total = 0
        for dia in range(cantidad_dias):
            total += matriz_gastos[dia][columna]
        totales_categorias.append(total)

    gasto_total = sum(totales_dias)
    restante = presupuesto - gasto_total
    porcentaje = (gasto_total / presupuesto) * 100
    promedio_diario = gasto_total / cantidad_dias

    mayor_dia = totales_dias.index(max(totales_dias))
    menor_dia = totales_dias.index(min(totales_dias))
    mayor_categoria = totales_categorias.index(max(totales_categorias))
    menor_categoria = totales_categorias.index(min(totales_categorias))

    dias_superiores = 0
    dias_sin_gastos = 0
    for total_dia in totales_dias:
        if total_dia > promedio_diario:
            dias_superiores += 1
        if total_dia == 0:
            dias_sin_gastos += 1

    categorias_mas_40 = []
    if gasto_total > 0:
        for indice in range(cantidad_categorias):
            porcentaje_categoria = (totales_categorias[indice] / gasto_total) * 100
            if porcentaje_categoria > 40:
                categorias_mas_40.append((categorias[indice], porcentaje_categoria))

    return {
        "totales_dias": totales_dias,
        "totales_categorias": totales_categorias,
        "gasto_total": gasto_total,
        "restante": restante,
        "porcentaje": porcentaje,
        "promedio": promedio_diario,
        "mayor_dia": mayor_dia,
        "menor_dia": menor_dia,
        "mayor_categoria": mayor_categoria,
        "menor_categoria": menor_categoria,
        "dias_superiores": dias_superiores,
        "dias_sin_gastos": dias_sin_gastos,
        "categorias_mas_40": categorias_mas_40
    }


def mostrar_resumen(matriz_gastos, categorias, presupuesto, resumen=None):
    """Presenta todos los indicadores solicitados."""
    if resumen is None:
        resumen = calcular_resumen(matriz_gastos, categorias, presupuesto)

    print("\n========== RESUMEN GENERAL ==========")
    print("Presupuesto disponible:", mostrar_dinero(presupuesto))
    print("Gasto total del periodo:", mostrar_dinero(resumen["gasto_total"]))
    print("Presupuesto restante:", mostrar_dinero(resumen["restante"]))
    print(f"Porcentaje del presupuesto utilizado: {resumen['porcentaje']:.2f}%")
    print("Promedio de gasto diario:", mostrar_dinero(resumen["promedio"]))

    if resumen["restante"] < 0:
        print("ALERTA: se superó el presupuesto.")
    else:
        print("Estado: no se superó el presupuesto.")

    print("\nGASTOS POR DÍA")
    for indice, total in enumerate(resumen["totales_dias"]):
        print(f"Día {indice + 1}: {mostrar_dinero(total)}")

    print("\nGASTOS POR CATEGORÍA")
    for indice, total in enumerate(resumen["totales_categorias"]):
        print(f"{categorias[indice]}: {mostrar_dinero(total)}")

    print(f"\nDía con mayor gasto: Día {resumen['mayor_dia'] + 1} "
          f"({mostrar_dinero(resumen['totales_dias'][resumen['mayor_dia']])})")
    print(f"Día con menor gasto: Día {resumen['menor_dia'] + 1} "
          f"({mostrar_dinero(resumen['totales_dias'][resumen['menor_dia']])})")
    print(f"Categoría con mayor gasto: {categorias[resumen['mayor_categoria']]} "
          f"({mostrar_dinero(resumen['totales_categorias'][resumen['mayor_categoria']])})")
    print(f"Categoría con menor gasto: {categorias[resumen['menor_categoria']]} "
          f"({mostrar_dinero(resumen['totales_categorias'][resumen['menor_categoria']])})")
    print("Días con gastos superiores al promedio:", resumen["dias_superiores"])
    print("Días sin gastos:", resumen["dias_sin_gastos"])

    if resumen["categorias_mas_40"]:
        print("Categorías que representan más del 40% del gasto total:")
        for nombre, porcentaje in resumen["categorias_mas_40"]:
            print(f"- {nombre}: {porcentaje:.2f}%")
    else:
        print("Ninguna categoría supera el 40% del gasto total.")


def consultar_dia(matriz_gastos, categorias):
    """Muestra los gastos de un día específico."""
    while True:
        dia = leer_entero_positivo("Ingrese el número del día que desea consultar: ")
        if 1 <= dia <= len(matriz_gastos):
            break
        print(f"Error: seleccione un día entre 1 y {len(matriz_gastos)}.")

    print(f"\nGastos del día {dia}:")
    for indice, categoria in enumerate(categorias):
        print(f"{categoria}: {mostrar_dinero(matriz_gastos[dia - 1][indice])}")
    print("Total del día:", mostrar_dinero(sum(matriz_gastos[dia - 1])))


def consultar_categoria(matriz_gastos, categorias):
    """Muestra los gastos de una categoría específica."""
    print("\nCategorías registradas:")
    for indice, categoria in enumerate(categorias):
        print(f"{indice + 1}. {categoria}")

    while True:
        opcion = leer_entero_positivo("Seleccione el número de la categoría: ")
        if 1 <= opcion <= len(categorias):
            break
        print(f"Error: seleccione una categoría entre 1 y {len(categorias)}.")

    indice_categoria = opcion - 1
    total = 0
    print(f"\nGastos de la categoría {categorias[indice_categoria]}:")
    for dia in range(len(matriz_gastos)):
        monto = matriz_gastos[dia][indice_categoria]
        total += monto
        print(f"Día {dia + 1}: {mostrar_dinero(monto)}")
    print("Total de la categoría:", mostrar_dinero(total))


def main():
    print("========================================")
    print(" SISTEMA DE CONTROL DE GASTOS PERSONALES")
    print("========================================")

    presupuesto = leer_float_positivo("Ingrese el presupuesto del periodo: ₡")
    cantidad_dias = leer_entero_positivo("Ingrese la cantidad de días que registrará: ")
    cantidad_categorias = leer_entero_positivo("Ingrese la cantidad de categorías: ")

    categorias = []
    for indice in range(cantidad_categorias):
        while True:
            nombre = input(f"Nombre de la categoría {indice + 1}: ").strip()
            if nombre:
                categorias.append(nombre)
                break
            print("Error: el nombre de la categoría no puede quedar vacío.")

    # Cada fila representa un día y cada columna una categoría.
    matriz_gastos = []
    print("\n========== REGISTRO DE GASTOS ==========")
    for dia in range(cantidad_dias):
        print(f"\nDÍA {dia + 1}")
        fila = []
        for categoria in categorias:
            monto = leer_float_positivo(
                f"Gasto en {categoria} (puede ser 0): ₡", permitir_cero=True
            )
            fila.append(monto)
        matriz_gastos.append(fila)

    resumen = calcular_resumen(matriz_gastos, categorias, presupuesto)

    # Menú de consultas: se repite hasta seleccionar salir.
    while True:
        print("\n============== MENÚ ==============")
        print("1. Consultar los gastos de un día específico")
        print("2. Consultar los gastos de una categoría específica")
        print("3. Mostrar el resumen completo")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            consultar_dia(matriz_gastos, categorias)
        elif opcion == "2":
            consultar_categoria(matriz_gastos, categorias)
        elif opcion == "3":
            mostrar_resumen(matriz_gastos, categorias, presupuesto, resumen)
        elif opcion == "4":
            print("Gracias por utilizar el sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Seleccione una opción del 1 al 4.")


if __name__ == "__main__":
    main()
