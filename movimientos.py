from logica import OPCIONES_1_A_9


def esta_en_lista(valor, lista):
    for elemento in lista:
        if elemento == valor:
            return True
    return False


def validar_movimiento(juego, tablero, casilla):
    if tablero < 0 or tablero > 8:
        return (False, "El tablero seleccionado no existe (debe ser del 1 al 9).")

    if casilla < 0 or casilla > 8:
        return (False, "La casilla seleccionada no existe (debe ser del 1 al 9).")

    if juego["tablero_activo"] != -1 and tablero != juego["tablero_activo"]:
        return (False, "Debes jugar en el tablero obligatorio " + OPCIONES_1_A_9[juego["tablero_activo"]] + ".")

    if juego["tablero_principal"][tablero] != "":
        return (False, "El tablero " + OPCIONES_1_A_9[tablero] + " ya esta cerrado (ganado o empatado).")

    if juego["tableros"][tablero][casilla] != "":
        return (False, "La casilla " + OPCIONES_1_A_9[casilla] + " ya esta ocupada.")

    return (True, "")


def solicitar_movimiento(juego):
    while True:
        tablero = -1
        tablero_valido = True

        if juego["tablero_activo"] == -1:
            entrada_tablero = input("Elige el tablero (1-9), R para reiniciar o M para menu: ")
            if entrada_tablero == "R" or entrada_tablero == "r":
                return ("reiniciar", -1, -1)
            elif entrada_tablero == "M" or entrada_tablero == "m":
                return ("menu", -1, -1)
            elif not esta_en_lista(entrada_tablero, OPCIONES_1_A_9):
                print("Error: debes escribir un numero del 1 al 9, R o M.")
                tablero_valido = False
            else:
                tablero = int(entrada_tablero) - 1
                if juego["tablero_principal"][tablero] != "":
                    print("Error: el tablero " + OPCIONES_1_A_9[tablero] + " ya esta cerrado. Elige otro disponible.")
                    tablero_valido = False
        else:
            tablero = juego["tablero_activo"]
            print("Debes jugar en el tablero " + OPCIONES_1_A_9[tablero] + ".")

        if tablero_valido:
            entrada_casilla = input("Elige la casilla (1-9), R para reiniciar o M para menu: ")
            if entrada_casilla == "R" or entrada_casilla == "r":
                return ("reiniciar", -1, -1)
            elif entrada_casilla == "M" or entrada_casilla == "m":
                return ("menu", -1, -1)
            elif not esta_en_lista(entrada_casilla, OPCIONES_1_A_9):
                print("Error: debes escribir un numero del 1 al 9, R o M.")
            else:
                casilla = int(entrada_casilla) - 1
                es_valido, mensaje_error = validar_movimiento(juego, tablero, casilla)
                if es_valido:
                    return ("jugar", tablero, casilla)
                else:
                    print("Error: " + mensaje_error)
