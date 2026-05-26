print("=== Cálculo de sumas con bucles ===")

# 1. Suma de pares entre 2 y 100
contador = 2
acumulador_pares = 0
while contador <= 100:
    acumulador_pares += contador
    contador += 2
print(f"Suma de pares de 2 a 100: {acumulador_pares}")

# 2. Suma de cuadrados entre 1 y 100
indice = 1
total_cuadrados = 0
while indice <= 100:
    total_cuadrados += indice ** 2
    indice += 1
print(f"Suma de cuadrados de 1 a 100: {total_cuadrados}")

# 3. Suma de impares en un rango
inicio = int(input("\nIngrese el inicio del rango: "))
fin = int(input("Ingrese el final del rango: "))
if inicio <= fin:
    suma_impares = sum([valor for valor in range(inicio, fin+1) if valor % 2 != 0])
    print(f"Suma de impares entre {inicio} y {fin}: {suma_impares}")
else:
    print("El inicio debe ser menor o igual al final.")

# 4. Suma de dígitos impares
numero = int(input("\nDigite un número entero: "))
suma_digitos = 0
for dig in str(numero):
    if int(dig) % 2 != 0:
        suma_digitos += int(dig)
print(f"Suma de dígitos impares en {numero}: {suma_digitos}")