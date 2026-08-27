# Biblioteca

Todo el material, ya encontrado y decidido. **Solo se abre lo de "ahora".**

---

## Seis semanas · a 8 h/día, 6 días

Unas 290 h disponibles. Dentro caben, con margen: lecciones 0-8 con
prácticas (~110 h) · matemáticas completas (~30 h) · los tres entregables
de `aria-core` (~60 h) · recall, apuntes y candidaturas (~30 h).

| Semana | Qué |
|---|---|
| **1** | **Diez sesiones de C++, solo eso.** Lecciones 0-3. La puerta cae el día 6 |
| 2-3 | Lecciones 4-8 hasta **gestión de memoria**. Prácticas 2, 3, 6 y 8. Matemáticas en paralelo, 2 h/día |
| 4-5 | **Capstone 1 · tracker de Kalman en C++**, escrito a mano |
| 6 | Consolidación, recall y candidaturas |

Y más adelante, cuando esté el bloque de geometría: **Capstone 2**.

---

## Los dos capstones

Pequeños, míos de arriba abajo, y cada uno cierra un hueco. **Demuestran
el hueco cerrado en vez de decir que lo cerré.**

### 1 · Tracker de Kalman en C++ · tras la lección 8

Modelo de velocidad constante, escrito a mano. Sin librerías de filtrado,
sin IA. Trayectoria sintética con ruido, filtrada, y comparada contra una
implementación mía en numpy que tiene que dar lo mismo. Con tests y CMake.

~250 líneas. Una semana.

**Hecho cuando:**

- [ ] Explico en voz alta qué son `x`, `P`, `F`, `H`, `Q` y `R`
- [ ] Sé por qué la ganancia sale lo que sale
- [ ] Sé qué pasa si subo `Q`, y por qué
- [ ] C++ y numpy coinciden
- [ ] El sanitizer no encuentra nada

Cierra C++ y la base de estimación de golpe. Es lo que preguntan en una
entrevista de percepción.

### 2 · Odometría visual monocular · tras el bloque de geometría

Features → matching → RANSAC → matriz esencial → recuperar pose →
acumular → dibujar la trayectoria. **Sin cierre de bucle, sin bundle
adjustment, sin IMU.** Solo VO.

En Python primero. ~300 líneas.

**Hecho cuando:**

- [ ] La trayectoria estimada se parece a la real en una secuencia de prueba
- [ ] Sé explicar por qué deriva
- [ ] Sé explicar por qué la escala es ambigua, y qué la resolvería

**Y esto es el primer agujero real de `aria-nav`.** No es un ejercicio: es
la primera pieza de la capa 2.

### La puerta para empezar a portar

**No es una fecha, es una lista.** Desde una hoja en blanco, sin mirar
nada, tengo que poder escribir y explicar:

- [ ] `struct` y `enum class`
- [ ] Una función y su declaración por separado
- [ ] Paso por valor frente a `const&` — y demostrar cuál copió
- [ ] `std::vector` y recorrerlo
- [ ] Pila, montículo, vida útil y propiedad
- [ ] Una clase pequeña con estado privado
- [ ] Un ejecutable y un test con CMake
- [ ] Usar el debugger

Si falta algo de esa lista, no se porta todavía. Da igual la semana.

### Cómo se porta

**`aria-guard` es el oráculo, no la muleta.**

Primero escribo los **casos de comportamiento** — coche acercándose,
persona lejana, silla próxima. Luego implemento en C++ **desde mi
comprensión**, sin el Python delante. Y solo al final comparo.

Traducir línea por línea mirando el original es copiar con pasos extra, y
es lo que produjo `aria-core`.

**`aria-core` se queda como material de lectura y auditoría.** No es algo
que haya que "terminar".

> **Puerta · día 6.** ¿Ocho de diez sesiones terminadas sin rediseñar el
> sistema? Una sola pregunta, y no es si aprendí mucho: es si el día
> ocurrió. Si la respuesta es no, el problema no es el plan.

