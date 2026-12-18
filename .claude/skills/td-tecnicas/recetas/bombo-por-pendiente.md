# A More Accurate Beat Detection – TouchDesigner Tutorial 77 · bileam tschepe (elekktronaut)
enlace: https://www.youtube.com/watch?v=H2ZvNA7UvQo · 16:50 · subido 20 ene 2026 · grabado en TD 2025.32050 · licencia: no la menciona. El componente ya hecho ("audio_lab", con info de la canción, nivel, espectro y ganancias) está en su Patreon; en el vídeo se construye entero a mano, así que no hace falta.

## Qué consigue
Saca tres señales limpias de una canción: bombo (graves), caja (medios) y hi-hats (agudos), cada una de 0 a 1 o como disparo seco. El truco es no mirar "cuánto suena" una banda, sino "lo rápido que sube": así el bajo sostenido no se confunde con el bombo. Sirve como sustituto del Audio Analysis de la paleta, que a él le parece poco preciso.

## Red completa
Valores comprobados en las capturas salvo los marcados con ⚠.

**Entrada (ya estaba montada al empezar)**
1. `audiofilein1 (audiofileinCHOP)` → tu canción. Él la arranca en el segundo 83 (Cue Point 83 s), donde entra el beat.
2. `audiodevout1 (audiodeviceoutCHOP)` ← input 0: audiofilein1 (para oírla).
3. `keyboardin1 (keyboardinCHOP)` → tecla `2` → exportada al pulso **Cue** del audiofilein1: al pulsar 2, la canción vuelve al segundo 83. Útil para repetir siempre el mismo trozo mientras ajustas.

**Cadena común**
4. `math1 (mathCHOP)` ← audiofilein1 → OP › **Combine Channels = Average** (izquierda + derecha → un canal mono). Mult-Add › **Multiply** = 1 por defecto: es la **ganancia global** (súbela a 2-3 si el sistema no detecta nada).
5. `audiospect1 (audiospectrumCHOP)` ← math1 →
   - **Mode** = Visualization (por defecto)
   - **FFT Size** = **16384** (el máximo)
   - **Frequency <-> Logarithmic Scaling** = **0** (escala de frecuencia lineal, "más precisa")
   - **High Frequency Boost** = 1 (lo sube "aunque no cree que cambie nada")
   - **Output Length** = **Match Length to Frequency** → cada muestra = 1 Hz. Ese es el truco que permite recortar por hercios.

**Rama BOMBO (kick)**
6. `trim1 (trimCHOP)` ← audiospect1 → **Unit Values = Absolute**, **Start = 50**, **End = 300**, Discard = Exterior, Shift Start to 0 = On. Como muestra = Hz, esto deja solo 50-300 Hz.
7. `analyze1 (analyzeCHOP)` → Function = **Average** (una sola muestra con la media de esas ~250).
8. `lag1 (lagCHOP)` → **Method = Lag Value**, **Lag = 0 / 0** (no suaviza nada), Overshoot = 0 / 0, **Clamp Slope = On**, **Max Slope = 2 / 0.1** (subida rápida permitida, bajada lentísima). Snap = On 0.0001.
9. `slope1 (slopeCHOP)` → por defecto. Saca la velocidad de cambio: un golpe = pico hacia arriba.
10. `math_gain (mathCHOP)` → Mult-Add › **Multiply = 2** (ganancia del bombo). Coloréalo de rojo: es un control importante.
11. `limit1 (limitCHOP)` → **Type = Clamp**, **Min = 0**, **Max = 1** (antes bajaba a -0,2 y pasaba de 1).
12. `trigger1 (triggerCHOP)` ← limit1 →
    - Trigger › **Trigger Threshold = 0.9** (alto para el bombo); Release = Trigger Threshold On; Trigger On = Increasing Values; Clamp at Peak Level On; Complete Envelope On (por defecto).
    - Attack: **apagar** los parámetros de ataque (⚠ en la captura no se ve la pestaña Attack; dice "turn these off" → Attack Length 0).
    - Sustain › **Decay Length = 0**, **Sustain Level = 1**, Min Sustain Length = 0, **Release Length = 0** (coloréalo rojo).
13. `switch1 (switchCHOP)` ← input 0: limit1 · input 1: trigger1 → **Index = 1** (usa el disparo). Con Index 0 tienes la señal continua (útil si quieres que cada golpe tenga su fuerza).
14. `rename1 (renameCHOP)` → **To = kick**.

**Rama CAJA (snare)**: copia de trim → rename.
15. `trim2` → Absolute, **Start = 2500**, **End = 4500**.
16. `analyze2` (Average) → `lag2` → **Lag 0 / 0, Clamp Slope On, Max Slope = 2 / 0.1** (lo dice así y se ve en pantalla) → `slope2` → `math_gain1` **Multiply = 3** → `limit2` (Clamp 0-1) → `trigger2` **Trigger Threshold = 0.6** (en la captura; dice que quizá haya que subirlo si coge demasiadas) → `switch2` (Index 1) → `rename2` **snare**.

