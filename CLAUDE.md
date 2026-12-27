# LIMINAL VISUALS — estudio de vídeo e imagen de Liminal Records

Proyecto creado el 18 dic 2026. Aquí Hugo pide vídeos e imágenes de Liminal **en lenguaje natural** y Claude los dirige, construye, revisa y renderiza.
Hugo programa a nivel cero: explica cada paso en llano, enséñale el resultado (frames o MP4) y no le pidas que toque código.

## Lo primero, siempre
1. Lee `brand/ADN-VISUAL.md`: la estética (técnica de Pangea, alma de Liminal; paleta 90/10; tratamientos L1-L5; 128 BPM; BANNED).
2. Mira la pieza anterior más parecida en `piezas/` (su `SPEC.md` y `QC.md`).

## Flujo de cada pieza (el comando `/visual <idea>` lo hace entero)
1. **Dirección** → agente `director-video`: escribe `piezas/<slug>/SPEC.md` (3 caminos, el elegido, plano a plano en compases, textos exactos, criterios de aceptación).
2. **Construcción** → copia `plantillas/liminal-base/` a `piezas/<slug>/` y adapta `index.html` (motor HyperFrames: HTML + GSAP + shader WebGL). Lee la skill `/hyperframes` antes de escribir la composición. Para piezas que necesiten React o datos, usa `remotion/` con las skills `remotion-*`.
3. **Check** → `npx -y hyperframes@0.10.49 check` dentro de la pieza (arregla errores; valora los avisos de zona segura, contraste y tamaño mínimo de 28 px).
4. **Snapshots** → `npx -y hyperframes@0.10.49 snapshot --at <segundos>` y míralos antes de renderizar.
5. **Revisión de frames** → agente `revisor-frames` sobre los snapshots o el render. Arregla todos los P0.
6. **Render** → `npx -y hyperframes@0.10.49 render -q delivery -o ../../renders/<slug>_v<n>.mp4` (unos 2 min por cada 15 s).
7. **QC frame a frame** → agente `revisor-frame-a-frame` (usa `scripts/frames.sh <video> info|stats|sheet|range|all`). Escribe `piezas/<slug>/QC.md`.
8. **Exportar para Instagram** → `bash scripts/export-ig.sh renders/<slug>_v<n>.mp4` → `_IG.mp4`.
9. Enséñale a Hugo la hoja de contacto (`frames/<video>/sheet.png`) y la ruta del MP4. Para iterar: "más lento", "menos naranja", "otra tipografía"… → nueva versión `_v<n+1>`, nunca sobrescribir.

Para una imagen fija (post, portada): mismo flujo, `snapshot --at <t>` del frame elegido, o una composición de duración 1 s.

