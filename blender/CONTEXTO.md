# LIMINAL · pasar los visuales a Blender (27 dic 2026)

Léelo entero antes de tocar nada. Hugo dirige; tú construyes, miras el resultado y se lo enseñas. Programa a nivel cero: en llano, sin pedirle código.

## Qué hay aquí
| Archivo | Qué es |
|---|---|
| `videos/nace_v1.mp4` | **La pieza actual.** 30 s, 1080×1350, 30 fps, con la 5.47 (128 BPM). Pendiente de la opinión de Hugo |
| `videos/explota_v2.mp4` | La anterior: buen color e intensidad, pero elementos sueltos y solapados sin sentido |
| `videos/raiz_v4_portada.mp4`, `raiz_v1_portada.mp4` | Versiones previas; la v1 es la que tenía "la magia" |
| `nace_v1_hoja.jpg`, `capas_hoja.jpg` | Hojas para verlo de un vistazo (4 imágenes por segundo; cada capa de principio a fin) |
| `capas/<nombre>/0001.png…` | Cada elemento suelto, 432×540, gris + transparencia, a 30 fps. La luz va en el gris |
| `datos/escena_nace.json` | Por fotograma, **de atrás a delante**: capa, imagen (decimal = entre dos), centro x/y (0-1, y hacia abajo), `alto` (parte de la pantalla), giro, opacidad, desenfoque, cercanía (0 lejos, 1 cerca) |
| `datos/groove.json` | `luz` por fotograma, `vaiven` (x, y, escala, giro) y `golpes` (fotograma y fuerza): el groove de la 5.47, no solo el bombo |
| `../lab/raiz-26dic/nace.py`, `explota.py` | El código 2D: la historia, el color por profundidad (`LEJ`, `MED`, `CER`) y los rastros de los blancos (`corre`) |
| `../lab/raiz-26dic/color_portada.cube` | Color de la portada para vídeo en blanco y negro |

Capas: `brote_s` hojas que se abren · `tulipan` se abre · `mano_s` · `baileB_mov` él, de espaldas, abre los brazos (principal) · `baileA_mov` él, otra toma · `libelula_s` aleteo en bucle · `luna_s` anillo → llena → anillo · `puntos_s` gente lejos · `diente` pétalos.

**No está en el repositorio:** el WAV de la 5.47 (música sin publicar) ni la portada original. El audio se saca de `nace_v1.mp4`. Por eso `nace.py` no se puede volver a renderizar aquí: en Blender se trabaja con las capas y los datos.

## La historia de NACE (compás = 0,46875 s)
| Compás | Qué pasa y por qué |
|---|---|
| 0-8 | Una semilla se abre a oscuras. La libélula pasa lejos |
| 8-16 | Una mano sube y la sostiene |
| 16-26 | La suelta: la planta se abre detrás de él mientras él abre los brazos, a la vez |
| 26-32 | Se recogen juntos; crece un tulipán cerrado |
| 32-36 | Silencio del bombo. La libélula se acerca al capullo |
| **36-44** | Lo toca: **el tulipán explota** y él nace de dentro de la flor |
| 44-52 | La flor se retira; él, pequeño, con la gente al fondo |
| **52-58** | Sale la luna, le hace de corona y **su luz abre las hojas** |
| 58-64 | La luna mengua, las hojas se recogen y la semilla queda dentro del anillo (enlaza con el principio) |

## Lo que Hugo quiere
- **Lo más importante (27 dic):** entender cada imagen y cómo se junta con las otras. Nada de elementos independientes ni solapados sin sentido. Una hoja que se abre funciona porque "conecta con la mente humana, es la naturaleza": hacer eso con todos.
- Una sola figura, sin duplicarse ni saltar de postura. Lo de delante tapa de verdad lo de detrás.
- Misma gama de la portada con muchos tonos y profundidad: negro azulado, pizarra, plata, blanco. **Nada de azul celeste chillón.**
- Blancos con destello y mucho difuminado en movimiento.
- Respira con poco y de repente explota: "impresionante pero con cabeza".
- Pulso con el groove: "pillado, desencajado", imprevisible, no solo con el bombo.
- La libélula, muy al fondo, volando, yendo y viniendo. La mano, mate y difuminada. Las plantas le encantan.
- Mucho espacio negativo en la luna, la gente y la libélula.
- **No:** marcos o cajas, cortes rectos, caras, pelo o cuernos añadidos, sombras de manos, partículas por todo, edificios.
- Cuando pide un cambio, se cambia solo eso. Versiones nuevas (`_v2`, `_v3`), nunca sobrescribir.
- Parpadeo: máximo 3 destellos de pantalla por segundo.

## Cómo hacerlo en Blender
Blender se maneja entero con Python (`bpy`). **No hace falta ningún conector:** se escribe un script y se lanza con `blender -b -P script.py`. El conector MCP solo sirve para tocar la ventana abierta en directo; hay uno oficial (Blender Lab, Blender 5.1+) y otro de la comunidad. Son código con acceso al PC: comprobar las instrucciones en blender.org y pedir el OK a Hugo antes de instalarlo.

La API cambia entre versiones (motor EEVEE, compositor, acciones): mirar la documentación de la versión instalada, no fiarse de la memoria.

1. **Escena base:** cada capa en un plano (secuencia de imágenes + transparencia, material de emisión) a distinta distancia de la cámara según `cercania`. Mover con `escena_nace.json`; el tamaño se compensa con la distancia para que el encuadre coincida con el 2D.
2. **Comprobar:** renderizar 6 fotogramas (120, 200, 340, 560, 680, 790) y ponerlos al lado de los de `nace_v1.mp4`. No seguir hasta que cuadren.
3. **Lo que Blender aporta:** cámara con movimiento lento y paralaje real, profundidad de campo, niebla con volumen, la luna y la flor como luces de verdad que iluminan a él y a las hojas, desenfoque de movimiento y resplandor.
4. **Con el OK de Hugo:** cambiar elementos planos por 3D (la luna primero, que es una esfera; luego pétalos y hojas).
5. Prueba corta antes del vídeo entero (compases 34-44 = fotogramas 478-619), a mitad de tamaño. Medir cuánto tarda un fotograma y decirlo.
6. Final: PNG + FFmpeg, 1080×1350, 30 fps, 900 fotogramas, audio de `nace_v1.mp4`. Guardar en `blender/renders/`.

Se guarda el `.blend` y el script que lo crea.

## Por mejorar en nace_v1
- Segundos 21-25: él, pequeño, tiene el borde derecho del brazo algo mordido (la toma original acaba ahí). Taparlo con niebla o luz, o encuadrar más cerca.
- Las capas son de 432×540: muy de cerca se ven blandas. Mejor lejos, desenfocadas, o rehechas en 3D.

## Límites
- Repositorio **privado**. Nada se publica ni se comparte sin el OK de Hugo.
- **Las capas salen de referencias de Pinterest:** valen para probar, no para publicar. Antes de publicar hay que rehacerlas con material propio, y el 3D es buena forma de hacerlo.
- Preguntar antes de instalar, borrar o sobrescribir.
- `CLAUDE.md` menciona rutas de `C:\Users\hugos\SISTEMA-CENTRAL`: solo existen en su otro PC.
