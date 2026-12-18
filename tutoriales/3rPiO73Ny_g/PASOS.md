# CRT/analog distorted TV screen effect (touchdesigner tutorial) · phase space
enlace: https://www.youtube.com/watch?v=3rPiO73Ny_g · 26:30 · publicado 8 dic 2023 · licencia: no la menciona. El .toe se vende en Gumroad (phasespace.gumroad.com); el vídeo de ejemplo es de Pexels.
Material estudiado: solo la transcripción (no hay `video.mp4` ni capturas). **Ojo:** el autor habla poco y trabaja en silencio largos ratos (huecos de 20-70 s en los subtítulos), así que muchos valores no se dicen. Lo deducido va con ⚠.

## Qué consigue (2-3 frases, en llano)
Convierte cualquier vídeo en la pantalla de una tele vieja de tubo: la imagen se rehace con miles de hexágonos diminutos rojos, verdes y azules (como los fósforos de una CRT), con las columnas desplazadas, la pantalla abombada, brillo que "sale" del cristal, ruido de señal y franjas horizontales que tuercen la imagen como una señal analógica mala.

## Red completa

### A · Entrada (00:25 – 01:10)
1. `constant_res (constantCHOP)` → la resolución del proyecto (⚠ canales de ancho y alto; valores no los dice).
2. `moviefilein1 (moviefileinTOP)` → el vídeo (sirve cualquier red tuya). Resolución = la del constant (⚠ referenciada). `Pixel Format` = **32-bit float**.

### B · El efecto principal, dentro de un `base_crt (baseCOMP)` (01:10 – 17:50)
3. `in1 (inTOP)` → entra el vídeo.
4. `res1 (resolutionTOP)` → resolución = la de la entrada **× 0.85** (⚠ por expresión del tipo `op('in1').width * 0.85`). Un poco menos que la entrada: cada píxel de aquí será un hexágono.
5. Separar los canales: tres `channelmixTOP` desde `res1`:
   - `chmix_r` → deja solo el rojo: celdas de verde y azul a **0**.
   - `chmix_g` → celdas de rojo y azul a **0**.
   - `chmix_b` → celdas de rojo y verde a **0**.
   Cada uno a un null: `red`, `green`, `blue (nullTOP)`. Guardan cuánto tiene que brillar cada punto de su color.
6. Posición de cada punto en 2D: el **rojo = horizontal** y el **verde = vertical** (⚠ no se ve con qué; lo normal es un `rampTOP` horizontal para el rojo y uno vertical para el verde, a la resolución de `res1`).
7. `math_x (mathTOP)` → Range: de **0–1** a **0 – (ancho de la entrada / 1000)** (⚠ la expresión literal no se ve; dice "input width divided by a thousand").
8. `math_y (mathTOP)` → igual con el **alto / 1000**.
9. `reorder1 (reorderTOP)` → junta el rojo de `math_x` y el verde de `math_y` en una sola textura.
10. (Más tarde, paso 19) un `compositeTOP` en Add que suma el desplazamiento de columnas.
11. `pos (nullTOP)` → "pos", la posición.
12. `circle1 (circleSOP)` → `Divisions` = **6** (hexágono).
13. `transform1 (transformSOP)` → `Uniform Scale` = "muy pequeño" (no lo dice).
14. `geo_r (geometryCOMP)` → dentro, el círculo y el transform. Página Instance: **Instancing On**, `Translate OP` = `pos`, `Translate X` = **r**, `Translate Y` = **g**. Instance 2: `Color OP` = `red`, color **r / g / b**.
15. `geo_g`, `geo_b` → copias con `Color OP` = `green` y `blue`.
16. `render_r`, `render_g`, `render_b (renderTOP)` → uno por geo, **por separado**. Resolución puesta a mano (se le olvida al principio; ⚠ valor no lo dice, la de la entrada). `cam1 (cameraCOMP)` y `light1 (lightCOMP)` compartidos.
17. `comp_rgb (compositeTOP)` → `Operation` = **Screen** de los tres renders.
18. `cam1` → `Projection` = **Orthographic**. `zoom (constantCHOP)` → referenciado en el `Ortho Width` de la cámara. Al moverlo se ve la rejilla.
   Desplazamiento rojo/azul: ahora los tres hexágonos están uno encima de otro. Se mueve **el rojo un poco a la izquierda y el azul un poco a la derecha** (como una CRT): un valor referenciado y, en el otro, el mismo **× −1** (igual y opuesto). ⚠ No se ve dónde (probablemente en el Translate X de `geo_r` y `geo_b`).
