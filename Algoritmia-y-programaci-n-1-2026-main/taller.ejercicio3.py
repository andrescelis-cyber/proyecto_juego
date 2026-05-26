print("=== Ejercicio III ===")

# 1. Potencias de 2 desde 2^0 hasta 2^20
print("\n---Potencias de 2---")
exp = 0
while exp <= 20:
    resultado = 2 ** exp
    print(f"2^{exp} = {resultado}")
    exp += 1

# 2. Suma de números impares entre a y b
print("\n---Suma de impares en un rango---")
a = int(input("Ingrese el inicio del rango: "))
b = int(input("Ingrese el final del rango: "))

suma_impares = 0
for valor in range(a, b + 1):
    if valor % 2 != 0:
        suma_impares += valor

print(f"La suma de los impares entre {a} y {b} es: {suma_impares}")

# 3. Suma de dígitos impares de una entrada
print("\n---Suma de dígitos impares---")
n = int(input("Digite un número entero: "))
suma_digitos = 0

while n > 0:
    digito = n % 10
    if digito % 2 != 0:
        suma_digitos += digito
    n //= 10

print(f"La suma de los dígitos impares es: {suma_digitos}")