n = int(input("Ingrese un número entero: "))

# 1. Cuadrados menores que n
i = 0
while i * i < n:
    print(i * i, end=" ")
    i += 1
print()  

# 2. Múltiplos de 10 menores que n
j = 10
while j < n:
    print(j, end=" ")
    j += 10
print() 

# 3. Potencias de 2 menores que n
k = 1
while k < n:
    print(k, end=" ")
    k *= 2
print()