n = int(input("Ingrese un número entero: "))

print(f"\nFactores de {n}:")

divisor = 2

while n > 1:
    if n % divisor == 0:
        print(divisor)
        n = n // divisor  
    else:
        divisor += 1      