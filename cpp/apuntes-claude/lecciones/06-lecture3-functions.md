# Lecture 3 — C++ Functions
*(vídeo `03_Modern C++ C++ Functions (Lecture 3, I. Vizzo, 2020).mp4` · `lecture_3.pdf`,
59 páginas)*

[← Índice](../apuntes.md)

> Nota de numeración: el profesor comenta al inicio del vídeo que esta es su cuarta semana de
> clase, aunque las slides y el nombre del fichero dicen "Lecture 3" — el curso empieza a
> contar desde 0 (Lecture 0 = semana 1). No es un error de las slides, es un desfase esperado
> entre "número de lección" y "semana del semestre".

Primera lección con más live coding real. El profesor advierte que a partir de aquí el ritmo
sube: menos "reglas", más código.

### C-style strings son "evil" (slide 1)

Demostración en vivo de por qué evitar `char*`/`strcpy` en este curso:
```c
#include <cstring>
#include <iostream>
int main() {
  const char source[] = "Copy this!";
  char dest[5];
  std::cout << source << '\n';
  std::strcpy(dest, source);
  std::cout << dest << '\n';
  // source is const, no problem right?
  std::cout << source << '\n';
}
```
`dest` solo tiene 5 bytes, pero `source` mide más — `strcpy` escribe fuera de los límites del
buffer. En la demo en vivo:
- **Sin optimizaciones** (`-O0`): el programa "funciona" pero imprimir `source` después de la
  copia da un resultado corrupto, pese a que `source` es `const`.
- **Con optimizaciones activadas**: el mismo programa **crashea** (overflow real). El profesor
  lo deja como ejercicio: identificar por qué el comportamiento cambia con optimizaciones.

**Regla explícita y con consecuencia real en la corrección:** usar `std::string` en vez de
C-strings en los homeworks. *"Si encuentro estilo C-string en tu código, el ejercicio se
considera completamente incorrecto"* — no es solo una recomendación de estilo.
```cpp
#include <string>
std::string source{"Copy this!"};
std::string dest = source;   // copia segura, sin riesgo de overflow
```
`std::string` — `#include <string>`, se concatena con `+`, se comprueba vacío con
`str.empty()`, funciona directamente con streams de I/O.

**Nota sobre buscar ayuda:** el profesor avisa de que la mayoría de respuestas de Stack
Overflow sobre C++ usan estilo C, y que añadir "modern C++" a la búsqueda no arregla esto de
forma fiable — la documentación de C++ moderno está más dispersa en la web.

### Definición formal de función

Cita de webopedia (slide 3): *"a named section of a program that performs a specific task"* —
en C++ **no hay distinción entre función y procedimiento** (a diferencia de otros lenguajes):
una función sin valor de retorno sigue llamándose función.

Cita de Bjarne Stroustrup (slide 4, capítulo 12 de su libro): *"A function cannot be called
unless it has been previously declared"* — ya visto en la práctica en Lecture 1 con
declaración/definición.

### Anatomía de una función (slides 5-8)

```cpp
[[attributes]] ReturnType FuncName(ArgumentList...) {
  // body
  return return_value;
}
```
- **Atributos opcionales** (`[[nodiscard]]`, `[[noexcept]]`, etc.) — mencionados pero no
  cubiertos en este curso.
- **Tipo de retorno**, **nombre** (Google style: `CamelCase`), **lista de argumentos**,
  **cuerpo** (donde ocurre el cómputo, siempre define un nuevo scope).
- **El cuerpo no puede añadir información fuera de su scope** — todo lo que la función necesita
  del "mundo exterior" debe llegar vía argumentos.
- Regla de diseño (slide 5): una función **debe hacer solo una cosa**, y hacerla bien.

### Tipo de retorno — reglas y errores típicos

| Firma | ¿Válido? |
|---|---|
| `int f1() {}` | ❌ error — declara `int` pero no retorna nada |
| `void f2() {}` | ✅ OK |
| `int f3() { return 1; }` | ✅ OK |
| `void f4() { return 1; }` | ❌ error — `void` no debe retornar valor |
| `int f5() { return; }` | ❌ error |
| `void f6() { return; }` | ✅ OK |

**Deducción automática de tipo de retorno (C++14):**
```cpp
auto GetDictionary() {
  return std::map<char, int>{{'a', 27}, {'b', 3}};
}
```

