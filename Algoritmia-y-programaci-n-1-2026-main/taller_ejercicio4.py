print("=== Ejercicio IV ===")

# Simulación de reloj digital
hora = 6
minuto = 0

print(f"El reloj marca {hora}:{minuto:02d} AM")

# Activar alarma si son las 6:00 AM
if hora == 6 and minuto == 0:
    print("\n--- Alarma activada ---")
    boton = input("Presione 'x' para apagar la alarma, o Enter para dejarla sonar: ")

    if boton.lower() == "x":
        print("La alarma fue apagada.")
    else:
        # Sonar alarma por 1 minuto usando while
        segundo = 1
        while segundo <= 60:
            print(f"Alarma sonando... segundo {segundo}")
            segundo += 1

        print("La alarma ha terminado después de 1 minuto.")
else:
    print("No es hora de alarma.")
