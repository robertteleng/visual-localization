# Lecture 9 — Templates
*(vídeo `09_Modern C++ Course Templates (Lecture 9, I. Vizzo, 2020).mp4` · `lecture_9.pdf`,
27 páginas + resumen final)*

[← Índice](../apuntes.md)

**Última lección de contenido nuevo del curso** ("hemos tenido diez semanas juntos", verificado
en audio). El profesor promete que si se entiende esta lección, *"sabrás más que al menos el
80% de los programadores de C++ que conozco"* (verificado en audio). Slides fuertemente
inspiradas en las charlas de Arthur O'Dwyer en CppCon (ya recomendado en Lecture 8).

### Motivación — programación genérica

- **Programación** (Wikibooks, slide 1): *"el arte de escribir código útil, mantenible y
  extensible que puede ser interpretado o compilado [...] para realizar una tarea con
  sentido."*
- **Metaprogramación** (Anders Hejlsberg, slide 1): *"escribir programas que manipulan otros
  programas (o a sí mismos) como si fueran datos."* — programas que escriben programas.
- **Template — definiciones de diccionario** (slide 2): algo que sirve de modelo para copiar;
  un formato preestablecido; un patrón para producir cosas similares.
- **Definición formal de C++** (slide 3): un template es una entidad de C++ (concepto visto en
  Lecture 2) que define **una familia de clases** (*class template*) o **una familia de
  funciones** (*function template*) — nunca una clase o función individual.

**Ejemplo motivador — la función `abs()`:**
```cpp
double abs(double x) { return (x >= 0) ? x : -x; }
int abs(int x) { return (x >= 0) ? x : -x; }
// ¿Y para long? ¿float? ¿tipos complejos? ¿char? ¿short? ¿dónde termina esto?
```
**Cómo lo resuelve C (C99, slide 5):** una función distinta por tipo, con nombres distintos —
`abs`, `labs`, `llabs`, `imaxabs`, `fabsf`, `fabs`, `fabsl`, `cabsf`, `cabs`, `cabsl` — mismo
algoritmo, copiado y pegado 9 veces con nombres diferentes.

### Function templates

```cpp
template <typename T>
T abs(T x) {
  return (x >= 0) ? x : -x;
}
```
**Regla central, repetida varias veces en la lección: los function templates NO son
funciones — son plantillas para generar funciones.** Y "no se paga por lo que no se usa": si
nadie llama a `abs<int>`, el compilador **no genera esa función en absoluto**.

**Demostrado en vivo con Compiler Explorer** (herramienta favorita del profesor para
templates): un template `void foo() {}` completamente vacío no genera ningún símbolo extra en
el binario si nunca se llama; llamarlo con `int` genera exactamente un símbolo
`void foo<int>()`; llamarlo también con `double` genera un segundo símbolo. El profesor
advierte de un matiz al usar la herramienta: con optimizaciones activadas, el compilador puede
eliminar todo si la función no hace nada — para ver el efecto real hay que desactivar
optimizaciones.

**Con varios tipos:**
```cpp
template <typename T, typename S>
T awesome_function(const T& var_t, const S& var_s) {
  T result = var_t;
  return result;
}
```
`T` y `S` pueden ser cualquier tipo — el nombre es arbitrario, el profesor bromea con que se
podría llamar `bananas` en vez de `T`.

**Uso — con y sin deducción de tipo:**
```cpp
auto abs_x = abs<double>(x);   // tipo explícito
int abs_y = abs<int>(y);
double abs_x_2 = abs(x);        // type deduction — el compilador infiere T=double de x
auto abs_y_2 = abs(y);           // type deduction — infiere T=int de y
```

### La pregunta central para razonar sobre templates

**Regla explícita, repetida como el punto más importante de toda la lección:** *"todo lo
relacionado con templates vive en el mundo estático — ocurre en compile time."* Antes de
intentar usar un template, la pregunta correcta es siempre: **¿conozco esta información en
compile time, o no?**

**Consecuencia práctica para el dominio de robótica/CV, dicha explícitamente:** el mundo de la
robótica es muy dinámico — la mayoría de los datos vienen de sensores en runtime. *"Es muy
improbable que necesites usar templates mucho, salvo escribiendo librerías o utilidades — para
los algoritmos centrales, el 99% ocurrirá en runtime."* Ejemplo dado: no tiene sentido intentar
"templatizar" un algoritmo ICP, porque toda la asociación de datos ocurre en runtime — no hay
nada ahí que se pueda resolver en compile time. **Advertencia: no emocionarse demasiado con
templates** — usarlos donde de verdad aportan, no como ejercicio de estilo.

