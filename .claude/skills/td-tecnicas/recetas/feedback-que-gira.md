# particlewave [audio-reactive touchdesigner tutorial 001] · eclipsys //
enlace: https://www.youtube.com/watch?v=ATLhkFcQZN0 · 14:35 · subido 22 oct 2023 · grabado en TD 2023.10130 (Experimental) · licencia: no la menciona. Música de prueba: "Monomi – Eidolon EP – 04" (de un tercero, solo para probar).
Material: el vídeo **no tiene voz útil ni subtítulos**. Todo lo de abajo se ha reconstruido leyendo las 145 capturas (una cada ~6 s) de `frames/`. Lo que se lee en pantalla va sin marca; lo que no se ve con seguridad lleva ⚠.

## Qué consigue
Una línea de 25 puntos suelta partículas que suben como humo y se dibujan como trazos; un LFO hace que la turbulencia vaya y venga. Ese render se mete en un feedback que gira (rotación -208) y se suma a sí mismo, de modo que los trazos se repiten alrededor del centro como una flor o un insecto simétrico. Después: separación de canales RGB, espejo, quitar el negro, bloom azul y audio que empuja la línea, el bloom y la opacidad del feedback.

## Red completa

**1 · SOP: la línea que emite (frames 4-27)**
1. `line1 (lineSOP)` → **Point A = -1, -0.5, -0.5** (⚠ el valor se está tecleando en la captura), **Point B = 0.5, 0, 0**, **Number of Points = 25**, Texture Coordinates = Unit.
2. `transform1 (transformSOP)` ← line1 → **Scale = 0.274, 0.274, 0.274**, **Uniform Scale = 1.58**. Translate/Rotate 0 (más tarde reciben el audio, ver bloque 5).
3. `particle1 (particleSOP)` ← transform1 →
   - State: **Particle Type = Render as Lines** (las partículas se dibujan como trazos: es el look), Behavior = Particle System, Point Reuse = Reuse Points in Loop, **Time Inc = 0.0166** (1/60), Jitter Births = On, Accurate Moves Off, Remove Unused Points Off.
   - Forces: **External Force = 0, 1, 0**, **Wind = 0, 1, 0** (todo sube), **Turbulence = [lfo1], 1, 0.8**, **Turb Period = 2.33**, Seed = 1.
   - Particles: **Mass = 0.05**, **Drag = 0.15**, **Birth = 10000**, **Life Expect = 3**, **Life Variance = 1**, **Alpha Speed = 0.382**, Surface Attraction 1, Birth Count 1.
4. `lfo1 (lfoCHOP)` → **Type = Sine**, **Frequency = 0.3**, Offset 0, Amplitude 1 → exportado a **Turbulence X** del particle1 (en la captura se ve 0.79653 = el valor del LFO).
5. `null1 (nullSOP)` ← particle1.

**2 · Render (frames 28-45)**
6. `geo1 (geometryCOMP)` → muestra null1 (⚠ no se ve cómo lo mete dentro; lo normal: un `inSOP`/`objectmerge` o el flag de render sobre null1). Material: `constant1 (constantMAT)` → **Color = 1, 1, 1** (blanco), Alpha 1.
7. `cam1 (cameraCOMP)` → **Translate = 14, -12, 13**, **Rotate = -40, -397, 10**, **Pivot = -14, 13, -36**. (Ángulo raro buscado a ojo moviendo valores.)
8. `light1 (lightCOMP)` → **Translate = 0, 0, 10**, Light Type = Distant Light, **Light Color = 0, 0.733, 1** (cian), Dimmer 1. ⚠ Con un Constant MAT la luz no afecta: parece una prueba que no influye.
9. `render1 (renderTOP)` → Camera = cam1, Geometry = `*`, Lights = `*`, **Anti-Alias = 4x**, Transparency = Sorted Draw with Blending. Common: **Resolution = 1020 × 1280** (vertical), Pixel Format 8-bit fixed (RGBA).
10. `null2 (nullTOP)` ← render1.

