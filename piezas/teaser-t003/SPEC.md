# Teaser Transmission_003 — SPEC v1
Formato: 1080×1920 · 30 fps · 15 s (= 8 compases a 128 BPM) · motor: hyperframes
Para qué: reel/story de Instagram que anuncia que Hugo pincha la Transmission_003 en enero. Tiene que sentirse como asomarse a un umbral de noche.
Idea en una línea: curvas de nivel que fluyen hacia un arco de piedra; dentro, una brasa respira hasta que el portal se enciende.

## Tres caminos
A · Arco con curvas de nivel (L1) que se tragan las líneas; la brasa respira y al final enciende el portal. → **Elegido**: es el umbral literal, usa la técnica T3 de Pangea con geometría y paleta de Liminal, y no necesita fotos.
B · Foto de Transmission_002 tratada con L2 + L3, la luz cenital como única brasa. (Para la siguiente pieza.)
C · Solo tipografía mono "transmitiendo" sobre grano, como una señal. (Muy sobrio; bueno para story de recordatorio.)

## Paleta
base `#111213`/`#1D2823` ~80 % · frío musgo `#3F4731` → liquen `#829652` en las líneas ~12 % · UN cálido: ámbar `#CB8A2C` / brasa `#C9591D` dentro del arco, ≤ 8 % · texto cera `#D9D3BF`, secundario `#8A8C88`.

## Tratamientos
L1: contornos del SDF del arco + fbm · ~9 bandas por unidad · warp 1.3 · deriva hacia dentro 0.28/s · línea fina antialias.
L3: la brasa con anillos posterizados (6 escalones), radio 2→9 % del ancho al encenderse.
L4: grano por frame 0.07 + gate weave ±0,6 px.
L5: respiración de la brasa, ciclo 3,75 s (2 compases), amplitud 30 %.

## Plano a plano
| t (s) | compás | qué se ve | movimiento | texto |
|---|---|---|---|---|
| 0.0 | 1 | campo de líneas + arco + brasa tenue (frame 0 = miniatura) | push-in 0→6 % en 15 s, sine.inOut | — |
| 1.875 | 2 | igual | líneas siguen fluyendo | arriba, mono letra a letra: "LIMINAL RECORDS — TRANSMISSION_003" |
| 3.75 | 3 | la brasa respira | — | banda centrada "TRANSMISSION" (Unbounded 250, fundido 1 s) |
| 5.625 | 4 | — | — | "003" grande bajo la banda (Unbounded 200), fundido 1 s |
| 7.5 | 5 | el portal se enciende: ámbar sube desde el suelo del arco | ignición 3,75 s, sine.inOut | — |
| 9.375 | 6 | — | — | abajo mono: "ENERO 2027" |
| 11.25 | 7 | — | — | abajo: "NOT TO BE UNDERSTOOD, / BUT TO BE EXPERIENCED." + logo pequeño |
| 13.125–15 | 8 | todo baja a 60 % menos la brasa | fundido sine.inOut | se queda |

## Tipografía
Display: Unbounded (assets/fonts) peso 250, tracking 0.22 em, 58 px; "003" peso 200, 150 px. Mono: IBM Plex Mono 28 px, tracking 0.12 em, mayúsculas.

## Frame 0
Arco + líneas + brasa ya visibles (no negro, no solo logo).

## BANNED en esta pieza
ADN §3.3 + naranja fuera del arco · rebotes · texto que se mueve después de aparecer.

## Criterios de aceptación
- Cálido ≤ 10 % del frame, siempre dentro del arco.
- Todo el texto en y 288-1248, x 120-888; legible a 360 px.
- Sin saltos de brillo frame a frame fuera de las entradas previstas.
- Líneas sin aliasing ni moiré visibles.
- Variables editables: los textos y la fecha.
