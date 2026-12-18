---
name: td-capas
description: Cómo se construye un visual de Liminal en TouchDesigner apilando capas (materia, movimiento, luz, color, textura y, al final, audio). Úsala cuando Hugo pida un look, un visual, una pieza en TD o "que se sienta" algo; antes de td-tecnicas. Incluye los looks base propios (luz en el agua, niebla con luz, humo) y la capa película como shaders GLSL.
---

# Capas · el método visual de Liminal

Hugo (18 dic 2026): "orgánico, no ficticio, cercano pero abstracto, que sientas antes que detectes". Un look suelto no basta: **el visual sale de combinar muchas capas**. Primero se diseña la imagen; **el audio entra el último**, conectado a parámetros que ya funcionan.

## La pila (de abajo arriba)
| # | capa | pregunta | de dónde sale |
|---|---|---|---|
| 1 | **Materia** | ¿qué hay? (real, de cerca) | material de Hugo (`entrada/`, Drive "Liminal · Entrada"), fotos/vídeo tratados, Gemini, o shaders base: `luz_agua`, `niebla_luz`, `humo` |
| 2 | **Mezcla de materias** | ¿qué se cruza? | 2-3 materias con composite (screen, multiply, luminance matte). Ej.: humo como máscara de agua; niebla delante de una foto |
| 3 | **Movimiento / tiempo** | ¿cómo respira? | td-tecnicas: `lumen-print-feedback`, `slit-scan-glsl`, `feedback-que-gira`, `deformacion-liquida-feedback`, `datamosh-optical-flow`. Siempre lento |
| 4 | **Luz** | ¿de dónde viene la luz? | `film-look-4-looks` (bloom soñador), `flash-destello` (encendido), halo de altas luces |
| 5 | **Color** | ¿qué temperatura? | lookup con rampa de la paleta (`rampa-termica-papel`), dos temperaturas, negros con color |
| 6 | **Textura** | ¿qué superficie? | `grano-vintage`, capa `pelicula.glsl`, `dithering-umbral` muy suave, franjas de `crt-senal-analogica` |
| 7 | **Audio** (último) | ¿qué parámetro late? | skill `td-audio-despues` |

## Reglas de combinación
- Mínimo 3 capas activas además de la textura; máximo una capa "protagonista" de movimiento a la vez.
- Abstracto pero real: si se reconoce el objeto a la primera, acerca, desenfoca o recorta; si parece generado por ordenador, mete materia real o grano.
- Paleta: verde profundo #0d0e0e–#1d2823–#3f4731 dominante, ámbar #cb8a2c/#d9bd69 y óxido #733128 como luz (90/10).
- Velocidades: deriva de ruido 0.03-0.06 por segundo; feedback con opacidad 0.95-0.995.
- Cada capa en su baseCOMP con entrada/salida null, para encender/apagar y reordenar.

## Looks base incluidos (`shaders/`)
- `_comun.glsl`: hash, noise, fbm deterministas. Se pega donde dice `//@COMUN`.
- `luz_agua.glsl`, `niebla_luz.glsl`, `humo.glsl`: uniform `uP` = (tiempo s, semilla, calidez 0-1, intensidad).
- `pelicula.glsl`: uniform `uF` = (frame, grano ~0.09, halo ~0.6, viñeta ~0.55).
- En TD: textDAT (language glsl) → glslTOP (pixeldat, 720×1280, rgba16float, vec0name). Red de ejemplo: `/project1/looks` en `touchdesigner/liminal-td.toe`.
- Vista previa sin TD: `python scripts/looks_preview.py 360 640 <carpeta>`.

## Flujo
1. Elige 1-2 materias + 1 movimiento + luz + color + textura (escríbelo como receta en `piezas/<slug>/TD.md`).
2. Copia del .toe antes. Construye capa a capa y mira cada una.
3. Saca 3-4 fotogramas con variaciones y enséñaselos a Hugo antes del audio.
4. Solo entonces: `td-audio-despues`.

**Aviso TD:** guardar muchos fotogramas seguidos con `.save()` desde execute_code puede colgar TD (pasó el 18 dic). Mejor de uno en uno o grabar vídeo.