**3 · Feedback que gira (frames 46-60)**
11. `comp1 (compositeTOP)` ← **input 0: transform2** · **input 1: null2** → **Operation = Add** (probó Multiply antes).
12. `feedback1 (feedbackTOP)` → **Target TOP = comp1** (⚠ el campo se rellena fuera de plano; es lo único que cierra el bucle).
13. `level1 (levelTOP)` ← feedback1 → Post: **Gamma 2 = 0.57**, **Opacity = 1** (luego audio, ver bloque 5), Brightness 2 = 1.
14. `transform2 (transformTOP)` ← level1 → **Rotate = -208**, Scale 1, Pivot 0.5, 0.5, Background negro → vuelve a comp1 (input 0).
    Resultado: cada vuelta el pasado gira -208° y se oscurece con la gamma, y se suma el render nuevo → simetría radial.

**4 · Post (frames 61-77)**
15. `rgbaDelay (componente de la Palette, Image Filters)` ← comp1 → primero **Red Delay = -15, Green = -10, Blue = -5**, luego **-6, -4, -2**; Alpha from All Delays = On, Dry/Wet = 1. Separa los canales en el tiempo → borde de arcoíris en los trazos.
16. `mirror1 (mirrorTOP)` ← rgbaDelay → **Pivot 0.5, 0.5**, **Rotate = 90**, **Extend = Mirror** → simetría tipo mariposa (en la parte final usa 270).
17. `rgbkey1 (rgbkeyTOP)` ← mirror1 → Red Min 0 / Max 1, Soft 0 (por defecto en la pestaña Red; ⚠ el ajuste real que hace en Green/Blue/Output no se ve). Sirve para que el negro se vuelva transparente (en una captura se ve el tablero de transparencia).
18. `bloom (componente de la Palette)` ← rgbkey1 →
    - Primera versión: Blur Size 20, Iterations 5, Threshold 0.26, Intensity 0.62, Bloom Level 0.392, Glow Level 0.4, **Glow Color = 0.12, 0.84, 1** (cian), Ramp Glow Level 0.619.
    - Versión final: **Blur Size 32, Iterations 10, Threshold 0, Intensity 0.16, Bloom Level 0.392 (luego audio), Glow Level 0.4, Glow Color = 0, 0.184, 1** (azul), **Ramp Glow Level 0.235**, Input Level 1.
19. `null3 (nullTOP)` → salida.

**5 · Audio (frames 80-127)**
20. `audiofilein1 (audiofileinCHOP)` → primero el audio por defecto de TD, luego su canción. **Play Mode = Locked to Timeline**, Repeat On.
21. `audiodevout1 (audiodeviceoutCHOP)` ← audiofilein1 → Buffer Length 0.15, Volume 1.
22. `audioAnalysis (componente de la Palette)` ← audiofilein1 → Low/Mid/High **Active = On**. Valores finales: **Low Threshold 0.1, Low Gain 6.91, Low Add -1, Low Smooth 1** · **Mid Threshold 0.271, Mid Gain 3.5707, Mid Add 0, Mid Smooth 0.318** · **High Threshold 0.246, High Gain 7, High Add 0.021**.
23. `select1 (selectCHOP)` ← audioAnalysis/out1 → **Channel Names = snare kick high mid low**.
24. `math1 (mathCHOP)` ← select1 → Range: From 0-1, To 0-1 (⚠ lo está editando; en el visor los canales rondan 0.5, así que el rango final puede ser otro).
25. Exportaciones (arrastrando canal → parámetro, "Export CHOP / CHOP Reference"):
    - TD dice "Copying channel select1 **high** for export" justo antes de rellenar **transform1 (SOP) Translate X** → la línea se desplaza con los agudos. Después aparecen también valores en **Translate Y, Translate Z y Rotate Y** (Tz y Ry siempre iguales). ⚠ Qué canal va a cada uno no se lee con certeza.
    - **bloom › Bloom Level** ← un canal de audio (pasa de 0.392 a 0.021 = el High Add en silencio; ⚠ probablemente *high*).
    - "Copying channel select1 **kick** for export" → **level1 › Opacity** (en las capturas va de 0.70 a 1.98): cada bombo hace que el feedback brille y se alargue.
    - "Copying channel math1 **high** for export" en la parte final (⚠ destino no visible).

