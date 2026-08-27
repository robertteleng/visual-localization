# Lecture 7 — Object Oriented Design
*(vídeo `07_Modern C++ Object Oriented Design (Lecture 7, I. Vizzo, 2020).mp4` ·
`lecture_7.pdf`, 51 páginas)*

[← Índice](../apuntes.md)

El profesor abre con una reflexión de método: si tuviera que rediseñar el curso desde cero,
esta sería probablemente la **primera** lección — es la base conceptual de casi todo lo demás.
Aviso explícito: ~98% de las ideas de diseño orientado a objetos son genéricas de cualquier
lenguaje, no específicas de C++ — de ahí que los libros de OOP normalmente no se centren en un
lenguaje concreto.

### Motivación — modelar vehículos de una ciudad

Ejemplo de partida: una clase base `Vehicle` con `fuelAmount()`, `capacity()`, `applyBrakes()`,
de la que derivan `Bus`, `Car`, `Truck`. Comparación directa C vs. C++ (slide 2):

```c
// C — no hay relación explícita entre tipos
typedef struct vehicle {
  int seats_; int capacity_; char* brand_;
} vehicle_t;
// Bus, Car, Truck deben "componerse" manualmente incluyendo un vehicle_t dentro
```
```cpp
// C++ — relación explícita
class Vehicle {
 private:
  int seats_ = 0; int capacity_ = 0; std::string brand_;
};
class Car : public Vehicle { /* ... */ };   // "a Car IS A Vehicle"
```

### Inheritance (herencia)

- Una clase o struct puede heredar datos y funciones de otra.
- **Tres tipos de herencia en C++:** `public` (la única usada en este curso, por convención
  Google Style), `protected`, `private`.
- **Herencia `public` = relación "is-a"**: si `Derived` hereda públicamente de `Base`, entonces
  *"Derived es un tipo de Base"*. Permite a `Derived` usar todos los miembros `public` y
  `protected` de `Base`. `Derived` conserva sus propias funciones especiales (constructores,
  destructor, operadores de asignación).

```cpp
class Rectangle {
 public:
  Rectangle(int w, int h) : width_{w}, height_{h} {}
  int width() const { return width_; }
  int height() const { return height_; }
 protected:                    // accesible por clases derivadas, NO por instancias externas
  int width_ = 0;
  int height_ = 0;
};
class Square : public Rectangle {
 public:
  explicit Square(int size) : Rectangle{size, size} {}   // refina el concepto: ancho == alto
};
```
**Por qué `protected` y no `private` aquí:** si `width_`/`height_` fueran `private`, `Square`
no podría acceder a ellos al heredar — `protected` existe exactamente para este caso: oculto al
exterior, visible para clases derivadas.

### Function overriding — no confundir con overloading

| | Overloading (Lecture 3) | Overriding |
|---|---|---|
| Selección de función | mismo nombre, **distintos parámetros** | mismo nombre y **mismos argumentos**, en clases distintas de una jerarquía |
| Cuándo se resuelve | **compile time** | **runtime** |
| Requiere clase | no, pueden ser funciones sueltas | sí, dentro de una jerarquía de clases |

- Cualquier función se puede declarar `virtual`. Si es `virtual` en la clase base, puede
  sobreescribirse (`override`) en la derivada.
- **Función virtual pura** (*pure virtual*): `virtual Func(<PARAMS>) = 0;` — obliga a **todas**
  las clases derivadas a implementarla, o no compilan.

### Clases abstractas e interfaces — nombres, no keywords del lenguaje

- **Clase abstracta:** tiene **al menos una** función virtual pura.
- **Interfaz:** tiene **solo** funciones virtuales puras, **sin ningún data member**.
- El compilador no distingue estos términos — son convenciones de diseño, no sintaxis.

