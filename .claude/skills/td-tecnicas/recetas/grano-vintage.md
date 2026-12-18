# Vintage Grain [TOUCHDESIGNER TUTORIAL] · Xtal
enlace: https://www.youtube.com/watch?v=j1YEivd1ISI · 16:00 · publicado 19 oct 2025 · licencia: no la menciona. El .toe está en Patreon (de pago); aquí solo la técnica.
Material estudiado: transcripción completa + 19 hojas + capturas sueltas (valores leídos en pantalla, TD con resolución 3840×2160 en el ejemplo).

## Qué consigue (2-3 frases, en llano)
Un grano de película "vivo": no es ruido pegado encima, sino una textura de ruido suave que se mueve, se le da brillo (bloom) y contraste, y se suma a la imagen. Encima va un segundo grano de color muy flojito (puntitos de colores) y una segunda capa de grano espejada para que no se vea repetitivo. Al final, una curva suave de película (medios algo levantados, luces suaves).

## Red completa
### Cadena A · grano principal (gris)
1. `moviefilein1 (moviefileinTOP)` → el vídeo base. Play On, Play Mode Sequential, Speed 1.
2. `in1 (inTOP)` ← moviefilein1. Para poder meter el efecto dentro de un COMP y reutilizarlo.
3. `noise1 (noiseTOP)` (sin cable de entrada; sus líneas punteadas son referencias de resolución).
   - Common: Output Resolution = Use Input ⚠ / Resolution: `resolutionw` = `op('in1').width`, `resolutionh` = `op('in1').height` (expresiones vistas en pantalla). Use Global Res Multiplier On. Pixel Format = Use Input.
   - Noise: Type = **Simplex 3D (GPU)**, Seed **4249**, Period **3**, Harmonics **1**, Harmonic Spread **0.5**, Harmonic Gain **0.88**, Exponent **0.83**, Amplitude **0.69**, Offset **1**, Monochrome On, Aspect Correct On. (Al principio prueba Seed 42, Period 1, Harmonics 2, Spread 2, Gain 0.7, Amp 0.5, Offset 0.5; los finales son los de arriba.)
   - Transform: Translate `tz` = `absTime.seconds*0.1` (expresión vista). Es lo que mueve el grano en el tiempo.
   - Output: Noise Scale 1, Alpha = One.
   - Mantener la misma resolución que el vídeo "evita errores de muestreo".
4. `bloom1 (bloomTOP)` ← noise1. Pre-Black Level 0, **Pre-Gamma 3**, Pre-Brightness 0, Min Bloom Radius 1, **Max Bloom Radius 0.207**, **Bloom Threshold -0.02**, **Bloom S-Curve 0.746**, **Bloom Fill 0.785**, **Bloom Intensity 4**, Output = Input + Bloom, Input Image 1. (Empieza con Max Radius 1, Threshold 0.01, S-Curve 0, Fill 0.65, Intensity 1.)
5. `function1 (functionTOP)` ← bloom1. Function RGBA = x (Input), **Function RGB = pow(x) (Input1 ^ Exponent)**, Function A = x, **Exponent Value 10**. ⚠ En pantalla también se lee "Re-Range ... 0.7 / 1" (no lo explica). Sirve para contrastar el ruido: quita zonas planas y deja solo los puntos brillantes (las motas del grano).
6. `add1 (addTOP)` ← input 0 = function1, input 1 = in1 (⚠ orden; en Add da igual). Suma el grano a la imagen.
7. `level1 (levelTOP)` ← add1. Página Post: **Gamma 2 = 1.43**, **Opacity 0.2**, Brightness 2 = 1, Clamp Off. "Controla la transparencia del grano".

### Cadena B · grano de color
8. `noise2 (noiseTOP)` → Type = **Random (GPU)**, Seed **9999**, **Amplitude 2**, Offset 0, **Monochrome Off** (por eso sale de colores).
9. `level2 (levelTOP)` ← noise2. Post: **Gamma 2 = 1.34**, **Opacity 0.15**, Brightness 2 = 1. "Sutil, que acompañe y no tape."
   ⚠ En la vista general la cadena B empieza en un nodo oscuro antes de noise2 (posiblemente el composite que menciona en 9:34, "Add a composite to prepare for the final merging"); no se distingue en las capturas.

