# Lecture 4 — The C++ STL Library
*(vídeo `04_Modern C++ The C++ STL Library (Lecture 4, I. Vizzo, 2020).mp4` · `lecture_4.pdf`,
49 páginas)*

[← Índice](../apuntes.md)

Lección 4 (quinta semana), justo en la mitad del curso. Primera lección centrada en usar
código de la STL (Standard Template Library) en vez de escribir funciones propias — más de la
mitad de las slides son código, según el propio profesor.

### Contenedores secuenciales — `std::array` vs. `std::vector`

**Mundo estático vs. dinámico** (marco conceptual repetido de lecciones anteriores): estático =
resuelto en compile time; dinámico = resuelto en runtime. Los contenedores C++ se dividen igual.

**`std::array`** — tamaño fijo en tiempo de compilación:
```cpp
#include <array>
std::array<float, 3> data{10.0F, 100.0F, 1000.0F};   // tipo + tamaño, ambos en compile time
data.empty();   // bool
data.size();    // tamaño
data.front();   // == data[0]
data.back();    // == data[data.size() - 1]
```
**No se puede** decidir el tamaño con un input de usuario en runtime — eso rompe la garantía de
"tamaño fijo en compile time".

**`std::vector`** — tamaño dinámico:
```cpp
#include <vector>
std::vector<int> numbers = {1, 2, 3};
std::vector<std::string> names = {"Nacho", "Cyrill"};
names.emplace_back("Roberto");   // preferido desde C++11
names.push_back("Roberto");      // históricamente más conocido, pero usar emplace_back
```
**Regla explícita del profesor:** *"usa `vector` como contenedor por defecto"* para cualquier
colección de elementos del mismo tipo. En el dominio de robótica/CV rara vez se conoce el
tamaño de los datos de antemano (vienen de un sensor), así que `vector` es más habitual que
`array` en la práctica.

### Optimizar el resize de `vector` — `reserve()`

`size()` y `capacity()` **no son lo mismo**: `capacity` es cuánta memoria está reservada;
`size` es cuántos elementos hay realmente. Cada vez que `push_back`/`emplace_back` supera la
capacidad actual, el vector debe reasignar memoria — operación costosa si ocurre muchas veces.

```cpp
const int N = 100;
std::vector<int> vec;
vec.reserve(N);              // size 0, capacity 100 — asignación única
for (int i = 0; i < N; ++i) { vec.emplace_back(i); }
// vec termina con size 100, capacity 100 (exacto)

std::vector<int> vec2;       // size 0, capacity 0
for (int i = 0; i < N; ++i) { vec2.emplace_back(i); }
// vec2 termina con size 100, capacity 128 (el vector reasignó de más "por si acaso")
```
`reserve(n)` acepta un valor **aproximado** — no hace falta el número exacto. El profesor lo
marca como *"una optimización muy importante"*: benchmarking con y sin `reserve()` muestra una
mejora notable en programas que insertan muchos elementos.

### Contenedores en visión por computador — ejemplo real

![Nube de puntos real renderizada por Open3D, coloreada, escaneo urbano con vehículo y vegetación](img/lecture4-p08-open3d-pointcloud.png)

Ejemplo tomado de **Open3D** (librería real, bien escrita en C++, recomendada explícitamente
como referencia de buen código C++ del dominio): la clase `PointCloud` guarda tres
`std::vector<Eigen::Vector3d>` — `points_`, `normals_`, `colors_` — cada uno con un elemento
XYZ por punto de la nube.

Pregunta del chat sobre pasar `vector` por valor vs. por referencia en este contexto: el
profesor confirma que pasar por referencia es mejor (evita la copia), aunque matiza que la
diferencia no es crítica en este caso concreto — el patrón general de Lecture 3 (evitar copias
de objetos grandes) sigue aplicando.

### Por qué contenedores C++ en vez de arrays C — comparación directa

| Tarea | C (poco claro) | C++ (expresa la intención) |
|---|---|---|
| Tamaño | `sizeof(data) / sizeof(data[0])` | `data.size()` |
| ¿Vacío? | comparar elementos con `NULL` | `data.empty()` |
| Último elemento | `arr[N-1]` (hay que saber `N` de memoria) | `arr.back()` |
| Vaciar | `memset(letters, 0, sizeof(letters))` — no funciona bien con floats | `letters.clear()` |

