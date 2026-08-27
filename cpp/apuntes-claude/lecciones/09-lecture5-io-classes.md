# Lecture 5 — I/O Files, Intro to Classes
*(vídeo `05_Modern C++ I O Files, Intro to Classes (Lecture 5, I. Vizzo, 2020).mp4` ·
`lecture_5.pdf`, 54 páginas)*

[← Índice](../apuntes.md)

Última lección de "C++ core language" — a partir de la siguiente, el curso entra en Modern C++
y clases con más profundidad. El profesor avisa que a partir de aquí el ritmo sube y avisa de
los plazos: Homework 4 ya publicado, Homework 5 saldrá esta semana y **está ligado al proyecto
final** — recomienda no dejarlo para el último momento porque el proyecto final solo tiene 4
semanas.

### Utility Library — panorama rápido

Dos grupos (slide 1): **language support** (interactúa directamente con el lenguaje: type
support como `std::size_t`, gestión de memoria dinámica como `std::shared_ptr`, manejo de
errores, initializer lists) y **general-purpose** (capas de funcionalidad sobre el lenguaje:
fecha/hora, `optional`/`variant`/`any`, `tuple`, `swap`/`forward`/`move`, hash, formatting
library — esta última pendiente para C++20 en el momento del vídeo).

```cpp
#include <utility>
int a = 3, b = 5;
std::swap(a, b);   // sin escribir una función swap propia
```

**`std::variant<T1, T2, ...>`** (C++17) — un objeto que puede contener uno de varios tipos, no
ambos a la vez:
```cpp
std::variant<int, float> v1;
v1 = 12;                          // v1 contiene int
std::cout << std::get<int>(v1);   // acceso por tipo — error si se pide el tipo equivocado
std::variant<int, float> v2{3.14F};
std::cout << std::get<1>(v2);     // acceso por índice — 0 = int, 1 = float
```

**`std::any`** — puede contener literalmente cualquier tipo (similar a la ausencia de tipado
de Python), pero requiere `any_cast<T>` explícito para leer el valor:
```cpp
std::any a;
a = 1;     std::cout << std::any_cast<int>(a);
a = 3.14;  std::cout << std::any_cast<double>(a);
a = true;  std::cout << std::any_cast<bool>(a);
```

**`std::optional<T>`** — evita un `if`/`else` para "puede que no haya valor":
```cpp
std::optional<std::string> StringFactory(bool create) {
  if (create) { return "Modern C++ is Awesome"; }
  return {};   // vacío
}
StringFactory(true).value();          // "Modern C++ is Awesome"
StringFactory(false).value_or(":(");  // ":(" — valor por defecto si está vacío
```

**`std::tuple`** — ya visto como spoiler en Lecture 3, aquí con más detalle:
```cpp
using Student = std::tuple<double, char, std::string>;
Student student2{1.4, 'A', "Jose"};
std::cout << std::get<std::string>(student2);   // acceso por tipo
std::cout << std::get<2>(student2);              // acceso por índice
auto [gpa, grade, name] = make_tuple(4.4, 'B', "");   // structured binding, C++17
```
**Consejo de estilo del profesor:** con tipos verbosos (como este `tuple`), definir un alias
con `using` (`Student` aquí) mejora mucho la legibilidad.

**`std::chrono`** — benchmarking simple (no es la mejor herramienta para medir performance en
serio, pero sirve para casos básicos):
```cpp
#include <chrono>
auto start = std::chrono::steady_clock::now();
fibonacci(42);
auto end = std::chrono::steady_clock::now();
std::chrono::duration<double> sec = end - start;
std::cout << "elapsed time: " << sec.count() << "s\n";
```

**⚠️ Aviso sobre C++ moderno en la industria real** (relevante para después del curso): aunque
este curso usa C++17, es muy improbable encontrar compiladores tan modernos en muchas empresas
en 1-2 años — la migración de toolchain es lenta en productos ya desplegados. La mayoría de las
utilidades "buenas" llegaron con C++14/17; con C++11 (ya con 10 años a sus espaldas en 2020) no
se dispone de gran parte de esto.

### Error handling con excepciones — resumido, no profundizado

El profesor saltó la mayor parte de esta sección por tiempo, pero deja la regla explícita:

