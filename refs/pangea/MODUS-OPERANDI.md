# Pangea: cómo están hechos sus vídeos (análisis del 19 dic 2026)

Material analizado: los **35 vídeos públicos** de @pangea_collective y @fleiss.pangea, entre reels y vídeos de carruseles. Están en `refs/pangea/videos/`, solo para estudio: **nunca se publican ni se usan en una pieza**.

Instagram sin sesión enseña 12 publicaciones; se bajaron todos los vídeos que contenían.

Método:
- Script `scripts/analiza_ref.py`, que mide la luz, el movimiento, el color y los cambios de imagen fotograma a fotograma.
- Tiras de fotogramas consecutivos en `refs/pangea/analisis/`.
- Curvas de luz en `curvas_luz.png`.
- Ráfagas fotograma a fotograma en `rafagas.png`.

## Lo que hacen (medido, no supuesto)

### 1. Un solo mapa de color para todo
- Cada fotograma se pasa a **una única rampa de color**, de marrón casi negro a naranja intenso.
- Fotos de bosque, manos, sombras, ballenas o grafitis acaban hablando el mismo idioma.
- **La coherencia no sale del montaje, sale de que todo es monocromo en la misma rampa.**
- Medido: la saturación y el "cálido" coinciden en todas las piezas, es decir, solo hay un tono.

### 2. El negro nunca es negro
- El suelo de luz está en **0,08**, un marrón oscuro y no negro puro, en casi todas las piezas.
- Medido: luz mínima de 0,07-0,08 en 20 de 23 piezas con movimiento.
- Por eso, cuando una imagen "se apaga", no se va a negro: **se disuelve en el color de fondo**. Hay un campo de color, no un agujero.

### 3. La luz respira con la música: la ola
- El brillo medio sube y baja como una ola suave, en triángulo o seno.
- **Mediana entre crestas: 0,93 s.** A 128 BPM, 2 tiempos son 0,94 s.
- **La luz respira a la mitad del tempo.** No es un parpadeo aleatorio: es el pulso de la pieza.

### 4. Así se hacen las transiciones que no se notan
- Fotograma a fotograma (`rafagas.png`), cada imagen **sale del color de fondo, sube a su máximo y vuelve a hundirse** dentro de su ola.
- El cambio de imagen ocurre en uno de dos puntos:
  - **En el valle:** la imagen ya es casi solo color de fondo y la siguiente nace de ahí. Es lo más frecuente.
  - **En la cresta:** dos imágenes muy brillantes se cambian en el pico de luz y el ojo no lo registra, porque la luz manda.
- **Nunca hay un fundido cruzado entre dos imágenes enteras.** Eso es lo que hacía parecer PowerPoint lo nuestro.
- Corrección: el detector marcaba cientos de "cortes de 1 fotograma". No lo eran: era la luz subiendo y bajando. Los cortes reales son pocos, de 1 a 3 por segundo como mucho, y van escondidos en la ola.

### 5. Las imágenes se revelan, no aparecen
- Al subir la luz, la imagen aparece **primero por sus contornos y zonas de más contraste**, y luego se rellena, como una foto revelándose en la cubeta.
- Ejemplo: la figura tumbada de `DayK9zukdCI` sale en líneas antes de ser masa.
- Técnicamente es un **umbral que baja** con la luz: un level o threshold animado, no una opacidad.

### 6. Pocos elementos y muy aislados
- Manos recortadas sobre campo liso, **sombras de figuras sobre una pared** (bailarinas, un perro), siluetas, árboles en negativo, mar y montaña.
- Una cosa por plano.
- Las **figuras sin cara se resuelven con sombras y siluetas**: en Pangea no hay ni un rostro.

### 7. Movimiento dentro del plano: lento, continuo y real
- El movimiento viene del propio material: manos que se cierran despacio, sombras que bailan, agua.
- La cámara apenas se mueve.
- El dinamismo lo pone **la luz**, no los cortes ni los efectos.

### 8. Otros recursos que se repiten
- **Doble exposición** puntual, como manos sobre bosque, solo durante la transición.
- **Negativo** en algunos planos, como el bosque en negativo de `DZGIgrUkYxw`.
- **Ancla fija y mundo que cambia:** en `DVHL6g9jCYV` el póster queda quieto mientras el fondo cambia cada 4-12 fotogramas.
- Leve **descuadre del fotograma**: aparece una franja en el borde, como un fotograma de película mal arrastrado.
- Piezas largas casi quietas, como `DRCaaoFCBlM`, de 130 s, sin cortes y con movimiento mínimo, y loops de 60 s casi estáticos para carruseles.
- Grano: sí, pero fino y del propio material, no una capa gruesa encima.

## Cómo lo traduce Liminal (técnica sí, motivos y color no)

| Pangea | Liminal |
|---|---|
| Rampa marrón → naranja | Rampa **negro verdoso `#111213` → musgo → liquen/cera fría**. El cálido (ámbar `#CB8A2C`) solo en lo más brillante del foco: la vela o la luz que entra |
| Suelo 0,08 marrón | Suelo **`#1D2823`** verde muy oscuro |
| Ola de luz cada 2 tiempos | Igual: **2 tiempos a 128 BPM** (0,94 s); en capítulos lentos, 1 compás |
| Cambio en valle o en cresta | Igual; el valle para la calma y la cresta para el clímax |
| Revelado por umbral | Igual: con la luz baja solo se ve el contorno de la figura, el agua o el ciervo |
| Sombras de bailarinas, manos | **Siluetas y sombras propias**: figura de espaldas, sombra en hormigón, animales en niebla. Nada de ojo, flor, serpientes ni masas de cuerpos |
| Doble exposición puntual | Solo en el cruce entre dos planos, y que rimen (figura → árbol, mano → agua) |

## Segunda mirada (26 dic 2026): cómo entra y se va cada cosa

Visto en secuencias a 8 fotogramas por segundo (4 s) de seis vídeos: `DZGIgrUkYxw`, `Db6UBgkETSw`, `DayK9ztER94`, `DayK9zukdCI`, `Db6UCZJkd0s` y `Dga0FxsEY3D`.

- **Una sola luz para la cosa y el lugar:** cuando algo crece, el fondo se hunde; cuando se va, vuelve. Nada parece puesto encima.
- **Cambio de lado:** el mismo objeto (las manos) es claro sobre oscuro y, al subir la luz, silueta oscura sobre claro.
- **Contorno primero, masa después**, por oleadas.
- **Ritmo desigual:** ratos vacíos y luego golpes seguidos.
- **Sombras en la pared:** las figuras pertenecen al edificio.

Aplicado en `lab/brota-26dic/` (técnica, sin sus motivos ni su naranja).
