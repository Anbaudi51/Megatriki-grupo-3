from logica import (
    crear_tablero,
    reiniciar_partida,
    actualizar_estado,
    cambiar_turno
)

from interfaz import (
    mostrar_menu,
    mostrar_reglas,
    mostrar_tablero
)

from movimientos import solicitar_movimiento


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
        opcion = input("Selecciona una opcion (1-3): ")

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
            print("Error: opcion no valida. Ingresa 1, 2 o 3.")


if _name_ == "_main_":
    ejecutar_juego()