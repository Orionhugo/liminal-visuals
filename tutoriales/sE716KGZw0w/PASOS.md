# morphing particles and pointclouds in touchdesigner using TOPs · wxll
enlace: https://www.youtube.com/watch?v=sE716KGZw0w · 27:52 · publicado 6 jul 2026 · licencia: no la menciona. **Los archivos .ply del tutorial y la parte de posproducción del vídeo de demo están en su Patreon** (de pago). El morph en sí se explica entero en el vídeo.
Material estudiado: solo la transcripción (no hay `video.mp4` ni capturas). Lo que no se dice en voz alta va marcado con ⚠.

## Qué consigue (2-3 frases, en llano)
Dos modelos 3D hechos de puntos (en el vídeo, un dragón y una mariposa) que se transforman el uno en el otro. Mientras mantienes pulsada una tecla, los puntos se van desordenando despacio como una explosión; al soltarla, cada punto vuela a su sitio en el otro modelo y recoge su color. Todo se hace con texturas (TOPs): cada píxel guarda la posición o el color de un punto.

## Red completa

### A · Posición de cada modelo (01:00 – 05:20)
Para cada nube de puntos (se copia la cadena entera y se cambia el archivo):
1. `pointfilein1 (pointfileinTOP)` → `File` = el .ply. En los canales rojo, verde y azul elige el que corresponda: según el archivo serán **X, Y, Z** (o los nombres que traiga). No todos los archivos traen las mismas opciones.
2. `pointtransform1 (pointtransformTOP)` → para escalar y girar todos los puntos. Más tarde (23:10) lo usa para cambiar el ángulo: rotaciones de "90, y otros 90" en algún eje (⚠ ejes no los dice; "no hay ciencia, juega hasta que te guste").
3. `fit_2x (fitTOP)` → Common → `Output Resolution` = **2X**. Ahora hay más de un millón de píxeles (puntos).
4. `fit_lim (fitTOP)` → Common → `Output Resolution` = **Limit Resolution**, **800 × 800** → **640.000 puntos**. Baja si tu PC no puede; sube si puede.
   En los dos fit: `Input Smoothness` = **Nearest Pixel** y `Viewer Smoothness` = **Nearest Pixel** (los puntos salen nítidos).
   **Por qué:** el primer modelo tenía 403.225 puntos y el segundo menos (~239.000). Para el morph, el punto nº N de un modelo tiene que tener un punto nº N en el otro; si no existe, el efecto no funciona. Los dos fit dejan **todas las nubes con el mismo número de puntos**, sean grandes o pequeñas.

### B · Color de cada modelo (05:25 – 07:00)
5. `pointfileselect1 (pointfileselectTOP)` → arrastra encima el `pointfilein1` (lo referencia). Canales = **red, green, blue** del archivo.
6. `math_col (mathTOP)` → **dividir entre 127** (⚠ el parámetro exacto no se ve; p. ej. multiplicar por 1/127). Si está bien, el modelo sale rojo. Motivo: el archivo no guarda el color entre 0 y 1.
7. `fit_2x` + `fit_lim` (copias de los de arriba, mismos ajustes) → 640.000 píxeles.
   Copiar el bloque para el segundo modelo.

### C · Cambiar de modelo (07:00 – 09:50)
8. `switch_pos (switchTOP)` → input 0 = posición modelo 1, input 1 = posición modelo 2.
9. `switch_col (switchTOP)` → input 0 = color modelo 1, input 1 = color modelo 2.
   En los dos: **`Blend between Inputs` = On**. Con valores intermedios del índice (p. ej. 0.5) mezcla las dos posiciones: eso es el morph limpio, todo a la vez.
10. `null_pos (nullTOP)` y `null_col (nullTOP)` → "el punto final de la frase".