```cpp
struct Printable {   // interfaz: solo funciones virtuales puras, sin datos
  virtual void Print() const = 0;
};
struct A : public Printable {
  void Print() const override { cout << "A" << endl; }
};
struct B : public Printable {
  void Print() const override { cout << "B" << endl; }
};
void Print(const Printable& var) { var.Print(); }
// uso: Print(A()); Print(B());
```

**Cuándo usar interfaces (slide 10):** cuando hay que **forzar** a otras clases a implementar
cierta funcionalidad; para pensar en clases en términos de funcionalidad abstracta; para
**ocultar la implementación** a quien llama; para extender funcionalidad fácilmente añadiendo
solo una clase nueva.

**Ejemplo real de Open3D — `Geometry2D`:**
```cpp
class Geometry2D {
 public:
  Geometry& Clear() = 0;
  bool IsEmpty() const = 0;
  virtual Eigen::Vector2d GetMinBound() const = 0;
  virtual Eigen::Vector2d GetMaxBound() const = 0;
};
class Image : public Geometry2D {
 public:
  Geometry& Clear() override;
  bool IsEmpty() const override;
  virtual Eigen::Vector2d GetMinBound() const override;
  virtual Eigen::Vector2d GetMaxBound() const override;
};
```
**Matiz señalado en una pregunta del chat:** `Clear()` e `IsEmpty()` **no** están marcadas
`virtual` en el ejemplo — técnicamente esto ya no es una interfaz pura, es una clase abstracta
(mezcla de virtuales puras y no puras). Diferencia práctica: las funciones no-`virtual` no
generan error de compilación si no se implementan (a menos que se llamen); las `virtual` puras
sí obligan a implementarlas siempre.

### Polimorfismo

Del griego *polys* ("muchos/mucho") + *morphē* ("forma") — permite que un objeto derivado
"tome la forma" de su clase base: `const Base& base = Derived(...)`.

**Progresión de tres ejemplos, mostrando por qué el polimorfismo real importa:**

1. **Sin polimorfismo real** (slide 15): dos objetos independientes (`Square`, `Rectangle`),
   cada uno con su getter llamado manualmente — *"just use all the objects as they are"*.
2. **Mejor pero aún sin polimorfismo** (slides 16-17): cada clase define su propio `Print()`
   (no `virtual`), pero sigue habiendo que llamar `sq.Print()` y `rec.Print()` por separado —
   sin relación real entre ambas llamadas.
