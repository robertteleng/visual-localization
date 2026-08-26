# visual-localization

Percepción y visión por computador, desde los fundamentos.

**[`BIBLIOTECA.md`](BIBLIOTECA.md) es el índice de todo.** Ábrelo si no
sabes qué toca.

## Qué hay aquí

| | |
|---|---|
| `cpp-bonn/` | **El curso de C++.** Es lo que estoy haciendo ahora |
| `basics-block/` | Fundamentos de percepción: probabilidad, rotaciones, mínimos cuadrados |
| `photogrammetry/` | Geometría: cámara, DLT, epipolar, triangulación, bundle adjustment |
| `slam/` | Kalman, EKF, ICP, RANSAC, graph SLAM |
| `DNN/` | Mi trabajo del día: código, apuntes, fotos del papel |
| `archive/` | Lo que ya no vale. No se abre |

Los cuatro primeros traen `ENLACES.md` con vídeos y PDFs, y un
`descargar.sh` que baja el material.

## Las dos reglas

**El papel va antes que el código.** Derivo a mano, y el código verifica.
No al revés.

**La IA no escribe mi C++.** Lo intento, compila o revienta, y *después*
pregunto por qué. Esta es la regla que impide que `aria-core` vuelva a
pasar.

Siempre: `-Wall -Wextra -fsanitize=address,undefined`

## El método

**Veo. Cierro el vídeo. Escribo de memoria. Compruebo.**

En C++ predigo qué va a pasar y el sanitizer me refuta. En matemáticas
derivo en papel y numpy me refuta. Lo que no me sale al escribirlo de
memoria es lo que no había entendido.

Apuntes propios, una página por clase: definición con mis palabras, un
ejemplo que me invento yo, el dibujo, y dónde falla.

## Empezar el día

```
cd cpp-bonn && cat ENLACES.md
```
