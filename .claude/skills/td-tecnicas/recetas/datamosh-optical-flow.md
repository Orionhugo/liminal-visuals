# Datamoshing on TouchDesigner, a tutorial · Neurotypique
enlace: https://www.youtube.com/watch?v=w8c33t2CgtA · 20:35 · subido 14 mar 2025 · licencia: no la menciona. El .toe exacto está en su Patreon, pero dice que es el mismo que sale siguiendo el vídeo (no hace falta pagar). Solo transcripción: no hay capturas, así que los valores son los que dice de palabra.

## Qué consigue
Un "datamosh" en tiempo real: la imagen se queda congelada y sus píxeles se arrastran siguiendo el movimiento de lo que pasa delante de la cámara, como cuando un vídeo comprimido se rompe. No toca los fotogramas del códec (I-frames y B-frames) como el datamosh clásico, pero se basa en la misma idea. De paso explica bien qué es un bucle de feedback y qué hace un Displace.

## Red completa
⚠ **Optical Flow TOP solo funciona en Windows** (sus usuarios de Mac no pudieron). Nosotros estamos en Windows, así que no hay problema.

**Parte 1 · el feedback explicado (didáctica)**
1. `videodevin1 (videodeviceinTOP)` → la webcam (⚠ no nombra el operador; dice "my webcam"). Para Liminal se cambia por un `moviefileinTOP` con vídeo propio.
2. `flip1 (flipTOP)` → **Flip X = On** (efecto espejo, solo por comodidad con la webcam).
3. `feedback1 (feedbackTOP)` ← input 0: flip1 → **Target TOP = null1** (arrastra el null al campo o escribe `null1`).
4. `transform1 (transformTOP)` ← feedback1 → Units = **Pixels** (menú junto a Translate), **Translate X = 10** (luego 5). Demuestra que dentro del bucle se desplaza 10 px **cada fotograma** y la imagen se va de la pantalla.
5. `null1 (nullTOP)` ← transform1. Fin del bucle.
6. `keyboardin1 (keyboardinCHOP)` → tecla **1** → arrastrado sobre el parámetro **Reset** (el interruptor, no el "Reset Pulse") del feedback1 como CHOP Reference. Mientras mantienes pulsado 1, el bucle se reinicia continuamente y ves la imagen en directo; al soltar, la imagen se congela dentro del bucle.

**Parte 2 · entender el Displace (didáctica)**
7. Sustituye el transform1 por `displace1 (displaceTOP)` (Insert Operator en el cable feedback → null). Input 0 = imagen fuente (los píxeles); input 1 = imagen que dice cuánto mover cada píxel.
8. `constant1 (constantTOP)` → Resolution **1280 × 720** (igual que la imagen), **Pixel Format = 32-bit float (RGBA)**, color **0.5, 0.5, 0.5** (gris medio = no mueve nada). Conectado a input 1 del displace.
   - Subir el rojo (0,501) mueve la imagen a la izquierda; bajarlo (0,499) a la derecha. Por defecto lo **vertical lo lleva el canal azul**: subirlo baja la imagen. Cambios minúsculos = desplazamientos grandes.
9. Cambia el constant por `noise1 (noiseTOP)` → Resolution **1280 × 720**, **Pixel Format = 32-bit float RGBA**, **Monochrome = Off**. "Caos instantáneo".
   - Opción A: Noise **Amplitude = 0.001**.
   - Opción B (la que elige): deja Amplitude 0.5 y baja en el displace el **Displace Weight** a **0 / 0** y súbelo hasta **0.002**.
   - Para animar el ruido: en el noise, Translate Z = `absTime.seconds` (lo dice como "abs time dot seconds"). ⚠ La guía de TD de este proyecto dice no usar `absTime.seconds`: mejor un `lfoCHOP` / `timerCHOP` o `speedCHOP` exportado.

