# Biblioteca

Todo el material, ya encontrado y decidido. **Solo se abre lo de "ahora".**

---

## Ahora · desde mañana

### C++ · [Modern C++ for CV, Bonn 2020](https://www.ipb.uni-bonn.de/teaching/cpp-2020/lectures/)

11 clases con vídeo y transparencias, 9 ejercicios, proyecto final de
visión. La única edición grabada completa.

Empieza en la [lección 0](https://www.youtube.com/watch?v=2xlk4bSPG38).
Material en `cpp-bonn/` — `./descargar.sh`.

### Matemáticas · en paralelo, ligero

Tres piezas y ya está el carril entero. **Menos de cinco horas.**

| | Qué | Cuánto |
|---|---|---|
| 1 | [3B1B · Essence of **Linear Algebra**](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) — 16 vídeos | 3 h |
| 2 | 3B1B · [regla de la cadena](https://www.youtube.com/watch?v=YG15m2VwSjA) y [Taylor](https://www.youtube.com/watch?v=3d6DsjIBzJ4) | 45 min |
| 3 | [Math Basics de Stachniss](https://www.youtube.com/watch?v=Q042jupFMbU) · `pho1-18` | 1 h |

**No** hace falta la serie de cálculo entera: integrales, el número e y
L'Hôpital no aparecen en este camino. Solo esos dos vídeos.

**Taylor es el que más pesa.** Linealizar es la idea central de todo:
Gauss-Newton linealiza, el EKF linealiza, el ESKF existe para que la
linealización siga siendo válida.

**El PDF de Stachniss es el atajo.** En 45 transparencias: resolver
`Ax=b`, resolver `Ax=0` con SVD, Gauss-Newton con jacobianos, matrices
antisimétricas y la derivada de una matriz de rotación. Es S2 y S3 de tu
plan viejo, sin lo que no vas a usar.

---

## Después · percepción

Los tres bloques de Stachniss, en este orden. Todos gratis, todos del
mismo laboratorio que el curso de C++.

**1 · [Basics Block](https://www.ipb.uni-bonn.de/online-training-robotics/)** — 7 vídeos.
Probabilidad, rotaciones y SO(3), coordenadas homogéneas, mínimos
cuadrados. Detalle en `basics-block/`.

**2 · [Mobile Robotics Block](https://www.youtube.com/watch?v=aGNPtwQyI-4)** —
Bayes filter, modelos de movimiento y observación, **Kalman y EKF**,
filtros de partículas, **ICP**, **RANSAC**, **SLAM**, graph-based SLAM,
factor graphs. Transparencias en `slam/` (zip de MSR2).

**3 · [Photogrammetric CV Block](https://www.youtube.com/watch?v=X7AghhqMUm8)** —
cámara, intrínsecos y extrínsecos, **DLT**, calibración, **P3P**, matriz
fundamental y esencial, epipolar, **8 puntos**, **triangulación**,
**bundle adjustment**. Transparencias y mapa vídeo↔PDF en
`photogrammetry/`.

Requisito para los tres: el carril de matemáticas de arriba.

---

## Cómo encaja el material

Los bloques online **no son cursos nuevos**: son las asignaturas de
semestre filtradas y reordenadas. Por eso el mismo vídeo aparece en dos
sitios.

| Curso | Vídeo | PDF | Ejercicios |
|---|---|---|---|
| Modern C++ 2020 | ✅ | ✅ sueltos | ✅ |
| Photogrammetry I & II | ✅ | ✅ 40 sueltos | zip común |
| MSR2 2021 | ✅ | ✅ zip completo | zip común |
| MSR1 2021 | ✅ | ❌ único sin | zip común |
| Bloques online | ✅ | ❌ (usar los de arriba) | zip común |

El hueco de MSR1 son mapas de ocupación y filtros de partículas. Bayes y
Kalman sí tienen PDF, en `pho2-13` y `pho2-14`.

## Los cuatro scripts

```
./cpp-bonn/descargar.sh        11 clases + 9 ejercicios + código
./basics-block/descargar.sh    ejercicios de todos los cursos
./photogrammetry/descargar.sh  40 PDFs de geometría
./slam/descargar.sh            zip completo de SLAM
```

Lo descargado va a `.gitignore`: es material de Bonn.

---

## Referencia, no curso

[learncpp.com](https://www.learncpp.com/) para buscar — el
[capítulo 22](https://www.learncpp.com/cpp-tutorial/introduction-to-smart-pointers-move-semantics/)
cubre `weak_ptr`, ciclos y custom deleters, que a Bonn le faltan ·
[cppreference](https://en.cppreference.com/w/cpp) ·
[C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

Si algo de álgebra se atraganta: tres o cuatro clases sueltas de
[MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
—proyección, mínimos cuadrados, SVD—. **No el curso entero.** Son 35
clases y no caben.

---

## Descartados

| | |
|---|---|
| Bro Code, 6 h | Tour de sintaxis, sin memoria |
| C++23 Fundamentals, 60 h | Va de CMake y vcpkg |
| Move to Modern C++ | Asume C++ clásico previo |
| Intermediate to Advanced | "Intermediate" = intermedio **en C++** |
| Beginning C++ (Buchalka), 46 h | Bueno, pero desde "qué es una variable" |
| Quick Start for Programmers, 8,5 h | Plan B si Bonn no engancha. 10 € |
| MIT 18.06 como curso | Un semestre. Solo clases sueltas |
| 3B1B · Essence of Calculus completa | Una variable. Solo los dos vídeos citados |
| Álgebra o percepción en Udemy | Peor que lo gratis, o no existe |

---

## El método, que es lo único nuestro

**Ves. Cierras el vídeo. Escribes de memoria. Compruebas.**

En C++: predices qué hace, compilas, y el sanitizer te refuta.
En matemáticas: derivas en papel, y numpy te refuta.

Apuntes propios, una página por clase, cuatro huecos siempre iguales:
definición con mis palabras · un ejemplo que me invento yo · el dibujo ·
dónde falla.

Si te sale más de una página, estás copiando.

---

**No falta material. Falta mañana a las nueve.**
