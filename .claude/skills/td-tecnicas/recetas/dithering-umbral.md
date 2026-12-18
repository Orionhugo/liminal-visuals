# Dithering / Bayer matrix ("dither ring", efecto de píxel) · canal (no consta: sin video.info.json; el autor menciona su tutorial anterior de un secuenciador, su Patreon y su Discord)
enlace: https://www.youtube.com/watch?v=nOYQGxdpYgw · ~20:30 (según los subtítulos) · licencia: no la menciona. El .toe estará en su Patreon ("el mismo archivo, sin valor añadido"); los números de la matriz están en la descripción del vídeo (no la tenemos). Transcripción sin marcas de tiempo, sin capturas.

## Qué consigue (2-3 frases, en llano)
Convierte una imagen en gris a solo blanco y negro con un patrón de puntitos ordenados (dithering, como las impresoras antiguas o los juegos de 8 bits), sin perder la sensación de grises desde lejos. El truco: comparar cada píxel de la imagen con un píxel de una "imagen umbral" (la matriz de Bayer de 8×8 repetida) usando el modo Hard Mix del composite. Cambiando esa imagen umbral por ruido o rampas sacas tus propios filtros.

## Red completa
### 0 · Entender el principio (demostración)
1. `noise1 (noiseTOP)` → imagen de prueba.
2. `thresh1 (thresholdTOP)` ← noise1. Threshold 0.5 por defecto: lo que está por debajo se vuelve transparente, lo de encima blanco. Prueba 0.1 y 0.789.
3. `comp1 (compositeTOP)` ← noise1 + `const1 (constantTOP)`. **Operation = Hard Mix**. Sin segunda entrada da error "not enough sources specified". Con un constant a 0.5 hace lo mismo que el threshold (quizá invertido en blanco/negro).
4. Clave: Hard Mix compara **píxel a píxel**: cada píxel de la segunda imagen es el umbral de ese píxel de la primera (más claro que él → blanco; más oscuro → negro). Cambiar el constant por un `ramp1 (rampTOP)` (arrastrar hasta que el cable se ponga amarillo) y bajar su Period: de lejos ya recrea los grises.

### 1 · La matriz de Bayer como textura
5. `text1 (textDAT)` → pegar los números de la matriz de Bayer (de la descripción del vídeo). Activar el operador (tecla A o el "+") para escribir dentro.
6. `convert1 (convertDAT)` ← text1. Una fila por línea; **Split Cells at = espacio** (" ", no dejarlo vacío) → tabla de 8×8.
7. `datto1 (dattoCHOP)` ← convert1. **Output = Channel per Row**, **First Row is = Values**, **First Column is = Values** (si no, se pierde una fila).
8. `chopto1 (choptoTOP)` ← datto1. Sale la matriz de 8×8 píxeles. En Common: **Viewer Smoothness = Nearest Pixel** (si no, se ve borrosa al verla).
9. `n (constantCHOP)` → `null1 (nullCHOP)`: canal `chan1` = **16** = cuántas veces se repite la matriz (16 × 8 = 128). Usar potencias de 2.
10. `fit_bayer (fitTOP)` ← chopto1. Resolución = `op('null1')['chan1'] * op('chopto1').width` (ancho) y lo mismo con height → **128 × 128** (él escribe "16 * 8" y luego lo hace con referencias para que sea "responsive"). Filtro **Nearest Pixel**.
11. `transform_bayer (transformTOP)` ← fit_bayer. **Scale = 1/op('null1')['chan1']** (1/16) en X e Y: un píxel de la matriz = un píxel real. Página **Tile: Extend = Repeat**, para que la matriz rellene todo en vez de dejar bordes negros. Resultado: 128 × 128 con la matriz repetida.

### 2 · La imagen y el dither
12. `noise2 (noiseTOP)` → imagen a tratar, **1280 × 1280**, Harmonics bajados (más suave). (Luego se cambia por vídeo, webcam, tipografía...)
13. `fit_img (fitTOP)` ← noise2. Copia y pega del fit_bayer: **misma resolución que la matriz** (clave).
14. `comp_dither (compositeTOP)` ← input 0 = fit_img, input 1 = transform_bayer. **Operation = Hard Mix**. Common: **Input Smoothness / filtro = Nearest Pixel** ("en la página Common del comp, pixel").
15. Animar el ruido: Translate con `absTime.seconds` ("el de siempre"). → ya tienes un shader de dithering.

### 3 · Variante con ruido como matriz
16. Duplicar un noise con **Period muy pequeño**, resolución 1280 × 1280 → hard mix con la imagen. Vale cualquier textura que de lejos sea gris medio y tenga grises más o menos lineales; también una rampa de period pequeño.

### Matriz de Bayer 8×8 estándar (referencia, NO leída del vídeo)
La del vídeo está en su descripción. La matriz de Bayer 8×8 estándar es esta (valores 0-63; ⚠ hay que dividirlos entre 64 para que vayan de 0 a 1, porque en TD 1 = blanco):
```
 0 32  8 40  2 34 10 42
48 16 56 24 50 18 58 26
12 44  4 36 14 46  6 38
60 28 52 20 62 30 54 22
 3 35 11 43  1 33  9 41
51 19 59 27 49 17 57 25
15 47  7 39 13 45  5 37
63 31 55 23 61 29 53 21
```

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- `chan1` del constant (16): tamaño del patrón. Con 32 en vez de 16 se rompe si no cuadra 1:1 ("estiramientos raros").
- La textura umbral: Bayer (ordenado, retro), ruido de period pequeño (orgánico, tipo grano), rampa (líneas).
- Resolución de trabajo: cuadrada y potencia de 2 (128, 1280×1280 en el ejemplo).
- Harmonics/Period del ruido de la imagen: lo suave que es la imagen de base.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- Imprescindible: **la imagen y la matriz con la misma resolución** y relación 1:1 de píxeles; si no, los píxeles no casan.
- Trabajar en resolución cuadrada y recortar después si hace falta otro formato.
- Nearest Pixel en el fit, en el visor del chopto y en el composite; si no, interpola y se pierde el patrón.
- En dattoCHOP: First Column is = Values (si no, pierdes una fila).
- Hard Mix con un constant = threshold; con una textura = threshold distinto en cada píxel.
- Para animar evita `absTime.seconds` si vas a grabar fuera de tiempo real (mejor un CHOP de tiempo).

## Para Liminal
- Encaje medio. El dithering Bayer puro es retro-digital (8 bits), que no es Liminal. Pero la versión con **ruido de period pequeño como matriz** da un "grano duro" que parece impresión, fotocopia o xilografía: encaja con lo "hecho a mano" del bloque selva (collage, textil, xilografía: selva 2, 6, 7) y con el negativo/solarizado (3, 12).
- Uso Liminal: dither con ruido sobre la imagen de arquitectura o niebla, y luego colorear el blanco y el negro con dos colores de la paleta (blanco = crema `#d9d3bf` o ámbar `#cb8a2c`, negro = verde tinta `#1d2823`) mediante lookup. A resolución alta (patrón fino) y con poca presencia, mezclado con el original, para que se "sienta" y no se detecte.
- Evitar: patrón Bayer grande y visible (pixel art), blanco y negro puro.
- Audio después: cambiar la textura umbral (subir su brillo) con el bombo hace que la imagen "se encienda" en puntos; o la mezcla dither/original respirando a 2 compases.

## Etiquetas
textura, dithering, píxel, umbral, hard mix, DAT-CHOP-TOP