**Rama HI-HATS (hats)**
17. `trim3` → Absolute, **Start = 8000**, **End = 15000**.
18. `analyze3` (Average) → `lag3` → **Max Slope = 5 / 2** (⚠ dicho de palabra: "lag to five and two"; no se ve en pantalla) → `slope3` → `math_gain2` **Multiply = 10** (dice que quizá 12) → `limit3` (Clamp 0-1) → `trigger3` **Trigger Threshold = 0.3** → `switch3` (Index 1) → `rename3` **hats**.

**Salida**
19. `merge1 (mergeCHOP)` ← rename1, rename2, rename3 (kick, snare, hats).
20. `null1 (nullCHOP)` → la salida que se referencia desde los visuales.
21. `trail2 (trailCHOP)` ← merge1 → solo para ver las curvas.
22. Opcional: `lag4 (lagCHOP)` entre rename y merge con **Lag = 0.2 / 0.2** (o un `filterCHOP`) para que el golpe se apague suave. Alternativa: en el trigger subir **Release Length** para que el disparo se desvanezca.

## Parámetros clave para jugar
- **Ganancia (math_gain, Multiply) contra umbral (Trigger Threshold)**: siempre se ajustan juntos. Si se pierden golpes: más ganancia o menos umbral. Si salta con todo: al revés. Punto de partida: bombo 2 / 0,9 · caja 3 / 0,6 · hats 10-12 / 0,3.
- **Max Slope del lag (subida / bajada)**: la subida alta deja pasar el golpe; la bajada muy baja (0,1) hace que tras el golpe la señal caiga despacio, así el slope no ve "bajadas" falsas. Juega con estos dos primero.
- **Rango de trim**: bombo 50-300 Hz, caja 2500-4500 Hz, hats 8000-15000 Hz. Cámbialos según la mezcla (un bombo de techno con mucha cola: prueba 40-120 Hz).
- **math1 Multiply (ganancia global)**: 1 por defecto; 2-3 si la canción está baja.
- **Switch Index**: 1 = disparo seco 0/1; 0 = señal continua con matices (para hats que no suenan todos igual).
- **Release Length del trigger o lag final 0,2**: cuánto tarda en apagarse cada golpe.

## Trucos y avisos
- El truco del vídeo ("the juicy part"): **Output Length = Match Length to Frequency** en el Audio Spectrum + **Trim en Absolute** = recortas bandas en hercios exactos.
- La segunda parte del truco: **Lag a 0 con Clamp Slope** + **Slope** detecta ataques, no volumen. Por eso ignora el bajo sostenido que suele "colarse" en el Audio Analysis normal.
- La salida del slope empieza en negativo (-0,1 / -0,2): por eso el limit 0-1 después de la ganancia.
- El trigger sin ataque ni sustain y con nivel 1 da un pulso limpio; si no lo limpias, "no se ve limpio".
- Cada canción es distinta: hay que reajustar ganancias y umbrales por tema. Usa la tecla de cue para repetir el mismo trozo.
- FFT 16384 es pesado pero preciso; con 60 fps va bien en su equipo.

## Para Liminal
- **Ya está aplicado** en `audio_luz` (null_golpe), según el índice. Es la base de "la luz que se enciende con el golpe" (MOODBOARD, fila 1 de la tabla de TD).
- Cómo usarlo con la estética: la señal nunca debe "saltar" a la vista. Usa el bombo con lag final 0,2-0,4 o Release Length para que la luz de un pavés o de una puerta (moodboard 15, 19, 22, 55) suba y caiga como respiración, no como estrobo. "Sientes antes que detectas": amplitud pequeña (10-30 %) sobre brillo, halo o grano, nunca sobre posición o escala bruscas.
- Reparto sugerido: **kick** → brillo del foco cálido (ámbar `#cb8a2c`) y halo; **hats** (switch en 0, señal continua) → intensidad del grano de película; **snare** → un parpadeo de fluorescente de 1-3 frames de vez en cuando (el "fallo de luz" de la receta v2), con umbral alto para que ocurra poco.
- Evitar: disparos en todo a la vez, escalas que laten, flashes blancos completos (va contra el BANNED de "cortes cada 0,5 s" y "texto que vibra").
- Orden de trabajo: primero diseñar el look sin audio con un LFO de 128 BPM (1 tiempo = 0,469 s) en lugar de `null_golpe`; cuando guste, cambiar la referencia del LFO por el canal `kick` de este null.

## Etiquetas
audio, análisis de audio, bombo, CHOP, luz, ritmo
