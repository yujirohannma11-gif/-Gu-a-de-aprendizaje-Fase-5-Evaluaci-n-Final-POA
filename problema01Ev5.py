"""
Evaluación Final POA - Fase 5
Curso: Fundamentos de Programación (213022) - UNAD
Problema 1
Johan Santiago Alvarez Cuellar
"""


def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión según su duración y clics.

    Args:
        duracion (int): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados durante la sesión.

    Returns:
        str: Clasificación del compromiso ("Alto", "Medio" o "Bajo").
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones):
    """
    Recorre la matriz de sesiones y muestra en consola el ID de cada cliente
    junto con su clasificación final de compromiso.

    Args:
        matriz_sesiones (list): Matriz con formato [id_cliente, duracion, clics].
    """
    print("=" * 52)
    print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 52)
    print(f"{'ID Cliente':<15} {'Duración (s)':<15} {'Clics':<10} {'Compromiso'}")
    print("-" * 52)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel_compromiso = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {duracion:<15} {clics:<10} {nivel_compromiso}")

    print("=" * 52)


def main():
    """Función principal que inicializa los datos y ejecuta el reporte."""
    # Matriz con 6 sesiones: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Alto: duración > 180 y clics > 8
        ["CLI-102", 45, 5],    # Bajo: duración < 60
        ["CLI-103", 120, 6],   # Medio: valores intermedios
        ["CLI-104", 300, 2],   # Bajo: clics < 3 (aunque duración sea alta)
        ["CLI-105", 180, 8],   # Medio: caso borde exacto (no supera > 180 ni > 8)
        ["CLI-106", 195, 10],  # Alto: duración > 180 y clics > 8
    ]

    generar_informe_sesiones(sesiones_clientes)


if __name__ == "__main__":
    main()