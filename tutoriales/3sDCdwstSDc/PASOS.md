# AUDIOREACTIVE LUMEN-PRINT - TOUCHDESIGNER TUTORIAL · PPPANIK
enlace: https://www.youtube.com/watch?v=3sDCdwstSDc · 54:10 (empieza a construir en el 06:50) · publicado 17 jul 2023 · licencia: no la menciona. El proyecto (.toe) está en su Patreon, pero **toda la técnica se explica en el vídeo**: no hace falta el archivo.
Material estudiado: solo la transcripción (no hay `video.mp4` ni capturas en esta carpeta). Todo lo que no se dice en voz alta va marcado con ⚠.

## Qué consigue (2-3 frases, en llano)
Imita el **lumen print**, una técnica analógica de fotografía: pones una planta encima de papel fotosensible al sol y queda su silueta en capas de blanco, gris y transparencia. Aquí unas fotos de flores con fondo transparente se van "quemando" en un bucle de feedback que deja zonas nítidas y zonas borrosas que se mueven solas, con un leve corrimiento como si la planta se hubiera movido sobre el papel. Al final se colorea con ruido y, con un detector de golpes, cada golpe cambia de flor (la anterior deja su huella) y avanza el color.

## Red completa

### A · Entrada (00:06:50 – 00:10:30)
Material: varias imágenes (él usa 3 flores renderizadas "tipo escáner") **con fondo transparente**, con zonas claras y oscuras y mucho detalle, y **todas del mismo formato** (las suyas son cuadradas). Recomienda usar más de una: al cambiar de imagen, la anterior deja huella en la siguiente y eso da profundidad.
1. `img_0`, `img_1`, `img_2 (moviefileinTOP)` → una imagen cada uno.
2. `switch_img (switchTOP)` → input 0 = img_0, input 1 = img_1, input 2 = img_2. `Index` → se exporta más tarde desde el contador de golpes (sección F). ⚠ No dice si activa `Blend between Inputs`; como luego suaviza el índice con un filter de 0,25 s, para que se vea una transición y no un salto haría falta activarlo.
3. `fit1 (fitTOP)` → para controlar la resolución en un solo sitio. Él usa "un formato 2K como este" (valor exacto: no lo dice; ⚠ cuadrado, tipo 2048×2048). **Con la licencia gratis hay que bajarlo** (máximo 1280×1280). Recomienda la resolución más alta que siga corriendo a 60 o 30 fps: más resolución = más detalle y menos emborronado. **Common → Pixel Format = 32-bit float (RGBA)**: lo dice dos veces, "muy importante", da más detalle y sombras más finas.
4. `mono1 (monochromeTOP)` → parámetros por defecto (no quiere el color de la imagen).
5. `null_entrada (nullTOP)` → cierra el bloque.

### B · Bucle de feedback: la "exposición" al sol (10:40 – 21:45)
6. `comp_screen (compositeTOP)` → `Operation` = **Screen** (cambia el Multiply por defecto). Input 0 = `null_entrada`; input 1 = el final del bucle (`level_fade`, paso 13). ⚠ El orden exacto de las entradas no se ve.
7. `feedback1 (feedbackTOP)` → su entrada sale de `null_entrada`. `Target TOP` = `comp_screen` (arrastra el comp encima del feedback). ⚠ Cuando más tarde mete el level como último operador del bucle, el bucle queda: feedback → blur → lumablur → displace → level → comp_screen.
8. `keyboardin1 (keyboardinCHOP)` → tecla **1**. Activa el viewer, arrastra el canal y lo exporta al pulso de reset del feedback (`Reset Pulse`). Cada vez que pulsas 1 se borra el feedback.
9. `null_vista (nullTOP)` → detrás de `comp_screen`, con el display activo (círculo azul) para verlo de fondo en la red.
10. `blur_suave (blurTOP)` → entre el feedback y el luma blur. `Filter Size` = **2** (borde apenas suavizado, que siga habiendo contraste con el luma blur).
11. `lumablur1 (lumablurTOP)` → input 0 = `blur_suave`; input 1 = `noise_luma`. Donde el ruido es blanco, emborrona; gris, menos; negro, nada. `White Filter Width` = **25** (subido desde el valor por defecto "porque estaba todo un poco blandurrio", y con 25 da el efecto "glowy"). `Black Filter Width` = se queda en 1.
12. `noise_luma (noiseTOP)` → input 0 = `feedback1` **solo para heredar la resolución**. `Output` = **Noise** (solo el ruido, sin mezclar la imagen). `Period` = **3** · `Harmonics` = **4** · `Amplitude` = **1.23** · `Offset` = **0** · `Seed` = "un número cualquiera" (no lo dice). Animación: página Transform → Translate, eje z (él dice "set axis"; ⚠ es la z) = `absTime.seconds * 0.1` (movimiento muy suave).
13. `displace1 (displaceTOP)` → detrás del luma blur. `Displace Weight` = **0.002** ("o 0.01, depende; prueba"). Input 1 = `noise_disp`. Es el "la planta se ha movido un poco sobre el papel": desenfoque de movimiento fino.
14. `noise_disp (noiseTOP)` → input 0 = el operador anterior (solo resolución). `Output` = **Noise**. `Monochrome` = **Off** (con color: cada canal empuja en una dirección distinta). `Period` = **2** · `Harmonics` = **3** · `Amplitude` = **0.15** (cuánto y qué rápido se deforma: alto = se deforma muy rápido; bajo = lento y suave). Translate z = `absTime.seconds * 0.1`.
15. `level_fade (levelTOP)` → **el último operador dentro del bucle**. Página Post → `Opacity` = **0.995**. Sin esto, con el tiempo todo queda emborronado; con él, las zonas borrosas se apagan poco a poco y se emborronan otras.
   Salida de `comp_screen` → `null_fb (nullTOP)`.
   Resultado en este punto: silueta que se va quemando, zonas nítidas y borrosas que cambian, leve arrastre.

