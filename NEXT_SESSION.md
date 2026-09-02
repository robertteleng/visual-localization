# Próxima sesión — retomar homework 2 (task_1: guessing game)

VO Sprint: no empezado todavía. Ver `vo-sprint/CLAUDE.md` cuando toque.

## Continuación inmediata (pausa de 15 min a mitad de sesión)

Auditoría completa de lecture 2 hecha (ver `cpp/lecciones/02/NOTAS.md`).
Huecos reales encontrados, dos bloqueantes para task_2 del homework:
`stringstream` y `argc`/`argv` (parsear `"100.txt"` en número+extensión,
recibir 2 argumentos por línea de comandos).

En marcha: `cpp/lecciones/02/practica/04_stringstream.cpp`, creado pero
vacío. Siguiente acción exacta: escribir el ejemplo de
`cpp/apuntes-claude/lecciones/04-lecture2-core-cpp.md` (partir
`"00205.txt"` en `int num` + `std::string ext` con `stringstream >>`),
con `#include <sstream>`. Después: `05_argc_argv.cpp` (aún vacío).

## Deuda pendiente, no bloqueante (auditoría de hoy)

Lecture 1 tiene dos huecos reales: compilación manual en 4 pasos y
librería estática a mano — solo vistos en la demo del profesor, nunca
practicados con las manos (mismo patrón que `<random>`). Detalle en
`cpp/lecciones/01/NOTAS.md`. No bloquean homework 2. Retomar cuando el
guessing game esté cerrado.

## Repaso de Lecture 2: completo

Ver `cpp/lecciones/02/NOTAS.md` para el detalle completo. Resumen: 7
ejercicios en `cpp/lecciones/02/practica/`, todos con enunciado propio,
comentados (solo porqués no obvios), compilados con sanitizers y
verificados con ejecución real:

- `01_if_else.cpp`, `01b_if_rango.cpp`, `01c_if_anidado.cpp`,
  `01d_if_float_gotcha.cpp` — if/else en todas sus variantes.
- `02_while_for.cpp`, `02b_while_reintento.cpp` — while/for/do-while,
  incluyendo el patrón de reintento de `cin` con el bug real de
  `cin.fail()` evaluado después de `cin.clear()` (encontrado y
  corregido por cuenta propia).
- `03_switch_enum.cpp` — switch + enum class.

Lecture 2 ya está sólida para retomar homework 2.

## Estado de homework 2 / task_1

`cpp/lecciones/02/task_1/`: CMakeLists.txt funcional (compila, enlaza en
`bin/task_1`), `.gitignore` local añadido, `src/main.cpp` sigue vacío.
El bug del `.gitignore` raíz (ignoraba `src/`/`include/` nuevos dentro de
`task_*/`) ya está corregido de forma general.

## Resultado previsto para la próxima sesión

Escribir `task_1/src/main.cpp` (guessing game), por piezas, en orden:

1. Generar número 0-99 con `<random>` (teoría nueva, no cubierta por
   lecture 2 — random_device + mt19937 + uniform_int_distribution).
2. Bucle `do-while` de lectura con reintento — ya tienes el patrón
   verificado en `02b_while_reintento.cpp`, solo hay que adaptarlo.
3. Warning a stderr si el número está fuera de 0-99 (no aborta, seguir
   pidiendo).
4. Comparación mayor/menor/acierto — ojo con la dirección invertida:
   el programa dice "mi número es menor/mayor", no "tu número es...".
5. El secreto debe imprimirse en la ÚLTIMA línea de salida, siempre
   (éxito o error).

Requisitos del enunciado (`cpp/homeworks/homework_2.pdf`): ejecutable
`task_1`, error exacto `"Error encountered, exiting..."` +
`EXIT_FAILURE` si `cin` falla de verdad (no simple fuera de rango),
warning exacto `"[WARNING] : Number must be between 0 and 99"` a stderr.

## Prompt de arranque

```
MODO APRENDIZAJE (ver README.md y METODO.md).

Retomo homework 2, task_1 (guessing game), en
cpp/lecciones/02/task_1/src/main.cpp. Lecture 2 ya repasada y verificada
(ver cpp/lecciones/02/NOTAS.md). Tengo ya verificado el patrón de
lectura+reintento en cpp/lecciones/02/practica/02b_while_reintento.cpp.

Dispongo de 60 minutos. Primero pregúntame qué espero, qué tengo ya
claro, y por dónde empezar — sin implementar nada todavía. La primera
pieza nueva es <random> (random_device + mt19937 +
uniform_int_distribution), que no cubre lecture 2. Guíame con la
escalera de ayuda de METODO.md.
```

---

*Al cerrar esta sesión: actualizar con qué parte de task_1 quedó hecha y
verificada, y cuál es la siguiente pieza concreta.*
