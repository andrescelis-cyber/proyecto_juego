import random

def elegir_dificultad():
    """
    Permite al usuario seleccionar un nivel de dificultad.

    Solicita una entrada por consola y valida que sea una opción válida
    (facil, medio o dificil). Cada dificultad corresponde a un número
    específico de intentos.

    Retorna:
    int: Número de intentos disponibles según la dificultad elegida.
    """
    opciones = {
        "facil": 10,
        "medio": 7,
        "dificil": 5
    }
    
    while True:
        entrada = input("Elige dificultad (facil / medio / dificil): ").strip().lower()
        
        if entrada in opciones:
            return opciones[entrada]
        else:
            print("Esa opción no existe. Escribe facil, medio o dificil.")


def generar_numero():
    """
    Genera un número aleatorio dentro de un rango definido.

    Retorna:
    int: Número entero aleatorio entre 1 y 100.
    """
    return random.randint(1, 100)


def jugar(intentos, numero_secreto):
    """
    Ejecuta la lógica principal del juego de adivinanza.

    El usuario intenta adivinar un número secreto dentro de un número
    limitado de intentos. Se proporcionan pistas después de cada intento.

    Parámetros:
    intentos (int): Cantidad de intentos disponibles.
    numero_secreto (int): Número que el usuario debe adivinar.

    Retorna:
    None: Muestra resultados directamente en consola.
    """
    while intentos > 0:
        print(f"\nTe quedan {intentos} intentos")
        
        try:
            intento = int(input("Adivina el número: "))
        except ValueError:
            print("¡Error! Tienes que poner un número, no letras.")
            continue
        
        if intento == numero_secreto:
            print("¡Felicidades! Adivinaste el número.")
            return
        
        elif intento < numero_secreto:
            print("Pista: El número que buscas es mayor.")
        
        else:
            print("Pista: El número que buscas es menor.")
        
        intentos -= 1
    
    print(f"\nSe acabaron los intentos. El número era {numero_secreto}")


# ----------- PROGRAMA PRINCIPAL ------------

"""
Punto de entrada del programa.

Configura el juego:
1. Solicita la dificultad.
2. Genera el número secreto.
3. Inicia la partida.
"""

intentos_usuario = elegir_dificultad()
secreto = generar_numero()
jugar(intentos_usuario, secreto)