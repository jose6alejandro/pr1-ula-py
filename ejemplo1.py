from pr1_ula import (

    imprimir, esperarMilisegundos, limpiar, saltar,
)

def main():
    limpiar()
    imprimir("Hola desde PR1-ULA", color=7, fondo=16)
    esperarMilisegundos(2000)
    limpiar()
    saltar(2)
    imprimir("Hola desde PR1-ULA", color=16, fondo=15)
    esperarMilisegundos(2000)

if __name__ == "__main__":
    main()
