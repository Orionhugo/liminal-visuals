# Film Look Color Grading [TouchDesigner Tutorial] · Xtal
enlace: https://www.youtube.com/watch?v=ysZ6ngyNGmE · 20:00 · publicado 7 mar 2026 · licencia: no la menciona. El .toe está en Patreon (de pago); aquí solo se usa la técnica.
Material estudiado: solo transcripción y descripción (YouTube dio 403 al vídeo, no hay capturas). Por eso casi ningún valor numérico se ve: el narrador explica qué hace cada parámetro pero no dice cifras.

## Qué consigue (2-3 frases, en llano)
De un solo vídeo saca cuatro "looks de película" a la vez, en cuatro ramas paralelas, para compararlos y elegir: (1) un brillo soñador y sobreexpuesto, (2) blanco y negro de película con contraste, (3) un solarizado (luces y sombras se invierten a partir de un punto) y (4) una "quemadura" roja de película analógica que sale de las zonas de luz. La idea de fondo es un "recetario": misma fuente, distinta forma de interpretar la luz y el color.

## Red completa
Fuente común (sin tocar el color: "entrada limpia y neutra"):
- `moviefilein1 (moviefileinTOP)` → el vídeo original. Sale a las 4 ramas.

### Rama 1 · Dream bloom (sobreexposición soñadora)
1. `level_expo (levelTOP)` ← input 0 = moviefilein1. Brightness (`brightness1`) subida, Gamma (`gamma1`) ajustada para abrir y suavizar los medios, Contrast (`contrast`) "relativamente controlado" para que las altas luces caigan suave y no se quemen. Valores (no lo dice).
2. `thresh_luces (thresholdTOP)` ← level_expo. Aísla las zonas claras. Threshold (`threshold`) (no lo dice): bajo = más zona "luz", alto = solo las luces más fuertes.
3. `blur_luces (blurTOP)` ← thresh_luces. Filter Size (`size`) (no lo dice): grande = halo más abierto y soñador; pequeño = halo apretado. El blur va SOLO sobre la máscara de luces, no sobre la imagen.
4. `comp_screen (compositeTOP)` → Operation = Screen. Entradas: el halo difuminado y la imagen original (⚠ orden de entradas no lo dice; en Screen el orden no cambia el resultado). Screen en vez de Add: no recorta y el halo se siente "luz añadida", no una capa encima.
5. `bloom1 (bloomTOP)` ← comp_screen. Ajusta Bloom Threshold, Bloom Intensity, Min Bloom Radius y Max Bloom Radius (el rango espacial del halo, "especialmente importante"). Valores (no lo dice).
6. `add_expo (addTOP)` ← input 0 = bloom1, input 1 = imagen original (⚠ orden deducido). Suma la luz otra vez sobre la base: controla cuánta sobreexposición se percibe.
7. `noise_grano (noiseTOP)` → grano sutil para quitar lo "digital limpio". Se ajustan Input Scale y Noise Scale (página Output: `inputscale`, `noisescale`) para tamaño y densidad del grano. Modo de mezcla con la imagen (no lo dice: "según el método de mezcla se integra suave sin tapar las luces"). ⚠ Se mezcla al final de la rama con un composite/add.

### Rama 2 · Monocromo de película
1. `mono1 (monochromeTOP)` ← moviefilein1. Quita el color.
2. `level_bn (levelTOP)` ← mono1. Brightness = base de exposición; Gamma = densidad de medios y sensación de profundidad; Contrast = separación luces/sombras, "equilibrado para no quedar duro y digital". Valores (no lo dice).

### Rama 3 · Solarizado
1. `mono2 (monochromeTOP)` + `level2 (levelTOP)` como en la rama 2 ("después de estructurar los tonos con mono y level").
2. `solarize1` ← level2. Lo llama "solarized TOP". ⚠ TD no trae un TOP nativo con ese nombre; en otros tutoriales de Xtal (ver zvWeddryX6c) es el componente de Palette > Derivative > ImageFilters > `solarize` (Base COMP con Light Threshold, Light Softness, Dark Threshold, Dark Softness, Dry/Wet Mix). Reordena los tonos alrededor de un umbral de luminancia: inversión no lineal de luces y sombras, como un revelado químico raro. Valores (no lo dice).

