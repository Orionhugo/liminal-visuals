# Designing Impactful Flash Effects for Music Videos and Live Visuals [TOUCHDESIGNER TUTORIAL] · Xtal
enlace: https://www.youtube.com/watch?v=zvWeddryX6c · 14:00 · publicado 20 abr 2025 · licencia: no la menciona. Proyecto en Patreon (de pago); aquí solo la técnica.
Material estudiado: transcripción completa + 18 hojas + capturas sueltas (valores leídos en pantalla).

## Qué consigue (2-3 frases, en llano)
Hace que el vídeo "dispare" destellos de luz rítmicos: una copia en blanco y negro, muy contrastada, se enciende y apaga con una onda cuadrada y se suma encima del vídeo. Hay dos destellos: uno lento y suave y otro rápido y fuerte, con un pequeño zoom en el momento del flash. Al final se mezcla con "luminance difference" y un solarizado para un ambiente más duro.

## Red completa
### Destello 1 (lento)
1. `moviefilein1 (moviefileinTOP)` → vídeo (MP4 o MOV).
2. `transform1 (transformTOP)` ← moviefilein1. **Scale 1.4, 1.4**, Translate 0 0, Rotate 0, Pivot 0.5 0.5, Pre-Multiply On. Encuadre más cerrado.
3. `level1 (levelTOP)` ← transform1. Pre: **Black Level 0.26**, **Brightness 1 = 2**, **Gamma 1 = 0.66**, **Contrast 1.44**. Tono más profundo y más contraste.
4. `blur1 (blurTOP)` ← level1. **Filter Size 5**. Base suave del brillo.
5. `mono1 (monochromeTOP)` ← blur1. **Monochrome 1** (al máximo), RGB = Luminance, Alpha = Alpha.
6. `level2 (levelTOP)` ← mono1. Pre: Black Level 0, **Gamma 1 = 2.22**, **Contrast 1.06**, **Brightness 1 = referencia a math1** (CHOP reference: arrastrar math1 al parámetro y elegir CHOP reference → `op('math1')['chan1']`).
7. `lfo1 (lfoCHOP)` → **Type = Square**, Play On, **Frequency 3**, **Offset 1.43**, **Amplitude 10**, Bias 0, Phase 0. (En la transcripción dice "sequence", en pantalla es Frequency.) "Primer flash, pulso algo más lento."
8. `math1 (mathCHOP)` ← lfo1. Página Range: **From Range -1, 1** → **To Range 0, 1**. Ajusta la intensidad que llega a Brightness.
9. `trail1 (trailCHOP)` ← math1. Active On, Window Length 4 (s), Capture = Time Slice. Solo para ver la onda.
10. `add1 (addTOP)` ← moviefilein1 + level2 (el vídeo y la línea del flash). ⚠ orden de entradas no se ve.
11. `feedback (Palette > Derivative > ImageFilters > feedback, Base COMP)` ← add1. **Opacity 1**, Reset Off, **Dry/Wet Mix 1**. Deja una pequeña estela/afterimage y refuerza el destello.
12. `transform2 (transformTOP)` ← feedback. **Scale 1.3, 1.3**. "Un ligero zoom durante el flash aumenta la sensación de impacto." ⚠ El zoom es fijo; se nota como impacto porque el flash es lo que cambia.

### Destello 2 (rápido y fuerte)
13. `level3 (levelTOP)` ← transform2. Pre: Black Level 0, **Brightness 1 = referencia a math2**, Gamma 1, Contrast 1.
14. `lfo2 (lfoCHOP)` → **Type = Square**, **Frequency 6**, **Offset 2**, **Amplitude 10**, Bias 0, Phase 0.
15. `math2 (mathCHOP)` ← lfo2. Range: **From Range -1, 1** → **To Range 0, 5** (rango mayor = flash más intenso).
16. `trail2 (trailCHOP)` ← math2. Window Length 4, Time Slice.

### Mezcla final y salida
17. `comp1 (compositeTOP)` ← **input 0 = level3**, **input 1 = add1** (leído en la lista Input OP). **Operation = Luminance Difference**. "Prueba otras operaciones para encontrar tu estilo"; luminance difference da algo "afilado y profundo".
18. `add2 (addTOP)` ← comp1 + ⚠ el vídeo (dice "mezcla el flash con el vídeo para que se vean los dos"; la segunda entrada no se lee).
19. `solarize (Palette > ImageFilters > solarize, Base COMP)` ← add2. **Light Threshold 0**, **Light Softness 0.061**, **Dark Threshold 1**, **Dark Softness 0.4**, **Dry/Wet Mix 1**.
20. `resolution1 (resolutionTOP)` → "activarlo para más nitidez en la salida" (resolución no la dice).
21. `out1 (outTOP)` → `moviefileout1 (moviefileoutTOP)`.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- lfo Frequency (3 y 6): cuántos destellos por segundo. Ojo: 3 y 6 Hz son muy rápidos (estroboscopio).
- lfo Offset/Amplitude + math To Range (0-1 y 0-5): cuánto sube el brillo en el flash.
- level1 Black Level (0.26) y Contrast (1.44): qué parte del vídeo llega a "encenderse" (solo las luces).
- blur1 Size (5): lo suave que es el borde del destello.
- transform Scale (1.4 / 1.3): el encuadre y el "impacto".
- comp1 Operation: Luminance Difference (duro), probar Screen o Add para algo más amable.
- solarize thresholds: cuánto se invierte la imagen.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- El truco es CHOP reference: el valor del math va directo al Brightness del level. El trail es solo un visor.
- Square LFO da flashes secos (encendido/apagado); el math pasa de -1..1 a 0..N.
- feedback y solarize no son TOPs nativos: se arrastran desde la Palette (Derivative > ImageFilters).
- Avisos de salud: destellos de 3-6 Hz son estroboscópicos (riesgo de fotosensibilidad). Para publicar, flashes más lentos o pocos.
- Formato de píxel: no lo dice. Brightness hasta 5 en 8 bit satura a blanco puro (es lo que busca).

## Para Liminal
- Sirve para "la luz que se enciende" (MOODBOARD punto 2) y para el "fallo de luz de 3 frames" y los "destellos de 1 frame de otra imagen" de la receta v2 del ADN.
- Qué tomar: la cadena level (solo altas luces) → blur → mono → level con Brightness controlado por un CHOP → add sobre la imagen. Es exactamente el encendido de fluorescente.
- Qué cambiar: nada de LFO cuadrado a 3-6 Hz (cortes cada 0,3 s = BANNED "cortes cada 0,5 s" y rompe la calma). En su lugar, un encendido de 0,5 s con parpadeo, respiración de 2 compases (3,75 s, L5) y un único fallo de 3 frames. Teñir el destello de ámbar `#cb8a2c` (lookup) en vez de blanco, para que sea la fuente de luz cálida contra el fondo frío.
- Luminance Difference y solarize al 100 % son demasiado "efecto"; como mucho, solarize con Dry/Wet bajo en un destello de 1 frame (guiño al negativo/solarizado del bloque selva, 3 y 12).
- Zoom: push-in lento 2-6 % por plano en vez de 1.3-1.4 de golpe.
- Audio después: sustituir lfo1/math1 por el golpe de bombo de `audio_luz` (null_golpe → lag → math) en Brightness de level2; el destello fuerte (level3) solo en momentos señalados (entrada del tema, cambio de 8 compases), no en cada golpe.

## Etiquetas
luz, flash, ritmo, CHOP-reference, feedback, color, audio (después)