### D · Render (09:50 – 13:30)
11. `geo1 (geometryCOMP)` → dentro, borra el torus.
12. `add1 (addSOP)` → añadir puntos (⚠ "add points"; un punto, deducido).
13. `convert1 (convertSOP)` → convertir a **Particles per Point** (⚠ "from type convert to particles per point"), `Particle Type` = **Render as Point Sprites**. Flag de render (morado) y de display (azul) en este.
14. `cam1 (cameraCOMP)`, `light1 (lightCOMP)`, `render1 (renderTOP)`.
15. `geo1` → página Instance → **Instancing On**. `Translate OP` = `null_pos`; `Translate X / Y / Z` = **r / g / b**. Página Instance 2 → `Color OP` = `null_col`; color = **r / g / b**.
16. `pointsprite1 (pointspriteMAT)` → arrastrado al geo (Material). Tamaño del punto = **0.7** ("se ve qué es, y en el morph se nota"; ⚠ el nombre del parámetro no lo dice).
17. `render1` → Common: `Viewer Smoothness` = **Nearest Pixel**, `Pixel Format` = **32-bit float** (más rango de color, más vivo y nítido).

### E · Control con CHOPs: explosión y cambio (13:30 – 23:05)
18. `keyboardin1 (keyboardinCHOP)` → tecla **1** (sirve cualquier número o letra).
Rama de la explosión (amplitud):
19. `math_amp (mathCHOP)` → página Range: `From Range` 0–1 → `To Range` **0–0.37** (pulsado = 0.37).
20. `lag_amp (lagCHOP)` → `lag1` (subida) y `lag2` (bajada). Ejemplo exagerado: 5 y 0.1 (5 s para subir, casi instantáneo al bajar). Valores finales: dice "me gustaban 0.7 y 0.2… o mejor 0.5" (⚠ queda **0.5 / 0.2**). Lo importante: **expansión lenta, morph rápido**.
21. `null_amp (nullCHOP)`.
Rama del índice:
22. `lag_idx (lagCHOP)` → **0.5 / 0.2** (⚠ cuelga del keyboard in: el umbral 0.7 del paso siguiente solo tiene sentido con valores 0-1, no con 0-0.37).
23. `count1 (countCHOP)` → disparo en **valores decrecientes**, umbral **0.7**: al soltar la tecla, cuando el valor baja de 0.7, cuenta +1. `Limit` = **Loop Min/Max**, máximo **1** (2 modelos; con 3 modelos, 2; siempre N−1).
24. `lag_idx2 (lagCHOP)` → mismos valores (0.5 / 0.2), para suavizar.
25. `null_index (nullCHOP)` → exportado (estrella del parámetro, arrastrar) al `Index` de `switch_pos` **y** de `switch_col`.
Explosión en la textura de posición:
26. `noise_exp (noiseTOP)` → después de `switch_pos`, usándolo de entrada. `Output` = **Noise** (solo ruido). `Monochrome` = **Off**. "Pon el segundo también" (⚠ no se entiende qué parámetro; con ello el ruido hace "más como líneas"). Resto de valores: "los que usé", **no los dice** (Patreon). `Amplitude` ← `null_amp` (CHOP reference).
27. ⚠ Se **suma** el ruido a la posición original ("añadimos distorsión a la posición original"; no dice con qué operador, p. ej. `compositeTOP` en Add o `mathTOP`). El resultado va a `null_pos`.
   Funcionamiento: mantienes 1 → la amplitud sube despacio y los puntos se dispersan; sueltas → el índice cambia de modelo y a la vez la amplitud baja: morph limpio.

### F · Jaula y fondo (25:00 – 26:50)
28. Caja: ⚠ la creación de la caja y del giro no se ve (salta pasos). `wireframe1 (wireframeMAT)` sobre la caja para que solo se vean las líneas; luego "wireframe mode = topology". Alternativa: `lineMAT` (controla grosor y más).
29. "Las bolas": `constant1 (constantMAT)` para quitar sombreado y reflejos. Caja escala **1.5**; la esfera que usa, **0.03** (⚠ aquí instancia esferas en vez de point sprites; no se ve el cambio). `geo1` escala **0.8** para que quepa dentro de la caja, que gira.
30. Fondo: insertar `transform1 (transformTOP)` tras el render → `Composite over Background Color` (⚠ nombre literal en TD: "Comp Over BG Color") y alfa del fondo = **1**. Otra forma: `constant1 (constantTOP)` negro a la resolución del proyecto + `over1 (overTOP)` con el efecto encima.

