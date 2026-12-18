# ADN VISUAL — Liminal Records × lenguaje Pangea

> ## ⚠ CORRECCIÓN DE HUGO (18 dic 2026), manda sobre todo lo de abajo
> 1. **La v1 (todo hecho con código: líneas sobre fondo plano) estaba mal.** Lo que le atrapa de Pangea es la **estética nostálgica** y sobre todo la **materia prima**: imágenes reales de fondo, tratadas, y la dinámica de la luz que **se apaga y se enciende**.
> 2. **Menos frío, más colores.** La regla 90/10 queda anulada: ámbar, verde, azul tinta, óxido y crema conviven. Paletas de película vieja (ver `piezas/teaser-t003-v2`).
> 3. **Hugo no sale en los vídeos.** Nada de sus fotos.
> 4. **La materia prima sale de su moodboard** (`Downloads\SYSTEM_MAXXING\_VISUAL_RAW\Nueva carpeta`, el mismo del Figma "03 · Archivo (Inspo)"): figuras humanas sin cara y diminutas, naturaleza (bosque, agua, cueva, niebla), minimalismo, arquitectura de vidrio y luz, movimiento, simbología (disco, anillo, puerta de luz).
> 5. **Derechos:** esas imágenes son de terceros (Pinterest). Valen para borradores y para fijar el estilo; para publicar hay que sustituirlas por material propio (generado o grabado) con el mismo aire.
> **Receta que funcionó (v2):** foto de referencia → mosaico Voronoi de ~11 px + posterizado 6-7 niveles + mezcla 50 % color propio / 50 % paleta de película + grano fuerte y polvo → 4 escenas de 2 compases con encendido de fluorescente (0,5 s de parpadeo), respiración de 1 compás, un fallo de luz de 3 frames y apagado antes del corte + destellos de 1 frame de otra imagen. Texto fijo desde el frame 0 con un velo oscuro debajo.

Creado: 18 dic 2026. Base para todo vídeo e imagen de Liminal que salga de este proyecto.
Fuentes: perfil de @pangea_collective (88 publicaciones; analizadas a mano las 16 últimas, los 4 reels y 2 carruseles el 18 dic 2026) y el material de Liminal (`refs/liminal/`, logo, Transmission 001-002, manifiesto "Not to be understood", paleta del EP 2027).

> Regla de oro: **la técnica de Pangea, el alma de Liminal.** De Pangea tomamos el *cómo* (materia, textura, ritmo lento, una banda tipográfica, el duotono). Nunca su *qué* (sus motivos, su naranja carne, su tipografía, sus composiciones concretas). Si un frame se podría confundir con un post de Pangea, está mal.

---

## 1. Qué hace Pangea a nivel técnico (lo aprendido)

### 1.1 Cuatro tratamientos de imagen que repiten
| # | Tratamiento | Dónde se ve | Cómo se construye en código |
|---|---|---|---|
| T1 | **Mosaico celular / posterizado orgánico**: la imagen se rompe en manchas planas con borde oscuro, como un óleo reducido a 4-6 tonos | Street Maths (bailarines), portada de la serie de residentes | Voronoi o Kuwahara sobre la imagen → posterizar a 4-6 niveles → oscurecer los bordes entre celdas (línea 2-4 px) |
| T2 | **Impasto**: pintura gruesa con relieve de espátula | Bailarinas (podcast de manuporres) | Normal map de ruido fbm alargado en la dirección del trazo + luz rasante; o imagen generada con IA y luego tratada con T1 |
| T3 | **Grabado de líneas de contorno (linocut)**: líneas paralelas orgánicas que rodean las formas, como curvas de nivel | Escalera hacia la puerta con ojo, "Claws", "Tare", serpientes | Campo de ruido con *domain warp* → `fract(n * K)` → `smoothstep` = bandas finas. K = 18-40 bandas |
| T4 | **Duotono naranja sobre negro + grano** | Los 4 reels (ojo, mano, flor-logo) | Mapa de gradiente de 2-3 colores sobre la luminancia + grano estocástico por frame + negros aplastados |

