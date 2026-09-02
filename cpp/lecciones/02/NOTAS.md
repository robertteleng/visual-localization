# Lección 02 · Core C++

## De memoria, con el vídeo cerrado

_(qué he entendido, con mis palabras)_

- `if / else if / else`: las ramas se comparan en orden; solo entra en la
  primera que sea verdadera. Orden correcto: `} else if (...) {`, nunca
  `if else`.
- `switch` necesita una **variable** con un valor, no el nombre del tipo.
  Con `enum class`, cada `case` hay que cualificarlo con `Tipo::VALOR`
  (no vale `VALOR` a secas, a diferencia del `enum` viejo de C).
- Cada `case` de un `switch` necesita `break`, si no la ejecución "cae"
  al siguiente case sin querer (fall-through).
- `std::cin >> num` puede fallar (p. ej. si tecleas texto en vez de un
  número). Cuando falla, **no toca `num`** — la variable se queda con lo
  que tuviera antes. Si `int num;` estaba sin inicializar, ese valor es
  indefinido (a veces sale 0, a veces basura real — no es fiable).
- Por eso: comprobar `std::cin.fail()` justo después de leer, **antes**
  de usar la variable para nada.
- Para volver a pedir el dato en vez de abortar: hace falta
  `std::cin.clear()` (limpia el estado de error) +
  `std::cin.ignore(1000, '\n')` (descarta el texto inválido que quedó a
  medias), dentro de un `do-while`.
- `do-while` es UNA sola sentencia: `do { ... } while (cond);` — un solo
  bloque, no dos bloques separados como `do {...}` seguido de
  `while(...) {...}` (eso da error de compilación: "expected ';' after
  do/while statement"). Útil cuando hay que ejecutar el cuerpo al menos
  una vez antes de poder evaluar la condición (aquí: hay que leer antes
  de saber si falló).
- Bug real encontrado y corregido: si la condición del `while` usa
  `std::cin.fail()` directamente, y dentro del cuerpo ya se llamó a
  `std::cin.clear()`, la condición siempre sale `false` (clear() borra
  el estado de fallo) — el bucle corta aunque la lectura de esa vuelta
  fuera inválida. Arreglo: guardar el resultado en un `bool` ANTES de
  limpiar (`bool fail_num = std::cin.fail();`), y usar esa variable en
  la condición del `while`, no `cin.fail()` de nuevo.
- Gotcha de floats, verificado con `std::setprecision(20)`:
  `0.1 + 0.2` con `double` da `0.30000000000000004441`, y
  `0.3` da `0.2999999999999999889` — visualmente "lo mismo", a nivel de
  bits distintos, por eso `==` dice "Son diferentes". Con `float` (32
  bits) salió "Son iguales" en esta prueba concreta — el margen de error
  de precisión simple coincidió por casualidad, no es garantía general.
  Ningún decimal como 0.1/0.2/0.3 tiene representación binaria exacta
  (igual que 1/3 no tiene decimales exactos en base 10). Conclusión:
  nunca comparar floats/doubles con `==`; comparar
  `std::abs(a - b) < epsilon`.

## Después de abrir el PDF / comparar con las notas oficiales

_(lo que se me había olvidado — eso es lo que hay que repasar)_

**Auditoría 2026-08-28**, comparando contra
`cpp/apuntes-claude/lecciones/04-lecture2-core-cpp.md` completo. Cubierto
con evidencia hoy: if/else, switch+enum, while/for/do-while, gotcha de
floats, %/división entera, cin.fail(). Huecos reales, no tocados:

- [ ] `break`/`continue` en un bucle (solo vimos `break` dentro de
      `switch`).
- [ ] `const` — mencionado en las notas oficiales ("declara todo const a
      menos que deba cambiar"), ningún ejercicio de hoy lo usó.
- [ ] Referencias `&` y `const&`.
- [x] `stringstream` — **bloqueante para task_2** del homework (parsear
      `<INT>.<EXT>`). Pendiente de practicar aislado.
- [x] `argc`/`argv` — **bloqueante para task_2** (recibe 2 argumentos
      por línea de comandos). Pendiente de practicar aislado.
- [ ] Range-for (`for (const auto& x : container)`) — necesita un
      contenedor (`vector`), que es de lecture 4. Bajo riesgo por ahora.
- [ ] Tipos built-in / operadores compuestos (`short`, `long`, `+=`)
      — triviales, riesgo bajo.

## Preguntas

_(las que surgieron mientras practicaba)_

- ¿Por qué no usar `goto` para "volver a pedir"? — Resuelto: rompe la
  programación estructurada, igual que `break` fuera de un `switch`
  (ya advertido en las notas oficiales). La herramienta correcta es
  `while`.

## Registro

- compilado / roto: todo compila con `-Wall -Wextra
  -fsanitize=address,undefined`. Un warning real de clang-tidy
  (`readability-misleading-indentation`) en `01_if_else.cpp`, corregido.
- dónde me equivoqué: `if else` en vez de `else if` (sintaxis). Asumir
  que "dentro del rango" tras un `cin.fail()` era un resultado válido,
  en vez de ver que era una variable sin inicializar dando un valor
  cualquiera.

## Ejercicios (`cpp/lecciones/02/practica/`)

- [x] `01_if_else.cpp` — if/else if/else, positivo/negativo/cero.
- [x] `01b_if_rango.cpp` — rango con `&&`, lectura por teclado,
      `cin.fail()` detectado y cortando con `return 1`.
- [x] `01c_if_anidado.cpp` — positivo/negativo con par/impar anidado
      dentro del rango. Verificado con 3 casos (par dentro, impar
      dentro, fuera de rango no evalúa par/impar).
- [x] `01d_if_float_gotcha.cpp` — verificado con `double` y `float` en
      el mismo programa, valores reales impresos con `setprecision(20)`.
- [x] `02_while_for.cpp` — while y for básicos (contador 0-4), ambos
      verificados.
- [x] `02b_while_reintento.cpp` — repite la lectura hasta un número
      válido, con dos bugs reales encontrados y corregidos por cuenta
      propia: (1) cin.fail()-tras-clear() (ver arriba), y (2) al pasar
      de do-while a while normal, el print final quedó DENTRO de las
      llaves del while por error, así que se imprimía en cada vuelta
      (incluidas las fallidas, con num=0 sin inicializar) en vez de una
      sola vez al salir. Verificado con "hola", "abc", "42" → repite 2
      veces, imprime el resultado solo una vez al final con 42.
- [x] `03_switch_enum.cpp` — switch + enum class, verificado.
