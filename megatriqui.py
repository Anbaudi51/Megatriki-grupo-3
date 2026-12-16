# ============================================================
# PROYECTO: MEGA TRIQUI (ULTIMATE TIC-TAC-TOE) EN TERMINAL
# Modalidad: Dos jugadores locales (Jugador X vs Jugador O)
# ============================================================

LINEAS_GANADORAS = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
)

OPCIONES_1_A_9 = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

ARCHIVO_REGLAS = "reglas.txt"
ARCHIVO_HISTORIAL = "historial.txt"


def crear_tablero():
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
    return crear_tablero()


def mostrar_menu():
    print("\n=========================================")
    print("               MEGA TRIQUI               ")
    print("=========================================")
    print("1. Iniciar partida (Jugador X vs Jugador O)")
    print("2. Consultar las reglas")
    print("3. Ver historial de partidas")
    print("4. Salir del programa")
    print("=========================================")


def mostrar_reglas(nombre_archivo=ARCHIVO_REGLAS):
    print("\n=========================================")
    print("          REGLAS DE MEGA TRIQUI          ")
    print("=========================================")
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                print(linea.rstrip())
    except FileNotFoundError:
        print("No se encontro el archivo " + nombre_archivo + ".")
    print("=========================================\n")


def mostrar_historial(nombre_archivo=ARCHIVO_HISTORIAL):
    print("\n--- HISTORIAL DE PARTIDAS ---")
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            numero = 1
            for linea in archivo:
                print(str(numero) + ". " + linea.rstrip())
                numero = numero + 1
            if numero == 1:
                print("El historial esta vacio.")
    except FileNotFoundError:
        print("Todavia no hay partidas registradas.")
    print("-----------------------------")

def registrar_resultado(ganador, nombre_archivo=ARCHIVO_HISTORIAL):
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        if ganador == "":
            archivo.write("Empate general\n")
        else:
            archivo.write("Gano el Jugador " + ganador + "\n")

def mostrar_tablero(juego):
    print("\n=========================================")
    if juego["ganador"] != "" or juego["empate"]:
        print("      MEGA TRIQUI - PARTIDA FINALIZADA")
    else:
        print("      MEGA TRIQUI - TURNO: JUGADOR " + juego["turno"])
        if juego["tablero_activo"] == -1:
            print("  Tablero permitido: libre (cualquier disponible)")
        else:
            print("  Tablero obligatorio: " + OPCIONES_1_A_9[juego["tablero_activo"]])
    print("=========================================")

    for fila_grande in range(3):
        inicio = fila_grande * 3

        encabezados = []
        for col_grande in range(3):
            idx = inicio + col_grande
            num = OPCIONES_1_A_9[idx]
            estado = juego["tablero_principal"][idx]
            if estado != "":
                encabezados.append("  [T" + num + ":" + estado + "]   ")
            elif juego["tablero_activo"] == idx and juego["ganador"] == "" and not juego["empate"]:
                encabezados.append(" *[ T" + num + " ]*  ")
            else:
                encabezados.append("  [ T" + num + " ]   ")

        print(encabezados[0] + " || " + encabezados[1] + " || " + encabezados[2])

        for fila_pequena in range(3):
            bloques_fila = []
            for col_grande in range(3):
                idx = inicio + col_grande
                tablero_actual = juego["tableros"][idx]
                base = fila_pequena * 3

                c0 = tablero_actual[base]
                c1 = tablero_actual[base + 1]
                c2 = tablero_actual[base + 2]

                if c0 == "":
                    c0 = "."
                if c1 == "":
                    c1 = "."
                if c2 == "":
                    c2 = "."

                bloques_fila.append(" " + c0 + " | " + c1 + " | " + c2 + " ")

            print(bloques_fila[0] + " || " + bloques_fila[1] + " || " + bloques_fila[2])

        if fila_grande < 2:
            print("=========== || =========== || ===========")

    print("\nTablero Principal:       Guia (1-9):")
    for fila in range(3):
        base = fila * 3
        p0 = juego["tablero_principal"][base]
        p1 = juego["tablero_principal"][base + 1]
        p2 = juego["tablero_principal"][base + 2]

        if p0 == "":
            p0 = "."
        if p1 == "":
            p1 = "."
        if p2 == "":
            p2 = "."

        g0 = OPCIONES_1_A_9[base]
        g1 = OPCIONES_1_A_9[base + 1]
        g2 = OPCIONES_1_A_9[base + 2]

        print("  " + p0 + " | " + p1 + " | " + p2 + "               " + g0 + " | " + g1 + " | " + g2)
    print("")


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


