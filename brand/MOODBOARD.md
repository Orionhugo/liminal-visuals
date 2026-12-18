# LECTURA DEL MOODBOARD — qué le gusta a Hugo (18 dic 2026)

Fuente: Figma "Liminal Records" → página **03 · Archivo (Inspo)**. Los bloques son Paleta antigua, Moodboard · origen, Fotos · hugo y Moodboard · selva.
Las imágenes en disco son estas:
- **origen** (66): `Downloads\SYSTEM_MAXXING\_VISUAL_RAW\Nueva carpeta`
- **selva** (12): `Downloads\LIMINAL RECORDS\refes epv2`
- Hojas de contacto numeradas en `refs/moodboard/hoja_*.jpg` e índice en `refs/moodboard/indice.txt`. Los números de abajo son los de esas hojas.
- "Fotos · hugo" no se usa, porque Hugo no sale en los vídeos.

Derechos: son imágenes de Pinterest. Sirven para fijar el ojo y para borradores, nunca para publicar.

## Lo que se repite (el ADN real, visto imagen a imagen)
1. **Una figura diminuta y sin cara frente a algo inmenso.** Cueva (18, 33), escalera blanca (5, 44), puerta de luz (55), pasillo de arcos (17, 32), bloque en la niebla (46), ciclista con linterna (11, 43). La escala es el mensaje: el umbral es enorme y la persona es un punto.
2. **La luz sale DE la arquitectura, no del cielo.** Paredes de pavés que brillan ámbar o verde (15, 19, 22, 34, 51, 64), suelo de luz verde (14, 65), óculo cenital (8, 41), lámpara-prisma (16), sol-disco al fondo de un pasillo (17). Es la "luz que se enciende": un muro, una puerta, un suelo.
3. **Dos temperaturas a la vez.** Ámbar u óxido contra verde profundo o azul tinta en el mismo plano (3, 12, 27, 37, 50). Nunca es un solo tono: un cálido y un frío que conviven. *"A place can hold two temperatures at once"* (título de la 12).
4. **Naturaleza contenida dentro de lo construido.** Invernaderos y selva bajo vidrio (1, 21, 58, 66), agua quieta en hormigón (24, 29, 63), cilindro de espejo en el bosque (28, 60), musgo dentro de una sala (8). Es el eco-brutalismo de Liminal.
5. **Agua quieta y reflejos.** Charcas negras (27, 30, 59), mar plano (13, 31), lago nocturno (57). Lo de arriba se repite abajo: el espejo como umbral.
6. **Textura de película, no digital.** Grano visible (2, 9, 49), desenfoque de movimiento (6, 45), viñeteado, negros con color (no negro puro). Analógico y algo roto.
7. **Movimiento borroso de cuerpos** (6, 45, 53): gente que pasa como fantasmas, con estelas.
8. **Símbolos:** el disco o sol rojo (12, 17, 23, 30), el anillo de luz alrededor de una silueta (23), la espiral de luz en el agua (selva 9-10), raíces y ramas como venas (48, selva 8 y 12) y el aura (54).

### Bloque "selva" (EP 2027)
Más oscuro, más orgánico y más "hecho a mano": collage, textil, xilografía (2, 6, 7), negativo y solarizado (3, 12), ramas en sombra (8), la línea de costa iridiscente (4) y la mano que hace una espiral de luz en el agua (9-10). Esta es la dirección del EP: **lo sagrado táctil**.

## Paleta que sale del tablero (de película vieja)
| Papel | Colores |
|---|---|
| Sombras (siempre con color) | negro verdoso `#0d0e0e` · verde tinta `#1d2823` |
| Fríos | musgo `#3f4731` · verde vidrio `#2f6b4f` · azul tinta `#245571` |
| Cálidos (la luz) | óxido `#733128` · ámbar `#cb8a2c` · oro viejo `#d9bd69` |
| Luz alta | crema `#d9d3bf` |
Regla: **un cálido y un frío en cada plano**, y el cálido es la fuente de luz.

## Cómo se traduce a TouchDesigner (técnicas ya probadas o por probar)
| Lo que se ve en el tablero | Técnica en TD | Estado |
|---|---|---|
| La luz que se enciende con el golpe | bombo por **pendiente** (espectro 50-300 Hz → analyze → slope → lag → math → limit), tutorial bileam #77 | ✅ en `audio_luz` |
| Color de película a dos temperaturas | monochrome → lookup con rampa (paleta) → cross 50 % con el color original | ✅ |
| Halo de pavés y óculo | altas luces (level, nivel de negro 0,55) → blur 40 → composite screen. Sube con el golpe (Xtal, "Film Look") | ✅ |
| Grano de película | grano de luz (random, overlay) + grano de color (randomgpu, 5-15 %), los dos con los graves (Xtal, "Vintage Grain") | ✅ |
| Niebla que respira | noise simplex3d lento → displace suave + level | ⏳ |
| Agua y reflejos | flip vertical + displace con ruido horizontal + oscurecer | ⏳ |
| Estelas de cuerpos (6, 45, 53) | feedback TOP con decay 0,85-0,95 sobre vídeo propio | ⏳ |
| Destello de flash | level brillo con square LFO o con el golpe + composite "luminance difference" (Xtal, "Flash") | ⏳ |
| Disco/sol y anillo de luz (23) | circle TOP + blur + feedback con el golpe | ⏳ |
| Espiral de luz en el agua (selva 9) | polar coords (GLSL) sobre ruido + rampa | ⏳ |

## Lo que NO es (para no confundirlo con Pangea)
Pangea va de ilustración hecha a mano, de naranja carne y de masas de cuerpos. Lo de Hugo es **arquitectura + naturaleza + luz + una figura sola**. Si un frame tiene más cuerpos que espacio, o el naranja lo llena todo, no es Liminal.