```cpp
foo(integer);   // OK — "integer" es un TIPO conocido en compile time
int x;
foo(x);         // ERROR — x es una VARIABLE, su valor no se conoce hasta runtime
```

### Template classes

```cpp
template <class T>
class MyClass {
 public:
  MyClass(T x) : x_(x) {}
 private:
  T x_;
};
MyClass<int> my_float_object(10);
MyClass<double> my_double_object(10.0);
```
Igual que con las funciones: **"class templates no son clases — son plantillas para generar
clases."** No se paga por lo que no se usa: si nadie instancia `MyClass<int>`, esa clase no se
genera. `std::vector` en sí es exactamente este mecanismo: **la STL no incluye ninguna clase
`vector` concreta — incluye un *template* de clase, y el compilador genera la versión concreta
(`vector<int>`, `vector<float>`, ...) que se necesite en compile time.**

### Template parameters

```cpp
template <typename T, size_t N = 10>
T AccumulateVector(const T& val) {
  std::vector<T> vec(val, N);
  return std::accumulate(vec.begin(), vec.end(), 0);
}
```
**Idea central para entender la sintaxis de `< >`:** pensar en los parámetros de template
**exactamente como argumentos de una función, pero en compile time** — hay dos "canales" de
paso de argumentos: entre `< >` (compile time, estático) y entre `( )` (runtime, dinámico).
`size_t N` no es un tipo, es un valor entero conocido en compile time — igual que un argumento
por defecto de función (Lecture 3), `N = 10` se usa si no se especifica.

```cpp
cout << AccumulateVector(1) << endl;              // T=int (deducido), N=10 (por defecto)
cout << AccumulateVector<float>(2) << endl;        // T=float (explícito), N=10 (por defecto)
cout << AccumulateVector<float, 5>(2.0) << endl;   // T=float, N=5 — ambos explícitos
```
**Regla dura: lo que va entre `< >` DEBE conocerse en compile time.** No se puede escribir
`AccumulateVector<float, a+b>` si `a`/`b` son variables — sea lo que sea, tiene que ser una
constante o un tipo resoluble antes de ejecutar el programa.

### Type deduction

El compilador infiere los tipos de template a partir de los argumentos de la llamada, sin
necesidad de especificarlos entre `< >`:
```cpp
template <typename T>
void foo(T x) { puts(__PRETTY_FUNCTION__); }
foo(4);        // void foo(T) [T = int]
foo(4.2);      // void foo(T) [T = double]
foo("hello");  // void foo(T) [T = const char *]
```

**Reglas resumidas** (slide 14): cada parámetro de la función puede o no contribuir a deducir
cada parámetro de template; al final, el compilador verifica que cada parámetro de template se
haya deducido al menos una vez (si no: *"couldn't infer template argument T"*) y que todas las
deducciones coincidan entre sí (si no: *"deduced conflicting types for parameter T"*).

**Ejemplo de conflicto real, resuelto paso a paso:**
```cpp
template <typename T, typename U> void f(T x, U y) { /* ... */ }
template <typename T> void g(T x, T y) { /* ... */ }

f(1, 2);    // OK — T=int, U=int
f(1, 2u);   // OK — T=int, U=unsigned int (dos parámetros de template, cada uno libre)
g(1, 2);    // OK — T=int (mismo tipo en ambos argumentos)
g(1, 2u);   // ERROR: "no matching function" — g() exige un ÚNICO T,
            // pero el primer arg deduce T=int y el segundo T=unsigned int → conflicto
```

**Type deduction para class templates — nuevo en C++17:**
```cpp
template <typename T>
struct Foo {
  Foo(T x) : x_(x) {}
  T x_;
};
auto obj = Foo<int>(10).x_;      // sintaxis clásica
auto same_obj = Foo(10).x_;       // C++17: deduce T=int del argumento del constructor
auto vec = std::vector<int>{10, 50};
auto same_vec = std::vector{10, 50};   // mismo mecanismo — solo funciona en C++17+
```
**Advertencia: solo funciona con C++17 o posterior** — con estándares anteriores, esta sintaxis
no compila.

### Template full specialization

Elegir, dentro de la familia de funciones/clases que genera un template, una implementación
**específica y distinta** para un tipo concreto:
```cpp
template <typename T>
bool is_void() { return false; }   // caso general: todo es "no void"

template <>
bool is_void<void>() { return true; }   // especialización total para void

std::cout << is_void<int>()   // false
          << is_void<void>(); // true — la especialización gana sobre el caso general
```
- **Sintaxis:** prefijo `template<>` (vacío), luego la definición normal de la función para el
  tipo concreto.
