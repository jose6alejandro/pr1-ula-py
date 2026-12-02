from pr1_ula import (

    limpiar, reproducirAudio, lienzo
)


def main():

    limpiar()

    FRAMES: list[str] = [
    '''\
           *
          ╱ ╲    
         ╱   ╲
        ╱ o o ╲
       ╱   +   ╲
      ╱ o  *  o ╲
     ╱  +  o  +  ╲
    ╱_____________╲
          |||
          |||
    ''',
    '''\
           * 
          ╱ ╲
         ╱   ╲
        ╱ * o ╲
       ╱   +   ╲
      ╱ o  +  o ╲
     ╱  *  o  *  ╲
    ╱_____________╲
          |||
          |||
    ''',
    '''\
           *
          ╱ ╲        
         ╱   ╲
        ╱ o * ╲
       ╱   o   ╲
      ╱ +  *  + ╲
     ╱  o  +  o  ╲
    ╱_____________╲
          |||
          |||
    ''',
    ]
    reproducirAudio("sonidos/navidad.mp3")

    lienzo(
        FRAMES,
        repeticiones=4,
        velocidad=500,
        colores={
            "╱": 46,
            "╲": 46,
            "_": 46,
            "|": 46,
            "o": 196,
            "+": 15,
            "*": 226,
        },
        fondo=16,
    )

if __name__ == "__main__":
    main()