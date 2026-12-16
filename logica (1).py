

from constantes import LINEAS_GANADORAS, OPCIONES_1_A_9


def crear_tablero():
    """Crea el estado inicial de una partida.

    Devuelve un diccionario con:
      - tableros: matriz de 9 listas, cada una con 9 casillas
      - tablero_principal: lista de 9 posiciones (ganador de cada tablero)
      - turno: de quien es el turno ("X" o "O")
      - tablero_activo: tablero obligatorio (-1 = libre)
      - ganador / empate: estado final de la partida
    """
    tableros = []
    for i in range(9):
        tablero_pequeno = ["", "", "", "", "", "", "", "", ""]
        tableros.append(tablero_pequeno)

    tablero_principal = ["", "", "", "", "", "", "", "", ""]

    juego = {
        "tableros": tableros,
        "tablero_principal": tablero_principal,
        "turno": "X",
        "tablero_activo": -1,
        "ganador": "",
        "empate": False
    }
    return juego


def reiniciar_partida():
    """Devuelve un estado de juego nuevo (partida desde cero)."""
    return crear_tablero()


def comprobar_victoria(cuadricula):
    """Revisa una cuadricula de 9 posiciones.

    Devuelve "X" u "O" si alguien tiene 3 en linea; si no, "".
    """
    for linea in LINEAS_GANADORAS:
        a = linea[0]
        b = linea[1]
        c = linea[2]
        if cuadricula[a] == "X" or cuadricula[a] == "O":
            if cuadricula[a] == cuadricula[b] and cuadricula[b] == cuadricula[c]:
                return cuadricula[a]
    return ""


def esta_lleno_3x3(cuadricula, indice=0):
    """FUNCION RECURSIVA: indica si no queda ninguna casilla vacia.

    Se revisa una casilla por llamada, avanzando 'indice'.
      - Caso base 1: se revisaron todas -> esta llena (True)
      - Caso base 2: se encontro una vacia -> no esta llena (False)
      - Caso recursivo: se llama a si misma con el siguiente indice
    """
    if indice == len(cuadricula):
        return True
    if cuadricula[indice] == "":
        return False
    return esta_lleno_3x3(cuadricula, indice + 1)


def actualizar_estado(juego, tablero, casilla):
    """Aplica una jugada ya validada y actualiza todo el estado.

    1. Coloca la ficha del turno actual.
    2. Revisa si gano o empato el tablero pequeno.
    3. Revisa si alguien gano (o empato) la partida completa.
    4. Define el tablero obligatorio del rival (o libre si esta cerrado).
    """
    juego["tableros"][tablero][casilla] = juego["turno"]

    # Resultado del tablero pequeno donde se jugo
    ganador_pequeno = comprobar_victoria(juego["tableros"][tablero])
    if ganador_pequeno != "":
        juego["tablero_principal"][tablero] = ganador_pequeno
        print(">>> El Jugador " + ganador_pequeno + " ha ganado el tablero " + OPCIONES_1_A_9[tablero] + "!")
    elif esta_lleno_3x3(juego["tableros"][tablero]):
        juego["tablero_principal"][tablero] = "E"   # E = empate
        print(">>> El tablero " + OPCIONES_1_A_9[tablero] + " ha terminado en empate.")

    # Resultado de la partida completa
    ganador_general = comprobar_victoria(juego["tablero_principal"])
    if ganador_general != "":
        juego["ganador"] = ganador_general
    elif esta_lleno_3x3(juego["tablero_principal"]):
        juego["empate"] = True

    # La casilla jugada decide el tablero del rival
    if juego["tablero_principal"][casilla] == "":
        juego["tablero_activo"] = casilla
    else:
        juego["tablero_activo"] = -1   # tablero cerrado: el rival elige libre


def cambiar_turno(turno_actual):
    """Alterna el turno: X pasa a O y O pasa a X."""
    if turno_actual == "X":
        return "O"
    else:
        return "X"
