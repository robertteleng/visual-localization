# Photogrammetry I & II ↔ PCV Block

**Son los mismos vídeos.** El PCV Block es Photogrammetry I & II con el
procesado de imagen y el machine learning quitados, reordenado en una
línea de geometría.

El bloque online **no publica transparencias**. Photogrammetry sí. Esta
tabla une las dos cosas: sigues el orden del bloque y usas el PDF de
Photogrammetry.

`./descargar.sh` baja los 40 PDFs a `slides/`.

## El PCV Block, en su orden, con su PDF

| # | Tema | Vídeo | PDF |
|---|---|---|---|
| 0 | Introducción al bloque | [ver](https://www.youtube.com/watch?v=X7AghhqMUm8) | — |
| 1 | Visual Features 1 · keypoints | [ver](https://www.youtube.com/watch?v=nGya59Je4Bs) | `pho1-10` |
| 2 | SIFT · 5 min | [ver](https://www.youtube.com/watch?v=4AvTMVD9ig0) | — |
| 3 | Binary features · 5 min | [ver](https://www.youtube.com/watch?v=25GkgxClSaU) | — |
| 4 | Visual Features 2 · descriptores | [ver](https://www.youtube.com/watch?v=CMolhcwtGAU) | `pho1-11` |
| 5 | RANSAC · 5 min | [ver](https://www.youtube.com/watch?v=9D5rrtCC_E0) | — |
| 6 | **RANSAC** | [ver](https://www.youtube.com/watch?v=Cu1f6vpEilg) | `pho2-06` |
| 7 | **Camera params · intrínsecos y extrínsecos** | [ver](https://www.youtube.com/watch?v=uHApDqH-8UE) | `pho1-20` |
| 8 | **DLT · calibración y localización** | [ver](https://www.youtube.com/watch?v=3NcQbZu6xt8) | `pho1-21` |
| 9 | Calibración de Zhang | [ver](https://www.youtube.com/watch?v=-9He7Nu3u8s) | `pho1-22` |
| 10 | **P3P · método de Grunert** | [ver](https://www.youtube.com/watch?v=N1aCvzFll6Q) | `pho1-23` |
| 11 | Fundamental y esencial · 5 min | [ver](https://www.youtube.com/watch?v=auhpPoAqprk) | — |
| 12 | **Orientación relativa · matriz F y E** | [ver](https://www.youtube.com/watch?v=gYYumFSDsvA) | `pho2-02` |
| 13 | **Geometría epipolar** | [ver](https://www.youtube.com/watch?v=cLeF-KNHgwU) | `pho2-03` |
| 14 | **Algoritmo de 8 puntos** | [ver](https://www.youtube.com/watch?v=zX5NeY-GTO0) | `pho2-04` |
| 15 | **Triangulación** | [ver](https://www.youtube.com/watch?v=UZlRhEUWSas) | `pho2-07` |
| 16 | Orientación absoluta | [ver](https://www.youtube.com/watch?v=roEjHhvLWmA) | `pho2-08` |
| 17 | Bundle adjustment · 5 min | [ver](https://www.youtube.com/watch?v=lmj2Jk5tl60) | — |
| 18 | **Bundle adjustment · fundamentos** | [ver](https://www.youtube.com/watch?v=sobyKHwgB0Y) | `pho2-09` |
| 19 | **Bundle adjustment · numérica** | [ver](https://www.youtube.com/watch?v=LKDLcKrWOIU) | `pho2-10` |
| 20 | SLAM · 5 min | [ver](https://www.youtube.com/watch?v=BuRCJ2fegcc) | — |
| 21 | **SLAM desde la fotogrametría** | [ver](https://www.youtube.com/watch?v=NW8hUcbjuIQ) | `pho2-15` |
| 22 | Ortofoto · 5 min | [ver](https://www.youtube.com/watch?v=fbXQGGG5DR0) | — |
| 23 | Ortofotos | [ver](https://www.youtube.com/watch?v=xoOJeogQvUA) | `pho2-11` |

En negrita, lo que aparece en `aria-core` o en una entrevista de percepción.

Ojo: la orientación absoluta del bloque online es una grabación de 2020;
en Photogrammetry II 2021 es [otra toma](https://www.youtube.com/watch?v=K5WG40gMlz8).
Mismo contenido, mismo PDF.

## Lo que el bloque se deja fuera

**De Photogrammetry I:** histogramas, imágenes binarias, convoluciones y
filtros de gradiente, transformaciones geométricas, matching por
correlación cruzada, segmentación, clasificación, redes neuronales y CNNs.

**De Photogrammetry II:** bag of visual words, Bayes filter, **Kalman y
EKF**, **EKF-SLAM**.

Esos cuatro últimos no se pierden: están en el **Mobile Robotics Block**,
que es la otra mitad del entrenamiento online.

Y dos PDFs de Photogrammetry I que el bloque no lista pero conviene tener:
`pho1-18` math basics y `pho1-19` coordenadas homogéneas.

## Cómo se reparte todo

| | Bloque online | Origen | PDF |
|---|---|---|---|
| Probabilidad, rotaciones, homogéneas, mínimos cuadrados | Basics | Pho I + 3DCS | parcial |
| Features, cámara, DLT, epipolar, triangulación, BA | **PCV** | **Pho I + II** | **sí** |
| Bayes, Kalman, EKF, partículas, ICP, SLAM, grafos | **Mobile Robotics** | MSR1 + MSR2 + Pho II | no |