- `throw` lanza una excepción; `try`/`catch` la captura en cualquier punto del programa.
- Clase base: `std::exception` (`#include <stdexcept>`); el constructor recibe un mensaje de
  error como string, accesible vía `.what()`.
  ```cpp
  if (badEvent) {
    std::string msg = "specific error string";
    throw std::runtime_error(msg);      // Runtime Error
  }
  throw std::logic_error(msg);          // Logic Error — error de lógica del usuario
  ```
  ```cpp
  try {
    x = someUnsafeFunction(a, b, c);
  } catch (runtime_error& ex) {
    cerr << "Runtime error: " << ex.what() << endl;
  } catch (logic_error& ex) {
    cerr << "Logic error: " << ex.what() << endl;
  } catch (exception& ex) {
    cerr << "Some exception: " << ex.what() << endl;
  } catch (...) {   // captura todo lo demás
    cerr << "Error: unknown exception" << endl;
  }
  ```
- **Regla dura, motivada por corrección real de homeworks:** el profesor vio varias entregas
  de Homework 2 usando `try`/`catch` de forma incorrecta. *"Solo se usan excepciones para
  comportamiento excepcional"* — un parámetro de entrada inválido **no** es una excepción, es
  algo que puede pasar normalmente y debe manejarse con un `if`/mensaje de error, no con
  `try`/`catch`. Google Style directamente **no usa excepciones**. En este curso es muy
  improbable que se necesiten, salvo al escribir librerías robustas.

### Leer y escribir ficheros de texto

Misma sintaxis que `cin`/`cout`/`cerr`, con `<fstream>`:
```cpp
using Mode = std::ios_base::openmode;
std::ifstream f_in(file_name, mode);        // input file stream — lectura
std::ofstream f_out(file_name, mode);        // output file stream — escritura
std::fstream f_in_out(file_name, mode);      // ambos, poco usado
```

**Modos de apertura** (slide 16): `ios_base::app` (append), `ios_base::ate` (posiciona al
final al abrir), `ios_base::binary` (modo binario), `ios_base::in` (lectura), `ios_base::out`
(escritura), `ios_base::trunc` (sobreescribe el fichero existente).

**Contexto real dado por el profesor:** en Homework 3 (generar un "image browser" en HTML) se
escribe todo por `std::cout` y se redirige a fichero desde la shell — una solución explícitamente
señalada como "mala idea, propensa a errores", usada solo porque en ese momento del curso aún
no se había visto cómo escribir ficheros directamente. La forma correcta se ve aquí.

**Lectura estructurada (columnas fijas)** — usar solo si **todas** las líneas tienen el mismo
formato de columnas:
```cpp
std::ifstream in("test_cols.txt", ios_base::in);
int i; double a, b; std::string s;
while (in >> i >> a >> s >> b) {   // el bucle falla y termina si el formato no encaja
  std::cout << i << ", " << a << ", " << s << ", " << b << std::endl;
}
```
Advertencia explícita: igual que con `stringstream` (Lecture 2), si el formato no coincide
exactamente, la lectura falla.

**Lectura línea a línea** (para ficheros no estructurados) — usar `getline` + parsear a mano:
```cpp
std::ifstream input("test_bel.txt", ios_base::in);
std::string line, file_name;
while (getline(input, line)) {
  std::string::size_type loc = line.find("filename", 0);
  if (loc != std::string::npos) {
    file_name = line.substr(line.find("=", 0) + 1, std::string::npos);
  }
}
```

**Escritura de texto** — misma sintaxis que `cout`:
```cpp
std::ofstream outfile("out.txt");
if (!outfile.is_open()) { return EXIT_FAILURE; }
double a = 1.123123123;
outfile << "Just string" << std::endl;
outfile << std::setprecision(20) << a << std::endl;   // <iomanip>, para no perder precisión al escribir ASCII
```

### Ficheros binarios (serialización)

- **Por qué:** los ficheros ASCII pierden precisión en floats al convertir a texto, y ocupan
  más espacio. Ejemplo dado: un `double` representado como string puede necesitar 21
  caracteres (21 bytes) frente a los 8 bytes reales del `double` en memoria.
- Escribir/leer binario significa volcar directamente los bytes en memoria — **hay que
  documentar la estructura del fichero**, porque un binario es solo ceros y unos, sin ninguna
  autoexplicación.