- **Suele eliminar la necesidad de usar `< >` de nuevo**, salvo que `T` no se pueda deducir del
  todo (p. ej. una función sin argumentos, como `sizeof`):
  ```cpp
  template <typename T> int my_sizeof() { return sizeof(T); }
  template <> int my_sizeof<void>() { return 1; }   // hay que especificar <void> explícitamente
  // o, con valor por defecto:
  template <typename T = void> int my_sizeof() { return sizeof(T); }
  template <> int my_sizeof() { return 1; }          // ya no hace falta <void>
  ```
- **Caso de uso real mencionado explícitamente:** librerías de serialización, o pasar mensajes
  entre nodos de ROS — si la serialización de un tipo concreto no está implementada por
  defecto, se necesita una especialización total para ese tipo.

### Template partial specialization

Una especialización que **sigue siendo un template** — necesita más "personalización" antes de
poder usarse:
```cpp
template <typename T> constexpr bool is_array = false;
template <typename Tp> constexpr bool is_array<Tp[]> = true;   // especialización parcial: cualquier array
std::cout << is_array<int>      // false
           << is_array<int[]>;  // true
```
Evita tener que escribir una especialización total por cada tipo de array posible
(`is_array<int[]>`, `is_array<double[]>`, ...) — la especialización parcial cubre "cualquier
tipo array de lo que sea" de una vez.

### Templates y el build system — el problema que confunde a casi todos

**Contexto explícito del profesor:** esto es algo con lo que muchos alumnos ya llevan
estancados desde Homework 3 o 4. El linker **no sabe nada sobre la implementación de un
template** — si se separa declaración y definición como con funciones normales (Lecture 1), el
build falla al enlazar con `undefined symbol`, porque el `.cpp` de la implementación nunca fue
realmente llamado con ningún tipo concreto, así que el compilador **no genera nada** al
compilarlo — no hay símbolo que el linker pueda encontrar.

**Tres formas correctas de organizar templates entre fichero de cabecera y fuente**
(demostradas en vivo, las tres compilando con éxito):

**1. Todo en el header** (recomendado por defecto, usado por librerías como Boost):
```cpp
// foo.hpp
template <typename T>
T foo(const T& x) { return x; }
```
Aclaración importante: esto **no es** "poner la implementación en el header" en el sentido
tradicional — es un *template* para generar la función, no la función en sí. Al incluir el
header y llamar la función con un tipo, el compilador la genera ahí mismo.

