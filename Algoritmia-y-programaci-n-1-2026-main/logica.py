import random


class JuegoMemoria:

    def __init__(self, filas=4, columnas=4):

        self.filas = filas
        self.columnas = columnas

        # =========================
        # CREAR CARTAS DINÁMICAS
        # =========================

        simbolos = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

        cantidad_parejas = (filas * columnas) // 2

        cartas = simbolos[:cantidad_parejas] * 2

        random.shuffle(cartas)

        # =========================
        # CREAR TABLERO
        # =========================

        self.tablero = []

        indice = 0

        for f in range(filas):

            fila = []

            for c in range(columnas):

                fila.append(cartas[indice])
                indice += 1

            self.tablero.append(fila)

        # =========================
        # ESTADOS DEL JUEGO
        # =========================

        self.cartas_descubiertas = []
        self.cartas_encontradas = []

        self.intentos = 0

    # =========================
    # OBTENER VALOR DE CARTA
    # =========================

    def obtener_valor(self, fila, columna):

        return self.tablero[fila][columna]

    # =========================
    # SELECCIONAR CARTA
    # =========================

    def seleccionar_carta(self, fila, columna):

        if (fila, columna) in self.cartas_descubiertas:
            return None

        if (fila, columna) in self.cartas_encontradas:
            return None

        self.cartas_descubiertas.append((fila, columna))

        if len(self.cartas_descubiertas) == 2:

            self.intentos += 1

            c1 = self.cartas_descubiertas[0]
            c2 = self.cartas_descubiertas[1]

            valor1 = self.obtener_valor(*c1)
            valor2 = self.obtener_valor(*c2)

            if valor1 == valor2:

                self.cartas_encontradas.extend([c1, c2])

                self.cartas_descubiertas = []

                return "pareja"

            else:

                return "fallo"

        return "continuar"

    # =========================
    # REINICIAR TURNO
    # =========================

    def reiniciar_turno(self):

        self.cartas_descubiertas = []

    # =========================
    # VERIFICAR VICTORIA
    # =========================

    def juego_ganado(self):

        total = self.filas * self.columnas

        return len(self.cartas_encontradas) == total