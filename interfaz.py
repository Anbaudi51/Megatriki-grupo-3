
# ============================================================
# MODULO: interfaz.py
# RESPONSABLE: Persona 1
# DESCRIPCION: Todo lo que se DIBUJA en pantalla: el menu
#              principal y el tablero de 81 casillas.
# ============================================================

from constantes import OPCIONES_1_A_9


def mostrar_menu():
    """Imprime el menu principal con sus 4 opciones."""
    print("\n=========================================")
    print("               MEGA TRIQUI               ")
    print("=========================================")
    print("1. Iniciar partida (Jugador X vs Jugador O)")
    print("2. Consultar las reglas")
    print("3. Ver historial de partidas")
    print("4. Salir del programa")
    print("=========================================")


def mostrar_tablero(juego):
    """Dibuja los 9 tableros pequenos, el tablero principal y la guia 1-9.

    Recibe el diccionario 'juego' (ver crear_tablero en logica.py).
    Marca con *[ T# ]* el tablero obligatorio para el siguiente turno.
    """
    # --- Encabezado: turno actual o aviso de partida finalizada ---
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

    # --- Los 9 tableros pequenos, de a tres por fila grande ---
    for fila_grande in range(3):
        inicio = fila_grande * 3

        # Linea de titulos: [T1], [T2]... (con el ganador si ya se cerro)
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

        # Las 3 filas internas de cada tablero pequeno
        for fila_pequena in range(3):
            bloques_fila = []
            for col_grande in range(3):
                idx = inicio + col_grande
                tablero_actual = juego["tableros"][idx]
                base = fila_pequena * 3

                c0 = tablero_actual[base]
                c1 = tablero_actual[base + 1]
                c2 = tablero_actual[base + 2]

                # Las casillas vacias se muestran como un punto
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

    # --- Tablero principal (resumen) junto a la guia de numeros ---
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
