# Lecture 6 — Modern C++ Classes
*(vídeo `06_Modern C++ Modern C++ Classes (Lecture 6, I. Vizzo, 2020).mp4` · `lecture_6.pdf`,
51 páginas)*

[← Índice](../apuntes.md)

Primera lección de la fase 3 del curso ("More in C++"). A partir de aquí los homeworks dan
menos pistas explícitas — más instrucciones de alto nivel, y el diseño de la API queda a cargo
del estudiante. **Homework 4** es una de las cuatro tareas centrales del proyecto final (junto
a HW5, HW7, HW8).

### Por qué clases — ejemplo motivador de 10 minutos

Punto de partida: código que modela una imagen con tres variables sueltas (`data`, `rows`,
`cols`) y funciones libres (`LoadImage`, `SaveImage`, `IsEmpty`) que reciben todo por
parámetro. El profesor identifica **cuatro problemas concretos** en ese diseño:

1. **Es C con sintaxis de C++** — usar `std::vector` no basta para que el código sea C++
   idiomático si el resto se sigue escribiendo como en C.
2. **Sin encapsulación** — `data`, `rows`, `cols` modelan conceptualmente una única entidad
   (una imagen) pero viven como tres variables independientes, sin relación explícita entre
   ellas.
3. **Sin seguridad ante errores de uso** — nada impide pasar `cols` dos veces por error en vez
   de `rows` y `cols`; el programa compila y corre, con un bug conceptual invisible.
4. **Sin seguridad de tipos** — `data` es solo un `vector<byte>`; nada distingue los bytes de
   una imagen de los bytes de cualquier otro dato del programa.

**Reescritura con una clase**, resolviendo los cuatro puntos: los tres datos quedan
encapsulados dentro de `class Image`; un constructor `Image(file_name)` construye la imagen
directamente desde disco; el destructor puede guardar automáticamente al destruirse; y las
funciones `IsEmpty()`/`Save()` ya no necesitan que el usuario pase manualmente `data`/`rows`/
`cols` — la clase ya los tiene. Resultado:
```cpp
Image lena("Lena.png");
if (lena.IsEmpty()) { /* error */ }
lena.Save("Lena_new.png");
```
El profesor es explícito: nunca se debería escribir la propia clase Image de producción (ya
existen librerías), esto es solo un ejemplo pedagógico.

### Vocabulario formal de clases

- **Type / class** — mismo concepto; se puede usar cualquiera de los dos términos.
- **Instance / object** — una variable de un tipo definido por clase.
- `string`, `vector` y el resto de tipos de la STL **son clases** — C++ soporta OOP como uno
  de sus varios paradigmas, no como el único.

### Anatomía de una clase

```cpp
class MyNewType {
 public:
  MyNewType();               // Constructor
  ~MyNewType();               // Destructor

 public:
  void MemberFunction1();
  void MemberFunction2() const;
  static void StaticFunction();

 public:
  MyNewType& operator+=(const MyNewType& other);           // Operador
  std::ostream& operator<<(std::ostream& os, const MyNewType& obj);

 private:
  int a_;
  std::vector<float> data_;
  MyType2 member_;             // Data members
};
```

### Sintaxis básica

- Definición: palabra clave `class`. **Tres modificadores de acceso:** `private`, `protected`,
  `public`. **Todo es `private` por defecto** si no se especifica.
- Acceso a miembros con `.`
- **Dos funciones especiales:** constructor (al crear una instancia), destructor (al
  destruirla).
- Google style: `CamelCase` para el nombre de la clase.

**`struct`** — en C++ significa algo distinto que en C: es simplemente **una clase donde todo
es `public` por defecto**. Google style: usar `struct` solo como contenedor simple de datos
("data container"); si necesita alguna función, debería ser `class`.
```cpp
struct ExampleStruct {
  Type value;
  Type value;
  // sin funciones
};
```
**Los structs deben inicializarse siempre con brace initialization:**
```cpp
struct NamedInt { int num; std::string name; };
NamedInt var{1, std::string{"hello"}};
PrintStruct({10, std::string{"world"}});
```

### Datos de la clase (Google style)

