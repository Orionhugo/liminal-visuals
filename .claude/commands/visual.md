---
description: Crea un vídeo o imagen de Liminal desde una idea en lenguaje natural. Recoge el material, propone 3 fotogramas clave, elige la ruta (código, TouchDesigner o mixta), construye, revisa, renderiza y exporta.
argument-hint: <idea en tus palabras, p. ej. "reel de 15 s de la 5.47, emoción: entrar en la cueva">
---

Hugo quiere: $ARGUMENTS

Sigue `CLAUDE.md` (sección "Sistema") sin saltarte pasos. Hugo programa a nivel cero: en cada paso dile en una línea qué haces.

## 0 · Brief (una sola tanda de preguntas, solo lo que falte)
Una pieza = **un tema del EP + una emoción + su audio + su material**. Si falta alguno de los cuatro, pregúntalo en UNA pregunta con opciones. Si Hugo dice "decide tú", decide.
- Audio: búscalo en `Desktop\01 ACTIVOS\<tema> Project\` (el export más reciente). Copia el trozo a `piezas/<slug>/assets/` con FFmpeg, nunca lo muevas.
- Material: mira `entrada/` (lo que Hugo deja en el PC) y la carpeta de Drive **"Liminal · Entrada"** (lo que sube desde el móvil, vía el conector de Google Drive). Cópialo a `piezas/<slug>/assets/`.

## 1 · Dirección y 3 fotogramas clave (PARADA)
1. Lee `brand/ADN-VISUAL.md`, `brand/MOODBOARD.md` y la pieza anterior más parecida en `piezas/`.
2. Lanza `director-video` → `piezas/<slug>/SPEC.md` (3 caminos, el elegido, plano a plano en compases).
3. Haz **3 fotogramas clave** (inicio, golpe, final): con material de Hugo tratado, o generados (paso 2), o un `snapshot` rápido.
4. **Para y enséñaselos a Hugo.** No construyas el vídeo hasta que diga cuál o qué cambia.

## 2 · Generar material que falte (si hace falta)
Por orden de preferencia:
1. **Material de Hugo** (siempre primero).
2. **Gemini** en Chrome (`gemini.google.com`, sesión de Hugo, sección Imágenes): prompts sacados de MOODBOARD.md, sin nombres de artistas y sin Pangea. Descarga a `piezas/<slug>/assets/generado/` y apunta el prompt en `generado/PROMPTS.md`.
3. **Canva** `generate-image` (conector ya conectado).
4. **TouchDesigner** generativo (niebla, ruido, luz) sin imagen de partida.
Lo de Pinterest y el moodboard es solo para referencia y nunca entra en una pieza publicada.

## 3 · Elegir la ruta de construcción
| Ruta | Cuándo | Cómo |
|---|---|---|
| **A · Código (HyperFrames)** | Tipografía, montaje por compases, cortes exactos, títulos, teaser con textos | Copia `plantillas/liminal-base/`, carga la skill `hyperframes:hyperframes`, `check` → `snapshot` → render |
| **A2 · Remotion** | Piezas con datos, listas o React | `remotion/` + skills `remotion-*` |
| **B · TouchDesigner** | Reactivo al audio, orgánico, feedback, materia viva | Agente `td-disenador` sobre `touchdesigner/liminal-td.toe` (copia antes), grabación MJPEG con audio → FFmpeg a MP4 |
| **C · Mixta (la más habitual)** | TD para la imagen viva + HyperFrames para tipografía, montaje y final | B → `renders/<slug>_td_v<n>.mp4` → se usa como vídeo de fondo en la composición de A |
Si falta una técnica de TD, lanza antes `td-tutoriales` con lo que se busca.

## 4 · Revisión, render y QC
1. `revisor-frames` sobre snapshots o fotogramas. Arregla los P0.
2. Render a `renders/<slug>_v<n>.mp4` (nunca sobrescribir; cada cambio = `v<n+1>`).
3. `revisor-frame-a-frame` → `piezas/<slug>/QC.md`.
4. `bash scripts/export-ig.sh renders/<slug>_v<n>.mp4` y `bash scripts/frames.sh <render> sheet`.

## 5 · Entrega
Enseña a Hugo la hoja de contacto (descríbela), las rutas del MP4 y del `_IG.mp4`, las 3 decisiones creativas y qué cambiarías con más tiempo. Pregunta qué ajustar.
Apunta la pieza en `C:\Users\hugos\SISTEMA-CENTRAL\ESTADO-LIMINAL.md`. Nada se publica ni se sube fuera: publica Hugo.
