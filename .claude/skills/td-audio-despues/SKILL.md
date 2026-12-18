---
name: td-audio-despues
description: Conectar el audio a un visual de Liminal en TouchDesigner DESPUÉS de que el look esté decidido - detección de bombo/caja/hats por pendiente, graves suavizados, y qué parámetro mover con cada uno. Úsala solo cuando Hugo haya aprobado el look sin audio.
---

# Audio, después del look

Regla: el audio no diseña la imagen, solo hace latir parámetros que ya funcionan quietos.

## Señales (receta completa en `bombo-por-pendiente.md`; red viva en `/project1/audio_luz`)
- **Golpe de bombo**: audiospectrum (una muestra por Hz) → trim 50-300 Hz → analyze average → slope → lag (0 / 0.32) → math fromrange 1.3-4.5 → limit 0-1 → null. Un pico limpio cada 0.47 s a 128 BPM; ignora el bajo sostenido.
- Caja 2500-4500 Hz (ganancia 3, umbral 0.6) · hats 8000-15000 Hz (ganancia 10, umbral 0.3).
- **Graves (energía lenta)**: lowpass 250 Hz → rms → rango → lag 0.15/0.8.
- **Deriva**: speedCHOP con velocidad base + graves (el tiempo avanza más rápido con el bajo).

## Qué mover (suave; nunca estrobo)
| señal | parámetro | cantidad |
|---|---|---|
| bombo | luz: level brightness / halo de altas luces / flash 0.5 s | +0.3 a +0.9, sin quemar el blanco |
| graves | velocidad de deriva, peso del displace, opacidad del feedback | pequeña |
| caja | encendido de una segunda luz o del grano de color | puntual |
| hats | detalle fino: grano, borde de humo | mínimo |

Comprueba con `inspect_values(record_seconds)` y graba un vídeo; mide brillo con FFmpeg signalstats (que los picos no lleguen a 255).
