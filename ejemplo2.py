from pr1_ula import (

    imprimir,  limpiar, leerEntrada, reproducirAudio, esperarMilisegundos
)
def main():
    limpiar()
    imprimir("Presione una tecla para reproducir audio: ")
    h = leerEntrada()
    imprimir(f"Has presionado la tecla: ({h}) ahora se reproducirá el audio")
    reproducirAudio("sonidos/avion.mp3")
    esperarMilisegundos(7000)

if __name__ == "__main__":
    main()

