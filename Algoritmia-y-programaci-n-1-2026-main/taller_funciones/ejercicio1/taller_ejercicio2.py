def suma(a, b):
    """
    Suma dos números.

    Parámetros:
    a (int | float): Primer número.
    b (int | float): Segundo número.

    Retorna:
    int | float: Resultado de la suma.
    """
    return a + b


def resta(a, b):
    """
    Resta dos números.

    Parámetros:
    a (int | float): Primer número.
    b (int | float): Segundo número.

    Retorna:
    int | float: Resultado de la resta.
    """
    return a - b


def multiplicacion(a, b):
    """
    Multiplica dos números.

    Parámetros:
    a (int | float): Primer número.
    b (int | float): Segundo número.

    Retorna:
    int | float: Resultado de la multiplicación.
    """
    return a * b


def division(a, b):
    """
    Divide dos números.

    Parámetros:
    a (int | float): Dividendo.
    b (int | float): Divisor.

    Retorna:
    float: Resultado de la división si b != 0.
    str: Mensaje de error si se divide por cero.
    """
    if b == 0:
        return "No se puede dividir por 0"
    return a / b


def potencia(base, exponente):
    """
    Calcula la potencia de un número usando multiplicación repetida.

    Parámetros:
    base (int | float): Número base.
    exponente (int): Exponente entero no negativo.

    Retorna:
    int | float: Resultado de la potencia.
    """
    resultado = 1
    for _ in range(exponente):
        resultado *= base
    return resultado


def raiz(numero):
    """
    Calcula la raíz cuadrada de un número.

    Parámetros:
    numero (int | float): Número a evaluar.

    Retorna:
    float: Raíz cuadrada si numero >= 0.
    str: Mensaje de error si el número es negativo.
    """
    if numero < 0:
        return "No existe raíz de número negativo"
    return numero ** 0.5


def factorial(n):
    """
    Calcula el factorial de un número entero.

    Parámetros:
    n (int): Número entero.

    Retorna:
    int: Factorial de n si n >= 0.
    str: Mensaje de error si n es negativo.
    """
    if n < 0:
        return "No existe factorial negativo"
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def inversa(n):
    """
    Calcula la inversa multiplicativa de un número.

    Parámetros:
    n (int | float): Número distinto de cero.

    Retorna:
    float: Resultado de 1/n si n != 0.
    str: Mensaje de error si n es 0.
    """
    if n == 0:
        return "No tiene inversa"
    return 1 / n


# ----------- PROGRAMA PRINCIPAL --------------

print("INICIANDO PROGRAMA")

while True:
    print("\n--- CALCULADORA ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Factorial")
    print("8. Inversa")
    print("9. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "9":
        print("Fin del programa")
        break

    try:
        if opcion in ["1", "2", "3", "4", "5"]:
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))

        if opcion == "1":
            print("Resultado:", suma(a, b))

        elif opcion == "2":
            print("Resultado:", resta(a, b))

        elif opcion == "3":
            print("Resultado:", multiplicacion(a, b))

        elif opcion == "4":
            print("Resultado:", division(a, b))

        elif opcion == "5":
            print("Resultado:", potencia(int(a), int(b)))

        elif opcion == "6":
            num = float(input("Ingresa el número: "))
            print("Resultado:", raiz(num))

        elif opcion == "7":
            num = int(input("Ingresa el número: "))
            print("Resultado:", factorial(num))

        elif opcion == "8":
            num = float(input("Ingresa el número: "))
            print("Resultado:", inversa(num))

        else:
            print("Opción inválida")

    except ValueError:
        print("Error: Ingresa valores numéricos válidos")