3. **Polimorfismo real, en runtime** (slide 18): `Print()` se marca `virtual` en la base y
   `override` en la derivada; una única función libre `PrintShape(const Rectangle& rec)`
   recibe **cualquier cosa que sea un Rectangle** (incluido un Square, porque *"a Square is a
   Rectangle, but a Rectangle is not a Square"*):
   ```cpp
   virtual void Rectangle::Print() const { cout << "Rec:" << width_ << " " << height_ << endl; }
   void Square::Print() const override { cout << "Sq:" << width_ << " " << height_ << endl; }
   void PrintShape(const Rectangle& rec) { rec.Print(); }
   PrintShape(rec);   // "Rec:..."
   PrintShape(sq);     // "Sq:..." — decidido en RUNTIME, según el tipo real del objeto
   ```

**Extensión con contenedor polimórfico** (usa punteros, tema completo de la próxima lección):
```cpp
vector<unique_ptr<Rectangle>> shapes;
shapes.emplace_back(make_unique<Rectangle>(10, 15));
shapes.emplace_back(make_unique<Square>(10));
for (const auto& shape : shapes) { shape->Print(); }   // cada uno imprime según su tipo real
```
**Cómo funciona por dentro (slide 9):** una clase con funciones `virtual` tiene una **tabla
virtual** (*vtable*); al llamar la función, la clase comprueba en runtime cuál de las funciones
virtuales coincide con la firma y la invoca — esto es "runtime polymorphism", tiene un coste en
tiempo pero es muy conveniente.

### `IS-A` vs. `HAS-A` — cuándo heredar y cuándo componer

| Relación | Ejemplo | Mecanismo |
|---|---|---|
| IS-A | `Square` **is a** `Shape`; `Student` **is a** `Human` | herencia |
| HAS-A | `Car` **has a** `Wheel` | composición (un data member del tipo `Wheel` dentro de `Car`) |

**Google Style: preferir composición.** **Estilo del profesor, explícito: no exagerar con el
diseño orientado a objetos** — en este dominio (robótica/CV) rara vez hace falta modelar
jerarquías profundas. Advertencia directa: una jerarquía de clases puede crecer sin límite
(`Image` → `Geometry2D` → `Geometry` → `MathSpace` → ...) hasta volverse imposible de navegar
o auditar (*"si necesitas ver algo de la clase base y estás heredando de 50.000 clases, es
imposible"*) y puede degradar el rendimiento — usar herencia solo cuando mejora legibilidad o
rendimiento real, no por pureza conceptual.

### Type casting — 5 formas, y por qué evitar el C-style cast

Cada variable tiene un tipo; convertir de un tipo a otro es *type casting*. **Hay 5 formas en
C++**, y el profesor prohíbe explícitamente el C-style cast a partir de esta lección:

| Cast | Cuándo | Uso |
|---|---|---|
| `static_cast<NewType>(var)` | **compile time** | el más usado; upcast de puntero derivado→base; rara vez necesario de forma explícita porque muchos casos ocurren implícitamente |
| `dynamic_cast<Base*>(derived_ptr)` | **runtime** | convierte puntero derivado→base; devuelve `nullptr` si falla; **Google style: evitar** |
| `reinterpret_cast<NewType>(var)` | — | reinterpreta los bytes crudos como otro tipo; **inseguro**, usado sobre todo al escribir ficheros binarios (Lecture 5) |
| `const_cast<NewType>(var)` | — | añadir/quitar `const`; poco usado |
| `(NewType)var` — **C-style, inseguro** | — | el compilador prueba, en orden: `const_cast` → `static_cast` → `static_cast`+`const_cast` → `reinterpret_cast` → `reinterpret_cast`+`const_cast` — **no hay forma de saber cuál se aplicó sin mirarlo con cuidado** |

**Por qué el C-style cast es peligroso, explicado en detalle:** al escribir `(float)x`, el
compilador prueba silenciosamente varias estrategias de casting en cascada hasta que una
funciona — el programador no elige cuál se usó, y el resultado puede ser cualquiera de las
cinco formas de arriba sin que el código lo indique. **Regla desde esta lección: prohibido usar
C-style cast.**

Google Style (slides 29-31): usar brace initialization para conversiones de tipos aritméticos
(`int64{x}`) porque falla en compilación si hay pérdida de información; `static_cast` para
value conversion explícita o upcast/downcast entre clase base y subclase (verificando que el
objeto realmente es una instancia de la subclase); `const_cast` para quitar el calificador
`const`; `reinterpret_cast` solo si se entiende bien el aliasing involucrado.

### Patrón 1 — Strategy

**Cuándo usarlo:** una clase depende de funcionalidad externa compleja que puede querer
cambiarse sin tocar su implementación.

```cpp
class Strategy {
 public:
  virtual void Print() const = 0;   // interfaz
};
class StrategyA : public Strategy {
 public:
  void Print() const override { cout << "A" << endl; }
};
class StrategyB : public Strategy {
 public:
  void Print() const override { cout << "B" << endl; }
};

class MyClass {
 public:
  explicit MyClass(const Strategy& s) : strategy_(s) {}
  void Print() const { strategy_.Print(); }   // delega, no reimplementa
 private:
  const Strategy& strategy_;   // referencia a la INTERFAZ, no a A o B específicamente
};

StrategyA strategy_a;
StrategyB strategy_b;
MyClass obj_1(strategy_a);
MyClass obj_2(strategy_b);
obj_1.Print();   // "A"
obj_2.Print();   // "B" — mismo código, distinta estrategia elegida al construir
```
**Señal explícita de mal uso del lenguaje, dada por el profesor:** si en el código aparece un
patrón de `if (...) { strategy_a } else if (...) { strategy_b }` con miembros separados por
tipo de estrategia dentro de la clase, es señal de que no se está aprovechando el lenguaje —
la alternativa correcta es el patrón Strategy de arriba.

**Ejemplo real de un proyecto propio del profesor (ICP para point clouds):** una clase base
abstracta `ICPStrategy` con métodos como `ProcessFirstCloud`, `RegisterNewCloud`; varias
estrategias concretas (mencionadas: una basada en "Delo1", otra en NARF keypoints) heredan e
implementan la interfaz con `override`. El nodo ROS del proyecto sostiene una referencia a
`ICPStrategy`, no a una implementación concreta — permitiría, en teoría, cambiar de estrategia
en tiempo de ejecución (aunque el profesor aclara que en la práctica "no tiene mucho sentido"
hacerlo dinámicamente en ese proyecto).

**Advertencia — no abusar del patrón:** solo usarlo cuando de verdad se necesita; si una clase
tiene un único método sin necesidad futura de otra implementación, no lo marques `virtual`
innecesariamente. Sirve sobre todo para evitar duplicar código y para reducir el tamaño de las
clases moviendo funcionalidad fuera de ellas.

### Patrón 2 — Singleton

**Cuándo usarlo:** cuando debe existir **una única instancia** de una clase en todo el
programa (ejemplo del propio curso: el diccionario de Bag of Visual Words del proyecto final).
**⚠️ Obligatorio para Homework 7** — verificado explícitamente en audio y en la slide 37.

**Nota de método, explícita:** este patrón **no usa ninguna idea de diseño orientado a
objetos** (no hay herencia ni polimorfismo) — se incluye en esta lección porque usa el mismo
tipo de "infraestructura del lenguaje" (funciones especiales, `static`, `delete`) para resolver
un problema de diseño distinto.

**Construcción paso a paso:**
```cpp
class Singleton {
 private:
  Singleton() = default;     // 1. ocultar constructor por defecto
  ~Singleton() = default;    // ... y el destructor — nadie puede crear/destruir instancias

 public:
  Singleton(const Singleton&) = delete;              // 2. eliminar capacidad de copia
  void operator=(const Singleton&) = delete;

  static Singleton& GetInstance() {                   // 3. única instancia, creada en compile time
    static Singleton instance;
    return instance;
  }
};
```
```cpp
auto& singleton = Singleton::GetInstance();   // acceso correcto
Singleton s1;                    // Compiler Error — constructor privado
Singleton s2(singleton);          // Compiler Error — copia eliminada
Singleton s3 = singleton;         // Compiler Error — copia eliminada
```
**Advertencia real sobre concurrencia (dada verbalmente, sin slide dedicada):** en un escenario
multi-hilo, tener una única instancia global accesible desde cualquier parte del programa puede
ser un problema real — múltiples hilos accediendo al mismo objeto en memoria. Es una de las
razones para no abusar del patrón, aunque no se profundiza más (tema de hilos fuera del alcance
de este curso).

**Regla de nuevo repetida: no abusar** — es fácil de aprender y fácil de mal-usar; normalmente
esconde un error de diseño, aunque a veces es genuinamente necesario.

### Patrón 3 — CRTP (Curiously Recurring Template Pattern)

Caso de uso dado: imprimir automáticamente el nombre del tipo cada vez que se crea un objeto,
sin duplicar código para cada tipo nuevo.

```cpp
#include <boost/core/demangle.hpp>
using boost::core::demangle;

template <typename T>
class Printable {
 public:
  explicit Printable() {
    cout << demangle(typeid(T).name()) << " created\n";
  }
};

class Example1 : public Printable<Example1> {};   // la clase se pasa a sí misma como template arg
class Example2 : public Printable<Example2> {};
class Example3 : public Printable<Example3> {};
```
```cpp
const Example1 obj1;   // → "Example1 Created"
const Example2 obj2;   // → "Example2 Created"
const Example3 obj3;   // → "Example3 Created"
```
El nombre "curiosamente recursivo" viene de que `Example1` hereda de `Printable<Example1>` —
la propia clase se pasa como argumento de template de su clase base.

### ✅ Tareas

- Dos vídeos recomendados (~10 min cada uno): *"Object Oriented Design"* (los 4 pilares:
  encapsulación, abstracción, herencia, polimorfismo,
  [youtu.be/pTB0EiLXUC8](https://youtu.be/pTB0EiLXUC8), slide 47) y *"Polymorphism"*
  ([youtu.be/bP-Trkf8hNA](https://youtu.be/bP-Trkf8hNA), slide 48).
- **⚠️ Obligatorio ("Must Watch"), prerequisito real para la próxima lección** (slide 49):
  *"Raw Pointers"* de Igor — **saltar el primer minuto 30**
  ([youtube.com/watch?v=mIrOcFf2crk&t=1729s](https://www.youtube.com/watch?v=mIrOcFf2crk&t=1729s)).
  El profesor lo remarca explícitamente en audio: es un vídeo de ~1 hora del profesor anterior
  del curso, y sin verlo la siguiente lección (Memory Management) va a costar mucho más —
  advierte en particular a quien no tenga fondo de ingeniería eléctrica/electrónica o
  experiencia previa con C, que los punteros llevan tiempo interiorizar.
- **Homework 7 requiere el patrón Singleton** (verificado en audio y slide).
- **Homework 8 probablemente usará el patrón Strategy** (dicho como "most likely" — no 100%
  confirmado en el momento del vídeo).

### Referencias (slides 50-51)

Object Oriented Design: [derived_class](https://en.cppreference.com/w/cpp/language/derived_class) ·
[virtual](https://en.cppreference.com/w/cpp/language/virtual) ·
[abstract_class](https://en.cppreference.com/w/cpp/language/abstract_class) ·
[override](https://en.cppreference.com/w/cpp/language/override) ·
[final](https://en.cppreference.com/w/cpp/language/final) ·
[friend](https://en.cppreference.com/w/cpp/language/friend). Type Conversion:
[static_cast](https://en.cppreference.com/w/cpp/language/static_cast) ·
[dynamic_cast](https://en.cppreference.com/w/cpp/language/dynamic_cast) ·
[reinterpret_cast](https://en.cppreference.com/w/cpp/language/reinterpret_cast) ·
[const_cast](https://en.cppreference.com/w/cpp/language/const_cast). Patrones:
[Strategy pattern (Wikipedia)](https://en.wikipedia.org/wiki/Strategy_pattern) ·
[refactoring.guru — strategy](https://refactoring.guru/design-patterns/strategy/cpp/example) ·
[Singleton pattern (Wikipedia)](https://en.wikipedia.org/wiki/Singleton_pattern) ·
[refactoring.guru — singleton](https://refactoring.guru/design-patterns/singleton/cpp/example) ·
[CRTP (Wikipedia)](https://en.wikipedia.org/wiki/Curiously_recurring_template_pattern).

**Verificación:** ✅ 2/2 cifras verificadas por grep (Homework 7 = Singleton confirmado en
audio y slide 37; Homework 8 = Strategy "most likely", igual en audio y transcript) · cobertura:
transcript completo (9.551 palabras) + 51/51 páginas de `lecture_7.pdf` · `large-v3-turbo`
(CUDA, NUC9). Sin imágenes: se descartó un meme puramente decorativo (slide 19); el diagrama de
memoria de la slide 49 pertenece al vídeo recomendado, no a contenido propio de esta lección, y
se referencia como enlace, no como imagen. Todo el código/diagramas propios de la lección se
representa igual de bien en texto.