**Parte 3 · el datamosh de verdad**
10. `opticalflow1 (opticalflowTOP)` ← flip1 (la cámara). Saca el movimiento: **rojo = horizontal, verde = vertical**, con valores negativos (de ahí los 32 bits).
11. `null2 (nullTOP)` ← opticalflow1, para mirar la textura (cuando no te mueves se ve negra).
12. `cache1 (cacheTOP)` ← opticalflow1 → **Cache Size = 2** (⚠ dice "cache size to... image"; deduzco 2), **Output Index = -1** (el fotograma anterior). Arregla el parpadeo: el Optical Flow da un fotograma negro de cada dos (se ve con un Texture 3D).
13. `comp1 (compositeTOP)` ← input 0: opticalflow1 · input 1: cache1 → **Operation = Average**. Ya no hay caídas a negro: movimiento estable.
14. `cache2 (cacheTOP)` ← comp1 → **Cache Size = 1**. Su parámetro **Active** es el "congelador": al apagarlo se queda con el último movimiento y lo repite una y otra vez. Esto es lo que da el datamosh: el mismo arrastre repetido.
15. `displace1` (el del bucle) → input 1 = **cache2**. Parámetros:
    - **Source Midpoint = 0, 0** (no 0.5, 0.5): para el Optical Flow "quieto" es negro, no gris.
    - **Horizontal Source = Red** (por defecto, bien), **Vertical Source = Green** (por defecto era Blue: hay que cambiarlo).
    - **Displace Weight** en negativo (pone un signo menos delante) porque si no el arrastre va al revés del gesto. El valor exacto (no lo dice); sube hasta que se note.
16. Optical Flow: **Threshold** (quita los movimientos pequeños/ruido; más alto = solo los grandes) y **Gamma** (cambia el punto medio, como los niveles de Photoshop; por debajo de 1 no le gusta, lo deja hacia 1).
17. `keyboardin1` (tecla 1) también va al **Active** de cache2: pulsado = todo normal; al soltar se congela imagen + movimiento.
18. Variante con dos teclas: `keyboardin2 (keyboardinCHOP)` tecla **2** → Active de cache2; la tecla 1 sigue en el Reset del feedback. Solo 2 pulsado = imagen congelada pero movimiento en vivo; soltar 2 = el movimiento también se congela; las dos a la vez y soltar = el efecto completo ("muy divertido con la mano").

## Parámetros clave para jugar
- **Displace Weight** (negativo): fuerza del arrastre. Con ruido, 0,002 ya es mucho; con optical flow, súbelo poco a poco.
- **Optical Flow Threshold**: limpia el movimiento pequeño. Alto = solo los gestos grandes arrastran.
- **Optical Flow Gamma**: alrededor de 1.
- **Cache2 Active**: congelar / descongelar el movimiento (el momento del "mosh").
- **Feedback Reset**: refrescar la imagen limpia.
- Ideas que deja abiertas: mezclar con un Composite la imagen original con la desplazada, y cambiar qué dispara el reset y la caché (no solo el teclado).

## Trucos y avisos
- Solo Windows (Optical Flow TOP).
- Todo en **32-bit float**: el optical flow y el displace trabajan con valores negativos; en 8 bits se pierden.
- El Optical Flow parpadea un fotograma negro de cada dos → cache de 1 fotograma atrás + Composite Average.
- El displace por defecto usa **Blue** para vertical; el Optical Flow va en **Green**. Error típico.
- El "punto quieto" del displace con optical flow es **0** (Source Midpoint 0,0), no 0,5.
- Un bucle de feedback = la imagen sale del null y vuelve a entrar en el feedback cada fotograma; cualquier cosa entre medias se acumula.

## Para Liminal
- **Qué sirve**: la idea de "imagen congelada que se arrastra con un movimiento grabado". Bien dosificado, es el **movimiento borroso de cuerpos** del moodboard (6, 45, 53): figuras que pasan como fantasmas y dejan estela. También sirve para un umbral que "se derrite" lentamente (puerta de luz, 55) al ritmo de un gesto.
- **Cómo**: sobre materia real tratada (vídeo propio de niebla, agua o una figura diminuta caminando), no sobre webcam. Displace Weight muy bajo para que el arrastre se note como respiración y no como glitch. Que el mosh dure 1-2 compases (1,875-3,75 s a 128 BPM) y se resetee en el compás, limpio.
- **Evitar**: el glitch agresivo de colores y bloques ("digital" y roto de más). Liminal es analógico y algo roto, no "error de ordenador". Nada de webcam ni de la cara de nadie (Hugo no sale).
- **Color**: después del displace, pasar por la cadena de película ya probada (monochrome → lookup con rampa de paleta → cross 50 %, grano y halo).
- **Audio después**: el look se diseña con teclas. Luego: el **Reset** del feedback con el `kick` de `null_golpe` cada 4 u 8 compases (un `countCHOP` o un `logicCHOP` para no resetear en cada golpe), y el **Active** de la caché con el `snare` para que el movimiento "se congele" en los golpes de caja.

## Etiquetas
feedback, distorsión, datamosh, optical flow, movimiento, estelas