### 1.2 Paleta Pangea (para reconocerla, **no** para usarla)
Negro marrón `#140806` · sangre seca `#3A0E0A` · óxido `#8A3A22` · carne `#C9764F` · melocotón `#D79A73` · hueso `#E6CDB0` · naranja vermellón `#E2531F` · carmesí `#B01818` · gris piedra `#9A9690`.
Lectura: **cálido, carnal, colectivo**. Todo es piel y fuego.

### 1.3 Movimiento en sus reels
- **Lento.** Push-in o zoom de 3-8 % en toda la duración. Nada de cortes rápidos.
- **La luz respira**: la exposición sube y baja (el ojo se ilumina y se apaga), en ciclos de 1,5-3 s.
- **De la oscuridad a la forma**: el sujeto (mano, iris, flor) aparece desde negro; transiciones por negro o por disolución de grano.
- **El texto no se mueve.** El gráfico vive; la tipografía es una placa fija encima.
- Un solo sujeto en macro, centrado o recortado por el borde.

### 1.4 Tipografía y composición
- **Una banda**: el nombre del artista en una display extendida, en el color de acento, cruzando el centro casi de borde a borde (80-95 % del ancho). La imagen es el póster; el nombre es una franja.
- Metadatos en caja alta pequeña con corchetes: `PANGEA [001]`, `27.02.2026`, `00:00-END`.
- Serie: cada artista recibe una obra hecha a mano por la misma ilustradora → coherencia de feed sin plantilla rígida.

### 1.5 Motivos
Ojo, flor-sol, serpientes y raíces, escalera hacia un arco, manos, masas de cuerpos bailando, insectos-planta. → **Son suyos. No los usamos.** (Excepción: el arco/portal es también nuestro; lo dibujamos con geometría de Liminal, no con su ilustración.)

---

## 2. Qué es Liminal (lo que no se negocia)

- **Concepto**: arte ritual. *Not to be understood, but to be experienced.* El umbral entre estados; alguien que cruza y respira, sin cara. Eco-brutalismo, geometría sagrada (no "digital"), vegetación contenida, penumbra.
- **Lectura emocional**: frío, quieto, solitario, ceremonial. **Una sola luz cálida.** (Pangea = fuego colectivo; Liminal = una vela en una bóveda.)
- **Logo**: cono + prismas + arco en línea de grabado técnico (`brand/Liminal.records.logo.png`). Se usa en negro sobre claro o en cera sobre oscuro; nunca recoloreado en naranja.
- **Fotografía propia**: Hugo de perfil o de espaldas, arquitectura de hormigón y piedra, foco cenital único, verde-gris frío, grano (Transmission 001-002).

### 2.1 Paleta Liminal (del EP 2027, sacada de las referencias)
| Rol | Colores |
|---|---|
| Base (70-85 % del frame) | negro verdoso `#111213` · `#1D2823` |
| Frío (10-25 %) | musgo `#3F4731` · liquen `#829652` · abisal `#245571` · cian `#48A0B9` · (verde vivo `#79AF43` solo en detalle) |
| Cálido (≤ 10 %, **un solo foco**) | brasa `#C9591D` · ámbar `#CB8A2C` · oro viejo `#D9BD69` |
| Texto y luz blanca | cera `#D9D3BF` |
| Sombras cálidas, solo si hay foco | sangre seca `#2C060C` · óxido `#733128` · terracota `#974834` |

**Regla 90/10**: un frame de Liminal es frío. El cálido es un punto (la llama, la mano que brilla, el portal que arde), no un baño. Si más del 15 % del frame es naranja, ya es Pangea.

### 2.2 Tipografía
- **Display**: Unbounded (variable, `brand/fonts/`), pesos 200-500, tracking amplio (+0.08 a +0.2 em), en mayúsculas. La "banda" de Liminal se hace con Unbounded ExtraLight muy espaciada, no con una extendida pesada.
- **Texto y metadatos**: IBM Plex Mono en mayúsculas (viene incluida en HyperFrames), como en el manifiesto. Corchetes y guiones bajos: `TRANSMISSION_003`, `[LR-003]`, `NOT TO BE UNDERSTOOD,`.
- Jerarquía con peso y gris (gris `#8A8C88` para lo secundario, cera para lo importante), no con tamaños gigantes.