- Los datos pueden ser de cualquier tipo (vectores, enteros, miembros de otras clases).
- **Todos los datos deben ser `private`.**
- `snake_case_` con guión bajo final para miembros privados.
- Los datos se fijan en el **constructor**; el destructor limpia si hace falta.

### Constructores y destructor

- Toda clase tiene **al menos un constructor y exactamente un destructor**.
- Un constructor es una función sin tipo de retorno explícito, con el mismo nombre que la
  clase. **Puede haber varios constructores** (sobrecarga).
- **Si no se define ningún constructor explícito, el compilador genera uno por defecto.** El
  destructor tiene la misma regla, y siempre se llama `~NombreClase()`.

```cpp
class SomeClass {
 public:
  SomeClass();                     // Default constructor
  SomeClass(int a);                // Custom constructor
  SomeClass(int a, float b);       // Custom constructor
  ~SomeClass();
};

SomeClass var_1;             // constructor por defecto
SomeClass var_2(10);         // constructor personalizado
SomeClass var_3{10};         // preferido: llaves — el tipo se comprueba en compile time
SomeClass var_5{10, 10.0};   // constructor con 2 args
```
**Regla de estilo explícita: usar siempre llaves `{}` para construir**, no paréntesis — el
compilador comprueba el tipo con más rigor.

### Getters, setters, e initializer lists

```cpp
class Student {
 public:
  Student(int id, string name): id_{id}, name_{name} {}   // initializer list
  int id() const { return id_; }
  const string& name() const { return name_; }
 private:
  int id_;
  string name_;
};
```
- **Usar initializer list** para inicializar los datos (no cuerpo del constructor).
- **El nombre del getter debe coincidir con el del miembro privado** (`id()` devuelve `id_`).
- **Evitar setters** — fijar los datos en el constructor.

### Declaración vs. definición (para métodos de clase)

Los data members pertenecen a la declaración; los métodos se pueden definir fuera de la clase
— el nombre de la clase pasa a formar parte del nombre de la función:
```cpp
class SomeClass {
 public:
  SomeClass();
  int var() const;
 private:
  void DoSmth();
  int var_ = 0;
};
SomeClass::SomeClass() {}          // constructor definido fuera
int SomeClass::var() const { return var_; }
void SomeClass::DoSmth() {}
```
**Recomendación:** separar declaración (`.hpp`) y definición (`.cpp`) — mismo patrón visto en
Lecture 1 para librerías. Típicamente `SomeClass` se declara en `some_class.hpp` y se define en
`some_class.cpp`.

### Inicializar miembros in-place (C++11)

```cpp
class Student {
 public:
  // no hace falta constructor por defecto explícito
 private:
  int earned_points_ = 0;
  float happiness_ = 1.0f;
};
```
**No inicializar en el constructor** si se puede hacer directamente en la declaración — elimina
la necesidad de un constructor por defecto explícito. **Nota, matiz importante:** esta regla
NO aplica a `struct` — dejar los miembros de un `struct` sin inicializar, porque definirlos
prohíbe usar brace initialization.

### Const correctness

`const` después de una función indica que **no modifica el objeto**. Marcar así toda función
que no deba cambiar el estado — permite pasar objetos por referencia const y seguir pudiendo
llamar a esas funciones. El profesor advierte explícitamente: *"reduce sustancialmente el
número de errores"*.