### C · Capas de transparencia (21:45 – 29:00): "mucho compositing, como posproducción"
16. `select_entrada (selectTOP)` → `TOP` = `null_entrada` (arrastrado).
17. `comp_over (compositeTOP)` → detrás del comp del feedback. `Operation` = **Over**, con el select **encima** (input 0 = `select_entrada`, input 1 = `null_fb`; ⚠ orden deducido de "sube el select por encima del comp").
18. `select_noise (selectTOP)` → `TOP` = `noise_luma` (el mismo ruido del primer luma blur).
19. `lumablur2 (lumablurTOP)` → input 0 = `comp_over`, input 1 = `select_noise`. **Al revés que en el bucle**: emborrona lo negro y deja nítido lo blanco → `White Filter Width` = **1**, `Black Filter Width` = **25**.
20. `noise_matte (noiseTOP)` → input 0 = el anterior (solo resolución). `Output` = **Noise**. `Period` = **1** · `Harmonics` = **0** · `Offset` = **3.8** · Translate z = `absTime.seconds * 0.1` · `Seed` cambiado (valor no lo dice).
21. `matte1 (matteTOP)` → pone la entrada 0 sobre la 1 a través de una máscara (entrada 2). ⚠ Entradas: input 0 = "este comp" (lo usa sobre las zonas blancas; no se ve cuál, probablemente `comp_over` o `null_fb`), input 1 = `lumablur2`, input 2 (matte) = `noise_matte`. `Matte Channel` = **Luminance**. Da blancos "quemados" que se mueven: más niveles de transparencia.
22. `comp_max (compositeTOP)` → input 0 = `matte1`, input 1 = "este comp también" (⚠ el mismo comp de antes). `Operation` = **Maximum** (gana el blanco más alto de cada capa). Alternativas que recomienda probar: **Minimum** (solo usa las zonas oscuras, "muy interesante"), **Difference** (puede ser interesante), **Add** ("un poco demasiado").
   Idea: repetir este bloque más veces con otros ajustes de level da aún más capas.

### D · Color (29:00 – 33:45)
23. `noise_tono (noiseTOP)` → detrás de `comp_max`, usándolo como entrada (⚠ dice "esta vez lo uso también como segunda entrada"; no se ve el cableado exacto). `Output` = **Noise**. `Harmonics` = bajado (⚠ valor exacto no lo dice; probablemente 0) · `Period` = **8** · el resto por defecto. Sirve para sacar aún más tonos; jugar con el period.
24. `noise_color (noiseTOP)` → copia del anterior con `Monochrome` = **Off** (colores). Se combina con lo anterior (operación no la dice) y luego "lo comp otra vez con las zonas negras" (⚠ operador y modo no se ven). Para el color usa "los mismos que en mi referencia" (no lo dice).
25. `level_brillo (levelTOP)` → si queda demasiado oscuro (el fondo no es blanco del todo), subir `Brightness`: fondo mucho más claro.
26. Fondo propio (opcional):
   - `select_x (selectTOP)` → (⚠ referencia a la imagen procesada, no se ve cuál) → `inside1 (insideTOP)`: mete una imagen dentro del canal alfa de la otra.
   - `constant_fondo (constantTOP)` detrás → su `Operation` (combinar con la entrada) = **Under** (primero prueba Over y corrige: "no, es Under") → color de fondo a elegir. Más limpio y fácil de manejar.
   - Otra vía: un `noiseTOP` (mismo operador de referencia para la resolución) con `Period` y `Scale` subidos, puesto **debajo** con un `overTOP`/under (él: "usa un over, ponlo debajo"), `Monochrome` = Off, `Amplitude` bajada, `Offset` subido → fondo de colores (valores no los dice).
