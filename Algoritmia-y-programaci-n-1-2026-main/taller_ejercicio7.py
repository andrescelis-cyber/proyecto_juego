import random

print("=== Ejercicio VII ===")
print("Simulación del paseo del borracho\n")

# Posición inicial
x, y = 0, 0

# Simular 100 intersecciones
paso = 1
while paso <= 100:
    direccion = random.choice(["arriba", "abajo", "izquierda", "derecha"])

    if direccion == "arriba":
        y += 1
    elif direccion == "abajo":
        y -= 1
    elif direccion == "izquierda":
        x -= 1
    elif direccion == "derecha":
        x += 1

    paso += 1

print(f"Ubicación final después de 100 pasos: ({x}, {y})")