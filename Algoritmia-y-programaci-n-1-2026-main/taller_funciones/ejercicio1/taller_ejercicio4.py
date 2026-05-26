# Datos de los estudiantes y sus tres notas
registro_notas = {
    "Harry": [3.8, 4.0, 4.2],
    "Ron": [3.2, 3.8, 2.8],
    "Hermione": [5.0, 5.0, 5.0],
    "Draco": [4.5, 4.2, 5.0],
    "Nevil": [2.5, 3.0, 3.2]
}

def calcular_media(lista):
    """
    Calcula el promedio simple de una lista de valores numéricos.

    Parámetros:
    lista (list[float | int]): Lista de números.

    Retorna:
    float: Promedio de los valores.
    None: Si la lista está vacía.
    """
    if not lista:
        return None
    return sum(lista) / len(lista)


def calcular_media_ponderada(lista, pesos):
    """
    Calcula el promedio ponderado de una lista de valores.

    Parámetros:
    lista (list[float | int]): Lista de notas.
    pesos (list[float]): Lista de pesos correspondientes a cada nota.

    Retorna:
    float: Promedio ponderado.
    None: Si las listas están vacías o tienen longitudes distintas.
    """
    if not lista or not pesos or len(lista) != len(pesos):
        return None
    
    suma_notas = 0

    for nota, peso in zip(lista, pesos):
        suma_notas += nota * peso
    
    return suma_notas


def promedios_simples(datos):
    """
    Calcula el promedio simple de cada estudiante.

    Parámetros:
    datos (dict[str, list[float]]): Diccionario con nombres y listas de notas.

    Retorna:
    dict[str, float]: Diccionario con el promedio simple por estudiante.
    """
    resultado = {}
    
    for nombre, notas in datos.items():
        resultado[nombre] = calcular_media(notas)
    
    return resultado


def promedios_ponderados(datos, pesos):
    """
    Calcula el promedio ponderado de cada estudiante.

    Parámetros:
    datos (dict[str, list[float]]): Diccionario con nombres y listas de notas.
    pesos (list[float]): Pesos aplicados a cada nota.

    Retorna:
    dict[str, float]: Diccionario con el promedio ponderado por estudiante.
    """
    resultado = {}
    
    for nombre, notas in datos.items():
        resultado[nombre] = calcular_media_ponderada(notas, pesos)
    
    return resultado


# Aquí definimos cuánto vale cada nota (30%, 30% y 40%)
pesos_examenes = [0.3, 0.3, 0.4]

# --- PARTE DE CÁLCULOS ---

simples = promedios_simples(registro_notas)
ponderados = promedios_ponderados(registro_notas, pesos_examenes)

# --- MOSTRAR LOS RESULTADOS ---

print("\n--- REPORTE DE NOTAS ---\n")

print("Promedios normales (sin porcentajes):")
for estudiante, valor in simples.items():
    print(f"{estudiante}: {round(valor, 2)}")

print("\nPromedios finales (con porcentajes):")
for estudiante, valor in ponderados.items():
    print(f"{estudiante}: {round(valor, 2)}")