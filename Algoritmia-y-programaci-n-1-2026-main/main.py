import tkinter as tk

from interfaz import InterfazMemoria
from logica import JuegoMemoria


def main():

    # Crear ventana
    ventana = tk.Tk()

    # Crear lógica inicial
    motor_logico = JuegoMemoria(4, 4)

    # Crear interfaz
    interfaz = InterfazMemoria(
        ventana,
        motor_logico
    )

    # Ejecutar aplicación
    ventana.mainloop()


# Punto de entrada
if __name__ == "__main__":
    main()