### Cadena C · segunda capa espejada (copia de A)
10. Copia (Ctrl+C / Ctrl+V) de la cadena de ruido (noise → bloom → function) con un segundo vídeo `moviefilein2 (moviefileinTOP)`.
11. `mirror1 (mirrorTOP)` ← la function copiada. **Pivot 1.7, 1.7**, Rotate 0, **Extend = Mirror**, Flip X Off, Flip Y Off. Refleja trozos del ruido: rompe la uniformidad y da "variación orgánica".
12. `add2 (addTOP)` ← mirror1 + moviefilein2. Fixed Layer = Input 2, Pre-Fit Overlay = Fill, Extend Overlay = Zero, Pivot 0.5 0.5.

### Mezcla y salida
13. `add3 (addTOP)` → junta la cadena A (add1/level1) con la C (add2). Mismos parámetros que add2 (Fixed Layer Input 2, Fill, Extend Zero).
14. Composite final (vista general: nodo de la derecha) ← add3 + cadena B (level2). ⚠ Si es Add o Composite y qué operación (no se lee).
15. `null1 (nullTOP)` → punto de salida estable.
16. `level3 (levelTOP)` ← null1. Pre: Invert 0, Black Level 0, Brightness 1 = 1, **Gamma 1 = 2** (empieza en 1), Contrast 1. Curva de película vintage: medios levantados, luces suaves, sombras menos densas.
17. `res1 (resolutionTOP)` ← level3. High Quality Resize On. (resolución no se ve)
18. `moviefileout1 (moviefileoutTOP)` ← res1. Type = Movie, Video Codec = **Photo/Motion JPEG**, File = TDMovieOut.0.mov, Movie Pixel Format YUV 4:2:0, Audio Codec MP3, 128 kb/s, Quality 1, **Movie FPS 60**.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- noise1 Period (3): tamaño de las manchas del grano. Más bajo = grano más fino.
- noise1 Exponent/Amplitude/Offset: cuánta "mota" hay. Offset 1 lo sube todo hacia blanco antes del bloom.
- `tz` = `absTime.seconds*0.1`: velocidad del hervor del grano. 0.05-0.3.
- bloom1 Intensity (4) y Max Radius (0.207): cuánto brilla y se difumina cada mota.
- function1 Exponent (10): dureza. Más alto = menos motas, más separadas; más bajo = velo gris.
- level1 Opacity (0.2) y level2 Opacity (0.15): la cantidad de grano gris y de color. Para algo sutil: 0.05-0.2.
- mirror1 Pivot (1.7): dónde se repliega el ruido.
- level3 Gamma (2): el "lavado" de película; 1.2-2.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- El ruido coge la resolución de `in1` por expresión: si cambias el vídeo, el grano se adapta. Mantener la misma resolución en todo "evita errores de muestreo y mantiene la distribución de píxeles en feedback y composites".
- Simplex 3D (GPU) da mejor calidad y rendimiento que el ruido por CPU.
- Ojo con `absTime.seconds`: el MCP de TD recomienda no usarlo (mejor un `lfoCHOP`/`speedCHOP`/`timerCHOP` referenciado); para grabar en tiempo no real conviene que el grano dependa del frame.
- Codec de salida Motion JPEG: coincide con lo que funciona con licencia gratis (`mjpa`). MP3 en el ejemplo; con licencia Non-Commercial usar audio `pcm16` (ver CLAUDE.md).
- No habla de formato de píxel; las sumas de varias capas en 8 bit pueden recortar las luces: ⚠ 16 bit float si se ve banda.

## Para Liminal
- Encaja con "textura de película, no digital" (MOODBOARD punto 6: imágenes 2, 9, 49) y con el L4 "grano de cinta" del ADN (intensidad 0.06-0.12). El grano de color de la cadena B ya está aplicado en `audio_luz` (randomgpu al 5-15 %).
- Por aplicar: la cadena A (simplex 3D lento + bloom + function pow) da un grano orgánico de motas que no parece ruido digital: bajar level1 Opacity a 0.06-0.12 para cumplir L4.
- La capa espejada sirve para que el grano no se repita en loops largos.
- level3 Gamma alto lava los negros: en Liminal los negros tienen que tener color (negro verdoso `#0d0e0e`), así que mejor gamma 1.2-1.4 y después el lookup de paleta, no un lavado gris.
- Evitar: grano tan fuerte que tape la figura diminuta (punto 1 del moodboard); grano que "hierve" rápido (rompe la calma).
- Audio después: Opacity de level1 y de level2 con los graves (ya hecho con el grano de color); la velocidad de `tz` podría subir un poco con la energía del tema. Primero el grano quieto y bonito, luego el audio.

## Etiquetas
textura, grano, película, ruido, bloom, color
