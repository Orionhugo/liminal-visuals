# Thermal Vision Effect: Creating a Heat Mapping Filter in TouchDesigner [TOUCHDESIGNER TUTORIAL] · Xtal
enlace: https://www.youtube.com/watch?v=uvSpe4YiZDs · 11:30 · publicado 23 mar 2025 · licencia: no la menciona. Proyecto en Patreon (de pago); aquí solo la técnica.
Material estudiado: solo transcripción y descripción (no hay capturas). No dice ningún valor numérico: todo lo que es cifra queda como (no lo dice).

## Qué consigue (2-3 frases, en llano)
Convierte un vídeo en una "cámara térmica": el brillo de cada zona se traduce a una rampa de colores (azul → verde → amarillo → naranja → rojo), con un bucle de feedback que deja un rastro borroso como de calor. Luego le añade una textura de papel que se mueve (ruido + displace + overlay) para que parezca un póster impreso animado.

## Red completa
### Parte 1 · base térmica
1. `moviefilein1 (moviefileinTOP)` → vídeo.
2. `lumalevel1 (lumalevelTOP)` ← moviefilein1. Ajusta brillo y contraste de la luminancia para preparar el mapa de calor. Valores (no lo dice).
3. `feedback1 (feedbackTOP)` → `blur1 (blurTOP)` → `level1 (levelTOP)` en cadena. ⚠ La entrada del feedback1 sería lumalevel1 (no lo dice explícito; un feedbackTOP necesita una entrada).
   - blur1: suaviza, "distorsión de calor". Filter Size (no lo dice).
   - level1: contraste y brillo del rastro. Valores (no lo dice).
4. `comp1 (compositeTOP)` ← entradas: lumalevel1 y level1 ("connect the comp node to both the Luma level and level nodes"). ⚠ orden de entradas (no lo dice).
5. En feedback1, parámetro **Target TOP** (`top`) = comp1 (arrastrar comp1 al parámetro). Así cierra el bucle.
6. comp1 **Operation = Over**: pone la imagen del bucle de feedback sobre el vídeo; "hace visibles efectos que antes no se veían".
7. `ramp1 (rampTOP)` → colores: rojo, naranja, amarillo, verde y azul (temperaturas). Posiciones de cada color (no lo dice): "que cada color pase suave al siguiente según la temperatura".
8. `lookup1 (lookupTOP)` ← input 0 = comp1, input 1 = ramp1 ("la rampa debajo del lookup"). Traduce brillo a color.
9. `null1 (nullTOP)` ← lookup1.

### Parte 2 · textura de papel / póster
10. `noise1 (noiseTOP)` → "ajustar los detalles del ruido" (no dice tipo ni valores). ⚠ Dice "connect the null and noise nodes in sequence to the lookup", pero por lo que sigue el ruido es una fuente aparte.
11. `level2 (levelTOP)` ← noise1. Contraste e intensidad del ruido (más sutil o más fuerte).
12. `blur2 (blurTOP)` ← ⚠ null1 (la imagen térmica). Suaviza.
13. `displace1 (displaceTOP)` ← input 0 = blur2, **input 1 = el ruido** (level2). Distorsión compleja guiada por el ruido. Displace Weight (no lo dice). Luego "ajustar el ruido hasta tener el efecto deseado".
14. `comp2 (compositeTOP)` ← "conectado después del blur" (⚠ blur2 o displace1) + el ruido. **Operation = Overlay**: realza las zonas claras y deja las oscuras intactas; integra el ruido como papel.
15. `null2 (nullTOP)` → `out1 (outTOP)` → `moviefileout1 (moviefileoutTOP)`.

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- lumalevel1: qué zonas serán "calientes" (claras) y cuáles "frías".
- feedback + blur1 + level1: largo y suavidad del rastro de calor (más blur = más halo; level más oscuro = rastro más corto).
- ramp1: TODA la paleta. Es lo que más cambia el resultado; anima a probar combinaciones libres.
- noise1 + level2: grano/fibra del papel.
- displace1 Weight: cuánto se deforma la imagen con el papel.
- comp2 Overlay: la textura se ve en las luces y no ensucia los negros.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- Bucle de feedback clásico: feedbackTOP → proceso → comp, y el Target TOP del feedback apunta al comp. Sin el Target, no hay bucle.
- Overlay elegido "porque realza lo claro y respeta lo oscuro".
- Sin valores en el vídeo: hay que ajustar a ojo con el material propio.
- Formato de píxel: no lo dice. En bucles de feedback, ⚠ 16 bit float evita bandas al ir apagándose.

## Para Liminal
- La paleta térmica (arcoíris) NO es Liminal. Pero la técnica sí: **lumalevel → lookup con rampa propia** es nuestra traducción del color de película. Con una rampa negro verdoso `#0d0e0e` → verde tinta `#1d2823` → azul tinta `#245571` → óxido `#733128` → ámbar `#cb8a2c` → crema `#d9d3bf`, las luces quedan cálidas y las sombras frías (MOODBOARD punto 3, "dos temperaturas": 3, 12, 27, 37, 50).
- El bucle feedback + blur sirve para "aura" y estelas suaves alrededor de una figura (punto 7 del moodboard, 6, 45, 53; símbolo aura 54).
- La textura de papel (ruido + displace + overlay) acerca el vídeo a lo "hecho a mano" del bloque selva (collage, textil, xilografía: selva 2, 6, 7). Displace muy bajo para no deformar la arquitectura.
- Evitar: el arcoíris térmico, look de "cámara de vigilancia/ciencia".
- Audio después: el Opacity/brillo del bucle de feedback (level1) con los graves para que el aura respire con el bombo; la posición de la rampa (desplazar el cálido) a 2 compases.

## Etiquetas
color, lookup, feedback, textura, papel, distorsión