27. Variantes del final (52:15 – 53:20):
   - Todo blanco sin grises: un `constantTOP` con `Operation` = **Inside**.
   - En negativo (no dice cómo; ⚠ un `invert`/level).
   - Color tipo **cianotipia** (otra técnica de copia analógica): cambiar el color del constant (valor no lo dice).

### E · Detector de golpes: componente `beat` (34:30 – 46:50)
Fuera del componente:
- `audiofilein1 (audiofileinCHOP)` → el audio de ejemplo de TD. **`Volume` = 1, no bajarlo aquí** (si lo bajas, deja de funcionar: los canales salen alterados).
- `audiodevout1 (audiodeviceoutCHOP)` → para oírlo. El volumen se baja **aquí**.
- Crea dos null, selecciónalos → clic derecho → **Collapse Selected** → un componente que llama `beat`.
Dentro de `beat`:
28. `in1 (inCHOP)` → entra el audio (`audiofilein1` conectado a la entrada del componente).
29. `math_mono (mathCHOP)` → `Combine Channels` = **Average** (de estéreo a mono).
30. `audiofilter1 (audiofilterCHOP)` → `Filter` = **Low Pass** (por defecto) · unidades en **Frequency** (⚠ él dice "lo cambio a frequency") · `Cutoff` = **180** (Hz) · `Roll-off` = **20**. Suaviza y deja solo el grave.
31. `analyze1 (analyzeCHOP)` → `Function` = **RMS Power**.
32. `threshold (constantCHOP)` → nombre del canal "threshold", valor **0.4** (para el audio de ejemplo de TD; con tu música hay que ajustarlo).
33. `math_umbral (mathCHOP)` → `Pre-Add` = exportado del constant con un **menos** delante, o sea `-op('threshold')['threshold']` (⚠ la expresión literal no se ve; debe dar −0.4). Usa un constant y no el número a mano porque luego lo saca como slider.
34. `logic1 (logicCHOP)` → por defecto, `Convert Input` = **Off When Zero or Less** (todo a 0 o 1).
35. `trigger1 (triggerCHOP)` → `Attack Length` = 0 · `Attack Level` = 0 · `Decay Length` = 0 · `Sustain Level` = 0 · `Release Length` = 0 · `Re-Trigger Delay` = **0.1** (empieza en 0.4 y lo deja en 0.1; es el tiempo mínimo entre dos golpes).
36. `filter1 (filterCHOP)` → `Filter Width` = **0** (o bypass, para no gastar). Está para cuando quieres que el golpe se desvanezca en vez de ser 0/1.
37. `rename1 (renameCHOP)` → de `chan1` a **`beat`**.
38. `out1 (outCHOP)`.
Parámetros del componente: clic derecho → **Customize Component** → nueva página "Custom settings" → `Threshold` (Float) y `Filter` (Float). Luego en el constant `threshold` → copiar el parámetro → **Paste Bind** sobre el slider Threshold; lo mismo con el `Filter Width` del filter1. Se puede guardar en la Palette para reutilizarlo.