---

## 3. La fusión: tratamientos Liminal (los que usaremos)

| Código | Nombre | Qué es | Parámetros de partida |
|---|---|---|---|
| **L1** | **Curvas de nivel del umbral** | T3 de Pangea aplicado a arquitectura y niebla: las líneas fluyen hacia un portal o un arco | 24-36 bandas · línea 1,5-3 px · domain warp 0.6-1.2 · deriva 0.02-0.05 unidades/s · color: musgo/liquen sobre negro verdoso |
| **L2** | **Piedra posterizada** | T1 sobre fotos de Hugo y de hormigón: celdas grandes y calmadas, borde fino | 5 niveles · celdas 14-28 px · borde 1-2 px en `#111213` · nunca sobre la cara |
| **L3** | **Duotono frío con una brasa** | T4 invertido: mapa de gradiente frío + una máscara radial que deja pasar el ámbar en un solo punto | gradiente `#111213 → #245571 → #D9D3BF` · máscara ámbar radio 6-14 % del ancho |
| **L4** | **Grano de cinta** | Grano por frame (sembrado con el número de frame), más un ligero *gate weave* | intensidad 0.06-0.12 · tamaño 1-1,5 px · weave ±0,6 px |
| **L5** | **Respiración** | La luz del foco cálido sube y baja como una respiración | ciclo = 2 compases a 128 BPM = **3,75 s** (o 1 compás = 1,875 s) · amplitud 15-35 % |

### 3.1 Movimiento Liminal
- Tempo base: **128 BPM** (1 tiempo = 0,469 s · 1 compás = 1,875 s · 4 compases = 7,5 s). Los cambios caen en compás.
- Cámara: push-in lento 2-6 % por plano, o quieta. Nunca zoom rápido, nunca *whip*, nunca rebote.
- Curvas: `sine.inOut` y `power1.inOut`. Prohibidos `back`, `elastic` y `bounce`.
- Entradas: desde negro o desde grano (la imagen se "revela" subiendo contraste), 0,9-1,9 s.
- Texto: aparece con un fundido de 0,6-1 s o letra a letra en mono (tipo transmisión, 30-45 ms por carácter) y **luego no se mueve**.
- Duraciones: reel/teaser 8-15 s; plano de 2-4 s; loop perfecto cuando sea fondo de story.

### 3.2 Composición
- Vertical 1080×1920 (reel/story) o 1080×1350 (post 4:5) o 1080×1080 (portada).
- **Zona segura de reels**: texto entre y=288 y y=1248 px, x=120-888 px. Arriba y abajo solo textura.
- Un sujeto. Mucho aire (60 % del frame puede ser casi negro).
- La banda de título en el tercio central; metadatos en mono pequeño arriba y abajo, alineados a una rejilla de 12 columnas.

### 3.3 Prohibido (BANNED)
Naranja de fondo completo · motivos de Pangea (ojo, flor, serpientes, masas de cuerpos) · tipografía extendida pesada roja · glow neón · lens flares · partículas genéricas · bokeh de stock · degradados morado-rosa · rebotes · cortes cada 0,5 s · texto que vibra · sombras paralelas · esquinas redondeadas · emojis · "cinematic" de plantilla · cara de Hugo procesada con L2.

---

## 4. Cómo se pide (prompts naturales que este proyecto entiende)
- "Teaser vertical de 10 s para Transmission 003: el portal respira y aparece el título."
- "Post 4:5 de la 5.47 con L1 y la cerilla como única luz."
- "Loop de 7,5 s para story, sin texto, curvas de nivel hacia el arco."
- "Coge esta foto mía (ruta) y hazle L2 + L3, banda con el título del EP."
Cada petición pasa por el **director** (concepto y SPEC), se construye, y pasan los dos **revisores** antes de entregar.