**6 · Variantes y grabación (frames 128-145)**
26. Segunda cadena de post: `rgbkey2 → rgbaDelay1 (-15/-10/-5, luego -6/-4/-5) → rgbkey3 → moviefileout1`.
27. `tile1 (tileTOP)` → **Repeat X = 2**, Repeat Y = 1, **Flip X = On, Flip Y = On** (probó Reflect X), luego **Repeat X = 1** con **Overlap U = 0.275** → duplica la figura en espejo.
28. `moviefileout1 (moviefileoutTOP)` → Type Movie, **Video Codec = Photo/Motion JPEG**, File `TDMovieOut.0.mov`, Movie Pixel Format YUV 4:2:0, Audio Codec MP3 128 kb/s, Quality 1, **Movie FPS 60**. (Coincide con lo que usamos con la licencia gratis.)

## Parámetros clave para jugar
- **particle1 Particle Type = Render as Lines**: sin esto no hay trazos.
- **Turbulence (LFO 0.3 Hz) y Turb Period 2.33**: cuánto se rizan los trazos y cada cuánto.
- **Birth 10000 / Life Expect 3 / Drag 0.15 / Mass 0.05**: densidad y largo de los trazos.
- **transform2 Rotate (-208)**: el ángulo decide cuántos "pétalos" salen. Ángulos cercanos a 360/n dan n brazos; valores raros, espirales.
- **level1 Gamma 2 (0.57) y Opacity**: cuánto dura el eco. Opacity > 1 lo hace explotar (por eso la mete con el bombo).
- **rgbaDelay** (-6/-4/-2 sutil, -15/-10/-5 fuerte): separación de color.
- **mirror1 Rotate (90/270)** y **tile1**: tipo de simetría.
- **bloom Intensity / Glow Color / Ramp Glow**: cuánto brilla y de qué color.
- **cam1**: el ángulo de cámara cambia por completo la forma.

## Trucos y avisos
- Feedback con **Composite Add** + **Transform que rota** + **Level con gamma < 1** = simetría radial que se renueva sola.
- 8-bit fixed en el render y el feedback: con Add satura rápido a blanco; en 16-bit float aguantaría mejor las luces altas (⚠ sugerencia, no del vídeo).
- Render vertical 1020 × 1280 (cabe en la licencia gratis, máximo 1280).
- El Particle SOP es CPU y pesado con 10000 nacimientos; en TD 2025 se podría rehacer con POPs.
- Grabar con Motion JPEG (.mov), como hace él.

## Para Liminal
- **Qué sirve**: el **feedback que gira y se suma** (bloque 3) es una forma muy directa de hacer **el anillo de luz alrededor de una silueta (23)**, el **óculo** (8, 41) o **la espiral de luz en el agua (selva 9-10)**: un trazo cálido que se repite alrededor de un centro y se apaga con la gamma. También el **Render as Lines** con viento hacia arriba: humo o incienso que sube (ritual).
- **Qué evitar**: es casi todo lo del BANNED: glow neón azul/cian, simetría de "insecto" psicodélico, separación RGB arcoíris, partículas genéricas sobre negro. Así tal cual es "visual de VJ", no Liminal. Tampoco usar su canción.
- **Cómo adaptarlo**: emisor = un solo punto o un arco pequeño (la puerta), no una línea; pocos nacimientos (500-2000), vida corta; color ámbar `#cb8a2c` / oro viejo `#d9bd69` sobre verde tinta `#1d2823` en vez de blanco y azul; rotación del feedback muy lenta (ángulo pequeño, 0,5-3°) para que sea un remolino que respira, no un caleidoscopio; level con gamma 0,8-0,9; rgbaDelay en -1/0/+1 o nada; bloom bajo y cálido. Mejor aún: componerlo **sobre materia real** (agua negra, niebla) con screen/add a poca opacidad, y pasar todo por la cadena de película (paleta, grano, halo).
- **Audio después**: diseñar con el LFO de la turbulencia a 128 BPM (0,267 Hz = 2 compases). Luego, como hace él, el `kick` de `null_golpe` (continuo y con lag) a **level1 Opacity**, pero entre 0,85 y 1,0, nunca por encima de 1: el anillo brilla un poco más en cada bombo. Los `hats` a Turbulence con amplitud pequeña.

## Etiquetas
partículas, feedback, simetría, luz, composición, audio, bloom
