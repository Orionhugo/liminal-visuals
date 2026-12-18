# Gráfico de datos audio-reactivo + displace + blob tracking (último tutorial de 2023, serie "Merry Crisis") · PPPANIK
enlace: https://www.youtube.com/watch?v=gWusA464neI · ~56:45 (según los subtítulos) · licencia: no la menciona. Sin info.json ni capturas: título deducido de la transcripción; todos los valores son los que dice de palabra.

## Qué consigue
Una pieza tipo "pseudo-datos científicos": una línea quebrada que avanza al ritmo de la música, con puntitos en cada vértice y números que los siguen. Esa línea, emborronada con feedback, se usa para deformar una imagen (en su caso, flores renderizadas en Cinema 4D) con un fondo de ruido de color. Encima, un Blob Track detecta dónde se deforma la imagen y le pone cajitas con su número. En el vídeo dice que los números son "pura pose": están para que quede bonito.

## Red completa

**A · Audio (basado en lo que aprendió de bileam/elekktronaut)**
1. `audiofilein1 (audiofileinCHOP)` → el sonido por defecto de TD (cámbialo en File).
2. `audiodevout1 (audiodeviceoutCHOP)` ← audiofilein1 (para oír; lo apaga mientras graba).
3. `math1 (mathCHOP)` ← audiofilein1 → **Combine Channels = Average** (mono). Más adelante, en Mult-Add › **Multiply = 0.5** para que la línea vaya a la mitad de velocidad ("más suave, menos nerviosa").
4. `analyze1 (analyzeCHOP)` → **Function = Maximum** (también vale RMS Power; le va mejor el máximo).
5. `filter1 (filterCHOP)` → **Filter Width = 0.2** (quita nervio; tocar luego: suaviza o pone nervioso el vídeo).
6. `speed1 (speedCHOP)` → por defecto. Convierte el volumen en una posición que avanza más rápido cuando suena más.

**B · Constantes de control**
7. `constant1 (constantCHOP)` → canales:
   - `resolution` = resolución final del render (⚠ el valor no lo dice; trabaja en **cuadrado**, lo dice al hablar del blob track: "since we use a square resolution").
   - `speed` = exportado desde speed1 (⚠ lo dice como "make a little channel called speed and export this").
   - `intersections` = número de vértices de la línea (empieza alto; luego **50** y después **25**).

**C · La línea (ruido → CHOP → SOP)**
8. `noise1 (noiseTOP)` → **Monochrome = Off**, **Pixel Format = 32-bit float**, Resolution = `intersections` (CHOP reference de constant1; ojo, NO la resolución del render; ⚠ deduzco un ancho de `intersections` × 1 de alto), Transform › **Translate Z = speed** (CHOP reference). Amplitude **0.5** (dice que amplitud y offset no importan mucho).
9. `limit1 (limitTOP)` ← noise1 (opcional, para un look geométrico) → pestaña **Quantize**:
   - **Quantize Value** (Step): escalones en el color → la línea se vuelve geométrica, con escalones más grandes cuanto mayor el paso.
   - **Quantize Position** (Step): pixela la posición → menos vértices. Lo prefiere a bajar `intersections` porque así no cambia la velocidad.
10. `null1 (nullTOP)` ← limit1.
11. `topto1 (toptoCHOP)` ← null1 → saca canales r, g, b (y a). Solo usará R y G.
12. `chopto1 (choptoSOP)` → CHOP = topto1, cambia los atributos **tx ty tz → r g** y borra el tercero. R = X, G = Y.
13. Ajustes del noise1 para la forma: **Period** alto = línea más redonda y suave; **Harmonics** = más locura en cada vértice (pone un número par); **Exponent** = cambia mucho el aspecto (con amplitud alta da una especie de "ejes de coordenadas centrados").
14. `null2 (nullSOP)` ← chopto1.
15. `geo1 (geometryCOMP)` → muestra null2. Material `linemat1 (lineMAT)`: **Width Near = Width Far** (la línea es 2D), color **blanco plano** en los dos colores.
16. `cam1 (cameraCOMP)` → **Projection = Orthographic**, **Ortho Width = 1**, **Ortho Origin = Bottom Left** (el gráfico solo tiene valores positivos).
17. `render1 (renderTOP)` → Geometry = geo1, Camera = cam1, Resolution = `resolution` (CHOP reference), **Pixel Format = 32-bit float**.
18. Puntos: copia geo + render → `geo2` (renombrada "points"): en el SOP **Draw Lines = Off**, **Draw Points = On**, multiplicador de tamaño de punto **= 5**. `render2` con Geometry = geo2, 32-bit float.
19. `comp1 (compositeTOP)` ← render1 (línea) + render2 (puntos) → **Operation = Over**.