def comprobar_victoria(cuadricula):
    for linea in LINEAS_GANADORAS:
        a = linea[0]
        b = linea[1]
        c = linea[2]
        if cuadricula[a] == "X" or cuadricula[a] == "O":
            if cuadricula[a] == cuadricula[b] and cuadricula[b] == cuadricula[c]:
                return cuadricula[a]
    return ""


def esta_lleno_3x3(cuadricula, indice=0):
    if indice == len(cuadricula):     
        return True
    if cuadricula[indice] == "":       
        return False
    return esta_lleno_3x3(cuadricula, indice + 1) 


def actualizar_estado(juego, tablero, casilla):
    juego["tableros"][tablero][casilla] = juego["turno"]

    ganador_pequeno = comprobar_victoria(juego["tableros"][tablero])
    if ganador_pequeno != "":
        juego["tablero_principal"][tablero] = ganador_pequeno
        print(">>> El Jugador " + ganador_pequeno + " ha ganado el tablero " + OPCIONES_1_A_9[tablero] + "!")
    elif esta_lleno_3x3(juego["tableros"][tablero]):
        juego["tablero_principal"][tablero] = "E"
        print(">>> El tablero " + OPCIONES_1_A_9[tablero] + " ha terminado en empate.")

    ganador_general = comprobar_victoria(juego["tablero_principal"])
    if ganador_general != "":
        juego["ganador"] = ganador_general
    elif esta_lleno_3x3(juego["tablero_principal"]):
        juego["empate"] = True

    if juego["tablero_principal"][casilla] == "":
        juego["tablero_activo"] = casilla
    else:
        juego["tablero_activo"] = -1


def cambiar_turno(turno_actual):
    if turno_actual == "X":
        return "O"
    else:
        return "X"


def jugar_partida():
    juego = crear_tablero()
    en_partida = True

    while en_partida:
        mostrar_tablero(juego)

        if juego["ganador"] != "" or juego["empate"]:
            print("=========================================")
            if juego["ganador"] != "":
                print("  FIN DE LA PARTIDA: GANA EL JUGADOR " + juego["ganador"] + "!")
            else:
                print("  FIN DE LA PARTIDA: EMPATE GENERAL.")
            print("=========================================")

            registrar_resultado(juego["ganador"])   

            opcion_valida = False
            while not opcion_valida:
                print("1. Jugar otra partida (reiniciar)")
                print("2. Volver al menu principal")
                decision = input("Selecciona una opcion (1-2): ")
                if decision == "1":
                    juego = reiniciar_partida()
                    opcion_valida = True
                elif decision == "2":
                    en_partida = False
                    opcion_valida = True
                else:
                    print("Error: opcion no valida. Escribe 1 o 2.")
        else:
            accion, tablero, casilla = solicitar_movimiento(juego)
            if accion == "reiniciar":
                juego = reiniciar_partida()
                print("\nPartida reiniciada correctamente.")
            elif accion == "menu":
                en_partida = False
            else:
                actualizar_estado(juego, tablero, casilla)
                if juego["ganador"] == "" and not juego["empate"]:
                    juego["turno"] = cambiar_turno(juego["turno"])


def ejecutar_juego():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion (1-4): ")
        if opcion == "1":
            jugar_partida()
        elif opcion == "2":
            mostrar_reglas()
            input("Presiona Enter para volver al menu principal...")
        elif opcion == "3":
            mostrar_historial()
            input("Presiona Enter para volver al menu principal...")
        elif opcion == "4":
            print("Gracias por jugar Mega Triqui. Hasta pronto.")
            break
        else:
            print("Error: opcion no valida. Ingresa 1, 2, 3 o 4.")


ejecutar_juego()
