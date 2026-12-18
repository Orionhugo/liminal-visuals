# Color Depth Map (título deducido de la transcripción) · Xtal
enlace: https://www.youtube.com/watch?v=xC1nFKRuC5U · ~16:50 (según los subtítulos) · licencia: no la menciona. No hay video.info.json ni capturas; transcripción sin marcas de tiempo. Dice que los enlaces de instalación están "en la descripción" (no la tenemos).

## Qué consigue (2-3 frases, en llano)
Saca un "mapa de profundidad" de cualquier foto o vídeo con IA (qué está cerca y qué está lejos, en grises), lo corta en 5 capas de distancia y pinta cada capa de un color. Así una imagen normal se convierte en bandas de color por distancia, como un mapa topográfico del espacio. Luego añade bordes entre capas y un giro de tono para probar paletas.

## Red completa
### Requisito (instalación externa, NO hecha: pide OK de Hugo)
- Componente **TDDepthAnything** (repositorio de GitHub, enlace en la descripción del vídeo). Requiere **Python 3.11** y **CUDA Toolkit 11.8**, descargar el repositorio y seguir sus pasos. Después se arrastra el componente al proyecto y se comprueba que "el motor está conectado".

### Cadena
1. `moviefilein1 (moviefileinTOP)` → foto o vídeo.
2. `TDDepthAnything (componente)` ← moviefilein1. Sale un mapa de profundidad en grises (brillo = profundidad estimada).
3. `null_depth (nullTOP)` ← TDDepthAnything. Punto limpio para ramificar.
4. `blur1 (blurTOP)` ← null_depth. Suaviza saltos y pequeñas variaciones. Valor (no lo dice): bajo = más detalle; alto = regiones más suaves.
5. `level1 (levelTOP)` ← blur1. Black Level, Brightness, Gamma o Contrast "según haga falta" para separar mejor las profundidades. Valores (no lo dice).
6. Capa de profundidad (se hace 5 veces, una por capa):
   - `thresh1 (thresholdTOP)` ← level1. Threshold = qué rango de profundidad entra. **Soften** (`soften`): bajo = corte duro; más alto = transición gradual. "Dejamos algo de suavidad para evitar bordes duros entre capas." Valores (no lo dice), salvo la última capa: **threshold ≈ 0.12**.
   - `const1 (constantTOP)` → color de la capa.
   - `mult1 (multiplyTOP)` ← input 0 = thresh1, input 1 = const1 (⚠ orden; en Multiply da igual). Pinta la capa.
   - Duplicar (threshold + constant + multiply) 4 veces más, cambiando el Threshold y el color en cada una.
7. `comp_capas (compositeTOP)` ← los 5 multiply. **Operation = Add**. Mapa de profundidad en color.
   - La capa de threshold ~0.12 cubre más imagen → su color es el que más pesa: usarla como color base y ajustar los demás alrededor.
   - Probar otras operaciones en este composite: **Difference, Brightest (Maximum), Divide** dan estructuras distintas con el mismo montaje.
8. `edge1 (edgeTOP)` ← comp_capas. Extrae los bordes entre regiones de color.
9. `comp_edge (compositeTOP)` ← comp_capas + edge1. **Operation = Overlay**: devuelve los bordes a la imagen, más definición entre capas.
10. `hsv1 (hsvadjustTOP)` ← rama desde el mapa de color (⚠ desde comp_edge o comp_capas). **Hue Offset** para girar toda la paleta a la vez sin perder la estructura. Él vuelve a una paleta morada y retoca colores individuales.
11. `out1 (outTOP)` → `moviefileout1 (moviefileoutTOP)` (ruta y formato a elegir; Record).

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- Los 5 Threshold: dónde cae cada corte de distancia. El de ~0.12 manda en la paleta.
- Soften de cada threshold: bordes duros (cartel) o degradados (niebla).
- Colores de los 5 constant: la paleta.
- Operación del composite: Add (suma, se aclara), Difference, Brightest, Divide.
- blur1: lo "suaves" que son las regiones.
- hsv Hue Offset: rotar la paleta entera para probar rápido.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- Depende de una instalación externa pesada (Python 3.11, CUDA 11.8, GPU NVIDIA). **No instalar sin el OK de Hugo.** Alternativa sin instalar: usar como "profundidad" una imagen generada o una rampa/luminancia (menos preciso).
- Con Add y 5 capas superpuestas puede pasarse de 1: ⚠ formato 16 bit float o bajar los colores.
- "No hay un resultado fijo": umbrales, colores, operación, blur y HSV cambian todo.

## Para Liminal
- Muy útil para la **escala**: separar la figura diminuta (cerca) de lo inmenso (lejos), MOODBOARD punto 1 (cueva 18, 33; escalera 5, 44; pasillo de arcos 17, 32; bloque en niebla 46).
- Uso Liminal: en vez de colores planos, cada capa = un tono de la paleta de película: lejos = azul tinta `#245571`/verde tinta `#1d2823` (frío, niebla), medio = musgo `#3f4731`, la fuente de luz = ámbar `#cb8a2c`. Soften alto para que parezca niebla por capas y no un cartel.
- Las bandas por profundidad recuerdan al L1 "curvas de nivel del umbral" y a los contornos de grabado: el edgeTOP en overlay suave da esa línea fina.
- Evitar: Difference/Divide y paletas saturadas tipo póster psicodélico; morado-rosa (BANNED).
- Audio después: el Threshold de la capa más lejana o la opacidad de una capa (la "niebla") respirando a 2 compases; el ámbar de la capa de luz con el bombo.

## Etiquetas
color, profundidad, IA, capas, composición, niebla