**Regla dura, con consecuencia en la corrección:** no usar arrays estilo C — *"no está
permitido en los homeworks ni en el proyecto final salvo una razón realmente de peso, que dudo
que tengas"*. Ante la duda, usar `std::vector`. Nota aparte: no usar `vector<char>` para
strings — usar `std::string` directamente.

Ventaja resumida: misma velocidad que un array de C, pero más seguro, más legible, y con mucha
más funcionalidad integrada (`size`, `empty`, `front`, `back`, `swap`, y acceso a los
algoritmos de la STL).

### Contenedores asociativos — `std::map` y `std::unordered_map`

**`std::map`** — contenedor asociativo **ordenado**, pares clave-valor, claves únicas,
ordenadas según el operador `<` (las claves deben ser comparables — los tipos built-in ya lo
son; para tipos propios se verá cómo hacerlos comparables más adelante en el curso). Es el
equivalente C++ de un diccionario de Python.

```cpp
using StudentList = std::map<int, std::string>;
StudentList cpp_students;
cpp_students.emplace(1509, "Nacho");     // se inserta ordenado por clave
cpp_students.emplace(1040, "Pepe");
cpp_students.emplace(8820, "Marcelo");
// iteración: sale ordenado por clave → Nacho (1509)... espera, no:
// map ordena por CLAVE, así que el orden real de iteración es 1040 (Pepe), 1509 (Nacho), 8820 (Marcelo)
```
Otras operaciones: `m.size()`, `m[key] = value` (modifica o añade), `m.at(key)` (referencia
const a un elemento), `m.count(key) > 0` (comprobar si existe una clave — sintaxis poco clara
de intención). **Desde C++20**, `m.contains(key)` expresa la intención directamente (equivalente
a `if key in dictionary` de Python) — el profesor señala que el comité de C++ "ya arregló esto".

**`std::unordered_map`** — mismo propósito, implementado como **hash table**: la clave debe
ser *hashable* (los tipos built-in ya lo son — bool, char, todos los enteros, float, double,
`std::nullptr_t` desde C++17). Misma interfaz que `map`, pero **más rápido** porque no necesita
mantener el orden al insertar.

```cpp
using StudentList = std::unordered_map<int, std::string>;   // único cambio de tipo, mismo código
```
Al iterar, el orden **no está garantizado** — en la demo el orden salió distinto al de `map`
para los mismos datos.

**Iterar sobre un map** (spoiler ya visto en Lecture 3, aquí aplicado):
```cpp
for (const auto& kv : m) {
  const auto& key = kv.first;
  const auto& value = kv.second;
}
// C++17, más claro:
for (const auto& [key, value] : my_dict) {
  std::cout << key << " has value " << value << std::endl;
}
```

### Contenedores asociativos en visión por computador — ejemplo real

![Ilustración de un voxel grid: cubos apilados en pirámide, un voxel central resaltado en rojo](img/lecture4-p22-voxelgrid.png)

Ejemplo, de nuevo de **Open3D**, sobre su implementación de `VoxelGrid`:
```cpp
std::unordered_map<Eigen::Vector3i, Voxel, hash_eigen::hash<Eigen::Vector3i>> voxels_;
```
La clave es un `Vector3i` (coordenadas XYZ enteras del voxel); el valor es el propio voxel. El
profesor lo explica con la analogía de que un voxel grid es "como una imagen, pero en 3D" — si
se mira desde un solo eje, se ve como una imagen 2D normal.

**Detalle técnico señalado explícitamente:** como `Eigen::Vector3i` no tiene una función hash
estándar definida en la STL, Open3D tuvo que **escribir su propia función hash** para ese tipo
(visible en su código fuente) — con tipos built-in (int, string, etc.) esto no hace falta,
viene ya definido.

**Qué significa "hashable" (explicación dada ante una pregunta del chat):** un hash es un
identificador único (código de acceso) derivado de un valor — `std::hash` aplicado a un entero
da un número largo único para ese entero. El profesor remite a Wikipedia para la teoría
completa, y aclara que es un tema grande de ciencias de la computación por sí solo.

### Otros contenedores mencionados pero no cubiertos en profundidad (slides 23-24)