### Rama 4 · Red film burn (quemadura roja)
1. `level_rojo (levelTOP)` ← moviefilein1. Brightness y Gamma preparan la base para que el tinte entre natural. Valores (no lo dice).
2. `thresh_rojo (thresholdTOP)` ← level_rojo. Máscara de luminancia: el rojo solo vivirá en las zonas de luz. Threshold bajo = más zona afectada; alto = solo altas luces.
3. `ramp_rojo (rampTOP)` → rampa de color "centrada en rojos" (colores exactos no los dice).
4. `lookup_rojo (lookupTOP)` ← input 0 = thresh_rojo, input 1 = ramp_rojo. Convierte brillo en color: altas luces = rojo más intenso, medios en transición, oscuros casi sin tocar. "No es poner rojo encima, es traducir la intensidad de luz a una respuesta de color".
5. `blur_rojo (blurTOP)` ← lookup_rojo. Filter Size (no lo dice): más grande = sangrado de luz más ancho (la "fuga" de la quemadura).
6. `comp_burn (compositeTOP)` → Operation = Screen. Entradas: original + rojo difuminado ("las fugas de luz afectan sobre todo a las altas luces").
7. `ramp_densidad (rampTOP)` → otra rampa, esta vez para dar dirección espacial al color (que el rojo pese más por un lado del encuadre). ⚠ Tipo de rampa y colores (no lo dice).
8. `level_ramp (levelTOP)` ← ramp_densidad. Black Level, Gamma y Contrast para que la rampa no quede ni muy intensa ni muy plana.
9. `comp_soft (compositeTOP)` → Operation = Soft Light. Entradas: comp_burn + level_ramp. Más sutil y "de emulsión" que Screen: mantiene la estructura de luz y da profundidad de color ("tinte que se mete en la película").
10. `level_final (levelTOP)` ← comp_soft. Reequilibra brillo y contraste de la rama.

### Salida
Las 4 ramas se ven a la vez en cuadrícula (arriba-izq. bloom, arriba-dcha. B/N, abajo-izq. solarizado, abajo-dcha. rojo). ⚠ Cómo las junta en la cuadrícula (no lo dice; probablemente un layoutTOP o los visores abiertos).

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- Threshold de las ramas 1 y 4: cuánta parte de la imagen cuenta como "luz". Es el control principal de la cantidad de halo o de rojo. Rango útil (no lo dice); en Liminal, el halo de altas luces se aplicó con nivel de negro 0,55 (ver MOODBOARD).
- Filter Size de los blur: radio del halo / sangrado. Liminal usó blur 40 en el halo de pavés (MOODBOARD).
- Bloom TOP: Bloom Threshold, Bloom Intensity, Min/Max Bloom Radius (alcance del halo).
- Elección del modo: Screen (luz añadida que no recorta) · Add (sobreexposición más fuerte) · Soft Light (tinte sutil, de emulsión).
- Colores de la rampa del lookup: deciden toda la paleta del "burn".
- Noise: Input Scale / Noise Scale = tamaño y densidad del grano.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- La idea central: no aplicar el efecto uniforme, sino guiado por las luces naturales de la imagen (threshold como máscara).
- El blur solo a la máscara de luces, nunca a la imagen entera (si no, todo se ablanda).
- Screen mejor que Add para el halo; Add solo al final para "empujar" la sobreexposición.
- Construir en paralelo permite comparar looks rápido; no hace falta borrar una rama para probar otra.
- No dice nada de formato de píxel; con bloom y sumas, conviene ⚠ 16 bit float en las ramas para no recortar las luces antes del level final.
- "Lo importante no es la combinación de nodos, sino cómo diseñas la interacción entre luz y color."

## Para Liminal
- Sirve mucho y ya se usó: el halo de altas luces de la rama 1 (level → threshold/level de negros → blur → composite Screen) está aplicado para el "halo de pavés y óculo" (luz que sale de la arquitectura, imágenes 15, 19, 22, 34, 51, 64 y 8, 41).
- La rama 4 es la más valiosa por aplicar: cambiar el rojo por **ámbar `#cb8a2c` / óxido `#733128`** en la rampa del lookup y usar la segunda rampa (Soft Light) con **verde tinta `#1d2823` / azul tinta `#245571`** al otro lado del encuadre = "dos temperaturas a la vez" (3, 12, 27, 37, 50). El cálido nace solo de las luces: encaja con "el cálido es la fuente de luz".
- Rama 2 (B/N) útil para escenas de niebla y cueva (18, 33, 46) con grano; mejor no 100 % monocromo: negros con color.
- Rama 3 (solarizado) solo en dosis mínimas: el bloque "selva" usa negativo y solarizado (3, 12), pero un solarizado completo grita "efecto". Usarlo en destello de 1 frame o al 10-20 % de mezcla.
- Evitar: rojo carmesí lleno de pantalla (es Pangea), glow exagerado tipo neón (BANNED).
- Audio después: Bloom Intensity o el Threshold de la rama 1 con el golpe de bombo de `audio_luz` (null_golpe), suavizado con lag, para que la luz "se encienda" con el bombo; la mezcla de la rama 4 respirando a 2 compases (3,75 s). Primero el look quieto, luego el audio.

## Etiquetas
color, luz, textura, grano, bloom, composición (ramas paralelas)