### G · Extra (27:15)
31. En `noise_exp`: tipo de ruido **4D** y `Translate 4D` (w) = `absTime.seconds * <número>` (no dice el número; "exagerado" y luego "más tranquilo"): los puntos se mueven sutilmente todo el rato.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- `fit_lim` (800×800): número de puntos. 400-1000 según el PC.
- `math_amp` To Range (0.37): cuánto se dispersan.
- `lag_amp` lag1 / lag2 (0.5 / 0.2; demo 5 / 0.1): lentitud de la explosión y rapidez del regreso.
- `count1` umbral (0.7): en qué momento del soltar cambia de modelo.
- Tamaño del point sprite (0.7) o de la esfera (0.03).
- `pointtransform1` rotaciones: el ángulo de cada modelo.
- `noise_exp` Period/Harmonics/Monochrome: forma de la dispersión (en líneas o en nube).
- Translate 4D: deriva constante de los puntos.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- **Mismo número de puntos en todas las nubes** (fit 2X + Limit Resolution): sin esto el morph falla.
- `Nearest Pixel` en todos los fit: si interpola, mezcla posiciones vecinas y salen puntos falsos.
- Color de .ply: dividir entre 127.
- `Blend between Inputs` en los dos switch: es lo que hace el morph.
- Los nombres (pos, col…) son libres, no son sintaxis.
- Render en 32-bit float.
- Rendimiento: 640.000 puntos instanciados; bajar a 600×600 si va lento. Con licencia gratis, el render máximo es 1280×1280.
- Faltan valores: el ruido de la explosión, la caja y la posproducción están en el Patreon.
- `absTime.seconds`: en nuestro proyecto, mejor `speedCHOP`/`timerCHOP`.
- Hoy (TD 2025) existen los POPs (puntos en GPU) que el puente de TD recomienda frente a SOPs; esta receta usa TOPs + instancing y funciona igual.

## Para Liminal
- **Riesgo alto de BANNED:** "partículas genéricas" está prohibido en el ADN. Un dragón y una mariposa de puntos en una caja que gira es justo eso. **La caja giratoria, el fondo negro y los colores vivos, fuera.**
- **Qué sí sirve:** la idea de fondo (dos imágenes con el mismo número de puntos, mezcladas con un switch en blend, y una dispersión lenta con lag asimétrico). Aplicado a **material real**: dos fotos de arquitectura o de naturaleza convertidas en nube de puntos (cada píxel de la foto = un punto, con su color, y la profundidad sacada del brillo). Ejemplo: la cueva (18, 33) que se deshace en polvo y se rehace en el pasillo de arcos (17, 32); la niebla (46). Emoción: algo que se disuelve y vuelve, el paso del umbral.
- Hacerlo lento (lag de subida 3-8 s, de bajada 1-2 s), puntos muy pequeños y densos para que se lea como **grano o polvo de luz** y no como partículas. Después, nuestro grano, halo y paleta de película encima. Cámara quieta o con un acercamiento del 2-6 %.
- **Audio, después:** primero el morph con la tecla. Luego `null_golpe` de `audio_luz` puede sumar un poco a la amplitud (la materia "respira" con el bombo, amplitud baja), y el cambio de imagen (el `count1`) cada 8 o 16 compases, no con cada golpe.
- Prioridad: media-baja. Antes conviene estudiar los candidatos "imagen a nube de puntos" del índice (3xNk2FgFKiM, TbM2_Cvygww).

## Etiquetas
partículas, nube de puntos, instancing, morph, CHOP (lag/count), 3D, composición
