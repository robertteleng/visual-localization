# Modern C++ for Computer Vision and Image Processing — Universidad de Bonn

Curso de Ignacio Vizzo y Cyrill Stachniss (2020), orientado a C++ moderno para robótica y visión
por computador. Fuente: los 17 vídeos de [`../videos/`](../videos/), transcritos con
`large-v3-turbo` vía CUDA (NUC9, RTX 5060 Ti). Transcript completo y segmentos con timestamp
(`transcripts.csv`, `segments.json`) generados en el repo `media-pipeline`, no incluidos aquí.
Slides de referencia cruzada: [`../slides/`](../slides/) (`lecture_N.pdf`, `bow.pdf`).

**Formato:** apuntes técnicos por lección — no es contenido tipo podcast (sin "plan accionable"
ni anécdotas con cifras personales). Por lección: tema, conceptos clave con su sintaxis,
comandos/código citados literalmente, y gotchas que el profesor señala explícitamente. Imágenes
solo cuando aportan algo que el texto/código no puede representar igual de bien (diagramas de
flujo con geometría real, capturas de pantalla) — nunca por defecto.

Cada lección vive en su propio fichero bajo [`lecciones/`](lecciones/).

---

## Índice

| # | Lección | Vídeo | Slides | Estado |
|---|---|---|---|---|
| — | [Welcome — Presentación del curso](lecciones/00-welcome.md) | `000_...Welcome...` | sin slides | ✅ |
| 0 | [Lecture 0 — The Basics](lecciones/01-lecture0-basics.md) | `00_...` | `lecture_0.pdf` | ✅ |
| T0 | [Tutorial 0 — Setting up the C++ dev box](lecciones/02-tutorial0-setup.md) | `00t_...` | sin slides | ✅ |
| 1 | [Lecture 1 — Build and Tools](lecciones/03-lecture1-build-tools.md) | `01_...` | `lecture_1.pdf` | ✅ |
| 2 | [Lecture 2 — Core C++](lecciones/04-lecture2-core-cpp.md) | `02_...` | `lecture_2.pdf` | ✅ |
| T2 | [Tutorial 2 — clang-tools](lecciones/05-tutorial2-clang-tools.md) | `02t_...` | sin slides | ✅ |
| 3 | [Lecture 3 — C++ Functions](lecciones/06-lecture3-functions.md) | `03_...` | `lecture_3.pdf` | ✅ |
| T3 | [Tutorial 3 — OpenCV 4 en GNU Linux](lecciones/07-tutorial3-opencv.md) | `03t_...` | sin slides | ✅ |
| 4 | [Lecture 4 — The C++ STL Library](lecciones/08-lecture4-stl.md) | `04_...` | `lecture_4.pdf` | ✅ |
| 5 | [Lecture 5 — I/O Files, Intro to Classes](lecciones/09-lecture5-io-classes.md) | `05_...` | `lecture_5.pdf` | ✅ |
| 6 | [Lecture 6 — Modern C++ Classes](lecciones/10-lecture6-modern-classes.md) | `06_...` | `lecture_6.pdf` | ✅ |
| 7 | [Lecture 7 — Object Oriented Design](lecciones/11-lecture7-oop-design.md) | `07_...` | `lecture_7.pdf` | ✅ |
| 8 | [Lecture 8 — Memory Management](lecciones/12-lecture8-memory-management.md) | `08_...` | `lecture_8.pdf` | ✅ |
| 9 | [Lecture 9 — Templates](lecciones/13-lecture9-templates.md) | `09_...` | `lecture_9.pdf` | ✅ |
| 10 | [Lecture 10 — Bag of Visual Words & Project Instruction](lecciones/14-lecture10-bag-of-visual-words.md) | `10_...` | `bow.pdf` | ✅ |
| 10a | [Bag of Visual Words — 5 minutos con Cyrill](lecciones/15-lecture10a-bow-5min.md) | `10a_...` | sin PDF propio | ✅ |
| — | [Outro — You made it!](lecciones/16-outro.md) | `11_...` | sin slides | ✅ |

---

## Notas de método

- Cada lección se redacta leyendo el **transcript completo** (`transcripts.csv`) y el **PDF de
  slides completo** correspondiente (todas las páginas, no solo un muestreo), cruzando ambas
  fuentes.
- Toda cifra, fecha, versión de software o URL citada se verifica con `grep` contra el
  transcript antes de afirmarse; lo no verificable se marca `[sin verificar]` o se omite.
- Cada lección barre explícitamente cualquier "tarea para la próxima sesión" o vídeo
  recomendado en las slides — no solo el contenido técnico — porque es contenido fácil de
  perder en una síntesis holística (ver `.claude/rules/synthesis.md` del repo).
- Cabecera de verificación al final de cada fichero de lección: cifras comprobadas + cobertura
  de páginas/palabras + modelo de transcripción usado.
