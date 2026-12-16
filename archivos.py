
from constantes import ARCHIVO_REGLAS, ARCHIVO_HISTORIAL


def mostrar_reglas(nombre_archivo=ARCHIVO_REGLAS):
    """LECTURA: muestra en pantalla el contenido de reglas.txt.

    Si el archivo no existe, avisa en vez de cerrar el programa.
    """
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
    """LECTURA: muestra las partidas guardadas en historial.txt, numeradas."""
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
    """ESCRITURA: agrega el resultado de una partida al final de historial.txt.

    El modo "a" (append) conserva lo que ya estaba escrito.
    ganador: "X", "O" o "" (cadena vacia = empate).
    """
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        if ganador == "":
            archivo.write("Empate general\n")
        else:
            archivo.write("Gano el Jugador " + ganador + "\n")
