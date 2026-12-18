# Blob Track [TOUCHDESIGNER TUTORIAL] · Xtal
enlace: https://www.youtube.com/watch?v=pegsP5VoQIA · 38:00 · publicado 8 jun 2025 · licencia: no la menciona. Proyecto en Patreon (de pago); aquí solo la técnica.
Material estudiado: transcripción completa y descripción (no hay capturas). Los subtítulos automáticos confunden nombres de operadores ("chop to stop", "DAT to SOP", "recorder", "select top"); abajo se pone el operador real más probable con ⚠.

## Qué consigue (2-3 frases, en llano)
Detecta las zonas que se mueven en un vídeo (blob track = "seguir manchas") y dibuja encima tres capas: los recuadros del seguimiento, círculos que siguen a cada mancha y dejan estela (feedback), y números/textos que acompañan a cada mancha. Además la estela de los círculos deforma el vídeo (displace). Es el look de "seguimiento técnico" de muchos videoclips.

## Red completa
### Entrada y base
1. `moviefilein1 (moviefileinTOP)` → vídeo.
2. `const_ref (constantTOP)` → **Resolution 1024 × 768**. Tamaño de referencia para todo (también lo usa el fit y luego los math).
3. `fit1 (fitTOP)` ← moviefilein1. Resolución = la del constant (⚠ por referencia o a mano).
4. `noise1 (noiseTOP)` → mapa de desplazamiento (valores no los dice).
5. `displace1 (displaceTOP)` ← input 0 = ⚠ fit1, input 1 = noise1. **Displace Weight 0.04** (sutil).
6. `tex3d1 (texture3dTOP)` ← fit1. Guarda frames en una textura 3D.
7. `timemachine1 (timemachineTOP)` ← tex3d1 y displace1 ("conectado a text 3D y displace"). ⚠ En el Time Machine TOP la entrada 0 es el buffer 3D y la 1 el mapa de tiempo: displace1 haría de mapa.
8. `cache1 (cacheTOP)` ← timemachine1. Guarda frames anteriores.
9. `blobtrack1 (blobtrackTOP)` ← cache1. El corazón: detecta zonas que cambian y las sigue. Parámetros (no los dice; de 5:56 a 7:30 los ajusta sin narrar).
10. `null_blob (nullTOP)` ← blobtrack1.
11. `select1 (selectTOP)` ← null_blob ("aislar canales o componentes").

### Capa de círculos que siguen a cada mancha
12. `circle1 (circleSOP)` → `null_circle (nullSOP)` → dentro de `geo1 (geometryCOMP)`.
13. `geo2 (geometryCOMP)` adicional. `cam1 (cameraCOMP)`.
14. `const_color (constantMAT⚠ o constantTOP)` → "conectado al primer geo, para cambiar el color luego". ⚠ Probablemente un Constant MAT como material de geo1.
15. `render1 (renderTOP)` y `render2 (renderTOP)` → dos renders (uno por geo).
16. Datos de las manchas (del blob track, tabla de info): 4 `select (selectDAT)` llamados **u**, **v**, **width**, **height**, cada uno aislando una columna.
17. Cada select → ⚠ `dattoCHOP` (la transcripción dice "DAT to SOP").
18. Cada uno → ⚠ `choptoTOP` (dice "chop to stop/node"), renombrados **R** y **G** (u, v) y **R1** y **G1** (width, height).
19. R + G → ⚠ `reorderTOP` (dice "recorder"): **Output Green = Input 2** (su rojo), **Output Blue = Zero**, **Pixel Format = 32-bit** (float). Igual con R1 + G1 en un segundo reorder.
20. `null` "**position**" ← primer reorder; `null` "**scale**" ← segundo reorder.
21. position → geo1 y scale → geo2 (⚠ como Instance de TOP: Translate desde position R/G, Scale desde scale R/G; "la posición y escala del geo los controla el dato externo").
22. `feedback1 (feedbackTOP)` ← render1 → estela: "los puntos pequeños se superponen y el color se intensifica".
23. `select2 (selectTOP)` + `null2 (nullTOP)` → llevan la estela al displace ("los contornos de la estela deforman el vídeo"). ⚠ Como segunda entrada de displace1 o de un segundo displace.
24. `level1 (levelTOP)` → subir Brightness para que se vean las estelas.
25. `comp1 (compositeTOP)` → **Operation = Over**: junta el blob track con las estelas.

### Capa de números/texto
26. 3 `select (selectDAT)` renombrados **u**, **v** y "v" (⚠ el tercero será el **id** de la mancha), cada uno → ⚠ `dattoCHOP` (dice "DAT to SOP").
27. Los dattoCHOP renombrados **x**, **y**, **id**. Output = **Channel per Column**, **First Row = Names**, **First Column = Values**.
28. `math1`, `math2 (mathCHOP)` ← x e y. Con el constant de referencia "para dar los valores de tamaño" (⚠ multiplicar u por 1024 y v por 768 para pasar a píxeles).
29. `merge1 (mergeCHOP)` ← math1, math2, id.
30. `rename1 (renameCHOP)` ← merge1. **To = `x y text`** (dice "X I and text").
31. ⚠ `choptoDAT` (dice "chop to stop") ← rename1, **Include Names On**.
32. ⚠ `text1 (textTOP)` (dice "text comp") → usa esa tabla como Specification DAT (columnas x, y, text): pone el número de cada mancha en su sitio. Fuente y tamaño a gusto.
33. Con los select anteriores añade otros textos al composite: las tres capas (blob track, estelas, texto) a la vez.

### Salida
34. `transform1 (transformTOP)` ← comp → ajusta tamaño final.
35. `null` → `res (resolutionTOP)` → `moviefileout1 (moviefileoutTOP)`.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- displace1 Weight (0.04): cuánto tiembla el vídeo.
- Parámetros del blobtrack (umbral, tamaño mínimo/máximo de mancha): cuántas manchas detecta (no los dice).
- Feedback (opacidad/decay): largo de la estela de los círculos.
- level1 Brightness: visibilidad de las estelas.
- Colores del constant, del texto y del blob track: "experimentad con los colores para que encajen con el material".

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- Usar un constant 1024×768 como referencia de resolución para que todo cuadre.
- Los TOPs que guardan posiciones/escalas tienen que ir en **32 bit** (float): en 8 bit las posiciones se redondean y saltan.
- dattoCHOP: First Column = Values; si no, se pierde una fila (mismo aviso que en el tutorial de dithering).
- Time Machine + Texture 3D + Cache cuestan memoria de GPU.
- Hay tramos largos sin narración (5:56-7:30, 11:27-14:32, 18:49-20:53): ahí ajusta cosas que no explica. Sin capturas no se pueden leer.

## Para Liminal
- Encaje bajo. El look de "seguimiento técnico" (recuadros, números, HUD) es lo contrario de "sientes antes que detectas" y se lee como plantilla.
- Lo único aprovechable: la **estela de feedback** que sigue el movimiento de una figura y el displace suave con esa estela (cuerpos-fantasma, MOODBOARD punto 7: 6, 45, 53), y la idea del anillo de luz alrededor de una silueta (23) si el círculo es un halo difuso ámbar sin borde. Sin números ni recuadros.
- Evitar: textos con coordenadas, recuadros, colores neón.
- Audio después: tamaño del halo o decay de la estela con los graves.

## Etiquetas
seguimiento, blob track, instancias, feedback, texto, datos, distorsión