**2. Header + fichero `_impl.hpp` incluido al final** (patrón usado en Boost, PCL — "muy
común"):
```cpp
// foo.hpp
template <typename T> T foo(const T& x);   // declaración
#include "foo_impl.hpp"                     // incluye la implementación al final
// foo_impl.hpp
template <typename T> T foo(const T& x) { return x; }   // definición real
```
El profesor advierte: esto es igual de "raro de ver" (un `#include` al final del propio header)
pero funciona exactamente igual que la opción 1, solo separa visualmente API de implementación
para que el header principal sea más legible.

**3. Header + `.cpp` con instanciación explícita de los tipos que se usarán:**
```cpp
// foo.hpp — solo declaración
template <typename T> T foo(const T& x);

// foo.cpp — implementación + instanciación EXPLÍCITA de cada tipo necesario
template <typename T> T foo(const T& x) { return x; }
template int foo<int>(const int& x);        // fuerza al compilador a generar esta versión
template double foo<double>(const double& x);
```
**Limitación explícita, confirmada en respuesta a una pregunta del chat:** con esta opción,
**solo** se pueden usar los tipos instanciados explícitamente en el `.cpp` — llamar la función
con cualquier otro tipo desde fuera de ese fichero **no compilará**.

**Ejemplo real, de nuevo Open3D** (`geometry/kdtree_flann`): el header declara `SearchKNN` sin
implementación; el `.cpp` la implementa y la instancia explícitamente solo para
`Eigen::Vector3d` y `Eigen::VectorXd` — dos únicos tipos que el algoritmo de árbol KD necesita
soportar en ese proyecto. Motivo explícito de usar esta forma en vez de copiar-pegar 2
implementaciones completas: si se cambia la lógica, solo hay que tocarla en un sitio.

Referencia adicional dada en las slides: [Moving Templates Out of Header Files (Dr. Dobb's)](http://www.drdobbs.com/moving-templates-out-of-header-files/184403420).

### `constexpr` — generación de código estático

```cpp
constexpr int factorial(int n) {
  return n <= 1 ? 1 : n * factorial(n - 1);
}
int main() {
  return factorial(10);   // GARANTIZADO calculado en compile time
}
```
`constexpr` especifica que el valor de una variable o función puede aparecer en una expresión
constante — *"esta función es para el compilador, no para el programa."*

**Solo funciona si el valor puede conocerse en compile time:**
```cpp
std::vector<int> vec;
constexpr size_t size = vec.size();   // ERROR — vec es dinámico, tamaño desconocido en compile time

std::array<int, 10> arr;
constexpr size_t size = arr.size();   // OK — el tamaño de un array es fijo en compile time
```

### ✅ Tareas

Vídeo recomendado: *"Template Normal Programming"* de Arthur O'Dwyer (CppCon 2016, parte 1 de
2, cada parte ~1h) — [youtu.be/vwrXHznaYLA](https://youtu.be/vwrXHznaYLA), slide 26. El
profesor lo recomienda con insistencia ("highly, highly, highly recommended") y adelanta que si
se completa este vídeo entero, se cubre todo lo necesario sobre templates para este curso.

### Referencias (slide 27)

[cppreference — templates](https://en.cppreference.com/w/cpp/language/templates) ·
[function_template](https://en.cppreference.com/w/cpp/language/function_template) ·
[class_template](https://en.cppreference.com/w/cpp/language/class_template) ·
[template_parameters](https://en.cppreference.com/w/cpp/language/template_parameters) ·
[template_argument_deduction](https://en.cppreference.com/w/cpp/language/template_argument_deduction) ·
[template_specialization](https://en.cppreference.com/w/cpp/language/template_specialization) ·
[partial_specialization](https://en.cppreference.com/w/cpp/language/partial_specialization).

---

## Cierre del curso — resumen y calendario (slides 52-53)

El profesor dedica los últimos minutos a repasar todo el temario recorrido en las 10 semanas
(cita textual verificada: *"empezamos este viaje hace 10 semanas diciendo 'talk is cheap, show
me the code'"*), organizado en tres bloques (slide 52):

| Tools | Core C++ | Modern C++ |
|---|---|---|
| GNU/Linux, editor de texto, build systems, Git, GDB, herramientas web (Quick Bench, Compiler Explorer, cppinsights.io, cppreference), clang-tools, OpenCV | Sintaxis básica, variables, tipos built-in, estructuras de control, strings de C++, funciones, overloading, pass by value/reference, namespaces, contenedores, iteradores, algoritmos STL, excepciones, utilidades, filesystem, I/O de ficheros, introducción a clases | enum classes, operator overloading, const correctness, typedef/using, static variables/methods, move semantics, special functions, inheritance, function overriding, abstract classes, interfaces, Strategy/Singleton/Polymorphism/Typecasting, memory management, stack vs. heap, pointers, `this`, memory issues, RAII, smart pointers, programación genérica, function/class templates, type deduction, partial specialization, template parameters, `constexpr`, generación estática de código |

**Calendario completo del curso** (slide 53, con fechas reales):

| Parte | Semana | Fecha | Tema | Homework |
|---|---|---|---|---|
| I: Tools | 1 | 20-abr | C++ Tools | HW1 (deadline oficial 8-may) |
| II: Core language | 2 | 27-abr | C++ Basic syntax | HW2 |
| | 3 | 4-may | C++ Functions | HW3 |
| | 4 | 11-may | C++ STL | HW4 |
| | 5 | 18-may | Filesystem + BoW Introduction | HW5 |
| III: Modern C++ | 6 | 25-may | Classes | HW6 |
| | 7 | 1-jun | OOP | HW7 |
| | 8 | 8-jun | Memory Management | HW8 |
| | 9 | 15-jun | Generics Programming | HW9 |
| IV: Proyecto final | 10 | 22-jun | Bag of Visual Words | — |
| | — | 29-jun | (sin lecciones) | — |
| | — | 6-jul | (sin lecciones) | Deadline final: **31-jul** |

**Cierre del profesor:** el curso entra ahora en su Fase IV — el proyecto final (place
recognition con Bag of Visual Words), con **~1 mes y medio** de plazo (verificado en audio:
"one month and a half"). Recomendación final explícita: mantenerse al día con los homeworks
para poder empezar el proyecto cuanto antes, en vez de dejarlo para el final.

**Verificación:** ✅ 3/3 cifras verificadas por grep ("80%" de programadores, "10 weeks" de
duración del curso, "one month and a half" de plazo para el proyecto final) · cobertura:
transcript completo (10.532 palabras) + 27/27 páginas de contenido de templates +
2/2 páginas de resumen/calendario final · `large-v3-turbo` (CUDA, NUC9). Sin imágenes: todo el
contenido (código, tablas de deducción de tipos, calendario del curso) se representa igual de
bien en texto/tablas, sin pérdida de información.