## Herramientas instaladas
- **FFmpeg 9.1** (winget, Gyan). No está en el PATH de esta shell: los scripts lo buscan solos; a mano: `export PATH="$(ls -d /c/Users/hugos/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin):$PATH"`.
- **HyperFrames 0.10.49** (HeyGen, Apache 2.0): motor principal. Versión fijada en cada pieza.
- **Remotion 4.0.550** en `remotion/` (`npm run dev` abre su Studio). Licencia gratis para equipos de hasta 3 personas.
- **Skills del proyecto** (`.claude/skills/`): `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `remotion-to-hyperframes`, `figma`, las 15 `remotion-*`, y las de TouchDesigner hechas de los tutoriales: `td-capas` (método por capas, looks base GLSL), `td-tecnicas` (16 recetas) y `td-audio-despues` (`remotion-best-practices`, `remotion-render`, `remotion-docs`…). Las globales de Hugo también sirven: `video`, `canvas-design`, `algorithmic-art`, `frontend-design`, `theme-factory`.
- **Agentes** (`.claude/agents/`): `director-video`, `revisor-frames`, `revisor-frame-a-frame`, `td-tutoriales` (busca y estudia tutoriales de TD → `tutoriales/<id>/PASOS.md`) y `td-disenador` (construye y graba en TD con el puente).
- **MCP**: para crear vídeo en local no hace falta ninguno. `remotion` (licencias) y `hyperframes` (nube de HeyGen) están registrados desde el 18 dic por petición de Hugo (ver "Sistema").

## TouchDesigner (desde el 18 dic 2026)
- TouchDesigner **2025.33550**, licencia Non-Commercial: salida máxima **1280×1280** (reels: exportar 720×1280 o por piezas y montar el final en HyperFrames).
- Puente MCP oficial de Derivative **TDMCP 1.1.64**: `touchdesigner/tdmcp/tdmcp.tox`. Se arrastra al proyecto de TD → P → pestaña MCP → Active On. Puerto 13316, solo localhost, pide permiso en TD la primera vez.
- Registrado en Claude Code (scope local) en `C:\Users\hugos` y en `liminal-visuals`. Las herramientas aparecen en la sesión siguiente con TD abierto y el puente activo.
- `execute_code` ejecuta Python con acceso a todo el PC: usarlo solo para trabajar dentro de TD. Guardar copia del `.toe` antes de cambios grandes.
- **Skills oficiales de TD (TDMCPSkills):** en la primera sesión con el puente, pulsar "Install Skills" en el panel MCP del tdmcp (o pedírselo a Hugo) y comprobar que no salen duplicadas.
- **Tutoriales:** `/tutorial-td <enlace>` → `scripts/tutorial.sh` (yt-dlp + FFmpeg) saca transcripción, capturas y hojas de contacto en `tutoriales/<id>/`, y se replica en TD. Biblioteca de componentes propios: `touchdesigner/biblioteca/`.
- **Moodboard leído:** `brand/MOODBOARD.md` (qué se repite en el Figma 03 · Archivo, paleta y técnica de TD para cada cosa). Hojas numeradas en `refs/moodboard/`. Índice de tutoriales: `tutoriales/INDICE.md`.
- **Grabar desde TD (licencia gratis):** H.264/H.265 piden licencia comercial → `moviefileoutTOP` con códec `mjpa` (.mov) y audio `pcm16` (MP3 exige 44,1 kHz), más un `executeDAT` que fuerce el cook mientras graba; luego FFmpeg a MP4. TD va lento con su ventana en segundo plano: las capturas sueltas engañan, mejor grabar.
- **YouTube:** pedir subtítulos `es` da error 429; algunos vídeos dan 403 sin `curl_cffi` (no instalado). `tutorial.sh` sigue con la transcripción.
- Recursos externos útiles: DBraun/TouchDesigner_Shared (GPL), td-shadertoy (MIT), awesome-touchdesigner, Audio Analysis 2.0 (derivative.ca). Revisar la licencia antes de usar algo en una pieza publicada.
- Licencia del puente: vale para visuales propios del sello; no para montar servicios de anuncios ni usar imágenes de terceros sin derechos.

## Sistema (18 dic 2026): cómo se crea cualquier pieza
- **Entrada única:** `/visual <idea>` (ver `.claude/commands/visual.md`): brief (tema del EP + emoción + audio + material) → director → **3 fotogramas clave y PARADA para que Hugo dirija** → generar lo que falte → ruta A (HyperFrames), A2 (Remotion), B (TouchDesigner) o C (TD + HyperFrames) → revisores → render → QC → IG.
- **Material de Hugo:** `entrada/` en el PC y la carpeta de Drive **"Liminal · Entrada"** (id `13jmMWQuEbjLQf5kOsXH4mtvXA2YDU8aO`, vía el conector de Google Drive).
- **Generación:** Gemini en Chrome (sesión de Hugo, gratis, sección Imágenes), Canva `generate-image` (conector) y TD generativo. Prompts en `piezas/<slug>/assets/generado/PROMPTS.md`.
- **Navegador (permiso de Hugo, 18 dic):** Claude puede entrar en su Chrome (extensión Claude in Chrome) u Opera, navegar y usar sus cuentas abiertas cuando el trabajo lo pida (Gemini, Figma, Pinterest, YouTube, GitHub, HeyGen, Remotion). Límites: Hugo pone las contraseñas y los códigos; nada de pagos, publicaciones ni envíos sin su OK.
- **Instalado desde fuentes oficiales:** plugin `hyperframes@hyperframes` 0.10.49 (GitHub heygen-com/hyperframes, scope proyecto; las skills antiguas están en `.claude/skills-respaldo-2026-12-18/`), Remotion 4.0.550 (npm) + skills `remotion-*`, MCP `remotion` (https://remotion.dev/mcp: solo licencias) y MCP `hyperframes` (https://mcp.heygen.com/mcp/hyperframes/: nube de HeyGen; Hugo tiene que autenticarse con `/mcp`; subir material o renderizar ahí, solo con su OK por pieza).
- **Permisos sin preguntar:** `.claude/settings.local.json` (web, navegador, TD, lectura de Drive/Figma, Canva para generar, comandos del flujo de vídeo).

## Blender (27 dic 2026)
Para trabajar en Blender: lee primero `blender/CONTEXTO.md` (vídeos, capas sueltas con transparencia, datos de la escena y del groove, y lo que Hugo quiere).

## Reglas
- **Privacidad**: no enviar la "usage note" ni `events`/`usage` de HyperFrames, y no usar `share`, `publish`, `cloud render` ni subir nada fuera sin el OK de Hugo.
- Nada se publica en redes desde aquí. Se entrega el archivo; publica Hugo.
- Material de Hugo: fotos y audio se copian a `piezas/<slug>/assets/`, nunca se mueven del original.
- Fuentes: Unbounded (OFL, `brand/fonts/`) e IBM Plex Mono (incluida). Ninguna otra sin `@font-face` a un archivo de `assets/fonts/`.
- Determinismo: nada de `Math.random()` ni `Date.now()`; el ruido sale de un hash del número de frame.
- No copiar a Pangea: ni motivos (ojo, flor, serpientes, cuerpos), ni su naranja de fondo, ni su tipografía.
- Al acabar una sesión de trabajo aquí, apunta en `C:\Users\hugos\SISTEMA-CENTRAL\ESTADO-LIMINAL.md` qué pieza se hizo y dónde está.

## Estructura
```
brand/        ADN-VISUAL.md · logo · fonts/
refs/         liminal/ (portadas, pins del EP) · pangea/ (notas)
plantillas/   liminal-base/ (shader L1+L3+L4+L5, tipografía, tecleo mono) · hf-ejemplo-warm-grain/
piezas/       una carpeta por pieza: SPEC.md, index.html, assets/, QC.md
remotion/     proyecto Remotion (React)
renders/      MP4 finales (_vN y _vN_IG)
frames/       hojas de contacto, PNG y stats de cada render
scripts/      frames.sh (revisión) · export-ig.sh
```
