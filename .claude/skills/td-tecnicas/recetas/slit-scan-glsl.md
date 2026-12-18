# GLSL Slit Scan Effect in TouchDesigner · The Interactive & Immersive HQ (presenta Lake Heckaman)
enlace: https://www.youtube.com/watch?v=e2on3iwVcEo · 12:08 · publicado 26 ene 2026 · licencia: no la menciona. El proyecto se descarga gratis dejando un correo en su web (no descargado). Aquí solo la técnica.
Material estudiado: transcripción completa y descripción (no hay capturas). El código GLSL lo dicta en voz; abajo está reconstruido de lo que dice (⚠ en lo que no se oye literal).

## Qué consigue (2-3 frases, en llano)
Una franja central de la imagen se ve "en vivo" y todo lo que queda a izquierda y derecha se va estirando hacia fuera, como si el tiempo se arrastrara en rayas horizontales. Es el efecto "slit scan" (escaneo por rendija): los píxeles de los lados copian a su vecino del frame anterior y se van propagando. Funciona con cualquier vídeo o webcam.

## Red completa
1. `in1 (inTOP)` → la entrada (vídeo, webcam o cualquier textura). Él la usa como post-proceso.
2. `info1 (infoCHOP)` ← arrastrar in1 sobre el Info CHOP; coger sus canales de resolución (`resx`, `resy`).
3. `fit1 (fitTOP)` ← in1. Resolución = los canales de info1 (para que la resolución se actualice sola si cambias la textura). ⚠ Nombres exactos de los canales (no los dice): en Info CHOP de un TOP son `resx` y `resy` → `op('info1')['resx']`, `op('info1')['resy']`.
4. `feedback1 (feedbackTOP)` ← fit1. **Target TOP** = null1.
5. `glsl1 (glslTOP)` ← **input 0 = feedback1**, **input 1 = fit1** (la imagen viva cableada directa al shader).
   - Página Vectors (uniforms): `uSlit` (vec2) = **0.2, 0.8** (borde izquierdo y derecho de la rendija). `uScanSpeed` (float) = (no lo dice el valor).
   - Luego los conecta a parámetros propios del componente: "Slit right, left, and speed".
6. `null1 (nullTOP)` ← glsl1. Se arrastra al parámetro Target TOP del feedback1.
7. `out1 (outTOP)` ← null1.
8. Si al empezar la imagen se queda congelada: **Reset** en el feedback.

### Código del pixel shader (reconstruido de la narración)
```glsl
// glsl1_pixel
uniform vec2 uSlit;        // x = borde izquierdo, y = borde derecho (0.2, 0.8)
uniform float uScanSpeed;  // cuántos píxeles avanza por frame

out vec4 fragColor;

void main()
{
    // tamaño de un píxel (1/ancho, 1/alto) multiplicado por la velocidad
    vec2 texelSize = uTDOutputInfo.res.xy * uScanSpeed;
    vec4 color;

    if (vUV.s < uSlit.x) {
        // píxel a la IZQUIERDA de la rendija: lee el píxel de su derecha en el feedback y lo propaga
        color = texture(sTD2DInputs[0], vec2(vUV.s + texelSize.x, vUV.t));
    } else if (vUV.s > uSlit.y) {
        // píxel a la DERECHA de la rendija: lee el píxel de su izquierda en el feedback y lo propaga
        color = texture(sTD2DInputs[0], vec2(vUV.s - texelSize.x, vUV.t));
    } else {
        // dentro de la rendija: imagen viva (input 1 = fit)
        color = texture(sTD2DInputs[1], vUV.st);
    }
    fragColor = TDOutputSwizzle(color);
}
```
Literal de lo que dice: `vec2 uSlit`, `uniform float uScanSpeed`, `if vUV.s < uSlit.x`, `texture(sTD2DInputs[0], vec2(vUV.s + ..., vUV.t))`, primero prueba `+ 0.1` ("esto está mal") y lo cambia por `texelSize.x`; `vec2 texelSize = uTDOutputInfo.res.xy * uScanSpeed`; `else if` con x mayor que la rendija (0.8) y signo cambiado; `else` → color = input 1. ⚠ Las líneas `out vec4 fragColor` y `TDOutputSwizzle` son la plantilla estándar del GLSL TOP (no las nombra).

## Parámetros clave para jugar (qué mueve cada uno, rango útil)
- `uSlit` (0.2, 0.8): ancho y posición de la franja viva. Muy estrecha = casi todo es estela; ancha = solo los bordes se estiran.
- `uScanSpeed`: píxeles que avanza la estela por frame. 1 = un píxel por frame (lento); valores mayores = barrido rápido. ⚠ rango útil (no lo dice); probar 0.5-5.
- Sugerencias suyas para seguir: hacerlo también en vertical (Y), con una orientación que no sea solo horizontal/vertical, o usar una textura de ruido para guiarlo.

## Trucos y avisos (rendimiento, errores, resolución, formato de píxel 16/32 bit, etc.)
- `uTDOutputInfo.res.xy` es (1/ancho, 1/alto): por eso sirve como "un píxel".
- Fit con resolución tomada del Info CHOP: el efecto se adapta solo a cualquier entrada.
- El feedback necesita Reset la primera vez; si no, se queda "atascado".
- Es muy ligero: unas pocas líneas de GLSL.
- Formato de píxel: no lo dice. Con speed fraccionario (< 1) la lectura interpola y se va emborronando: puede ser bonito o no.

## Para Liminal
- Encaja con "movimiento borroso de cuerpos, gente que pasa como fantasmas con estelas" (MOODBOARD punto 7: imágenes 6, 45, 53) y con la idea de umbral: una rendija viva (la puerta) y el tiempo estirándose a los lados.
- Uso Liminal: rendija estrecha centrada (0.46-0.54) sobre un pasillo, una puerta de luz o agua; speed bajo (estela lenta, nada nervioso); después grano (j1YEivd1ISI) y lookup de paleta. Una variante vertical sobre una figura que cruza = "la figura deja rastro al atravesar el umbral".
- La sugerencia de "guiarlo con ruido" da un slit scan orgánico, menos digital: mejor para Liminal que el corte recto.
- Evitar: la rendija ancha con barridos rápidos tipo "glitch" (se lee como efecto de plantilla).
- Audio después: `uScanSpeed` con la energía del tema (lag largo), o mover `uSlit` (abrir la rendija) a 4 compases; nada de saltos con cada golpe.

## Etiquetas
tiempo, feedback, GLSL, distorsión, movimiento, estelas
