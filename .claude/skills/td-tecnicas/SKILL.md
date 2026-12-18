---
name: td-tecnicas
description: Catálogo de técnicas de TouchDesigner sacadas de 16 tutoriales de YouTube (recetas con operadores y valores). Úsala antes de construir cualquier efecto en TD para Liminal - grano, película, halo, destello, feedback, estelas, slit scan, datamosh, deformación líquida, lumen print, dithering, partículas, profundidad, CRT, detección de bombo - y para saber qué técnica encaja con una idea del moodboard.
---

# Técnicas de TouchDesigner · Liminal

Cada receta (`recetas/<nombre>.md`) sale de un tutorial transcrito: red completa operador a operador, parámetros, trucos y "Para Liminal". Lo marcado con ⚠ es deducido; "(no lo dice)" = valor a calibrar mirando.

## Cómo usarla
1. Busca abajo la capa que necesitas (ver skill `td-capas`: materia → movimiento → luz → color → textura → audio).
2. Lee la receta entera antes de construir. Adapta, no copies: paleta Liminal (verde profundo + ámbar, negros con color), lento, orgánico.
3. Construye en TD con el puente MCP (`get_help` antes de cada parámetro), en un baseCOMP propio, terminando en null.
4. Apunta en la tabla si quedó aplicada y dónde.

## Catálogo por capa (relevancia para Liminal)

### Movimiento / tiempo
| receta | qué hace | Liminal |
|---|---|---|
| `lumen-print-feedback` | Feedback Screen + luma blur guiado por ruido + displace 0.002 + level opacidad 0.995: la imagen se "revela" como foto al sol; variante cianotipia | **alta** |
| `slit-scan-glsl` | Rendija en vivo y lados estirados en el tiempo (shader + feedback) | **alta** (cuerpos, umbral) |
| `feedback-que-gira` | Feedback con giro y suma, separación de color, espejo, bloom | alta reconvertido (anillo de luz, espiral en agua, ámbar y lento); tal cual baja |
| `deformacion-liquida-feedback` | Línea de ruido renderizada + feedback borroso que deforma una imagen; time machine | media |
| `datamosh-optical-flow` | Displace por optical flow en feedback + caché congelada | media (cuerpos que se derriten, suave) |

### Luz
| `film-look-4-looks` | 4 looks en paralelo: bloom soñador, B/N película, solarizado, quemadura (→ ámbar/óxido) | **alta** |
| `flash-destello` | Copia B/N contrastada + LFO → add, zoom, luminance difference, solarizado | **alta** (encendido de fluorescente 0.5 s, no estrobo) |

### Color
| `rampa-termica-papel` | Brillo → color con rampa (lookup) + feedback blur + papel | media (rampa con nuestra paleta, aura) |
| `capas-de-profundidad-ia` | Mapa de profundidad IA en 5 capas de color | media · **requiere instalar TDDepthAnything (Python 3.11, CUDA 11.8): pedir OK a Hugo** |

### Textura
| `grano-vintage` | Simplex3d animado + bloom + curva, sumado; grano de color; capa espejada | **alta** (opacidad 0.06-0.12) |
| `dithering-umbral` | Bayer / ruido como umbral con Hard Mix | media (versión ruido, tipo grabado, 2 colores) |
| `crt-senal-analogica` | Rejilla RGB de tubo, curvatura, franjas de señal que tuercen la imagen | media (solo franjas + bloom; rejilla no) |

### Partículas / materia
| `imagen-a-particulas-pops` | POPs: el movimiento del vídeo suelta partículas con su color | media (polvo/ceniza, pocas, cálidas) |
| `morph-nubes-puntos` | Morph entre .ply igualando puntos con fit; explosión con lag | media-baja (riesgo "partículas genéricas") |
| `blob-track-estelas` | Seguimiento de manchas con estela y textos | baja (solo la estela) |

### Audio (siempre al final; ver `td-audio-despues`)
| `bombo-por-pendiente` | Bombo/caja/hats por pendiente del espectro | **alta** (aplicada en `/project1/audio_luz`) |

## Reglas Liminal al aplicar
- Prohibido (ADN-VISUAL): neón azul, simetría psicodélica, estética HUD/datos, partículas genéricas, estrobo rápido, motivos de Pangea.
- Determinismo: semillas por frame (`me.time.frame`), nada aleatorio sin semilla.
- Licencia Non-Commercial: máx 1280×1280; grabar MJPEG .mov + pcm16 y pasar a MP4 con FFmpeg.
- Varios tutoriales venden su .toe (Patreon/Gumroad): no lo tenemos ni hace falta; la receta basta.