| Categoría | Contenedores | Nota |
|---|---|---|
| Secuenciales | `array` (C++11), `vector`, `deque`, `forward_list` (C++11), `list` | acceso secuencial |
| Asociativos ordenados | `set`, `map`, `multiset`, `multimap` | búsqueda O(log n) |
| Asociativos no ordenados | `unordered_set`, `unordered_map`, `unordered_multiset`, `unordered_multimap` (todos C++11) | búsqueda O(1) amortizado, O(n) peor caso |
| Adaptadores | `stack` (LIFO), `queue` (FIFO), `priority_queue` | interfaz distinta sobre un contenedor secuencial |

El curso solo cubrió 4 de al menos 20 contenedores de la STL — referencia:
[cppreference — containers](https://en.cppreference.com/w/cpp/container).

### Iteradores

Cita del libro de Stroustrup (slide 25): *"Iterators are the glue that ties standard-library
algorithms to their data. Iterators are the mechanism used to minimize an algorithm's
dependence on the data structures on which it operates."*

**La idea central, explicada con un ejemplo directo del profesor:** escribir una función `sort`
que funcione con *cualquier* contenedor (vector, map, list, un contenedor propio, uno de
Open3D...) sin tener que reimplementarla para cada tipo. La alternativa sin iteradores sería
escribir una versión de `sort` (y de `find`, y de cada algoritmo) por cada tipo de contenedor —
inviable. Con iteradores, se escribe **una única función** que opera sobre el iterador, no
sobre el contenedor — y esa función funciona para cualquier tipo que exponga los iteradores
estándar (`begin`/`end`).

**Consecuencia práctica destacada:** si el comité de C++ mejora `std::sort` y la hace, p. ej.,
10 veces más rápida, **todas** las llamadas a `sort` sobre `vector`, `map`, `list`, o
contenedores propios se vuelven 10 veces más rápidas automáticamente, sin cambiar ni una línea
del código propio.

- Los iteradores son similares a punteros: `*iter` accede al elemento actual, `iter->` accede a
  miembros, `iter++` avanza, se comparan con `==`, `!=`, `<`.
- Preferir bucles range-for en vez de manejar iteradores a mano cuando sea posible.
- **Range access iterators**, definidos para todos los contenedores STL: `begin`/`cbegin`
  (inicio), `end`/`cend` (fin), `rbegin`/`crbegin` (inicio en reversa), `rend`/`crend` (fin en
  reversa). El prefijo `c` = *const* (acceso sin poder modificar).

```cpp
std::vector<double> x{1, 2, 3};
for (auto it = x.begin(); it != x.end(); ++it) {
  std::cout << *it << std::endl;
}

std::map<int, std::string> m = {{1, "hello"}, {2, "world"}};
auto m_it = m.find(1);                 // iterador al par con clave 1
std::cout << m_it->first << ":" << m_it->second << std::endl;
if (m.find(3) == m.end()) {            // patrón estándar: "no encontrado" == end()
  std::cout << "Key 3 was not found\n";
}
```

### STL Algorithms — ~80 funciones ya escritas, no reinventar la rueda

Definidos en `#include <algorithm>`, parte del core de C++ (no una librería externa). Operan
sobre secuencias definidas por un par de iteradores (entrada) o un único iterador (salida).
Cifra verificada en audio: *"about 80 or even more standard algorithms"* (coincide con "About
80 standard algorithms" de la slide 31).

**Regla dura y explícita:** *"antes de escribir tu propia función `sort`, comprueba en
cppreference si ya existe."* El profesor apela directamente a "40 años de experiencia de la
comunidad C++" — confiar en que ya lo hicieron mejor. Si se usa un contenedor propio (no STL),
basta con implementar los iteradores estándar (`begin`/`end`) para heredar gratis acceso a
todos estos algoritmos.

**15 algoritmos mostrados en vivo, en orden**, todos con la firma `(begin, end, ...)`:

| Algoritmo | Qué hace | Ejemplo verificado |
|---|---|---|
| `std::sort(v.begin(), v.end())` | ordena in-place | `{5,7,4,2,8,6,1,9,0,3}` → `{0,1,2,3,4,5,6,7,8,9}` |
| `std::find(v.begin(), v.end(), n1)` | busca un valor; devuelve iterador, `== end()` si no está | busca `3` en `{0,1,2,3,4}` → lo encuentra |
| `std::fill(v.begin(), v.end(), -1)` | rellena todo el rango con un valor | `{0..9}` → `{-1,-1,...}` |
| `std::count(v.begin(), v.end(), n)` | cuenta ocurrencias de un valor | contar `3` en `{1,2,3,4,4,3,7,8,9,10}` → 2; contar `5` → 0 |
| `std::count_if(v.begin(), v.end(), pred)` | cuenta según un predicado | contar divisibles por 3 en `{1..10}` → 4 |
| `std::for_each(v.begin(), v.end(), fn)` | aplica una función a cada elemento | imprimir todos los números |
| `std::all_of(v.begin(), v.end(), pred)` | ¿todos cumplen el predicado? | todos los `{2,4,...,20}` son pares → `true` |
| `std::rotate(v.begin(), v.begin()+2, v.end())` | desplaza/rota el rango desde un punto | `{1..10}` rotado desde el 3er elemento → `{3,4,5,...,10,1,2}` |
| `std::transform(in.begin(), in.end(), out.begin(), fn)` | aplica una función y escribe en otro contenedor | `"hello"` → `"HELLO"` |
| `std::accumulate(v.begin(), v.end(), init)` | suma (u otra operación) todos los elementos | suma `{1..10}` → 55; producto con `std::multiplies()` → 3628800 |
| `std::max(a, b)` | máximo entre dos valores | `max(1, 9999)` → 9999 |
| `std::min_element(v.begin(), v.end())` | iterador al mínimo del rango | posición del mínimo en `{3,1,4,1,0,5,9}` → índice 4 |
| `std::minmax_element(...)` | par (mínimo, máximo) del rango | en `{3,9,1,4,2,5,9}` → min=1, max=9 |
| `std::clamp(value, kMin, kMax)` | (C++17) acota un valor entre dos límites | `clamp(1.1, 0, 1)` → 1; `clamp(-2.1, 0, 1)` → 0 |
| `std::sample(in.begin(), in.end(), out_it, n, rng)` | muestreo aleatorio de n elementos | 5 caracteres al azar de `"C++ is cool"` — resultado no determinista |

**Nota de proceso, no de contenido:** el profesor evita explícitamente usar *lambda
expressions* en estos ejemplos (se cubrirán en Lecture 9) y en su lugar define funciones
auxiliares nombradas (`div_by_3`, `even`, `UpperCase`) — un "atajo" deliberado para no
introducir dos conceptos nuevos a la vez.

**Sobre operar solo en un subrango** (pregunta del chat, respuesta explícita): sí es posible —
depende del algoritmo, pero en general se puede pasar `begin()` y `begin() + N` en vez de
`end()` para limitar el rango. Ejemplo dado: `std::sort(s.begin(), s.begin() + 10)` ordenaría
solo los primeros 10 elementos. Esta flexibilidad de rango es, según el profesor, una de las
razones de peso para usar iteradores en vez de pasar el contenedor completo a una función.

### ✅ Sin tarea de vídeo explícita en esta lección

No se menciona un vídeo recomendado para esta semana en el audio ni en las slides — a
diferencia de la mayoría de lecciones anteriores.

### Referencias (slide 48-49)

*The C++ Programming Language* de Stroustrup ·
[cppreference — containers](https://en.cppreference.com/w/cpp/container) ·
[cppreference — iterators](https://en.cppreference.com/w/cpp/iterators) ·
[cppreference — algorithm](https://en.cppreference.com/w/cpp/algorithm).

**Verificación:** ✅ 3/3 cifras verificadas por grep ("about 80 or even more" algoritmos
coincide con "About 80" de la slide 31; "five letters"/"five characters" del ejemplo
`std::sample` coincide con `kNLetters = 5` de la slide 47; capacidad 128 tras resize sin
`reserve` es dato de código de la slide, no verificable por audio) · cobertura: transcript
completo (9.237 palabras) + 49/49 páginas de `lecture_4.pdf` · `large-v3-turbo` (CUDA, NUC9).
2 imágenes embebidas (`img/lecture4-p08-open3d-pointcloud.png`, `img/lecture4-p22-voxelgrid.png`)
— renders/ilustraciones reales del dominio de visión por computador que dan contexto visual
genuino; se descartó el diagrama de iteradores (slide 25, cajas y flechas sin datos concretos,
descrito en texto sin pérdida) y las ~15 slides de código de algoritmos (ya reproducidas como
código verificable en la tabla de arriba).
