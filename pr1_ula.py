import math
import os
import random
import time
from collections.abc import Sequence
from pathlib import Path


_audio_actual: Path | None = None


def _obtener_pygame():
    try:
        os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
        import pygame
    except ImportError as error:
        raise ImportError(
            "La reproducción de audio necesita pygame-ce. "
            "Instala las dependencias con 'pip install -r requirements.txt'."
        ) from error
    return pygame


def imprimir(
    texto: str,
    color: int | None = None,
    fondo: int | None = None,
) -> None:
    """Imprime texto con colores ANSI opcionales para texto y fondo."""
    if not isinstance(texto, str):
        raise TypeError("texto debe ser una cadena")
    estilos = []
    if color is not None:
        if not isinstance(color, int) or isinstance(color, bool):
            raise TypeError("color debe ser un entero")
        if not 1 <= color <= 255:
            raise ValueError("color debe estar entre 1 y 255")
        estilos.append(f"\033[38;5;{color}m")
    if fondo is not None:
        if not isinstance(fondo, int) or isinstance(fondo, bool):
            raise TypeError("fondo debe ser un entero")
        if not 1 <= fondo <= 255:
            raise ValueError("fondo debe estar entre 1 y 255")
        estilos.append(f"\033[48;5;{fondo}m")
    if estilos:
        texto = f"{''.join(estilos)}{texto}\033[0m"
    print(texto, end="", flush=True)


def saltar(lineas: int = 1) -> None:
    """Imprime la cantidad indicada de saltos de línea."""
    if not isinstance(lineas, int) or isinstance(lineas, bool):
        raise TypeError("lineas debe ser un entero")
    if lineas < 0:
        raise ValueError("lineas no puede ser negativo")
    print("\n" * lineas, end="", flush=True)


def espaciar(espacios: int) -> None:
    """Imprime la cantidad indicada de espacios."""
    if not isinstance(espacios, int) or isinstance(espacios, bool):
        raise TypeError("espacios debe ser un entero")
    if espacios < 0:
        raise ValueError("espacios no puede ser negativo")
    print(" " * espacios, end="", flush=True)


def leerEntrada(tipo: str = "texto") -> str | int | bool | float:
    """Lee una línea y la convierte al tipo indicado."""
    if not isinstance(tipo, str):
        raise TypeError("tipo debe ser una cadena")

    tipo = tipo.strip().lower()
    tipos_validos = ("texto", "entero", "booleano", "real", "caracter")
    if tipo not in tipos_validos:
        raise ValueError(
            "tipo debe ser texto, entero, booleano, real o caracter"
        )

    entrada = input()
    if tipo == "texto":
        return entrada
    if tipo == "entero":
        try:
            return int(entrada.strip())
        except ValueError as error:
            raise ValueError(
                f"Se esperaba un entero; se recibió {entrada!r}"
            ) from error
    if tipo == "booleano":
        valores_booleanos = {
            "verdadero": True,
            "true": True,
            "si": True,
            "sí": True,
            "1": True,
            "falso": False,
            "false": False,
            "no": False,
            "0": False,
        }
        valor = entrada.strip().lower()
        if valor not in valores_booleanos:
            raise ValueError(
                "Se esperaba verdadero/falso, si/no, true/false o 1/0"
            )
        return valores_booleanos[valor]
    if tipo == "real":
        try:
            valor_real = float(entrada.strip())
        except ValueError as error:
            raise ValueError(
                f"Se esperaba un número real; se recibió {entrada!r}"
            ) from error
        if not math.isfinite(valor_real):
            raise ValueError("El número real debe ser finito")
        return valor_real

    if len(entrada) != 1:
        raise ValueError(
            f"Se esperaba un solo carácter; se recibieron {len(entrada)}"
        )
    return entrada


def generarAleatorio(minimo: int, maximo: int) -> int:
    """Genera un entero aleatorio entre minimo y maximo, ambos incluidos."""
    if not isinstance(minimo, int) or isinstance(minimo, bool):
        raise TypeError("minimo debe ser un entero")
    if not isinstance(maximo, int) or isinstance(maximo, bool):
        raise TypeError("maximo debe ser un entero")
    if minimo > maximo:
        raise ValueError("minimo no puede ser mayor que maximo")
    return random.randint(minimo, maximo)


def esperarMilisegundos(milisegundos: int) -> None:
    
    """Espera la cantidad indicada de milisegundos."""
    if not isinstance(milisegundos, int) or isinstance(milisegundos, bool):
        raise TypeError("milisegundos debe ser un entero")
    if milisegundos < 0:
        raise ValueError("milisegundos no puede ser negativo")
    time.sleep(milisegundos / 1000)


