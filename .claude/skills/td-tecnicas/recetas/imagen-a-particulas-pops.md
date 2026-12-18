# TouchDesigner Tutorial: Interactive Particle (Image to Particle) · Axi0m
enlace: https://www.youtube.com/watch?v=BEUKPKxKa_Q · 10:58 · subido 3 jul 2026 · licencia: no la menciona ("úsalo bajo tu propia responsabilidad"). La versión empaquetada como herramienta (.tox) está en su Patreon; en el vídeo se monta entera. Música del vídeo hecha por el autor.
Material: solo transcripción y subtítulos (la carpeta `frames/` está vacía y no hay video.mp4). Las expresiones de los Math Mix POP **no se dictan**: se describen. Lo que se escribe abajo como expresión es ⚠ deducido.
Capítulos: 0:00 intro · 1:02 Optical Flow · 1:36 partículas · 6:23 color e instancias · 8:21 render y post FX.

## Qué consigue
Convierte el movimiento de un vídeo en partículas: donde algo se mueve, nacen puntos con el color del vídeo y salen despedidos hacia fuera desde el contorno, frenándose y encogiéndose a medida que envejecen. Encima se les pone estela con un feedback y un bloom. Se hace con POPs (los operadores de puntos en GPU de TD 2025).

## Red completa

**1 · Optical Flow**
1. `moviefilein1 (moviefileinTOP)` → cualquier vídeo.
2. `opticalflow1` → **Optical Flow** de la **Palette** (pestaña Palette, se arrastra). ⚠ Es el componente de paleta, no el Optical Flow TOP (aunque hacen lo mismo: movimiento → canales R y G). **Threshold** = el que quieras.
3. `null1 (nullTOP)` ← opticalflow1.

**2 · Partículas**
4. `toptopop1 (toptoPOP)` ← null1 → añadir el atributo **Tex** (coordenadas de textura), que se usará luego para recuperar el color original del vídeo.
5. `delete1 (deletePOP)` → por atributo **Color**, componente **0** → borra los puntos negros (sin movimiento). ⚠ "enter color zero, and delete the black points": deduzco Color[0] por debajo de un umbral bajo.
6. `particle1 (particlePOP)` ←
   - **Max Particles** = el que quieras.
   - **Birth Rate** = `Max Particles / 2` (referencia al parámetro, dividido entre 2). ⚠ expresión deducida: `me.par.maxparticles / 2` (nombre exacto del parámetro: comprobar con get_help).
   - **Life Expect = 1** · **Life Variance = 0.5** (muerte aleatoria).
   - **Initialize** y **Start** ← `keyboardin1 (keyboardinCHOP)` tecla **1** (para reiniciar el bucle de feedback).
   - Pestaña **Attributes**: **Color** y **Tex**. Color = para calcular la fuerza; Tex = para colorear.
7. `flow (mathmixPOP)` (renombrado *flow*):
   - Uniforms: nombre **flowScale** (constante para escalar la fuerza; valor = el que quieras).
   - Combine: (a) convierte el **Color (R, G)** en **X, Y** (la dirección del movimiento); (b) multiplica por la **vida** de la partícula, para que el empuje se haga más pequeño al alejarse del contorno; (c) multiplica por un valor **negativo**, para que la fuerza vaya **hacia fuera** del contorno. ⚠ Fórmula aproximada: `fuerza = vec3(Color.r, Color.g, 0) * vida * flowScale * -1`.
8. `curl (noisePOP)` (renombrado *curl*) → un poco de ruido sobre la fuerza. **Period** y **Amplitude** al gusto.
9. Arrastrar **curl** sobre el **particle1** → crea el bucle de feedback (el particle POP usa esa cadena como su "feedback").
10. `partScale (mathmixPOP)` (renombrado *part scale*) → **Life Expect − PartAge** (la esperanza de vida del particle1 menos la edad de la partícula) → la partícula encoge al acercarse al final de su vida. ⚠ La operación exacta en el Math Mix no se dicta.
11. `random1 (randomPOP)` → algo de aleatoriedad en el tamaño: **Value A** y **Value B** a tu gusto.