**D · Los números que siguen los vértices**
20. `select1/2/3 (selectCHOP)` ← topto1: el 1 solo **r**, el 2 solo **g**, el 3 todos.
21. `math2 (mathCHOP)` ← select r → **Multiply = resolution**. `math3` ← select g → **Multiply = resolution** (los valores van de 0 a 1; el texto trabaja en píxeles).
22. `math4 (mathCHOP)` ← select todos → **Combine Channels = Add** (suma r+g+b: un número "de datos" inventado).
23. `merge1 (mergeCHOP)` ← en orden **R, G, todos**.
24. `rename1 (renameCHOP)` → **To = x y text**.
25. `choptodat1 (choptoDAT)` ← rename1 → **Include Names = On**.
26. `text1 (textTOP)` → Resolution = `resolution`, **Specification DAT = choptodat1**, **Font Size = 12**. Los números aparecen sobre cada punto.
27. `select (selectTOP)` → text1; `transform (transformTOP)` → un pequeño desplazamiento para que el número no tape el punto.
28. `comp2 (compositeTOP)` → línea+puntos **Over** números. Hace una copia del comp: una sin números (para la deformación) y otra con números (para superponer al final).

**E · Mapa de deformación con feedback**
29. `blur1 (blurTOP)` ← comp de la línea sin números → por defecto (para que la deformación sea suave).
30. `comp3 (compositeTOP)` ← input 0: blur1 · input 1: level1 (bucle) → **Operation = Over**.
31. `feedback1 (feedbackTOP)` → **Target TOP = comp3**.
32. `blur2 (blurTOP)` ← feedback1 → **Filter Size = 7** (se suma 7 en cada vuelta: cada vez más borroso).
33. `level1 (levelTOP)` ← blur2 → **Opacity = 0.99** (se desvanece un poco en cada vuelta) → vuelve a comp3.
34. `keyboardin1 (keyboardinCHOP)` → tecla **1** al **Reset** del feedback.

**F · Imagen a deformar**
35. `moviefilein1 (moviefileinTOP)` → su imagen (flores de Cinema 4D, PNG con fondo transparente).
36. `fit1 (fitTOP)` → Resolution = `resolution`, **Fit = Outside** ("a bit outside"), **Pixel Format = 32-bit float**.
37. `noise2 (noiseTOP)` → copia del noise de la línea pero con Resolution = `resolution`.
38. `displace1 (displaceTOP)` ← input 0: fit1 · input 1: noise2 → **Displace Weight ≈ 0.01** ("quizá algo más").
39. Desplazamiento temporal: `texture3d1 (texture3dTOP)` ← displace1 (por defecto) → `timemachine1 (timemachineTOP)` ← input 0: displace1 · input 1: un mapa de tiempo → **Offset en frames = 120** (2 s a 60 fps). Entre medias, un `noise3 (noiseTOP)` con los dos inputs conectados y **Output = Noise** como mapa de tiempo (deformación "líquida"); sube un poco los Harmonics si quieres.
40. `select (selectTOP)` → el comp3 (el mapa de la línea con feedback).
41. `displace2 (displaceTOP)` ← input 0: timemachine1 · input 1: ese select → **Displace Weight = 0.05** (probó 0,07) · **Offset Weight = 2 × Displace Weight** (copia el parámetro y multiplícalo por 2: evita que se vean líneas en los bordes sin usar Extend Mirror).

**G · Fondo y color**
42. `noise4 (noiseTOP)` ← (con displace2 como input 0 solo para heredar resolución) → **Output = Noise**, **Harmonics = 1** o **Period = 12** → un degradado grande y orgánico.
43. `displace3 (displaceTOP)` ← copia de displace2, deforma noise4 con el mismo mapa.
44. `noise5 (noiseTOP)` → los dos inputs, Output = Noise, Period alto, **con color** (Monochrome Off). Offset más alto = más claro, Amplitude más baja = menos saturado.
45. `comp4 (compositeTOP)` → **Over**: la flor sobre el fondo. Para colorear la flor: otro noise de color con **Operation = Inside** usando la flor como máscara.

