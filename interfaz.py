
from logica import OPCIONES_1_A_9


def mostrar_menu():
    print("\n=========================================")
    print("               MEGA TRIQUI               ")
    print("=========================================")
    print("1. Iniciar partida (Jugador X vs Jugador O)")
    print("2. Consultar las reglas")
    print("3. Salir del programa")
    print("=========================================")


def mostrar_reglas():
    print("\n=========================================")
    print("          REGLAS DE MEGA TRIQUI          ")
    print("=========================================")
    print("1. Juegan dos personas locales: Jugador X y Jugador O (inicia X).")
    print("2. El tablero principal tiene 9 tableros pequenos de 3x3 (81 casillas).")
    print("3. Los tableros y las casillas se numeran del 1 al 9:")
    print("      1 | 2 | 3")
    print("      4 | 5 | 6")
    print("      7 | 8 | 9")
    print("4. En el primer turno, el Jugador X elige cualquier tablero y casilla.")
    print("5. La casilla que elijas determina el tablero obligatorio para el rival.")
    print("6. Si ese tablero ya fue ganado o esta lleno, el rival elige libremente.")
    print("7. Ganas un tablero pequeno al lograr 3 simbolos en linea (y queda cerrado).")
    print("8. Un tablero pequeno lleno sin ganador queda empatado (marca E).")
    print("9. Gana quien consiga 3 tableros pequenos en linea en el tablero principal.")
    print("   Si se resuelven los 9 tableros sin ganador, la partida es empate.")
    print("Durante cualquier turno puedes escribir R para reiniciar o M para menu.")
    print("=========================================\n")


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