**Solo se puede retornar un tipo** — no existe el "multi-return" de Python directamente. Pero
con **structured bindings (C++17)**, sí se puede simular con sintaxis similar:
```cpp
#include <iostream>
#include <tuple>
using namespace std;

auto Foo() {
  return make_tuple("Super Variable", 5);
}
int main() {
  auto [name, value] = Foo();
  cout << name << " has value: " << value << endl;
}
```
Nota de verificación: la slide 13 afirma que esta versión corre **"18 times faster"** que el
equivalente en Python; en el audio el profesor dice de viva voz **"20 times faster"** en el
mismo punto de la explicación. Ambas cifras aparecen, una en cada fuente — no se puede resolver
la discrepancia sin volver a correr el benchmark; se dejan ambas explícitas en vez de elegir
una arbitrariamente. C++17 (no 11) es justificado explícitamente aquí como una de las razones
por las que el profesor cambió el estándar del curso.

### ⚠️ Nunca retornar una referencia a una variable local

Bug real demostrado en vivo, con una vuelta de tuerca sobre debugging:

```cpp
int& MultiplyBy10(int num) {   // retval se crea aquí
  int retval = 0;
  retval = 10 * num;
  return retval;
}   // retval se destruye aquí — ya no es accesible

int main() {
  int out = MultiplyBy10(10);
  std::cout << "out is " << out << std::endl;
  return 0;
}
```
- **Sin optimizaciones:** el compilador avisa con un warning, pero el programa "funciona"
  (imprime basura o, por suerte, el valor correcto según el estado de la memoria).
- **Con optimizaciones activadas:** el programa deja de funcionar — imprime basura de forma
  consistente.
- **El giro real de la demo:** al añadir una línea de debug (`std::cout << retval;` dentro de
  la función, solo para inspeccionar el valor) el programa "vuelve a funcionar" incluso con
  optimizaciones — por casualidad de cómo queda la memoria, no porque el bug se haya arreglado.

**Lección explícita del profesor, no solo técnica sino de metodología:** *"el hecho de que algo
funcione no significa que sea correcto, ni que vaya a seguir funcionando en cinco minutos o en
un mes."* Advierte contra la práctica real que ha visto hacer a gente: dejar un `print` de
debug porque "si lo quito, deja de funcionar" — sin investigar la causa real. Prohibido
explícitamente en homeworks y en el proyecto final.