### F · El golpe cambia la imagen y el color (46:50 – 52:10)
39. `null_beat (nullCHOP)` → salida de `beat`.
40. `count_img (countCHOP)` → `Limit` = **Loop Min/Max**, `Limit Max` = **2** (3 imágenes → índices 0, 1, 2 y vuelve a 0; con N imágenes, N−1).
41. `filter_img (filterCHOP)` → `Filter Width` = **0.25** (por defecto 1 s: transición de un segundo). Opcional: sin él el cambio es seco, "pum pum".
42. `null_img (nullCHOP)` → exportado al `Index` de `switch_img`.
43. `count_color (countCHOP)` → copia del anterior con el **límite apagado** (cuenta sin fin).
44. `filter_color (filterCHOP)` → duración de la transición de color (con 1 tarda más).
45. `math_paso (mathCHOP)` → `To Range` de 0–1 a **0–0.1**: cada golpe suma 0.1 y no 1 (pasos de color más pequeños).
46. `null_color (nullCHOP)` → exportado (CHOP reference) al Translate z de `noise_color` (el ruido de color). También al ruido de fondo si quieres que el fondo cambie de color.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- `level_fade` Opacity (0.995): lo que dura la "memoria" de la exposición. 0.99 = se borra rápido; 0.999 = queda casi todo.
- `lumablur1` White Filter Width (25): cuánto brillo difuso tienen las zonas borrosas. 1-40.
- `blur_suave` Filter Size (2): dureza del borde. 1-4.
- `noise_luma` Period 3 / Harmonics 4 / Amplitude 1.23: tamaño y cantidad de las zonas borrosas. Más period = manchas más grandes.
- `displace1` Displace Weight (0.002-0.01): cuánto se "mueve la planta". Por encima de 0.02 se rompe.
- `noise_disp` Amplitude (0.15): velocidad y fuerza de la deformación.
- `noise_*` velocidad: el `0.1` de `absTime.seconds * 0.1`. Más bajo = más quieto.
- `comp_max` Operation: Maximum (blancos), Minimum (sombras), Difference.
- `noise_tono` Period (8): número de tonos de la imagen.
- `threshold` (0.4) y `Re-Trigger Delay` (0.1): cuántos golpes detecta.
- `filter_img` (0.25) y `filter_color` (1): suavidad de los cambios con el golpe.
- `math_paso` To Range (0.1): cuánto cambia el color en cada golpe.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- **32-bit float en el fit del principio**, imprescindible para el feedback: con 8 bit las sombras se rompen en escalones.
- Licencia gratis: el "2K" que usa él no se puede; bajar el fit a 1280×1280 como máximo (o 720×1280 en vertical).
- Las imágenes: **fondo transparente** y todas del **mismo tamaño**, si no tocan nodos extra.
- El level con Opacity debe ser **el último** del bucle; si no, todo acaba borroso.
- El noise que solo da resolución: `Output` = Noise para que no mezcle la imagen.
- `audiofilein` con `Volume` 1; bajar el volumen en `audiodeviceout`.
- Usa `absTime.seconds` para animar. En nuestro proyecto es mejor un `speedCHOP` o `timerCHOP` (las reglas del puente TD lo piden y así la grabación es reproducible).
- Reset del feedback con la tecla 1 (keyboard in → Reset Pulse). Al grabar, resetear antes de empezar.
- Sin capturas: los cableados de los pasos 21-24 y 26 son deducidos (⚠).

## Para Liminal
- **Es de lo más cercano al moodboard que hemos estudiado.** Es una técnica analógica de verdad (copia por contacto al sol), con textura de papel y capas, no "digital". Encaja con la 6 (textura de película), con el bloque **selva** (raíces y ramas como venas, 48 y selva 8 y 12; negativo y solarizado, selva 3 y 12; xilografía y "hecho a mano", selva 2, 6, 7) y con lo "sagrado táctil" del EP 2027. Emoción: memoria, huella, algo que se revela despacio. "Se siente antes de detectarse".
- **Qué usar:** el bucle B entero (screen + luma blur con ruido + displace mínimo + level 0.995) y el bloque C (matte con ruido de luminancia + Maximum/Minimum). La materia prima: siluetas de helechos, ramas, raíces, musgo y hojas **propias** (fotos de Hugo de plantas sobre fondo blanco, o recortes generados), nunca las flores del tutorial.
- **Color:** en vez del ruido de colores del paso 24, pasar el resultado por nuestro look ya probado (monochrome → lookup con rampa de la paleta del moodboard). Papel = crema `#d9d3bf` o verde tinta `#1d2823` con la silueta en ámbar `#cb8a2c` (dos temperaturas). La variante **cianotipia** del final (azul tinta `#245571` + crema) es muy Liminal. El negativo también (selva 3, 12).
- **Qué evitar:** los colores aleatorios saturados del ruido (paso 24) y el fondo de ruido multicolor (26): dan arcoíris, lejos de la paleta. Flores tipo Pangea (la flor es motivo suyo): mejor ramas, raíces y hojas.
- **Movimiento:** bajar el `0.1` a 0.03-0.05 para que respire lento, en ciclos de compás (1,875 s a 128 BPM).
- **Audio, después:** primero se diseña el look sin audio, cambiando de imagen a mano (tecla). Luego: en vez de su detector RMS, usar nuestro `null_golpe` de `audio_luz` (bombo por pendiente, bileam #77) para avanzar `count_img` **cada 4 u 8 compases** (no en cada golpe: sería demasiado rápido para Liminal) con `filter_img` de 1-2 s, y que el golpe suba un poco el `White Filter Width` o el Opacity del level (la luz que se enciende). El paso de color (`math_paso`) en 0.02-0.05.

## Etiquetas
textura, feedback, analógico, capas, desenfoque selectivo (luma blur), color, audio (detección de golpe), naturaleza/plantas, cianotipia