19. Desplazar una de cada dos columnas en vertical:
   - `pattern1 (patternCHOP)` → `Type` = **Square** · `Length` = el **ancho en píxeles** (de `res1`) · `Number of Cycles` = **la mitad** de eso (⚠ por expresión).
   - `choptotop1 (choptoTOP)` → `Pixel Format` = **32-bit**.
   - `chmix_offset (channelmixTOP)` → pasa el dato al canal **G** (para mover en vertical, no en horizontal).
   - `fit_offset (fitTOP)` → de 1 píxel de alto al **alto** de la resolución. Se ven franjas verticales alternas negras y verdes.
   - `level_offset (levelTOP)` → `Brightness` = **0.003** (ese valor es el tamaño del desplazamiento).
   - `comp_offset (compositeTOP)` → `Operation` = **Add** con la posición (`reorder1`), antes de `pos`.
   Por qué hexágonos y no rectángulos: con rectángulos, al alejarse, salían patrones de interferencia (moiré) feos; probó formas y desplazamientos hasta dar con esto.
20. Parámetros propios del base (Customize Component): **Zoom, Density, Scale, Horizontal offset, Vertical offset**, enlazados (copiar parámetro → pegar referencia) donde tocan. ⚠ No dice cada uno a qué va; lógico: Zoom → `zoom`; Density → el 0.85 de `res1`; Scale → el `Uniform Scale`; Horizontal offset → el desplazamiento rojo/azul; Vertical offset → el `Brightness` 0.003.

### C · Posproducción (17:50 – 22:00)
21. `noise_señal (noiseTOP)` → `Type` = **Random** · `Seed` = `absTime.seconds` (cambia cada frame) · resolución puesta · `Monochrome` = **Off** · `Amplitude` = **0.06**.
22. `comp_ruido (compositeTOP)` → `Operation` = **Add** (ruido sobre el CRT).
23. `lensdistort1 (lensdistortTOP)` → "más o menos **3**" (⚠ no dice qué parámetro). Abomba la imagen como una pantalla de tubo.
24. `bloom1 (bloomTOP)` → "parte muy importante: la luz que sale de la pantalla" (valores no los dice).
25. `transform_bg (transformTOP)` → para quitar otra vez la transparencia (⚠ fondo con alfa 1).
26. Suavizar sin perder nitidez: `blur1 (blurTOP)` sobre la imagen (valor no lo dice) + la imagen **sin blur** pasada por `level_op (levelTOP)` con la `Opacity` bajada (valor no lo dice) y puesta **encima** con un `compositeTOP` (⚠ operación no la dice; Over). Suaviza sin quitar toda la nitidez.
27. "RGB delay": un retraso entre canales, "lo pongo muy bajo" (⚠ no dice el operador; en TD suele hacerse con un `cacheselectTOP`/`timemachineTOP` por canal o un componente de la Palette).

### D · Distorsión y líneas de barrido (22:00 – 25:15)
Se puede poner **antes o después** del efecto CRT. Él lo pone después (menos lógico físicamente, pero le gusta más).
28. `displace1 (displaceTOP)` → `Extend` = **Mirror** · `Displace Weight` = **10** (⚠ "like 10"; él no explica la escala).
29. `noise_a (noiseTOP)` → resolución puesta · `Pixel Format` 32-bit · `Monochrome` = **On** · parámetros "los ajusto" (no los dice) · movimiento en **y** y **z** (Translate y/z animados; valores no los dice) · `Scale X` = **0.17** → franjas horizontales.
30. `noise_b (noiseTOP)` → copia con "algunas cosas cambiadas" (no dice cuáles).
31. `comp_avg (compositeTOP)` → `Operation` = **Average** de los dos ruidos.
32. `slope1 (slopeTOP)` → `Strength` ≈ **3** → al input 1 de `displace1`. El slope convierte el ruido en direcciones de empuje.
   Ajustes: parámetros del ruido (estilos distintos), fuerza, y si afecta en vertical, horizontal o ambos.