```cpp
// Escribir
std::ofstream file(file_name, ios_base::out | ios_base::binary);
int rows = 2, cols = 3;
std::vector<float> vec(rows * cols);
file.write(reinterpret_cast<char*>(&rows), sizeof(rows));
file.write(reinterpret_cast<char*>(&cols), sizeof(cols));
file.write(reinterpret_cast<char*>(&vec.front()), vec.size() * sizeof(float));

// Leer (el orden y tipos DEBEN coincidir exactamente con cómo se escribió)
std::ifstream in(file_name, ios_base::in | ios_base::binary);
int r = 0, c = 0;
in.read(reinterpret_cast<char*>(&r), sizeof(r));
in.read(reinterpret_cast<char*>(&c), sizeof(c));
std::vector<float> data(r * c, 0);
in.read(reinterpret_cast<char*>(&data.front()), data.size() * sizeof(data.front()));
```

**Demostrado en vivo:** para 2 enteros (4 bytes cada uno) + un vector de 6 floats (4 bytes cada
uno), el fichero binario resultante pesa exactamente **32 bytes** (`4+4+6×4 = 32`) — ni un byte
más, porque el binario guarda exactamente los datos en memoria, sin overhead de representación
textual.

| | Pros | Cons |
|---|---|---|
| Binario | Más rápido (lectura y escritura) · tamaño drásticamente menor · sin pérdida de precisión en floats · muchas librerías de serialización disponibles (ej. Boost.Serialization) | Sintaxis fea · no legible por humanos · hay que conocer la estructura exacta de antemano para leer correctamente |

**Relevancia directa para el curso, con consecuencia práctica:** *"necesitas usar esto para tu
homework"* — **Homework 5** consiste en calcular descriptores SIFT y guardarlos en formato
binario, que luego se usa en el **proyecto final**.

### Filesystem library (C++17)

Operaciones sobre paths, ficheros y directorios, inspirada en `boost::filesystem`:
```cpp
#include <filesystem>
namespace fs = std::filesystem;

// Iterar un directorio
fs::create_directories("sandbox/a/b");
std::ofstream("sandbox/file1.txt");
for (auto& p : fs::directory_iterator("sandbox")) {
  std::cout << p.path() << '\n';
}

// Nombre de fichero, extensión, stem
fs::path("/foo/bar.txt").filename();   // "bar.txt"
fs::path("/foo/bar.txt").extension();  // ".txt"
fs::path("/foo/bar.txt").stem();       // "bar"

// Comprobar existencia
if (fs::exists(p)) { /* ... */ }
```

**Pregunta del chat: "¿esto no era `experimental::filesystem`?"** Respuesta explícita del
profesor: sí y no. Si sigue apareciendo como `experimental` en el compilador instalado, es
señal de un problema de instalación del toolchain (más probablemente en Ubuntu 18.04, que trae
compiladores más antiguos) — no del código. El profesor lo aprovecha como diagnóstico útil: si
`filesystem` no compila directamente, algo está mal configurado en el setup de Tutorial 0, y
ofrece ayuda por Discord.

### Types are indeed important — el Mars Climate Orbiter (1999)

![Fotografía del Mars Climate Orbiter, la sonda de la NASA perdida en 1999](img/lecture5-p35-mars-orbiter.png)

Caso histórico real (usado también por Bjarne Stroustrup como ejemplo, según el profesor): en
1999 la NASA perdió la sonda **Mars Climate Orbiter** cuando se acercaba a la órbita de Marte.
Causa raíz: **dos interfaces de software intercambiaban un `double` sin especificar unidades**
— una esperaba el sistema métrico, la otra el sistema imperial. El valor se desvió en un factor
verificado de **exactamente 4.65**. Consecuencia real, no solo técnica: además de perder la
sonda, varios doctorados y promociones se vieron afectados por el fallo.

