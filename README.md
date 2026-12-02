# PR1-ULA en python

`pr1-ula` es una biblioteca pequeña para practicar entrada y salida
por terminal, pausas, colores, reproducción de audio y animaciones de texto.
Sus funciones conservan nombres en español para que sea fácil leerlas y
usarlas en los ejemplos.

Esta versión de la biblioteca esta orientada a la programación en python y está formada por el módulo `pr1_ula.py`. Los programas de ejemplo
se ejecutan desde este directorio y lo importan con `from pr1_ula import ...`.

## Requisitos e instalación

- Python 3.10 o posterior.
- Una terminal compatible con secuencias ANSI para mostrar colores y limpiar la
  pantalla.
- `pygame-ce`, necesario para reproducir audio.

Abre una terminal en la carpeta del proyecto e instala la dependencia:
```sh
python -m pip install -r requirements.txt
```

No es necesario instalar el proyecto como paquete: los scripts pueden importar
`pr1_ula.py` porque están en la misma carpeta. Para reproducir los ejemplos,
ejecútalos desde esa carpeta:

```powershell
python ejemplo1.py
```
## Prototipos de las funciones

Los prototipos muestran los parámetros y valores de retorno de cada función.
Los argumentos con valor predeterminado son opcionales.

### Terminal y colores

```python
imprimir(
    texto: str,
    color: int | None = None,
    fondo: int | None = None,
) -> None

saltar(lineas: int = 1) -> None
espaciar(espacios: int) -> None
limpiar() -> None
```

- `imprimir` escribe texto sin añadir un salto de línea. `color` cambia el
  color del texto y `fondo` el color de fondo. Ambos aceptan códigos ANSI del
  1 al 255; si se omiten, se conserva el color normal de la terminal.
- `saltar` escribe la cantidad indicada de saltos de línea.
- `espaciar` escribe espacios en la línea actual.
- `limpiar` borra la pantalla y lleva el cursor al inicio.

Por ejemplo:

```python
imprimir("Hola, PR1-ULA", color=46, fondo=16)
saltar(1)
```

### Entrada y pausas

```python
leerEntrada(tipo: str = "texto") -> str | int | bool | float
esperarMilisegundos(milisegundos: int) -> None
```

`leerEntrada` lee una línea desde el teclado y la convierte según `tipo`:

| `tipo` | Resultado |
| --- | --- |
| `"texto"` | La línea ingresada como `str` (predeterminado). |
| `"entero"` | Un número entero (`int`). |
| `"real"` | Un número decimal (`float`). |
| `"booleano"` | `True` o `False`; acepta `verdadero/falso`, `sí/no`, `true/false` y `1/0`. |
| `"caracter"` | Un único carácter (`str`). |

Si el valor no corresponde al tipo solicitado, la función produce un error
descriptivo. `esperarMilisegundos` pausa el programa el número indicado de
milisegundos; el valor no puede ser negativo.

```python
imprimir("¿Cuántos años tienes? ")
edad = leerEntrada("entero")
imprimir(f"Edad ingresada: {edad}")
```

### Números aleatorios

```python
generarAleatorio(minimo: int, maximo: int) -> int
```

Genera un número entero aleatorio dentro del rango indicado, incluyendo ambos
extremos. Los límites deben ser enteros y `minimo` no puede ser mayor que
`maximo`.

```python
numero = generarAleatorio(1, 6)  # Simula el resultado de un dado
```

### Audio

```python
reproducirAudio(archivo: str) -> None
detenerAudio(archivo: str) -> None
```

`reproducirAudio` inicia la reproducción sin detener el resto del programa. La
ruta puede ser absoluta o relativa al directorio desde donde se ejecuta Python.
`detenerAudio` detiene el audio activo si se le pasa la misma ruta. Los archivos
de audio de los ejemplos están dentro de `sonidos`.

```python
reproducirAudio("sonidos/avion.mp3")
esperarMilisegundos(7000)
detenerAudio("sonidos/avion.mp3")
```

### Animación de texto

```python
lienzo(
    frames: Sequence[str],
    repeticiones: int = 1,
    velocidad: int = 500,
    colores: dict[str, int] | None = None,
    fondo: int | None = None,
) -> None
```

- `frames` es una secuencia no vacía de dibujos; cada dibujo es una cadena de
  texto multilínea.
- `repeticiones` indica cuántas veces se reproduce la secuencia y debe ser
  mayor que cero.
- `velocidad` es la pausa entre cuadros, en milisegundos.
- `colores` asigna un color ANSI a cada símbolo de un carácter, por ejemplo
  `{"*": 226, "o": 196}`.
- `fondo` es opcional y acepta un código ANSI del 1 al 255.

```python
frames = [
    " o \n/|\\\n/ \\",
    "\\o/\n | \n/ \\",
]

lienzo(
    frames,
    repeticiones=3,
    velocidad=400,
    colores={"o": 226},
    fondo=16,
)
```

## Qué muestra cada ejemplo

### `ejemplo1.py`: texto, colores y pausas

Limpia la terminal, imprime un saludo con distintos colores de texto y fondo,
espera dos segundos entre mensajes y utiliza `saltar` para separar el contenido.
Es el ejemplo más corto para probar la salida por terminal.

### `ejemplo2.py`: entrada del usuario y audio

Muestra una pregunta, espera una línea de texto mediante `leerEntrada` y
reproduce `sonidos/avion.mp3`. Después espera siete segundos. La ruta del audio
es relativa a la carpeta del proyecto, así que ejecuta el script desde esa
carpeta.

### `ejemplo3.py`: animación, colores y audio

Define `FRAMES` como una lista de dibujos multilínea y los reproduce con
`lienzo`. El diccionario `colores` asigna colores a los caracteres del dibujo;
`fondo` establece el color del lienzo. También inicia
`sonidos/navidad.mp3`. Puedes modificar los dibujos, los colores, la velocidad
y el número de repeticiones para crear tu propia animación.

# Referencia
    PR1-ULA, Una biblioteca amistosa para un curso introductorio de programación - https://github.com/perezj89/pr1-ula