**Solución correcta cuando se necesita devolver un objeto grande sin copiarlo:** el compilador
implementa **Return Value Optimization (RVO)** automáticamente — no hace falta hacer nada
especial:
```cpp
Type DoSomething() {
  Type huge_variable;
  // ...
  return huge_variable;   // el compilador optimiza esto, no copia
}
Type out = DoSomething();  // no copia
```
Referencia: [Copy elision — RVO en Wikipedia](https://en.wikipedia.org/wiki/Copy_elision#Return_value_optimization).

### Variables locales

- Se inicializan cuando la ejecución alcanza su definición (no antes) — antes de ese punto, no
  son accesibles por ninguna otra parte del programa.
- **Salvo que se declaren `static`, cada invocación de la función crea su propia copia** de las
  variables locales.
- **`static` local** — un único objeto asignado estáticamente, compartido por todas las
  llamadas:
  ```cpp
  void Counter() {
    static int counter = 0;
    std::cout << "counter state = " << ++counter << std::endl;
  }
  // Counter() 5 veces → counter pasa de 1 a 5, no se reinicia entre llamadas
  ```
  **Recomendación explícita del profesor (etiquetada "NACHO-STYLE" en la slide): evitar
  `static` local salvo necesidad real.** Motivo personal: pasó semanas depurando un bug
  relacionado con el orden de inicialización estático ("static init order fiasco" —
  [isocpp.org/wiki/faq/ctors#static-init-order](https://isocpp.org/wiki/faq/ctors#static-init-order)).
  Regla general: si sientes la necesidad de usar muchas `static`, probablemente hay un error de
  diseño detrás.
- **`counter++` vs `++counter`:** solo importa el orden de evaluación dentro de una expresión
  compuesta (p. ej. un bucle) — para un uso aislado no hay diferencia.
- Toda variable local se destruye al salir del scope de la función — de ahí la regla de no
  devolver referencias a ellas.

### Lista de argumentos (parámetros)

Por defecto, C++ **copia** los argumentos salvo que se declaren como referencia:

```cpp
void f(type arg1, type arg2) {
  // f tiene una COPIA de arg1 y arg2
}
void f(type& arg1, type& arg2) {
  // f tiene una REFERENCIA — puede modificar arg1/arg2 originales
}
void f(const type& arg1, const type& arg2) {
  // f NO puede modificar arg1 ni arg2
}
void f(type arg1, type& arg2, const type& arg3);   // se pueden mezclar
```

**Argumentos por defecto** — solo se fijan en la **declaración**, no en la definición:
```cpp
std::string SayHello(const std::string& to_whom = "world") {
  return "Hello " + to_whom + "!";
}
SayHello();             // "Hello world!"
SayHello("students");   // "Hello students!" — sobreescribe el default
```
**Pros:** simplifica llamadas. **Cons** (slide 25): se evalúan en cada llamada, el valor queda
oculto en la declaración, puede dar comportamiento inesperado si se abusa. Google style: "solo
usarlos cuando mejoran mucho la legibilidad". **Estilo del profesor: nunca usarlos** — de nuevo
por experiencia real cazando bugs relacionados con argumentos por defecto en bases de código
grandes, donde no hay tiempo de revisar 2.000 llamadas de función para saber si alguna depende
de un default oculto.

### Pasar objetos grandes: por valor vs. por referencia

```cpp
void DoSmth(std::string huge_string);          // lento — copia
void DoSmth(std::string& huge_string);          // rápido — referencia, PERO puede modificar el original sin que se note desde fuera
void DoSmth(const std::string& huge_string);   // rápido Y seguro — no puede modificar
```
Riesgo señalado de una referencia no-const: al llamar `DoSmth(hello)`, es imposible saber sin
mirar la implementación si `hello` sigue siendo el mismo tras la llamada. La solución es usar
siempre `const&` cuando la función no necesita modificar el argumento. Convención: `snake_case`
para todos los argumentos de función; evitar referencias no-const (Google style, herencia de
código pre-C++11).

![Benchmark real (quick-bench.com): pasar un string por valor es 5 veces más lento que por referencia](img/lecture3-p30-passbyvalue-benchmark.png)

Cifra verificada en el audio ("five times slower/faster" — coincide con "5 times SLOWER" de la
slide 30): pasar un `std::string` por valor es **5 veces más lento** que por referencia en el
benchmark mostrado ([quick-bench.com](http://quick-bench.com/LqwBlCOM3KrQE4tqupBtzqJmCdw)). El
profesor lo enmarca como "no es un cambio dramático de código — un solo `&` — pero hay que
entender por qué se hace, porque hace tu programa 5 veces más rápido".

**Intuición visual dada en el vídeo (sin slide física, descrita verbalmente):** pasar por
referencia es como pasar la misma taza — llenarla la llena de verdad, en el objeto original.
Pasar por valor es como pasar una copia de la taza — llenar la copia no afecta a la original.

### `inline`

Las llamadas a función tienen un coste real (aunque no enorme). Para funciones pequeñas,
`inline` es una **pista** (hint) al compilador, no una orden — le sugiere generar el código
directamente en el punto de llamada en vez de hacer un `call`. El compilador puede ignorarlo
o hacerlo de todas formas sin que se pida.

```cpp
inline int fac(int n) {
  if (n < 2) { return 2; }
  return n * fac(n - 1);
}
int main() { return fac(10); }
```
Demostrado en vivo con [Compiler Explorer](https://godbolt.org/): al activar optimizaciones con
7 llamadas a una función factorial pequeña, el compilador reemplaza **todas las llamadas por
una única constante precalculada** (`1748` en la demo) — el cómputo entero desaparece en tiempo
de compilación. El profesor lo presenta como ejemplo de por qué C++ puede ser tan rápido: gran
parte del trabajo se hace antes de ejecutar el programa.

### Overloading: C vs. C++

**Estilo C** (una función por tipo, nombres distintos):
```c
#include <math.h>
double cos(double x);
float cosf(float x);
long double cosl(long double x);
```
Problema explícito: hay que saber qué tipo se está usando y llamar a la función correcta —
si el tipo cambia, hay que cambiar también la llamada.

**Estilo C++ (overloading — una sola función, varias firmas):**
```cpp
#include <cmath>
double cos(double x);
float cos(float x);
long double cos(long double x);
```
*"El compilador infiere la función correcta a partir de los argumentos."* Reglas explícitas
(slide 39): **no se puede sobrecargar solo por tipo de retorno** — el tipo de retorno no juega
ningún papel en la resolución de overloads. Google style: evitar overloads no obvios.
```cpp
std::string TypeOf(int) { return "int"; }
std::string TypeOf(const std::string&) { return "string"; }
```
El profesor menciona que esto se puede resolver de forma aún más elegante con **templates**
(una sola implementación genérica), tema de una lección posterior.

### Namespaces

- **Para qué sirven:** evitar colisiones de nombres y agrupar el proyecto en módulos lógicos.
  ```cpp
  namespace module_1 { int SomeFunc() {} }
  namespace module_2 { int SomeFunc() {} }   // mismo nombre, sin conflicto
  ```
- **Acceso con prefijo o `using`:**
  ```cpp
  namespace fun { int GetMeaningOfLife(void) { return 42; } }
  namespace boring { int GetMeaningOfLife(void) { return 0; } }
  // uso: boring::GetMeaningOfLife(), fun::GetMeaningOfLife()
  ```
- **⚠️ Evitar `using namespace <name>` — regla dura, con ejemplo de error real.** Si se define
  una función `pow` propia mientras `using namespace std;` está activo, el compilador no puede
  decidir entre la `pow` propia y `std::pow` (de `<cmath>`) — error de "overload ambiguo",
  incluso si el `std::pow` proviene de un fichero completamente distinto que ni se sabe que se
  incluyó indirectamente. **Nunca usar `using namespace <algo>` en ficheros `.hpp`** — es un
  error grave porque contamina el namespace de todo el que incluya ese header sin saberlo.
  Solución: usar `using` explícito solo para lo necesario:
  ```cpp
  using std::cout;
  using std::endl;
  // pow propio ya no colisiona porque std::pow sigue necesitando el prefijo std::
  ```
- **Namespaces sin nombre (*nameless*/*unnamed*)** — para ocultar constantes/funciones de otros
  ficheros sin usar `static` (estilo antiguo):
  ```cpp
  namespace {
    const int kLocalImportantInt = 13;
    const float kLocalImportantFloat = 13.0f;
  }   // namespace
  ```
  Recomendación Google Style explícita en la slide: usar un namespace sin nombre cuando una
  constante de fichero no debe verse desde fuera de ese fichero.

### Buenas prácticas para funciones (slide 40, con ejemplos)

- Partir cómputos complicados en trozos pequeños con nombre.
- Mantener las funciones **cortas** — regla práctica: si no cabe en una pantalla, probablemente
  es demasiado larga.
- Evitar comentarios innecesarios — el código debe hablar por sí mismo.
- Una función = una tarea.
- Si no se puede dar un nombre corto a la función, probablemente hace demasiado y hay que
  dividirla.
- Evitar macros de estilo C; si son estrictamente necesarias, usar nombres feos en mayúsculas
  para que destaquen como una anomalía.

**Ejemplo bueno** (slide 41): `CreateVectorOfZeros(int size)` — el nombre dice exactamente qué
hace, sin necesidad de leer la implementación.

**Ejemplos malos, con lo que está mal en cada uno:**
- **#1** (slide 42): función llamada `Func`, parámetros `a`/`b` sin significado, y hace más de
  una cosa dependiendo del valor de `b` — nombre inútil, variables inútiles, sin propósito único.
- **#2** (slide 43): `CreateVectorAndPrintContent` — nombre demasiado largo, señal de que hace
  dos cosas; arreglo (slide 44): separar en `CreateVector` + `PrintVector`.
- **#3** (slides 45-47): `SquareNumber(int num)` cuya implementación oculta llama a
  `CallYourAunt()` con un comentario que explica que hay que hacerlo o el programa falla con
  error 314 — la analogía del profesor: recibes una llamada de tu tía preguntando qué pasa,
  porque tu función escondía un efecto secundario invisible desde la declaración. El punto:
  quien usa una función normalmente solo ve la **declaración**, no la implementación — un
  efecto oculto ahí es un error de diseño grave.

### ✅ Tareas

- **Homework 3** saldrá el mismo día del vídeo, centrado en escribir funciones.
- Recordatorio de plazos: **Homework 1 vence el viernes** de esa semana; el profesor avisa de
  que solo vio una entrega de Homework 2 hasta el momento y pide no acumular retraso, ya que la
  dificultad de los homeworks aumenta con el tiempo.
- Vídeo recomendado (no obligatorio): *"Agile Project Management"* de GitLab, ~15 min
  ([youtu.be/cVC8bcV8zsQ](https://youtu.be/cVC8bcV8zsQ), slide 57) — contexto sobre cómo se
  gestionarán las revisiones de código del curso (issues y milestones en GitLab), y relevancia
  para quien acabe trabajando en la industria (robótica cada vez más orientada a prácticas de
  software profesional).

### Referencias (slides 58-59)

*The C++ Programming Language* de Stroustrup (Funciones: cap. 12, Namespaces: cap. 14) ·
[cppreference — functions](https://en.cppreference.com/w/cpp/language/function) ·
[learncpp.com — C-style strings](https://www.learncpp.com/cpp-tutorial/66-c-style-strings/).

**Verificación:** ✅ 3/3 cifras verificadas por grep (5x pass-by-value confirmado en audio y
slide 30; 20x en audio vs. 18x en la slide 13, ambas cifras declaradas por discrepancia real
entre fuentes, no resuelta) · cobertura: transcript completo (9.551 palabras) + 59/59 páginas
de `lecture_3.pdf` · `large-v3-turbo` (CUDA, NUC9). 1 imagen embebida
(`img/lecture3-p30-passbyvalue-benchmark.png`, slide 30) — captura real de gráfico de benchmark
con datos medidos; todo el resto (ejemplos de código, tablas de reglas) se representa igual de
bien en texto.