### El día

| | | |
|---|---|---|
| 3 h | **C++** | Innegociable. Alta intensidad |
| 2 h | Matemáticas | Desde la semana 2 |
| 0,5 h | Mapa de `aria-core` | Al final del bloque de C++ |
| 1 h | Recall | En voz alta, en inglés, sin notas |
| 0,5 h | Candidaturas | No se pausan por el curso |

### El mapa de `aria-core` · media hora al día

**No reescribo nada. Dibujo.** Diagramas de bloques a mano o en mermaid,
que no necesitan saber C++ — solo seguir ficheros, `#include`, llamadas y
firmas.

**La pregunta que responde el mapa:** por dónde entra un frame, qué lo
toca y en qué orden, y qué sale por el otro lado. Si no puedo trazar ese
camino entero, ahí está el hueco.

**Dibujo primero, verifico después.** Miro nombres de ficheros y carpetas,
apuesto por cómo está organizado, y luego abro el código. Lo que me
sorprenda es lo que he aprendido. Igual que con el `v[7]`.

**Crece con el curso:** semana 1, ficheros y flujo · lección 6, qué clases
hay · lección 8, quién reserva y quién libera. Ahí ya tengo el segundo
mapa, el de propiedad y vidas útiles.

**Si un día se come el bloque de C++, se queda sin hacer.** El curso es el
trabajo; esto es el complemento.

> Ojo con la palabra "recordar": `aria-core` no lo escribí yo, así que no
> hay nada que recordar. Leerlo dará sensación de entenderlo, y esa
> sensación es la trampa.

**Compromiso pequeño, resto opcional.** Las 3 h de C++ son el día; si algo
se tuerce, se hacen esas y el día cuenta. Domingo libre, y no es
negociable: seis semanas a ocho horas sin descanso se rompen en la tres.

### [Modern C++ for CV, Bonn 2020](https://www.ipb.uni-bonn.de/teaching/cpp-2020/lectures/)

**La meta no es el curso entero: es la pasada núcleo.** Lecciones 0 a 8 —
hasta gestión de memoria— y las prácticas 2, 3, 6 y 8. El proyecto de Bag
of Visual Words y el resto se deciden después, no ahora.

Comprometerse hoy con las 180 horas del semestre es el plan de 72 días
con otra cara.

