# Índice de tutoriales de TouchDesigner

Se descargan con `bash scripts/tutorial.sh <enlace>` y los estudia el agente `td-tutoriales`.

| id | Título · canal | Técnica | Estado |
|---|---|---|---|
| H2ZvNA7UvQo | A More Accurate Beat Detection (#77) · bileam tschepe | Bombo, caja y hats por **pendiente** del espectro (slope CHOP): ignora el bajo sostenido | Descargado · **aplicado** en `audio_luz` (null_golpe) el 18 dic · PASOS.md completo |
| j1YEivd1ISI | Vintage Grain · Xtal | Grano de película: simplex3d animado + bloom + function, sumado; grano de color randomgpu a poca opacidad; capa espejada | Descargado · **aplicado en parte** (grano de color) · PASOS.md con valores leídos en pantalla |
| ysZ6ngyNGmE | Film Look Color Grading · Xtal | 4 looks en paralelo: bloom de ensueño (level → threshold → blur → screen → bloom), monocromo de película, solarizado y "film burn" rojo | Solo transcripción (YouTube dio 403 al vídeo) · **aplicado** el halo de altas luces · PASOS.md |
| zvWeddryX6c | Designing Impactful Flash Effects · Xtal | Flash: monochrome + level con LFO cuadrado → add sobre el vídeo, zoom leve en el flash, composite "luminance difference" | Descargado · PASOS.md con valores leídos en pantalla · pendiente de aplicar |
| w8c33t2CgtA | Datamoshing on TouchDesigner · Neurotypique | Feedback + displace con Optical Flow (solo Windows), caché que congela el movimiento → arrastre tipo datamosh | Solo transcripción · PASOS.md |
| gWusA464neI | Gráfico de datos audio-reactivo + displace + blob track (último de 2023, "Merry Crisis") · PPPANIK | Línea de ruido (TOP→CHOP→SOP) que avanza con el audio; su render con feedback (blur 7, level 0,99) deforma una imagen; time machine con ruido | Solo transcripción (sin info.json) · PASOS.md |
| BEUKPKxKa_Q | Interactive Particle (Image to Particle) · Axi0m | POPs: Optical Flow → partículas que salen del contorno con el color del vídeo, feedback de estelas y bloom | Solo transcripción (frames vacío) · PASOS.md, expresiones deducidas |
| ATLhkFcQZN0 | particlewave [audio-reactive tutorial 001] · eclipsys // | Particle SOP "Render as Lines" + feedback que rota (-208°) y suma → simetría radial; rgbaDelay, mirror, bloom, audio a opacidad | Descargado sin voz · red reconstruida desde capturas · PASOS.md |
| uvSpe4YiZDs | Thermal Vision Effect · Xtal | Luma level → bucle feedback+blur+level (comp Over como target) → lookup con rampa; textura de papel: noise → displace → comp Overlay | Solo transcripción (sin valores) · PASOS.md |
| xC1nFKRuC5U | Color Depth Map · Xtal | Profundidad con IA (TDDepthAnything: pide Python 3.11 + CUDA 11.8, **no instalado**) → 5 capas threshold × constant → composite Add → edge en Overlay → HSV | Solo transcripción · PASOS.md |
| e2on3iwVcEo | GLSL Slit Scan Effect · The Interactive & Immersive HQ | Feedback + GLSL: rendija viva en el centro y estela que se propaga a los lados (código en PASOS.md) | Solo transcripción · PASOS.md |
| pegsP5VoQIA | Blob Track · Xtal | blobtrack TOP + instancias de círculos con estela de feedback + textos con datos (DAT→CHOP→TOP, reorder 32 bit) | Solo transcripción (nombres de operadores deducidos) · PASOS.md |
| nOYQGxdpYgw | Dithering con matriz de Bayer · (canal no consta) | Composite **Hard Mix** contra una textura umbral (Bayer 8×8 repetida o ruido fino), misma resolución 1:1, nearest pixel | Solo transcripción · PASOS.md |
| 3sDCdwstSDc | AUDIOREACTIVE LUMEN-PRINT · PPPANIK | Copia analógica al sol (lumen print): feedback screen + luma blur con ruido + displace mínimo + level 0,995; capas con matte y Maximum; golpe RMS cambia de imagen y color (.toe en Patreon, técnica completa en el vídeo) | Solo transcripción · PASOS.md · pendiente |
| sE716KGZw0w | morphing particles and pointclouds using TOPs · wxll | Morph entre nubes de puntos .ply: fit 2X + Limit 800×800 (mismo nº de puntos), switch con blend, explosión con noise + lag asimétrico, count al soltar la tecla (.ply y posproducción en Patreon) | Solo transcripción · PASOS.md · pendiente |
| 3rPiO73Ny_g | CRT/analog distorted TV screen effect · phase space | Pantalla de tubo: hexágonos RGB instanciados (3 renders en screen), columnas desfasadas con pattern CHOP; ruido, lens distort, bloom; franjas con 2 ruidos (scale X 0,17) → average → slope → displace (.toe en Gumroad) | Solo transcripción · PASOS.md · pendiente |

## Buscados y no descargados (candidatos)
- Feedback: `a7KtirwLoyo` (Okamirufu), `JkKHKsY31no` (Interactive & Immersive HQ), `88GuBq_Y1ns` (Pao Olea)
- Imagen a nube de puntos: `3xNk2FgFKiM` (nicholaspjm), `TbM2_Cvygww` (PPPANIK)
- VHS: `WS4iZxoQT5s` (bileam #18)
- Paisajes generativos: `kmDYZ8JmQyM` (supermarket sallad) · Crecimiento orgánico: `BKiK9G53WOw` (bileam #25)
- Ableton + TD: `8fBo5oFZPck` (bileam)

## Avisos técnicos (YouTube, 18 dic 2026)
- Pedir subtítulos "es" (traducción automática) provoca el error **429**. El script pide ahora solo inglés.
- Algunos vídeos dan **403** sin "impersonation" (haría falta instalar `curl_cffi`, pendiente del OK de Hugo). El script sigue y se queda con la transcripción.

## Añadidos desde las referencias de Instagram de Hugo (18 dic, otra sesión) → recetas en `touchdesigner/TECNICAS.md`
| id | Título · canal | Técnica | Estado |
|---|---|---|---|
| BEUKPKxKa_Q | Interactive Particle (Image to Particle) · Axi0m | Vídeo → partículas POP con optical flow | Transcripción (vídeo 403) |
| ATLhkFcQZN0 | particlewave 001 · eclipsys | Partículas audio reactivas | Sin subtítulos · 145 capturas |
| sE716KGZw0w | morphing particles and pointclouds using TOPs · wxll | Nubes de puntos con instancing | Transcripción |
| pegsP5VoQIA | Blob Track · Xtal | Blob tracking + estelas + números | Transcripción |
| 3sDCdwstSDc | Audioreactive Lumen-Print · PPPANIK | Feedback + luma blur con máscara de noise | Transcripción |
| gWusA464neI | Audioreactive Pseudo-Data-Graph Displacement · PPPANIK | Línea de datos falsa que desplaza + blobs | Transcripción |
| w8c33t2CgtA | Datamoshing · Neurotypique | Feedback + displace con optical flow | Transcripción |
| nOYQGxdpYgw | Dithering · Neurotypique | Dither Bayer / hard mix | Transcripción |
| 3rPiO73Ny_g | CRT/analog TV · phase space | Fósforos RGB instanciados + barrido | Transcripción |
| xC1nFKRuC5U | Color Depth Map · Xtal | Depth Anything + franjas de color | Transcripción (necesita plugin) |
| e2on3iwVcEo | GLSL Slit Scan · IIHQ | Slit scan con GLSL en feedback | Transcripción |
| uvSpe4YiZDs | Thermal Vision · Xtal | Mapa de calor con lookup + ramp | Transcripción |
