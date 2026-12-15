# ============================================================
# MODULO: constantes.py
# RESPONSABLE: Persona 1
# DESCRIPCION: Valores fijos que usan todos los demas modulos.
# ============================================================

# Combinaciones de posiciones (indices 0-8) que forman una linea de 3.
# Se usa tanto en los tableros pequenos como en el tablero principal.
LINEAS_GANADORAS = (
    (0, 1, 2),  # filas
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),  # columnas
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),  # diagonales
    (2, 4, 6)
)

# Opciones validas que el jugador puede escribir para tablero o casilla.
OPCIONES_1_A_9 = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

# Nombres de los archivos externos que usa el programa.
ARCHIVO_REGLAS = "reglas.txt"          # se LEE (reglas del juego)
ARCHIVO_HISTORIAL = "historial.txt"    # se ESCRIBE (resultado de cada partida)
