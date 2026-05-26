import tkinter as tk
from tkinter import font, messagebox

from logica import JuegoMemoria


class InterfazMemoria:

    def __init__(self, ventana, logica):

        self.ventana = ventana
        self.logica = logica

        # =========================
        # CONFIGURACIÓN VENTANA
        # =========================

        self.ventana.title("Memory Game - Dashboard")
        self.ventana.geometry("900x800")
        self.ventana.config(bg="#f0f0f0")

        # =========================
        # FUENTES
        # =========================

        self.fuente_titulo = font.Font(
            family="Helvetica",
            size=22,
            weight="bold"
        )

        self.fuente_cartas = font.Font(
            family="Helvetica",
            size=18,
            weight="bold"
        )

        self.fuente_ui = font.Font(
            family="Helvetica",
            size=12
        )

        # =========================
        # TÍTULO
        # =========================

        self.titulo = tk.Label(
            self.ventana,
            text="MEMORY GAME",
            font=self.fuente_titulo,
            bg="#f0f0f0",
            fg="#2c3e50"
        )

        self.titulo.pack(pady=20)

        # =========================
        # PANEL SUPERIOR
        # =========================

        self.frame_superior = tk.Frame(
            self.ventana,
            bg="#f0f0f0"
        )

        self.frame_superior.pack(pady=10)

        # Intentos
        self.label_intentos = tk.Label(
            self.frame_superior,
            text="Intentos: 0",
            font=self.fuente_ui,
            bg="#f0f0f0"
        )

        self.label_intentos.pack(side=tk.LEFT, padx=20)

        # =========================
        # DIFICULTAD
        # =========================

        self.label_dificultad = tk.Label(
            self.frame_superior,
            text="Dificultad:",
            font=self.fuente_ui,
            bg="#f0f0f0"
        )

        self.label_dificultad.pack(side=tk.LEFT)

        self.dificultad = tk.StringVar()

        self.dificultad.set("Medio")

        self.menu_dificultad = tk.OptionMenu(
            self.frame_superior,
            self.dificultad,
            "Fácil",
            "Medio",
            "Difícil"
        )

        self.menu_dificultad.config(
            font=self.fuente_ui
        )

        self.menu_dificultad.pack(side=tk.LEFT, padx=10)

        # =========================
        # BOTÓN NUEVO JUEGO
        # =========================

        self.boton_nuevo = tk.Button(
            self.frame_superior,
            text="Nuevo Juego",
            font=self.fuente_ui,
            bg="#27ae60",
            fg="white",
            cursor="hand2",
            command=self.reiniciar_juego
        )

        self.boton_nuevo.pack(side=tk.LEFT, padx=20)

        # =========================
        # TABLERO
        # =========================

        self.tablero_frame = tk.Frame(
            self.ventana,
            bg="#d1d1d1",
            bd=2,
            relief="sunken"
        )

        self.tablero_frame.pack(padx=20, pady=20)

        # Matriz de botones
        self.botones = []

        # Crear tablero inicial
        self.crear_tablero_visual()

    # =========================
    # REINICIAR JUEGO
    # =========================

    def reiniciar_juego(self):

        dificultad = self.dificultad.get()

        if dificultad == "Fácil":

            filas = 2
            columnas = 4

        elif dificultad == "Medio":

            filas = 4
            columnas = 4

        else:

            filas = 4
            columnas = 6

        # Nueva lógica
        self.logica = JuegoMemoria(
            filas,
            columnas
        )

        # Limpiar tablero
        for widget in self.tablero_frame.winfo_children():
            widget.destroy()

        self.botones = []

        # Reiniciar intentos
        self.label_intentos.config(
            text="Intentos: 0"
        )

        # Crear tablero nuevo
        self.crear_tablero_visual()

    # =========================
    # CREAR TABLERO
    # =========================

    def crear_tablero_visual(self):

        for f in range(self.logica.filas):

            fila_botones = []

            for c in range(self.logica.columnas):

                boton = tk.Button(
                    self.tablero_frame,
                    text="?",
                    width=6,
                    height=3,
                    font=self.fuente_cartas,
                    bg="#3498db",
                    fg="white",
                    activebackground="#2980b9",
                    cursor="hand2",
                    command=lambda r=f, col=c:
                    self.procesar_click(r, col)
                )

                boton.grid(
                    row=f,
                    column=c,
                    padx=5,
                    pady=5
                )

                fila_botones.append(boton)

            self.botones.append(fila_botones)

    # =========================
    # PROCESAR CLICK
    # =========================

    def procesar_click(self, fila, columna):

        resultado = self.logica.seleccionar_carta(
            fila,
            columna
        )

        if resultado is None:
            return

        valor = self.logica.obtener_valor(
            fila,
            columna
        )

        boton = self.botones[fila][columna]

        boton.config(
            text=valor,
            bg="white",
            fg="black"
        )

        self.actualizar_intentos()

        # Fallo
        if resultado == "fallo":

            self.ventana.after(
                1000,
                self.ocultar_cartas
            )

        # Pareja
        elif resultado == "pareja":

            for fila_p, columna_p in self.logica.cartas_encontradas:

                self.botones[fila_p][columna_p].config(
                    bg="#2ecc71",
                    fg="white",
                    state="disabled"
                )

        # Victoria
        if self.logica.juego_ganado():

            messagebox.showinfo(
                "¡Felicidades!",
                "¡Has encontrado todas las parejas!"
            )

    # =========================
    # OCULTAR CARTAS
    # =========================

    def ocultar_cartas(self):

        for fila, columna in self.logica.cartas_descubiertas:

            boton = self.botones[fila][columna]

            boton.config(
                text="?",
                bg="#3498db",
                fg="white"
            )

        self.logica.reiniciar_turno()

    # =========================
    # ACTUALIZAR INTENTOS
    # =========================

    def actualizar_intentos(self):

        self.label_intentos.config(
            text=f"Intentos: {self.logica.intentos}"
        )
        