# Basics Block — Stachniss

Los fundamentos que van delante de Mobile Robotics y de Photogrammetric
Computer Vision. Siete vídeos.
[Web del curso](https://www.ipb.uni-bonn.de/online-training-robotics/)

Ejecuta `./descargar.sh` para bajar el zip con los ejercicios de todos sus
cursos. Está en `.gitignore`.

## Antes de empezar

Stachniss recomienda como preparación:

- [3Blue1Brown · Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
- [MIT · Linear Algebra](https://www.youtube.com/playlist?list=PLE7DDD91010BC51F8)

No hacen falta enteros para empezar. El de 3B1B en paralelo es suficiente.

## Los vídeos, en orden

| | Tema | |
|---|---|---|
| 1 | Welcome | [ver](https://www.youtube.com/watch?v=ufoDDOZ5c5A) |
| 2 | Probability Primer for Probabilistic Robotics | [ver](https://www.youtube.com/watch?v=JS5ndD8ans4) |
| 3 | **3D Coordinates and Representations of Rotations** | [ver](https://www.youtube.com/watch?v=YXGUGSAv09A) |
| 4 | Quaternions and 3D rotation (3Blue1Brown) | [ver](https://www.youtube.com/watch?v=zjMuIxRvygQ) |
| 5 | Homogeneous Coordinates — 5 minutos | [ver](https://www.youtube.com/watch?v=PvEl63t-opM) |
| 6 | **Homogeneous Coordinates — clase completa** | [ver](https://www.youtube.com/watch?v=MQdm0Z_gNcw) |
| 7 | **Least Squares — An Informal Introduction** | [ver](https://www.youtube.com/watch?v=r2cyMQ5NB1o) |
| 8 | You Did It! | [ver](https://www.youtube.com/watch?v=5AAQPni7Wyw) |

Los tres en negrita son el núcleo. El 4 es de 3Blue1Brown, no de Bonn.

## Por qué estos cuatro temas

**Probabilidad** → sin gaussianas y covarianzas no hay Kalman.
**Rotaciones** → sin SO(3) no hay pose, ni IMU, ni ESKF.
**Coordenadas homogéneas** → la proyección de cámara se vuelve
multiplicación de matrices.
**Mínimos cuadrados** → es el motor de calibración, triangulación, PnP,
bundle adjustment y graph SLAM. El mismo algoritmo con residuos distintos.

## Después

**[Mobile Robotics Block](https://www.ipb.uni-bonn.de/online-training-robotics/)**
— Bayes filter, modelos de movimiento y observación, **Kalman y EKF**,
filtros de partículas, **ICP**, **RANSAC**, **SLAM**, graph-based SLAM,
factor graphs.
[Introducción](https://www.youtube.com/watch?v=aGNPtwQyI-4)

**[Photogrammetric CV Block](https://www.ipb.uni-bonn.de/online-training-pcv/)**
— modelo de cámara, dos vistas, triangulación, PnP, bundle adjustment.

Hay una serie corta, **"5 Minutes with Cyrill"**, con un resumen de cada
tema en cinco minutos. Sirven para el recall: ves el largo, y días después
el corto para comprobar si te acuerdas.