33. Final: comenta que suele tratar antes la entrada con mosaico (tiling) y bucles de feedback (no lo enseña).

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- `res1` × 0.85 (Density): cuántos hexágonos. Menos = celdas más grandes y legibles.
- `zoom` (Ortho Width): lo cerca que ves la rejilla.
- `transform1` Uniform Scale: tamaño del hexágono (huecos negros entre puntos).
- Desplazamiento rojo/azul: separación de color.
- `level_offset` Brightness (0.003): desfase entre columnas.
- `noise_señal` Amplitude (0.06): nieve de la señal. 0.02-0.1.
- `lensdistort1` (~3): curvatura de la pantalla.
- `bloom1`: brillo del cristal.
- `noise_a` Scale X (0.17) y velocidad en y: grosor y velocidad de las franjas. `slope1` Strength (3) y `displace1` Weight (10): fuerza de la torcedura.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- 32-bit float en el vídeo de entrada, en el `choptoTOP` y en los ruidos de distorsión: son datos de posición, no imagen.
- **Tres renders separados** + Screen: así los colores se suman como luz.
- Hexágonos en vez de rectángulos para evitar el moiré al alejar.
- Hay que poner la resolución de los render a mano (se le olvida).
- Rendimiento: tres geometrías instanciadas con tantos puntos como píxeles de `res1`. Con 1280×1280 × 0.85 son ~1,2 millones de hexágonos por color: pesado. Bajar Density si va lento.
- Licencia gratis: todo a 1280 como máximo.
- `Seed = absTime.seconds`: en nuestro proyecto, mejor `absTime.frame` o un `timerCHOP` para que la grabación sea reproducible.
- Muchos valores no se dicen: el .toe está en Gumroad (de pago).

## Para Liminal
- **Encaje parcial.** La CRT con píxeles RGB visibles es la nostalgia de "tele de los 90", más tecnológica que el moodboard (que es **película**: grano, viñeta, negros con color, punto 6). Una rejilla de hexágonos RGB entera se lee como "efecto retro" y roza lo "cinematic de plantilla" del BANNED.
- **Qué sí sirve, por partes:**
  - El **bloque D** (dos ruidos estirados en X 0.17 → average → slope → displace en Mirror): una señal que respira y tuerce la imagen en franjas horizontales. Muy útil para el **agua y los reflejos** (punto 5: charcas, lago nocturno) y para la "niebla que respira" de la tabla del moodboard, con un Displace Weight mucho más bajo y lento.
  - El **suavizado del paso 26** (blur + original con opacidad encima): halo suave sin perder detalle, como en una lente vieja.
  - El **bloom + lens distort** leve: luz que sale del cristal (la luz sale de la arquitectura, punto 2), viñeta curva.
  - El ruido de señal Add a 0.03-0.06 se parece a nuestro grano de color, pero el nuestro (Xtal) ya está aplicado.
  - La rejilla CRT solo como **momento** (un fallo de 3 frames, una "transmisión" que se cuela, en línea con `TRANSMISSION_003`), con Density muy alta para que casi no se vea, y teñida con la paleta (ámbar/verde vidrio) en vez de RGB puro.
- **Qué evitar:** RGB puro saturado, aberración cromática fuerte (suena a glitch de stock), torcedura rápida.
- **Audio, después:** diseñar primero sin audio. Luego el `null_golpe` puede subir un instante el `Displace Weight` o el Amplitude del ruido (el fallo de luz de 3 frames de la receta v2) y el bloom con el golpe (la luz que se enciende). La deriva de las franjas, a tempo: un ciclo por compás (1,875 s a 128 BPM).

## Etiquetas
distorsión, textura, analógico, pantalla CRT, instancing, luz (bloom), color (RGB), señal/scanlines