**La lección explícita:** un `double` es solo 8 bytes sin ningún significado — puede
representar cualquier unidad. Ejemplo dado con un LED:
```cpp
// Mal — la unidad es ambigua
void blink_led_bad(int time_to_blink) { /* ... */ }
// ¿milisegundos? ¿segundos? — el error solo se detecta en runtime, si se detecta

// Bien — la unidad es explícita, el tipo lo garantiza
void blink_led_good(miliseconds time_to_blink) { /* ... */ }
```
```cpp
blink_led_good(100);     // ERROR de compilación: ¿qué unidad?
blink_led_good(100ms);   // OK
blink_led_good(5s);      // ERROR de compilación: unidad incorrecta (segundos, no ms)
```
**Pregunta central del profesor como criterio de diseño:** *"¿cuándo detectarás el error — en
compile time o en runtime?"* Todo el sistema de tipos de C++ busca mover los errores a compile
time — antes de "enviar el robot a Marte", en palabras del profesor.

**Versión con más flexibilidad**, usando `std::chrono::duration` genérico:
```cpp
template <class rep, class period>
void blink_led(duration<rep, period> blink_time) {
  auto x_ms = duration_cast<miliseconds>(blink_time);
}
blink_led(2s);     // funciona
blink_led(150ms);  // funciona
blink_led(150);    // ERROR: ¿qué unidad?
```

**Ejemplo real del propio campo — ROS1 vs. ROS2** (slides 39-40): ROS1 usa
`ros::Rate loop_rate(10);` — el `10` es solo un entero, sin indicar si son Hz o ms; solo quien
ya conoce ROS1 sabe que es Hz. ROS2 corrige esto con tipos explícitos:
`timer_ = create_wall_timer(100ms, timer_callback);` — misma funcionalidad, pero
**garantizado en compile time** que el timer corre cada 100ms (10 Hz), con mejor legibilidad y
sin ambigüedad.

### Clases y tipos — introducción de alto nivel (el resto se ve en próximas lecciones)

Advertencia explícita: este curso **no es un curso de programación orientada a objetos**
completo (eso requeriría un semestre entero); se toman las técnicas necesarias del paradigma,
pero no se explican todos sus conceptos en profundidad — ayuda tener experiencia previa con
Java o Python.

- **Clase = tipo definido por el usuario.** El profesor usa "class" y "type" indistintamente
  a propósito: prefiere pensar en C++ como "el lenguaje para crear tipos" en vez de solo
  "el lenguaje de las clases", porque asociar clases únicamente a OOP es limitante — se pueden
  crear tipos sin que el objetivo sea el paradigma orientado a objetos.
- Cita de Stroustrup (slide 41): *"C++ classes are tools for creating new types that can be
  used as conveniently as the built-in types [...] allow the programmer to express
  relationships among classes."*
- Cita de Stroustrup (slide 42): *"A type is a concrete representation of a concept [...] A
  program that provides types that closely match the concepts of the application tends to be
  easier to understand, easier to reason about, and easier to modify."*
- **Reglas básicas de clase** (se detallan en la próxima lección, aquí solo se enumeran):
  - Una clase consiste en **data members** y **member functions**.
  - Las member functions pueden definir el significado de creación (constructor), copia,
    movimiento y destrucción.
  - Acceso con `.` para objetos, `->` para punteros.
  - Se pueden sobrecargar operadores (`+`, `!`, `[]`, etc.) para una clase — ejemplo dado:
    fusionar dos point clouds con `point_cloud3 = point_cloud1 + point_cloud2` en vez de una
    función `MergePointClouds(pc1, pc2)` — más expresivo del intent del programa.
  - Una clase es un namespace que contiene sus miembros.
  - `public` = interfaz visible al exterior; `private` = detalles de implementación ocultos.
  - `struct` es una clase donde los miembros son `public` por defecto (la única diferencia real
    con `class`).

**Ejemplo de definición de clase** (sintaxis completa se ve en la próxima lección):
```cpp
class Image {   // debería estar en Image.hpp
 public:
  Image(const std::string& file_name);
  void Draw();

 private:
  int rows_ = 0;   // nuevo en C++11: inicializar directamente en la declaración
  int cols_ = 0;
};
// La implementación (definición) va en Image.cpp
```

**Ejemplos reales de clases del dominio** (de nuevo Open3D, slide 46): entidades 2D
(`Image`, `RGBDImage` heredan de `Geometry2D`); entidades 3D (`OrientedBoundingBox`,
`AxisAlignedBoundingBox`, `LineSet`, `MeshBase`, `Octree`, `PointCloud`, `VoxelGrid`, todas
heredan de `Geometry3D`); superficies 3D (`TetraMesh`, `TriangleMesh` heredan de `MeshBase`).

