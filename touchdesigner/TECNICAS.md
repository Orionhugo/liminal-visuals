# Recetario de técnicas de TouchDesigner — referencias de Hugo (18 dic 2026)

Sacado de las referencias que Hugo mandó (reels de pbltrr, wxll.hx, hintenauchmith y abysshinnnn) y de los tutoriales que las explican (transcripciones en `tutoriales/<id>/`).
Cada receta: **qué es → cadena de nodos → mandos → versión Liminal**. Úsalas como piezas: casi todas son "filtros" que van entre un `Movie File In` y la salida, y se apilan.

Notación: `A → B` es conectar; `[feedback: X]` significa que el Target del Feedback TOP es X (bucle).

---

## Bloque 1 · Filtros de imagen ("looks")

### 1. Mapa de calor / térmico  — ref. pbltrr "TouchFilter" (flores con manchas azul-rojo-amarillo)
Tutorial: Xtal `uvSpe4YiZDs`.
- `Movie File In → Level (luma: oscuros/claros) → Lookup ← Ramp` (la rampa es la paleta: azul → verde → amarillo → rojo → blanco).
- Movimiento de "calor": `Feedback → Blur → Level` en bucle, `Composite (over)` encima del original.
- Textura: `Noise → Level → Blur → Displace (input 2 = noise)` y `Composite (overlay)` del noise a poca opacidad.
- pbltrr además suaviza mucho (blur grande) y mete grano y bloom → "flores de luz".
- **Liminal:** rampa con la paleta cálida del EP (tinta #245571 → musgo #3F4731 → ámbar #CB8A2C → brasa #C9591D → cera #D9D3BF). Aplicada solo a las altas luces y mezclada con el original (lookup al 40-60 %), queda nostálgica en vez de "cámara térmica".

### 2. Grano vintage  — Xtal `j1YEivd1ISI` (ya aplicado en parte por la otra sesión)
- `Noise (simplex 3D, animado con absTime) → Bloom → Function` sumado al vídeo; grano de color `Noise (random GPU)` a poca opacidad; capa espejada.

### 3. Look de película / halo  — Xtal `ysZ6ngyNGmE` (aplicado el halo)
- Halo de ensueño: `Level → Threshold (solo altas luces) → Blur grande → Composite (screen) → Bloom`.
- Otros 3 looks en paralelo: monocromo de película, solarizado, "film burn" rojo (útil para transiciones).

### 4. Dither de 1 bit / "recibo de papel"  — ref. wxll TD30 "1-bit Dither", "Receipt Paper"
Tutorial: Neurotypique `nOYQGxdpYgw`.
- Base: imagen en gris → `Composite (hard mix)` con una textura umbral (dither = comparar cada píxel con su umbral).
- Matriz de Bayer: tabla (DAT) → `DAT to CHOP` → `CHOP to TOP` → `Tile` a la resolución, filtro **nearest** (sin interpolar), resolución cuadrada y 1:1 de píxel.
- Variantes: usar noise como umbral (dither aleatorio) o dos noises combinados.
- "Receipt paper": dither + papel crema (`Constant` #EDE6D6) + tinta negra/gris, algo de blur y textura de papel. Encaja con el lado "archivo" de Liminal.
- **Liminal:** dos tintas de la paleta (p. ej. tinta #245571 sobre cera #D9D3BF) en vez de blanco y negro.

### 5. Mapa de profundidad en color  — ref. wxll "Depth Map"
Tutorial: Xtal `xC1nFKRuC5U`. **Necesita el componente "TD Depth Anything"** (IA, GitHub de Torin Blankensmith; tutorial `9-e4MguRDA0`). Pendiente de instalar con OK de Hugo.
- `Movie File In → TDDepthAnything → Null → Blur → Level`.
- Por cada franja de profundidad: `Threshold → Multiply ← Constant (color)`; 5 franjas → `Composite (add)`.
- Extra: `Edge → Composite (overlay)` para contornos; `HSV Adjust` para girar el tono.
- **Liminal:** cada franja un color de la paleta; el fondo lejano en oscuro (la figura sale de la oscuridad).

### 6. CRT / pantalla analógica  — ref. wxll "CRT", abysshinnnn
Tutorial: phase space `3rPiO73Ny_g`.
- Separar R, G y B en tres TOPs → instanciar círculos (los fósforos) con cada canal → 3 `Render` → `Composite (add)`.
- Líneas de barrido: TOP de 1 px de alto → `Fit` a la altura → `Level` bajo → `Composite`.
- Ruido: `Noise (random, seed = absTime.frame)` a poca opacidad. Suavizado: blur + original encima al 50 %.
- Distorsión: `Displace (extend: mirror, weight ~10) ← Noise`; `Slope` para relieve.

### 7. Visión nocturna  — ref. wxll "Night Vision"
- Igual que el térmico, con rampa negro → verde → blanco, más grano fuerte, viñeta y una línea de barrido. Variante Liminal: verde liquen #829652 en vez de verde fósforo.

---

## Bloque 2 · Movimiento y tiempo (la "dinámica")

### 8. Datamosh  — ref. wxll "Datamosh"
Tutorial: Neurotypique `w8c33t2CgtA` (Optical Flow TOP: **solo Windows**, Hugo tiene Windows ✅).
- Bucle `[feedback: displace]`: `Feedback → Displace ← Optical Flow (del vídeo)` → los píxeles "se arrastran" con el movimiento.
- `Cache` para congelar el fotograma de referencia; tecla (Keyboard In CHOP) o **el bombo** como reset del feedback y del cache.
- **Liminal:** cada golpe de bombo resetea → el datamosh "respira" con el tema.

### 9. Estiramiento de píxeles / barras  — ref. abysshinnnn (barras verticales azules, cortes en blanco)
Tutoriales: Xtal `Y0dKOEejv_s` (no disponible), Xtal project file XTAL-PF-017, IIHQ slit scan `e2on3iwVcEo`.
- Pixel stretch: `Displace` con un mapa que repite una sola fila/columna (`Crop` de 1 px → `Fit` a toda la imagen) → la imagen se estira en barras.
- Slit scan: `Fit → [feedback: GLSL] → Null`; el shader copia la columna del centro y desplaza el resto un píxel por fotograma (efecto "tiempo en tiras").
- Lo de abysshinnnn además: imagen en duotono cian/azul (`Lookup`), recortes rectangulares (`Crop` + `Over`), destellos de blanco 1-2 frames y cortes secos al ritmo.

### 10. Flash de impacto  — Xtal `zvWeddryX6c` (descargado por la otra sesión)
- `Monochrome + Level` con LFO cuadrado → `Composite (add)` sobre el vídeo, zoom leve durante el flash, `luminance difference`.

### 11. Lumen print (desenfoques que van y vienen)  — PPPANIK `3sDCdwstSDc`
- Bucle `[feedback: comp]`: `Feedback → Blur → Luma Blur ← Noise (máscara) → Level (el último del bucle)`. Donde el noise es blanco se desenfoca; donde es negro no. El noise se mueve → zonas que se emborronan y se recuperan.
- Varias capas así combinadas con `Composite`/`Matte`; el noise se desplaza con el audio (null del análisis → transform del noise).
- **Muy Liminal:** materia que se derrite y vuelve, como memoria. Candidata número 1 para la 5.47.

---

## Bloque 3 · Partículas y nubes de puntos

### 12. Imagen/vídeo → partículas (POPs)  — Axi0m `BEUKPKxKa_Q`
- `Movie File In → Optical Flow → Null → TOP to POP (con color) → Delete POP (borra negro)`.
- `Particle POP` (máx. partículas, vida ~0,5) + fuerzas: `Math Mix POP "flow"` (uniform flowscale × vida) + `Noise POP "curl"` en bucle → `Math Mix "partscale"` (más pequeñas al envejecer) + `Random POP`.
- Color: `Lookup Texture POP ← Select (vídeo original)`. Forma: `Circle POP (surface, scale 0.0005) → Copy POP`.
- Render: `Geometry COMP + Camera + Constant MAT → Render TOP → Composite (over) sobre el vídeo`. Estelas: `Feedback + Level (opacidad) + Composite`. Final: `Bloom`.

### 13. Nubes de puntos que se transforman (TOPs)  — wxll `sE716KGZw0w`
- Posiciones y colores como texturas (TOPs) → `Switch` entre formas → `Null` → `Geometry` con instancing (translate = TOP de posiciones, color = TOP de color), point sprites, 32-bit float.
- Morph: mezclar dos TOPs de posiciones; "explotar" sumando noise 4D con `absTime.seconds`.

### 14. Particlewave (audio reactivo)  — eclipsys `ATLhkFcQZN0`
- **Sin subtítulos**: hay 145 capturas en `tutoriales/ATLhkFcQZN0/frames/`; leerlas cuando se replique.

---

## Bloque 4 · Seguimiento (que la imagen "lea" lo que pasa)

### 15. Blob tracking con estelas  — Xtal `pegsP5VoQIA` · ref. wxll "Blob Tracking"
- `Movie File In → Fit → Blob Track TOP` (con Non-Commercial ya sin límite de blobs).
- Datos de cada blob (u, v, ancho, alto, id) → `Select → DAT to SOP / CHOP` → posicionan geometría (círculos/cuadros) y textos con números.
- Estelas: `Render → Feedback → Level` sobre el vídeo; el vídeo distorsionado con `Noise → Displace` + `Time Machine`/`Cache`.
- **Liminal:** marcos finos color cera alrededor de las figuras sin cara, números en IBM Plex Mono → estética de "archivo/transmisión".

### 16. Gráfico de datos falso con desplazamiento  — PPPANIK `gWusA464neI`
- `Noise → TOP to CHOP → CHOP to SOP` = línea de "datos" → render con `Line MAT` y cámara ortográfica (render 32-bit).
- Esa línea desplaza la imagen (`Displace`), `Feedback → Blur → Level` para el rastro, y blob tracking sobre la diferencia → números sobre los blobs.

---

## Cómo combinarlas para Liminal (idea de cadena maestra)
`Material propio → [Lumen print o Datamosh] → [Mapa de calor cálido o Dither de 2 tintas] → Grano vintage → Halo → Flash / apagones al bombo (audio_luz) → Salida 1080×1280`.
Cada bloque es un `.tox` en `touchdesigner/biblioteca/` con 3-5 mandos (intensidad, paleta, reacción al audio) para cambiar el look sin tocar nodos.

## Pendiente
- Instalar TD Depth Anything (receta 5) solo con OK de Hugo.
- Descargar los vídeos de los tutoriales cuando haya memoria libre (cerrar Ableton) para leer valores exactos de las capturas.
- TouchFilter de pbltrr: es de pago/Patreon (`patreon.com/pbltrr`); no hace falta, la receta 1 llega al mismo sitio.