**Error típico de const correctness**, demostrado con un caso real de la comunidad ("Coding
Horror"):
```cpp
class Student {
 public:
  Student(string name) : name_{name} {}
  const string& name() { return name_; }   // ⚠️ falta const aquí
 private:
  string name_;
};
void Print(const Student& student) {
  cout << "Student: " << student.name() << endl;   // ERROR de compilación
}
```
Error real del compilador: *"passing 'const Student' as 'this' argument discards qualifiers"*.
Aunque `name()` no modifica nada internamente, el compilador **no puede garantizarlo** porque
la función no está marcada `const` — así que rechaza la llamada sobre un objeto `const&`. La
solución es marcar `name() const`.

### L-values, R-values, y `std::move`

- **Todo expresión es un lvalue o un rvalue.** Los lvalues pueden aparecer a la izquierda del
  operador de asignación (`=`); los rvalues son todo lo demás.
  ```cpp
  int a;              // "a" es lvalue
  int& a_ref = a;      // "a_ref" es una referencia a un lvalue
  a = 2 + 2;           // "a" es lvalue, "2 + 2" es rvalue
  int b = a + 2;        // "b" es lvalue, "a + 2" es rvalue
  int&& c = std::move(a);   // "c" es rvalue
  ```
- **`std::move` no mueve nada por sí mismo.** Es literalmente equivalente a un `static_cast` a
  referencia rvalue — solo *permite* al que recibe el valor moverlo. Cita textual de
  cppreference (slide 17): *"allowing the efficient transfer of resources from t to another
  object [...] exactly equivalent to a static_cast to an rvalue reference type."*
- **⚠️ Nunca acceder a una variable después de moverla** — el estado tras el move es
  indefinido:
  ```cpp
  string str = "Hello";
  vector<string> v;
  v.push_back(str);              // copia str (usa overload const T&)
  cout << "After copy, str is " << str << endl;   // seguro, str intacta

  v.push_back(std::move(str));   // mueve str (usa overload T&&), puede vaciarla
  cout << "After move, str is " << str << endl;    // ⚠️ NO HACER — comportamiento indefinido
  ```
- **Cómo pensar en `move`: en términos de ownership, no de "mover objetos físicamente".**
  *"Una entidad posee (owns) una variable si la elimina"* — un scope de función posee las
  variables que declara; un objeto de clase posee sus data members. Mover una variable
  transfiere la propiedad de sus recursos a otra variable. La pregunta de diseño correcta es
  *"¿quién debería ser el dueño de esto?"*
- **Rendimiento (slides 21-23):** benchmark de intercambiar dos objetos con 200 strings —
  `copy_swap` (copia 3 veces) vs. `move_swap` (mueve 3 veces con `std::move`).

  ![Gráfico de benchmark real: barra "StringCopySwap" mucho más alta (más lenta) que "StringMoveSwap"](img/lecture6-p23-move-benchmark.png)

  Regla de rendimiento explícita (slide 24): *"Runtime: better than copying, worse than passing
  by reference"* — mover es más rápido que copiar, pero más lento que pasar por referencia sin
  transferir ownership.

### Operator overloading

```cpp
<RETURN_TYPE> operator<NAME>(<PARAMS>)
```
`<NAME>` es el operador objetivo (`>`, `<`, `=`, `==`, `<<`, etc.) — tiene todos los atributos
de una función normal, y siempre contiene la palabra `operator` en su nombre.

**Ejemplo — operador `<` para poder usar `std::sort` directamente:**
```cpp
class Human {
 public:
  Human(int kindness) : kindness_{kindness} {}
  bool operator<(const Human& other) const {
    return kindness_ < other.kindness_;
  }
 private:
  int kindness_ = 100;
};
std::vector<Human> humans = {Human{0}, Human{10}};
std::sort(humans.begin(), humans.end());   // funciona gratis, sin escribir un sort propio
```
Enlace directo con Lecture 4 (iteradores/algoritmos genéricos): definir `operator<` es lo único
necesario para reutilizar `std::sort` sobre un tipo propio.

**Ejemplo — operador `<<` para imprimir directamente con `cout`:**
```cpp
class Human {
 public:
  int kindness(void) const { return kindness_; }
 private:
  int kindness_ = 100;
};
std::ostream& operator<<(std::ostream& os, const Human& human) {
  os << "This human is this kind: " << human.kindness();
  return os;
}
// uso: for (auto&& human : humans) { std::cout << human << std::endl; }
```

**Aplicación al dominio real, dada verbalmente sin slide dedicada:** sumar dos point clouds
(`point_cloud3 = point_cloud1 + point_cloud2`) mediante `operator+` es mucho más expresivo que
una función `MergePointClouds(pc1, pc2)` — misma idea que en Lecture 3 con el operador `<<`
para I/O.

### Las 6 funciones especiales — regla de "todo o nada"

| # | Función | Se llama automáticamente cuando... | Firma (para `MyClass`) |
|---|---|---|---|
| 1 | Constructor por defecto | se crea sin argumentos | `MyClass()` |
| 2 | Constructor de copia | se copia el objeto | `MyClass(const MyClass& other)` |
| 3 | Operador de asignación por copia | se asigna desde un lvalue | `MyClass& operator=(const MyClass& other)` |
| 4 | Constructor de movimiento | se mueve el objeto | `MyClass(MyClass&& other)` |
| 5 | Operador de asignación por movimiento | se asigna desde un rvalue | `MyClass& operator=(MyClass&& other)` |
| 6 | Destructor | se destruye el objeto | `~MyClass()` |

```cpp
class MyClass {
 public:
  MyClass() { cout << "default" << endl; }
  MyClass(const MyClass& other) { cout << "copy" << endl; }
  MyClass(MyClass&& other) { cout << "move" << endl; }
  MyClass& operator=(const MyClass& other) { cout << "copy operator" << endl; return *this; }
  MyClass& operator=(MyClass&& other) { cout << "move operator" << endl; return *this; }
};
MyClass a;                    // DEFAULT
MyClass b = a;                 // COPY constructor
a = b;                          // COPY assignment operator
MyClass c = std::move(a);       // MOVE constructor
c = std::move(b);                // MOVE assignment operator
```

**⚠️ Regla dura, "rule of all or nothing" (slide 35):**
- Si **ninguna** de las 6 se define explícitamente → **todas** se generan automáticamente.
- Si **alguna** se define explícitamente → **ninguna** de las otras se genera automáticamente.

**Recomendación explícita: intentar no definir ninguna** — el compilador suele dar una mejor
implementación que la escrita a mano, salvo necesidad real. Si hay que definir una, usar
`= default` para pedir explícitamente al compilador la implementación por defecto en las demás:
```cpp
class MyClass {
 public:
  MyClass() = default;
  MyClass(MyClass&& var) = default;
  MyClass(const MyClass& var) = default;
  MyClass& operator=(MyClass&& var) = default;
  MyClass& operator=(const MyClass& var) = default;
};
```

**Funciones eliminadas (`= delete`):** cualquier función se puede marcar como eliminada —
llamarla produce un error de compilación. Caso de uso explícito: eliminar los constructores de
copia cuando debe garantizarse **una sola instancia** de la clase (patrón Singleton, que se
verá en la próxima lección y se usará en **Homework 7**). El compilador también marca algunas
funciones como eliminadas automáticamente — ejemplo dado: si la clase tiene un data member
`const`, los constructores/operadores de copia y movimiento quedan implícitamente eliminados.

### Static members

- **Variable static de clase:** existe **una única vez por clase**, no por objeto — el valor es
  el mismo en todas las instancias. Antes de C++17 debía definirse en el `.cpp`; desde C++17 se
  puede dar el valor directamente en el header.
- **Función static de clase:** no necesita un objeto de la clase para llamarse, pero sí puede
  acceder a miembros privados (necesita un objeto para eso). Sintaxis:
  `ClassName::MethodName(<params>)`.

```cpp
class Counted {
 public:
  Counted() { Counted::count++; }
  ~Counted() { Counted::count--; }
  static int count;   // declarado aquí, definido en el .cpp (pre-C++17)
};
int Counted::count = 0;   // definición única, en el .cpp
```

**Ejemplo real de función static — distancia entre puntos** (slide 40-41): dos formas de
exponer la misma operación, y por qué preferir la static en este caso:
```cpp
class Point {
 public:
  Point(int x, int y) : x_(x), y_(y) {}
  static float Dist(const Point& a, const Point& b) { /* ... */ }
  float Dist(const Point& other) { /* ... */ }   // versión no-static, sintaxis rara
 private:
  int x_ = 0; int y_ = 0;
};
Point::Dist(p1, p2);   // "calcula la distancia entre p1 y p2" — se lee bien
p1.Dist(p2);            // suena como si p1 "tuviera" la operación de distancia — menos claro
```
El profesor señala explícitamente que llamar a `p1.Dist(p2)` suena raro conceptualmente
(*"¿por qué p1 calcula la distancia?"*), mientras que `Point::Dist(p1, p2)` deja claro que es
una operación del **tipo** Point sobre dos puntos, no de un punto concreto.

### `using` para alias de tipos

Reemplaza al `typedef` heredado de C — sintaxis básica: `using NewType = OldType;`. Fuera de
una función declara un alias global; dentro de una función, el alias queda limitado a ese
scope.
```cpp
template <class T, int SIZE>
struct Image {
  using Ptr = std::unique_ptr<Image<T, SIZE>>;   // se puede usar dentro de clases
  std::array<T, SIZE> data;
};
template <int SIZE>
using Imagef = Image<float, SIZE>;    // combinado con template

int main() {
  using Image3f = Imagef<3>;           // alias local a la función
  auto image_ptr = Image3f::Ptr(new Image3f);
}
```
Sin impacto en runtime, solo mejora la legibilidad — recomendación explícita de empezar a
usarlo desde ahora para reducir verbosidad en tipos con templates.

### Scoped enums (`enum class`)

Los `enum` planos son herencia de C; los `enum class` son *scoped* — el valor queda dentro del
namespace del propio enum.
```cpp
enum class Channel { STDOUT, STDERR };
void Print(Channel print_style, const string& msg) {
  switch (print_style) {
    case Channel::STDOUT: cout << msg << endl; break;
    case Channel::STDERR: cerr << msg << endl; break;
    default: cerr << "Skipping\n";
  }
}
Print(Channel::STDOUT, "hello");
```
**Regla del profesor: usar siempre `enum class` en vez de `enum` plano** — evita que el
compilador confunda valores numéricos "sueltos" de distintos enums entre sí (el `switch` no
permite mezclar, a diferencia de un `enum` plano donde cualquier entero encaja).

Google style: `CamelCase` para el nombre del tipo enum, `kSomeConstant` o `ALL_CAPS` para los
valores. Por defecto los valores empiezan en 0; se pueden fijar explícitamente
(`OPTION_1 = 10`, incluso en hexadecimal `OPTION_2 = 0x2`).

### ✅ Tareas

- Ver *"C++ Classes"* (~10 min, [youtu.be/2BP8NhxjrO0](https://youtu.be/2BP8NhxjrO0), slide
  48) — el profesor recomienda este canal pese a que usa Visual Studio (algunas cosas de la
  IDE son "magia de Microsoft"), porque explica bien los conceptos en formato corto.
- Ver *"Using Google Test / GTest / GMock — Part 1: Introduction"*
  ([youtu.be/nbFXI9SDfbk](https://youtu.be/nbFXI9SDfbk), slide 49) — testing unitario, tema
  que se usará a partir de **Homework 7, 8, 9 y el proyecto final**. El profesor anuncia que
  dará un tutorial propio sobre esto si encuentra tiempo entre esta semana y la siguiente.

### Referencias (slides 50-51)

[cppreference — classes](https://en.cppreference.com/w/cpp/classes) ·
[data members](https://en.cppreference.com/w/cpp/language/data_members) ·
[member functions](https://en.cppreference.com/w/cpp/language/member_functions) ·
[static](https://en.cppreference.com/w/cpp/language/static) ·
[operators](https://en.cppreference.com/w/cpp/language/operators) ·
[constructors](https://en.cppreference.com/w/cpp/language/constructor) ·
[destructor](https://en.cppreference.com/w/cpp/language/destructor) ·
[copy constructor](https://en.cppreference.com/w/cpp/language/copy_constructor) ·
[move constructor](https://en.cppreference.com/w/cpp/language/move_constructor) ·
[copy assignment](https://en.cppreference.com/w/cpp/language/copy_assignment) ·
[move assignment](https://en.cppreference.com/w/cpp/language/move_assignment).

**Verificación:** ✅ 3/3 cifras verificadas por grep ("10 minutes" del vídeo recomendado y del
ejemplo motivador inicial; Homework 4 confirmado como destino explícito de la regla de
todo-o-nada; "six special functions"/"six guys" coincide con las 6 funciones de la slide 34) ·
cobertura: transcript completo (9.149 palabras) + 51/51 páginas de `lecture_6.pdf` ·
`large-v3-turbo` (CUDA, NUC9). 1 imagen embebida (`img/lecture6-p23-move-benchmark.png`, slide
23) — gráfico real de benchmark con barras de datos medidos (copy vs. move), no reproducible en
texto sin perder la comparación visual; se descartó el meme de Doge (slide 33, puramente
decorativo) y el resto del código/tablas, ya cubiertos como texto verificable.