**El ejercicio central de la lección — modelar una entidad del mundo real como abstracción:**
partiendo de una imagen real de 512×512 px, se define `class Image` con `rows`, `cols`,
`num_channels`, y un `vector<byte>` con los datos crudos (un byte por canal por píxel). El
objetivo es poder escribir código que exprese la intención en inglés casi llano:
```cpp
Image linux_pic("linux.png");
linux_pic.DrawToScreen();
linux_pic.ToGrayScale();
```

**Realización concreta, otra vez de Open3D** (`Open3D::Geometry::Image`):
```cpp
class Image : public Geometry2D {
 public:
  /// Width of the image.
  int width_ = 0;
  /// Height of the image.
  int height_ = 0;
  /// Number of channels in the image.
  int num_of_channels_ = 0;
  /// Image storage buffer.
  std::vector<uint8_t> data_;

  void Clear() const override;
  bool IsEmpty() const override;
  Image FlipHorizontal() const;
  Image FlipVertical() const;
  Image Filter(Image::FilterType type) const;

 protected:
  void AllocateDataBuffer() {
    data_.resize(width_ * height_ * num_of_channels_);
  }
};
```

**"¿Se alcanzó el objetivo?"** — demostración final de que el código resultante lee casi como
inglés natural:
```cpp
#include <Open3D/Geometry/Image.h>
using namespace Open3D::Geometry;

int main() {
  Image linux_pic(".data/linux.png");
  auto flipped_linux = linux_pic.FlipHorizontal();
  auto sobel_filter = Image::FilterType::Sobel3Dx;
  auto filtered_linux = linux_pic.Filter(sobel_filter);
  if (filtered_linux.IsEmpty()) {
    std::cerr << "Couldn't Filter Image!\n";
  }
}
```

### ✅ Tareas

- **Obligatorio, sin excusas** (así lo dice literalmente el profesor): ver *"5 Minutes with
  Cyrill — Bag of Visual Words"* ([youtu.be/a4cFONdc6nc](https://youtu.be/a4cFONdc6nc), slide
  52) antes del homework — este es el hilo directo hacia el vídeo de Bag of Visual Words de
  Cyrill Stachniss (Lecture 10) y el proyecto final del curso.
- Recomendado, si no se conocen los descriptores SIFT: *"Visual Features: Descriptors (SIFT,
  BRIEF, and ORB)"*, de Cyrill Stachniss
  ([youtu.be/CMolhcwtGAU](https://youtu.be/CMolhcwtGAU), slide 53) — necesario para Homework 5.
- Homework 5 saldrá pronto: cálculo de descriptores SIFT + guardado en formato binario,
  requiere haber visto también el Tutorial 3 (OpenCV).
- Recordatorio de deuda pendiente: seguir sin entregar Homework 3 y 4 es motivo explícito de
  aviso del profesor para ponerse al día antes de que la dificultad siga subiendo.

### Referencias (slide 54)

[cppreference — utility](https://en.cppreference.com/w/cpp/utility) ·
[cppreference — error handling](https://en.cppreference.com/w/cpp/error) ·
[cppreference — io](https://en.cppreference.com/w/cpp/io) ·
[cppreference — filesystem](https://en.cppreference.com/w/cpp/filesystem) ·
[cppreference — classes](https://en.cppreference.com/w/cpp/classes).

**Verificación:** ✅ 2/2 cifras verificadas por grep (desviación de 4.65 del Mars Climate
Orbiter; "five minutes"/"no excuses" del vídeo obligatorio de Bag of Visual Words) · cobertura:
transcript completo (10.852 palabras) + 54/54 páginas de `lecture_5.pdf` · `large-v3-turbo`
(CUDA, NUC9). 1 imagen embebida (`img/lecture5-p35-mars-orbiter.png`, slide 35) — fotografía
histórica real de la sonda, insustituible por texto; todo el resto (código, tablas de modos de
apertura de fichero, diagramas de clase Image "real world entity → abstraction") se representa
igual de bien en texto/código, incluidas las dos slides "Real Word Entity / Abstraction"
(idénticas entre sí, sin datos nuevos que el bloque de código no reproduzca ya).