def limpiar() -> None:
    """Limpia la pantalla de la terminal y mueve el cursor al inicio."""
    print("\033[2J\033[H", end="", flush=True)


def _imprimir_con_colores(
    lineas: Sequence[str],
    colores: dict[str, int],
    fondo: int | None,
) -> None:
    partes: list[str] = []
    for indice, linea in enumerate(lineas):
        color_actual: int | None = None
        if fondo is not None:
            partes.append(f"\033[48;5;{fondo}m")
        for caracter in linea:
            color = colores.get(caracter)
            if color != color_actual:
                if color is None:
                    partes.append("\033[39m")
                else:
                    partes.append(f"\033[38;5;{color}m")
                color_actual = color
            partes.append(caracter)
        partes.append("\033[0m")
        if indice < len(lineas) - 1:
            partes.append("\n")
    print("".join(partes), end="", flush=True)


def lienzo(
    frames: Sequence[str],
    repeticiones: int = 1,
    velocidad: int = 500,
    colores: dict[str, int] | None = None,
    fondo: int | None = None,
) -> None:
    """Reproduce dibujos coloreados sobre un fondo de lienzo opcional."""
    if isinstance(frames, (str, bytes)) or not isinstance(frames, Sequence):
        raise TypeError("frames debe ser una secuencia de dibujos")
    if not frames:
        raise ValueError("frames no puede estar vacio")
    if not isinstance(repeticiones, int) or isinstance(repeticiones, bool):
        raise TypeError("repeticiones debe ser un entero")
    if repeticiones < 1:
        raise ValueError("repeticiones debe ser mayor que cero")
    if not isinstance(velocidad, int) or isinstance(velocidad, bool):
        raise TypeError("velocidad debe ser un entero en milisegundos")
    if velocidad < 0:
        raise ValueError("velocidad no puede ser negativa")
    if fondo is not None:
        if not isinstance(fondo, int) or isinstance(fondo, bool):
            raise TypeError("fondo debe ser un entero")
        if not 1 <= fondo <= 255:
            raise ValueError("fondo debe estar entre 1 y 255")
    if colores is not None:
        if not isinstance(colores, dict):
            raise TypeError(
                "colores debe ser un diccionario de simbolos y codigos"
            )
        for simbolo, color in colores.items():
            if not isinstance(simbolo, str) or len(simbolo) != 1:
                raise ValueError("cada clave de colores debe ser un solo simbolo")
            if not isinstance(color, int) or isinstance(color, bool):
                raise TypeError("cada color debe ser un entero")
            if not 1 <= color <= 255:
                raise ValueError("cada color debe estar entre 1 y 255")

    frames_validados: list[list[str]] = []
    for frame in frames:
        if not isinstance(frame, str):
            raise TypeError("cada frame debe ser un dibujo de texto")
        lineas = frame.splitlines()
        if not lineas:
            raise ValueError("cada frame debe contener un dibujo")
        frames_validados.append(lineas)

    alto = max(len(lineas) for lineas in frames_validados)
    ancho = max(len(linea) for lineas in frames_validados for linea in lineas)
    if ancho == 0:
        raise ValueError("los dibujos no pueden estar vacios")
    frames_lienzo = [
        [linea.ljust(ancho) for linea in lineas]
        + [" " * ancho] * (alto - len(lineas))
        for lineas in frames_validados
    ]

    for _ in range(repeticiones):
        for lineas in frames_lienzo:
            limpiar()
            _imprimir_con_colores(lineas, colores or {}, fondo)
            esperarMilisegundos(velocidad)


def reproducirAudio(archivo: str) -> None:
    """Inicia la reproducción sin bloquear las instrucciones siguientes."""
    global _audio_actual
    if not isinstance(archivo, str) or not archivo.strip():
        raise ValueError("archivo debe ser una ruta no vacía")
    ruta = Path(archivo).expanduser()
    if not ruta.is_file():
        raise FileNotFoundError(f"No existe el archivo de audio: {ruta}")

    pygame = _obtener_pygame()
    if not pygame.mixer.get_init():
        pygame.mixer.init()
    _audio_actual = None
    pygame.mixer.music.load(str(ruta))
    pygame.mixer.music.play()
    _audio_actual = ruta.resolve()


def detenerAudio(archivo: str) -> None:
    """Detiene el audio activo si coincide con el archivo indicado."""
    global _audio_actual
    if not isinstance(archivo, str) or not archivo.strip():
        raise ValueError("archivo debe ser una ruta no vacía")
    if _audio_actual is None:
        return
    ruta = Path(archivo).expanduser().resolve()
    if ruta != _audio_actual:
        raise ValueError("el archivo indicado no es el audio actual")

    pygame = _obtener_pygame()
    pygame.mixer.music.stop()
    _audio_actual = None