**3 · Color del vídeo e instancias**
12. `select1 (selectTOP)` → el vídeo original (moviefilein1).
13. `lookuptexture1 (lookuptexturePOP)` → TOP = select1 (usa Tex para leer el color del vídeo en cada partícula).
14. `delete2 (deletePOP)` → **Color 0** otra vez, con un **Value** al gusto como umbral → borra las partículas oscuras.
15. `circle1 (circlePOP)` → **Connectivity = Surface**, **Divisions = 16** (más ligero), **Uniform Scale = 0.0005** (partícula diminuta).
16. `copy1 (copyPOP)` ← input 0: circle1 · input 1 (plantilla): delete2 → pestaña Template: **Template Scale = partScale** (el atributo creado en el paso 10); pestaña **Template Attributes**: añadir **Color** (copia el color a cada círculo).

**4 · Render y post**
17. `geo1 (geometryCOMP)` + `cam1 (cameraCOMP)` → la cámara encuadra exactamente la misma zona que el vídeo original (no dice valores).
18. `constant1 (constantMAT)` → arrastrado al geo1.
19. `render1 (renderTOP)`.
20. `select2 (selectTOP)` → el vídeo original.
21. `comp1 (compositeTOP)` → **Operation = Over**. **Input 0 = render1, input 1 = select2** (las partículas encima del vídeo; avisa de comprobar el orden).
22. Estelas: `feedback1 (feedbackTOP)` + `level1 (levelTOP)` + `comp2 (compositeTOP)`. Arrastra comp2 sobre el feedback1 (Target TOP = comp2). **Opacity** del level al gusto. **Reset Pulse** del feedback ← keyboardin1. ⚠ Orden deducido: comp1 → comp2 (input 0), feedback1 → level1 → comp2 (input 1); la operación del comp2 no se dice.
23. `bloom1 (bloomTOP)` al final.

## Parámetros clave para jugar (los que enumera el autor)
- **delete (Value)**: cuánto movimiento hace falta para que nazca una partícula.
- **random (Value A / Value B)**: rango de tamaños.
- **curl (Period, Amplitude)**: cuánto serpentean.
- **flow (flowScale)**: fuerza del empuje hacia fuera (en negativo = hacia fuera).
- **particle (Max Particles)**: densidad (y coste).
- **Optical Flow (Force, Threshold)**: sensibilidad al movimiento.
- **level (Opacity)** del feedback: largo de la estela.

## Trucos y avisos
- Truco central: el Optical Flow da la dirección del movimiento en R y G; los POPs leen ese color como un vector y lo convierten en fuerza.
- Multiplicar la fuerza por la vida restante = las partículas salen fuertes del contorno y se frenan solas.
- Guardar **Tex** desde el principio para poder recuperar el color del vídeo al final (el color de trabajo se ha usado para la fuerza).
- Borrar puntos negros dos veces (antes de simular y antes de instanciar): ahorra GPU.
- Circle con 16 divisiones y escala 0,0005: muchas partículas sin hundir el rendimiento.
- Requiere TD con POPs (2025). Funciona en Windows (Optical Flow).

## Para Liminal
- **Qué sirve**: la idea de que **solo lo que se mueve se deshace en materia**. Una figura diminuta que camina (moodboard 11, 43) o un cuerpo que pasa (6, 45, 53) y deja un polvo de su propio color que se dispersa y apaga. Es "movimiento borroso de cuerpos" con otra textura: ceniza, polen, polvo en un haz de luz. Con el color del propio vídeo, mantiene las dos temperaturas del plano.
- **Cuidado con el BANNED**: "partículas genéricas" y "glow neón" están prohibidos. Para que no lo sea: pocas partículas, muy pequeñas, vida corta, bloom suave y cálido (no blanco azulado), y que el vídeo de fondo siga mandando. Si se ve "efecto de partículas", sobra.
- **Cómo**: vídeo propio (niebla atravesada por una figura, agua con un gesto de mano como la espiral de luz de selva 9-10). Max Particles bajo, delete con umbral alto (solo el movimiento claro), estela larga con level 0,9-0,95, y después la cadena de película (paleta, grano, halo).
- **Audio después**: primero el look sin audio. Luego, el `kick` de `null_golpe` (continuo, con lag) a **flowScale** (cada bombo empuja un poco más el polvo) o al **Birth Rate**; los `hats` al **curl Amplitude** para un temblor fino. Amplitudes pequeñas.

## Etiquetas
partículas, POPs, optical flow, movimiento, feedback, estelas, color