Empieza en la [lección 0](https://www.youtube.com/watch?v=2xlk4bSPG38).
Material en `cpp/` — `./descargar.sh`.

### La sesión, y esto es lo que la hace sostenible

**No reconstruyas todos los ejemplos de una clase.** Uno solo, mínimo,
escrito desde cero, que pruebe el concepto.

**Cinco líneas de registro después de compilar.** No una página. La página
obligatoria es la puerta de atrás por la que vuelve la evasión — las
chuletas de agosto ya lo demostraron.

**Romper a propósito y sanitizers a fondo: solo en punteros, vidas útiles,
copia y movimiento.** En el resto, ralentiza sin enseñar.

**Día mínimo:** diez minutos de C++ cuentan como sesión hecha.

### Matemáticas · cuando toque, no todavía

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

**Pero esas cinco horas son el mapa, no el entrenamiento.** Dan intuición,
no fluidez operativa. La fluidez son entre 15 y 25 horas de problemas
resueltos a mano, y se hacen **cuando el tema aparece**, no antes.

**Cantera de ejercicios: [Michigan Robotics](https://github.com/michiganrobotics)**
— [rob101](https://github.com/michiganrobotics/rob101) (álgebra lineal
computacional, 1,1k ⭐, en Julia) y
[rob501](https://github.com/michiganrobotics/rob501) (matemáticas para
robótica, 2,5k ⭐, mínimos cuadrados y estimación). Los dos con libro de
texto. Detalle en `mates/README.md`.

Dónde se va a notar si no las haces: al justificar `P`, `Q`, `R`, la
innovación y la ganancia en Kalman · al construir el jacobiano del EKF ·
al explicar residuos y por qué se fija una pose en un pose graph · en DLT,
matriz esencial y triangulación, donde todo se reduce a una SVD.

---

## Después · percepción

Los tres bloques de Stachniss, en este orden. Todos gratis, todos del
mismo laboratorio que el curso de C++.

**1 · [Basics Block](https://www.ipb.uni-bonn.de/online-training-robotics/)** — 7 vídeos.
Probabilidad, rotaciones y SO(3), coordenadas homogéneas, mínimos
cuadrados. Detalle en `percepcio./percepcion/basics-block/`.

**2 · [Mobile Robotics Block](https://www.youtube.com/watch?v=aGNPtwQyI-4)** —
Bayes filter, modelos de movimiento y observación, **Kalman y EKF**,
filtros de partículas, **ICP**, **RANSAC**, **SLAM**, graph-based SLAM,
factor graphs. Transparencias en `percepcio./percepcion/slam/` (zip de MSR2).

**3 · [Photogrammetric CV Block](https://www.youtube.com/watch?v=X7AghhqMUm8)** —
cámara, intrínsecos y extrínsecos, **DLT**, calibración, **P3P**, matriz
fundamental y esencial, epipolar, **8 puntos**, **triangulación**,
**bundle adjustment**. Transparencias y mapa vídeo↔PDF en
`percepcio./percepcion/photogrammetry/`.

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
./cpp/descargar.sh        11 clases + 9 ejercicios + código
./percepcion/basics-block/descargar.sh    ejercicios de todos los cursos
./percepcion/photogrammetry/descargar.sh  40 PDFs de geometría
./percepcion/slam/descargar.sh            zip completo de SLAM
```

Lo descargado va a `.gitignore`: es material de Bonn.

---

## Lo que a Bonn le falta

Cuatro huecos. **Ninguno es ahora — todos van después de la lección 8.**

| | Qué | De dónde | Cuándo |
|---|---|---|---|
| 1 | `weak_ptr`, ciclos de `shared_ptr`, custom deleters, `noexcept` | [learncpp cap. 22](https://www.learncpp.com/cpp-tutorial/introduction-to-smart-pointers-move-semantics/) | media tarde, tras la lección 8 |
| 2 | **Concurrencia** — hilos, mutex, atomics | learncpp o Meyers | tras el capstone 1 |
| 3 | CUDA y TensorRT desde C++ | documentación de NVIDIA | al tocar `aria-core` |
| 4 | **ROS2** | documentación oficial | al integrar `aria-scene` |

Los huecos 2 y 4 **aparecen en las ofertas de trabajo**. No son opcionales
a medio plazo, pero tampoco son el bloqueo de hoy.

Y hay un quinto que no es material: **escribir mucho C++ yo.** Bonn da los
conceptos y nueve prácticas; la fluidez sale de los capstones y de
reescribir `aria-core`.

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

## El método

**Ves. Cierras el vídeo. Escribes de memoria. Compruebas.**

En C++: predices qué hace, compilas, y el sanitizer te refuta.
En matemáticas: derivas en papel, y numpy te refuta.

**La IA no escribe mi primer intento.** Después sí puede: revisar lo que
escribí, darme una pista, o hacerme de entrevistador. La prohibición
absoluta me deja bloqueado horas y no protege de nada.

## La meta con aria-core

No es "defender 5.593 líneas una por una". Eso no lo pide nadie y no
cabe. Son tres entregables:

1. **Mapa de arquitectura** — qué módulos hay y cómo fluyen los datos.
2. **Mapa de propiedad y vida útil** — quién posee cada recurso, cuánto
   vive, quién lo libera.
3. **Veinte funciones de la ruta crítica**, explicadas a fondo.

Eso sí es defendible en una entrevista, y es alcanzable.

---

**No falta material. Falta mañana a las nueve.**
