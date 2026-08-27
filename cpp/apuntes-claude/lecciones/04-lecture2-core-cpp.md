# Lecture 2 — Core C++
*(vídeo `02_Modern C++ Core C++ (Lecture 2, I. Vizzo, 2020).mp4` · `lecture_2.pdf`, 39 páginas)*

[← Índice](../apuntes.md)

Última lección "de reglas" antes de empezar a programar de verdad — el profesor la llama
*"the legals"*: no es código nuevo, es el vocabulario formal de C++ (glosario del estándar),
estructuras de control (que no son específicas de C++), y los tipos built-in.

### El glosario formal de C++ (slides 1-9)

El profesor insiste en usar esta terminología al hablar/preguntar en el canal, porque es la
que aparece en cppreference y en el estándar:

| Término | Definición (cita literal de la slide) | Ejemplo |
|---|---|---|
| **Keyword** | palabra reservada con significado especial en el lenguaje | `const`, `auto`, `friend`, `false` |
| **Entity** | valores, objetos, referencias, funciones, enumeradores, tipos, class members, templates, namespaces | — **las macros del preprocesador NO son entities** |
| **Declaration** | introduce una entity, le asocia un nombre y define sus propiedades | `int foo;` |
| **Definition** | la declaración que define TODAS las propiedades necesarias para usar la entity | `void GreatFunction() { /* ... */ }` |
| **Statement** | una instrucción; toda sentencia C++ termina en `;` | `int a;` |
| **Expression** | secuencia de operadores y operandos que especifica un cómputo | `a + b` |
| **Name / Scope** | un nombre solo es válido dentro de la parte del programa (scope) donde se declaró | ver más abajo |
| **Type** | todo objeto/referencia/función/expresión debe tener un tipo — fundamental, compuesto o definido por el usuario; completo o incompleto | `float`, `MyType` |
| **Variable** | todo objeto y referencia declarados que sean variables, **excepto** los data members no estáticos | `int foo;` es variable; `MyType.data_member` no lo es |
| **Identifier** | secuencia arbitrariamente larga de dígitos, guiones bajos, letras latinas (may/min) y casi todo Unicode; debe empezar por un no-dígito; case-sensitive | `s_my_var` válido, `6_a` inválido |

**Comentarios** — tres tipos (ya vistos en Lecture 0, reforzado aquí): `//` línea, `/* */`
bloque, y bloque multilínea. El profesor repite la recomendación de expresar la intención en
el código, no en comentarios.

**Scope — regla central que el profesor promete repetir durante todo el curso:** cualquier
`{ }` abre un nuevo scope, sin importar qué lo precede (namespace, función, o nada). Una
variable solo vive dentro del scope donde se declaró; acceder fuera de él es error de
compilación. Ejemplo verificado de la slide 6:
```cpp
int my_variable;   // "my_variable" es el nombre

{                    // <- esto define un nuevo scope
  float var_fl;      // var_f válida solo dentro de este scope
}                    // <- fin del scope

var_fl;              // Error: var_fl fuera de su scope
int var_fl;           // Válido: var_fl no estaba declarada en ESTE scope
```

### Tabla completa de keywords (slide 10)

