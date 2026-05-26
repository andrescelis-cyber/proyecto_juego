def obtener_estadisticas(datos):
    """
    Calcula estadísticas básicas de una lista de valores numéricos.

    Parámetros:
    datos (list[float | int]): Lista de valores numéricos.

    Retorna:
    tuple:
        - float: Media de los datos.
        - float | int: Valor máximo.
        - float | int: Valor mínimo.
        Si la lista está vacía, retorna (None, None, None).
    """
    if not datos:
        return None, None, None

    media = sum(datos) / len(datos)
    maximo = max(datos)
    minimo = min(datos)

    return media, maximo, minimo


def contar_sobre_promedio(datos, promedio):
    """
    Cuenta cuántos valores en una lista son mayores o iguales a un umbral dado.

    Parámetros:
    datos (list[float | int]): Lista de valores numéricos.
    promedio (float): Valor umbral de comparación.

    Retorna:
    int: Cantidad de elementos que son >= promedio.
    """
    superiores = [valor for valor in datos if valor >= promedio]
    return len(superiores)


def main():
    """
    Ejecuta el análisis de temperaturas y muestra un reporte en consola.

    Define una lista de temperaturas, calcula:
    - Promedio
    - Valor máximo
    - Valor mínimo
    - Cantidad de días con temperatura mayor o igual al promedio

    Finalmente imprime un reporte formateado.
    """
    temperaturas = [
        18, 20, 22, 25, 27, 31, 33, 36, 34, 30, 28, 26, 
        24, 23, 21, 19, 17, 16, 18, 20, 22, 24, 26, 29
    ]

    prom, t_max, t_min = obtener_estadisticas(temperaturas)
    total_sobre_prom = contar_sobre_promedio(temperaturas, prom)

    print("-" * 30)
    print(" REPORTE METEOROLÓGICO ")
    print("-" * 30)
    print(f"Promedio térmico: {prom:.2f} °C")
    print(f"Pico máximo:      {t_max} °C")
    print(f"Pico mínimo:      {t_min} °C")
    print(f"Días sobre media: {total_sobre_prom}")
    print("-" * 30)


if __name__ == "__main__":
    main()