**H · Blob tracking con números**
46. `blobtrack1 (blobtrackTOP)` ← input 0: la imagen ya deformada por la línea · input 1: select del **timemachine1** (antes de la deformación de la línea). Detecta la diferencia = donde la línea deforma.
    - **Blob Color**: azul. **Minimum Blob Size = 0.01**. **Maximum Blob Size**: algo más grande (no dice cuánto). **Threshold ≈ 0.5**.
47. Activa la flecha del blob track para ver su DAT de información.
48. `select (selectDAT)` → Rows: todas · Columns **by Name**: **Start Name = id**, **End Name = v** (columnas id, u, v).
49. `dattochop1 (dattoCHOP)` → **Output = Channel per Column**, **First Row is = Names**, **First Column is = Values**.
50. `select` u y v juntos + `select` id (con resolución cuadrada u y v van juntos; con 16:9 sepáralos).
51. `math (mathCHOP)` u,v → **Multiply = resolution**. `merge` → `rename` **x y text** → `choptoDAT` (Include Names) → `textTOP` (Specification DAT, Font Size 12, Resolution = resolution) → `selectTOP`.
52. Comps finales **Over**: imagen + líneas/puntos/números + números de los blobs.
53. Color de líneas y números: `constantTOP` con el color deseado multiplicando (todo lo demás por defecto): "multiplica el color sobre el blanco".

## Parámetros clave para jugar
- **noise1 Period / Harmonics / Exponent**: forma de la línea (suave, nerviosa, ejes centrados).
- **limit1 Quantize Value / Position**: look geométrico y número de vértices.
- **intersections**: 25-50 deja ver los vértices.
- **math1 Multiply (0,5)** y **filter1 Width (0,2)**: velocidad y suavidad de la reacción al audio.
- **blur2 Filter Size 7** + **level1 Opacity 0,99**: cuánto dura la estela del mapa.
- **displace2 Weight 0,05 / Offset Weight 0,1**: fuerza de la deformación por la línea.
- **timemachine Offset 120 frames**: lo "líquido" del tiempo.
- **blobtrack Threshold 0,5 / Min Size 0,01**: cuántas cajitas salen.

## Trucos y avisos
- Dos resoluciones distintas: `intersections` (del noise que genera la línea) y `resolution` (del render). No confundir las CHOP references.
- 32-bit float en noise y renders (coordenadas exactas).
- Cámara ortográfica con origen abajo-izquierda para que 0-1 del ruido = 0-1 de la pantalla y los números caigan sobre los puntos.
- Offset Weight = 2 × Displace Weight para esconder bordes.
- Usa muchos `selectTOP/CHOP` para separar el proyecto por secciones.
- Rendimiento: le iba a pocos fps en el portátil (blob track + time machine + varios renders).

## Para Liminal
- **Qué sirve**: la sección **E + F**: un mapa de deformación hecho con una línea que avanza con el audio, emborronado con feedback (blur 7 + level 0,99), aplicado con poco peso a una imagen real. Da una deformación orgánica, lenta, que "respira" con la música sin parecer un efecto. También el **time machine con ruido**: textura de agua/niebla que se mueve como líquido (moodboard 5: agua quieta y reflejos; 4: niebla).
- **Evitar**: la estética "data/HUD" (números, cajitas de blob, líneas blancas finas, gráficos científicos). Es justo lo "digital" que Liminal no es. Tampoco el fondo de ruido arcoíris.
- **Cómo usarlo**: imagen propia de arquitectura o agua (no flores de stock) → displace con el mapa de la línea a 0,02-0,05 → cadena de película (paleta a dos temperaturas, grano, halo). La línea no se ve nunca: solo se nota en cómo se mueve la materia. Para un loop de story, que la línea dé la vuelta en 4 compases (7,5 s).
- **Audio después**: diseñar primero con un `lfoCHOP` lento en vez de `speed1`. Luego cambiar a la cadena A (analyze Maximum → filter 0,2 → speed), o mejor, al `kick` continuo de `null_golpe` (switch en 0) pasando por un speed, para que la deformación avance solo cuando entra el bombo.

## Etiquetas
distorsión, displace, feedback, audio, textura, datos, blob tracking, time machine