Las palabras reservadas no se pueden usar como identificadores propios — la slide lista el
juego completo (`alignas`, `and`, `bitor`, `class`, `concept` desde C++20, `co_await`,
`reflexpr`, etc.), incluyendo cuáles son nuevas por estándar (`(since C++11)`, `(since C++20)`,
`(TM TS)` para el Transactional Memory Technical Specification). No se reproduce entera aquí
por ser una lista de referencia — consultar `lecture_2.pdf` p.10 o [cppreference](https://en.cppreference.com/w/cpp/keyword).

### Tabla de operadores comunes (slide 11)

| Categoría | Operadores |
|---|---|
| Asignación | `= += -= *= /= %= &= \|= ^= <<= >>=` |
| Incremento/decremento | `++a --a a++ a--` |
| Aritméticos | `+a -a a+b a-b a*b a/b a%b` |
| Lógicos | `!a a&&b a\|\|b` |
| Comparación | `a==b a!=b a<b a<=b a>b a>=b a<=>b` |
| Acceso a miembro | `a[b] *a &a a->b a.b a->*b a.*b` |
| Otros | `a(...)`, `a,b`, `a?:` |

### Estructuras de control — sintaxis, no conceptos nuevos

El profesor es explícito: estas ideas no son específicas de C++ (mismas en Python, Java, C,
Julia, R). Solo cambia la sintaxis (llaves `{}` en vez de indentación).

- **`if`/`else if`/`else`** — el `STATEMENT` puede ser cualquier expresión booleana; todas las
  ramas `else` son opcionales.
- **`switch`** — recordatorio explícito: **no olvidar `break`** en cada `case`, o la ejecución
  cae al siguiente (`default` incluido). El `STATEMENT` normalmente es `int` o un valor de
  `enum`.
  - Comparación C vs C++ (slides 14-15): en C, un `switch` sobre un `int color` con
    comentarios explicando qué significa cada número (`// RED == 1`) es frágil — si cambia el
    valor hay que recordar actualizar el comentario, y el bug resultante ("la intención está
    mal, no el código") es difícil de depurar. En C++, usar `enum class RGB { RED, GREEN,
    BLUE }` hace el `switch` autoexplicativo y evita construir un `color` inválido (p. ej. `4`).
    ```cpp
    // C++ style
    enum class RGB { RED, GREEN, BLUE };
    RGB color = RGB::GREEN;
    switch (color) {
      case RGB::RED:   std::cout << "red\n"; break;
      case RGB::GREEN: std::cout << "green\n"; break;
      case RGB::BLUE:  std::cout << "blue\n"; break;
    }
    ```
- **`while`** — se usa cuando el número de iteraciones no se conoce de antemano; fácil de
  convertir en bucle infinito por error.
- **`for`** — "en C++ los bucles `for` son *muy* rápidos" (slide 17); menos flexible que
  `while` pero menos propenso a errores. Usar `for` cuando el número de iteraciones es fijo.
- **Range-for / for-each** (C++11, slide 18): itera sobre contenedores (`array`, `vector`) sin
  variable auxiliar de índice — "muestra la intención con la sintaxis".
  ```cpp
  for (const auto& value : container) {
    // se ejecuta para cada valor del container
  }
  ```
  **Novedad C++17** (slide 19, marcada explícitamente "Spoiler Alert" — se explicará más
  adelante): desestructurar pares clave/valor al iterar un `std::map`, de forma similar a
  Python:
  ```cpp
  std::map<char, int> my_dict{{'a', 27}, {'b', 3}};
  for (const auto& [key, value] : my_dict) {
    cout << key << " has value " << value << endl;
  }
  ```
- **`break` / `continue`** (slide 21): `break` sale del bucle; `continue` salta a la siguiente
  iteración. El profesor advierte que `break` fuera de un `switch` no se considera
  *programación estructurada* — válido, pero a evitar salvo necesidad real.

### C++ es ~15x más rápido que Python en este ejemplo

![Captura de terminal con benchmark real: tiempos de ejecución main.cpp (~1.97ms) vs main.py (~32.71ms), con media y desviación estándar](img/lecture2-p20-cpp-vs-python-benchmark.png)

Comparando la misma lógica (range-for con desestructuración de diccionario) en C++17 vs
Python: **el C++ es ~15 veces más rápido** (verificado: "about 15 times faster" / "15 times
performance at runtime" en el audio, coincide con "≈15 times faster than Python" en la slide
20), con prácticamente la misma sintaxis y solo dos caracteres extra. El profesor lo usa como
argumento de por qué C++ sigue mereciendo la pena pese a la sintaxis algo más compleja que
Python.

### Tipos built-in (slide 22)

```cpp
bool this_is_fun = true;        // Boolean: true o false
char carret_return = '\n';      // Carácter único
int meaning_of_life = 42;       // Entero
short smaller_int = 42;         // Entero corto
long bigger_int = 42;           // Entero largo
float fraction = 0.01f;         // Punto flotante simple precisión
double precise_num = 0.01;      // Punto flotante doble precisión
auto some_int = 13;             // Deducción automática de tipo → int
auto some_float = 13.0f;        // → float
auto some_double = 13.0;        // → double
```

`auto` deduce el tipo a partir del literal — el profesor promete profundizar en deducción
automática de tipos más adelante, pero adelanta que mejora la legibilidad a largo plazo.

**Operaciones aritméticas** (slide 23): todos los tipos `char`/`int`/`float` son "arithmetic
types". Aritméticas: `+ - * /`. Comparación: `< > <= >= ==` (devuelven `bool`). Azúcar
sintáctico: `a += 1` ⟺ `a = a + 1` (igual para `-= *= /=`).

**⚠️ Gotcha explícito — nunca comparar floats con `==`** (slides 23-24): debido a cómo se
representan internamente los números en coma flotante, dos valores que se ven idénticos en el
código fuente pueden no serlo a nivel de bits. Ejemplo de la slide (`const float var = 84.78;
84.78 == var` puede devolver `false`) — el profesor lo deja como pregunta abierta ("true or
false???") para que se investigue por qué, sin resolverlo en el vídeo.

**Operadores adicionales** (slide 25): booleanos `||` (or), `&&` (and), `!` (not). Sobre
enteros: `/` es división entera (`7 / 3 == 2`), `%` es módulo (`7 % 3 == 1`). Incremento/
decremento: `a++ ⟺ ++a ⟺ a += 1` (mismo para `--`). **Advertencia explícita:** no usar
incremento/decremento dentro de otra expresión, p. ej. `a = (a++) + ++b` — el resultado es
imposible de predecir con seguridad y "es imposible saber qué estás intentando hacer".

### Variables (slides 26-31)

- **Patrón de declaración:** `<TYPE> <NAME> [= <VALUE>];` — toda variable tiene un tipo fijo
  (no puede cambiar), y **siempre que sea posible se debe inicializar**.
- **Nombrado** (Google Style, ya visto): empezar con letra, nombres significativos, sin miedo
  a nombres largos, **no incluir el tipo en el nombre**, **no usar negaciones** en el nombre,
  `snake_case` en minúsculas. Motivo explícito: alguien que lee un programa grande reconoce
  que algo es una variable por su estilo, sin tener que buscar la declaración.
- **Las variables viven en scopes** (slide 28): hay un único scope global; los scopes locales
  empiezan en `{` y acaban en `}`; toda variable muere al final de su scope — "esto es el
  núcleo del sistema de memoria de C++".
- **`const`** (slide 29): protege de cambios accidentales; se puede usar con cualquier tipo;
  forma parte del tipo (`kSomeInt` tiene tipo `const int`, no solo `int`). Convención Google:
  `CamelCase` empezando por `k` minúscula (`kImportantFloat`, `kSomeInt`, `kHello`).
  **Consejo explícito del profesor:** *"declara todo `const` a menos que deba cambiar"*.
- **Referencias** (slide 30): `&` declara que una variable es una referencia a otra
  (`float& ref = original_variable;`). La referencia forma parte del tipo. Cualquier cambio a
  través de la referencia afecta a la variable original y viceversa. Beneficio explícito:
  **rendimiento — evita copiar datos** (se profundiza en la próxima lección).
  - `const` con referencias (slide 31) reduce el control que da una referencia normal, para
    evitar cambios no deseados: `const float& ref = original_variable;`.

### String streams (slides 32-35)

Ejemplo comparativo C vs C++ para partir un nombre de fichero (`"00205.txt"`) en un número
entero (`205`) y una extensión (`"txt"`):

**Versión C** (usando `strtok`, demostrada en vivo compilando con `gcc`):
```c
#include <stdio.h>
#include <string.h>
int main() {
  char filename[] = "00205.txt";
  char *pch;
  pch = strtok(filename, ".");
  while (pch != NULL) {
    printf("%s\n", pch);
    pch = strtok(NULL, ".");
  }
  return 0;
}
```
Problema señalado en vivo: el resultado son **dos strings** (`"00205"` y `"txt"`) — el número
sigue siendo texto, con ceros a la izquierda, y convertirlo a entero real requiere un paso
adicional.

**Versión C++ con `stringstream`:**
```cpp
#include <iomanip>
#include <iostream>
#include <sstream>
using namespace std;

int main() {
  stringstream filename{"00205.txt"};
  int num = 0;
  string ext;
  filename >> num >> ext;   // separa por el delimitador implícito
  cout << "Number    is: " << num << endl;
  cout << "Extension is: " << ext << endl;
  return 0;
}
```
Al ejecutarlo: `Number is: 205` (entero real, sin ceros a la izquierda) y `Extension is: txt`.
El profesor lo destaca como mismo rendimiento que la versión C, pero más legible y más fácil
de extender (añadir un campo más solo cuesta una variable extra, sin tener que reescribir el
parsing manual).

### Parámetros de entrada del programa (`argc`/`argv`) — slides 36-37

**Contenido presente solo en las slides, no mencionado en el audio de este vídeo:**

```cpp
int main(int argc, char const *argv[]);
```
- `argc` — número de argumentos recibidos por el binario.
- `argv` — array de strings con los argumentos; **por defecto `argc == 1` y
  `argv[0] == "<ruta_del_binario>"`** (el nombre/ruta del propio programa siempre es el primer
  argumento).

```cpp
#include <iostream>
#include <string>
using std::cout;
using std::endl;

int main(int argc, char const *argv[]) {
  cout << "Got " << argc << " params\n";
  cout << "Program: " << argv[0] << endl;
  for (int i = 1; i < argc; ++i) {   // desde 1, no desde 0
    cout << "Param: " << argv[i] << endl;
  }
  return 0;
}
```
Referencia: [cppreference — main function](http://en.cppreference.com/w/cpp/language/main_function).

### ✅ Tarea

Ver *"Give me 15 minutes & I'll change your view of GDB"* de Greg Law (CppCon,
[youtu.be/PorfLSr3DDI](https://youtu.be/PorfLSr3DDI), slide 38) — vídeo recomendado sobre el
debugger, no mencionado con más detalle en el audio de esta lección.

### Referencias (slide 39)

Página de referencia visual de cppreference con todos los conceptos del lenguaje
([en.cppreference.com/w/cpp/language](https://en.cppreference.com/w/cpp/language)) — mapa
completo de: basic concepts, declarations, expressions, initialization, functions, statements,
classes, templates, exceptions, misc/idioms.

**Verificación:** ✅ 2/2 cifras verificadas por grep ("15 times faster" confirmado en audio y
slide 20, coincide con el 15x explícito de la slide) · cobertura: transcript completo
(8.102 palabras) + 39/39 páginas de `lecture_2.pdf` · `large-v3-turbo` (CUDA, NUC9). 1 imagen
embebida (`img/lecture2-p20-cpp-vs-python-benchmark.png`, slide 20) — captura real de terminal
con datos de benchmark (media, desviación estándar), género de contenido que una tabla de
texto no reproduce fielmente. `argc`/`argv` (slides 36-37) está presente solo en las slides,
sin mención en el audio — capturado igualmente por el barrido completo de ambas fuentes.
