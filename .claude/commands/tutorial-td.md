---
description: Lee un tutorial de YouTube de TouchDesigner (transcripción + capturas) y lo replica en el TD de Hugo con el puente TDMCP, adaptado a Liminal
argument-hint: <enlace de YouTube> [notas de Hugo]
---
Tutorial: $ARGUMENTS

1. Ejecuta `bash scripts/tutorial.sh <enlace>` (cada 4 s; usa 2 s si el tutorial va rápido). Queda en `tutoriales/<id>/`: `transcripcion.txt`, `frames/`, `hoja_XX.jpg`, `video.mp4`.
2. Lee la transcripción entera y mira TODAS las hojas. Para los momentos donde cambian parámetros, abre las capturas sueltas de `frames/` y lee los valores en pantalla.
3. Escribe `tutoriales/<id>/PASOS.md`: versión de TD del vídeo, material que usa, y la receta numerada (nodo → tipo → parámetros exactos → conexiones), marcando con ⚠ lo que se deduce y no se ve.
4. Cuéntale a Hugo en llano qué hace el tutorial y qué partes no se pueden replicar tal cual (plugins de pago, material ajeno, versión). Pregunta si replicar exacto primero o ir directo a la versión Liminal.
5. Con el puente `touchdesigner`: guarda copia del .toe, construye la red dentro de un `baseCOMP` con el nombre del tutorial, ordenada y comentada, siguiendo las skills oficiales de TD. Compara el resultado con las capturas del vídeo y corrige.
6. Versión Liminal: adáptalo a `brand/ADN-VISUAL.md` (cálido y nostálgico, varios colores, materia propia, luz que se apaga y enciende, su audio). Guárdalo como .tox en `touchdesigner/biblioteca/`.
7. Apunta en ESTADO-LIMINAL.md qué tutorial se replicó y dónde está el .tox.
