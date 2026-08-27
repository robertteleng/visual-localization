# Modern C++ for Computer Vision — Bonn 2020

Vizzo, Bogoslavskyi y Stachniss.
[Web del curso](https://www.ipb.uni-bonn.de/teaching/cpp-2020/lectures/)

## La estructura del curso

**Parte I · herramientas** — lecciones 0 y 1
**Parte II · el lenguaje** — lecciones 2 a 5
**Parte III · C++ moderno** — lecciones 6 a 9
**Parte IV · proyecto final** — lección 10

**El ejercicio N va con la lección N.** Siempre.

**Mi meta es la lección 8**, Memory Management, con las prácticas 2, 3, 6
y 8. Las lecciones 9 y 10 se deciden después.

> La tabla de las transparencias dice "Containers" en la 4 y "STL" en la
> 5. Los vídeos grabados dicen "STL" en la 4 y "I/O y clases" en la 5.
> **Manda el vídeo** — la tabla era el plan.

## Clases

| | Tema | Vídeo | Transparencias |
|---|---|---|---|
| 0 | Introducción, Hello World | [ver](https://www.youtube.com/watch?v=2xlk4bSPG38) | `lecture_0.pdf` |
| 1 | Build and Tools | [ver](https://www.youtube.com/watch?v=9mZw6Rwz1vg) | `lecture_1.pdf` |
| 2 | Core C++ | [ver](https://www.youtube.com/watch?v=0Jqwxr7vER4) | `lecture_2.pdf` |
| 3 | C++ Functions | [ver](https://www.youtube.com/watch?v=b1VdTKNEbrk) | `lecture_3.pdf` |
| 4 | The C++ STL Library | [ver](https://www.youtube.com/watch?v=T2ZwqdwHRxg) | `lecture_4.pdf` |
| 5 | I/O Files, intro a clases | [ver](https://www.youtube.com/watch?v=8IHAwmbUuKU) | `lecture_5.pdf` |
| 6 | Modern C++ Classes | [ver](https://www.youtube.com/watch?v=F17qtCThTeg) | `lecture_6.pdf` |
| 7 | Object-Oriented Design | [ver](https://www.youtube.com/watch?v=MckfsqU8qdw) | `lecture_7.pdf` |
| **8** | **Memory Management** | [ver](https://www.youtube.com/watch?v=OLl6TSmhIIs) | `lecture_8.pdf` |
| 9 | Templates | [ver](https://www.youtube.com/watch?v=QDSsf5DwoSQ) | `lecture_9.pdf` |
| 10 | Proyecto: Bag of Visual Words | [ver](https://www.youtube.com/watch?v=e2OBwMqGhzc) | `bow.pdf` |

## Ejercicios

| | Tema | Va con la clase |
|---|---|---|
| 1 | Bash and Build System | 1 |
| 2 | Core C++ | 2 |
| 3 | C++ Functions | 3 |
| 4 | The C++ STL Library | 4 |
| 5 | SIFT Serialization Library | 5 |
| 6 | C++ Classes | 6 |
| 7 | BoVW Dictionary | 7 |
| **8** | **Stack / Heap** | **8** |
| 9 | BoVW Histograms | 9 |

El código de los ejercicios marcados se reutiliza en el proyecto final.
No los tires.

## Método

Ves la clase. **Cierras el vídeo.** Escribes el código de memoria. Compilas:

```
g++ -Wall -Wextra -fsanitize=address,undefined -g main.cpp -o main && ./main
```

Lo rompes a propósito. Y **entonces** comparas con los ejemplos del curso.

Lo que no te salga al escribirlo de memoria es lo que no habías entendido.
