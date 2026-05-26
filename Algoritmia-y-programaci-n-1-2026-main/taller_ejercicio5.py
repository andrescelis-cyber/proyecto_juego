print("=== Ejercicio V ===")
print("Simulación automática del tanque de agua\n")

capacidad = 10
# Nivel inicial
nivel = capacidad

while True:
    nivel -= 1
    print(f"Extrayendo agua... nivel actual: {nivel}")

    if nivel <= 0:
        print("Tanque vacío → válvula abierta")
        for nivel in range(1, capacidad + 1):
            print(f"Llenando... nivel {nivel}")
        print("Tanque lleno → válvula cerrada")
        break