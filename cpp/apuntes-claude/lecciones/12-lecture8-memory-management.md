# Lecture 8 — Memory Management
*(vídeo `08_Modern C++ Memory Management (Lecture 8, I. Vizzo, 2020).mp4` · `lecture_8.pdf`,
64 páginas)*

[← Índice](../apuntes.md)

La lección más larga del curso — el propio profesor cierra agradeciendo "1 hora y 40 minutos"
de sesión (verificado en audio). Continúa directamente de donde quedó el vídeo de Igor sobre
raw pointers (tarea obligatoria de la lección anterior) — empieza a media explicación de
punteros a punteros, sin repetir desde cero.

### Punteros — repaso rápido antes de entrar en memoria real

- Un puntero es una variable que almacena una **dirección de memoria**. En sistemas de 64 bits,
  un puntero siempre ocupa **8 bytes** (antes, en sistemas de 32 bits, ocupaba 4) —
  independientemente de cuán grande sea el objeto al que apunta.
- `<TYPE>*` define un puntero a `<TYPE>`; un puntero solo puede apuntar a variables de su
  propio tipo. Los punteros no inicializados apuntan a una dirección aleatoria — **siempre
  inicializar** con una dirección real o con `nullptr`.
- **Punteros que no poseen memoria (*non-owning*):** un puntero crudo no libera la memoria a la
  que apunta al salir de su scope. **Regla explícita: los raw pointers nunca deben poseer
  memoria** — eso es trabajo de los smart pointers (ver más abajo).
- Operador `&` devuelve la dirección de una variable; `sizeof(pointer)` = 8 bytes en sistemas
  de 64 bits.
- Operador `*` (dereferencing) devuelve el valor al que apunta el puntero.
  - **Dereferenciar `nullptr` → Segmentation Fault.**
  - **Dereferenciar un puntero no inicializado → comportamiento indefinido.**
  - Guardas de seguridad: `if (some_ptr) { ... }` / `if (!some_ptr) { ... }`.

**Demo en vivo con un debugger (Eclipse, sin proceder a un tutorial formal por falta de
tiempo):** inspeccionar el valor de una variable, su dirección, y el contenido crudo de la
memoria — el profesor lo recomienda como técnica de aprendizaje: crear ejemplos pequeños y
recorrerlos paso a paso con un debugger para desarrollar intuición sobre direcciones.

### Arrays en memoria

Los elementos de un array son **contiguos en memoria**; el nombre de un array es en realidad
un alias a un puntero a su primer elemento:
```cpp
double ar[3];
double* ar_ptr = ar;         // equivalente a...
double* ar_ptr = &ar[0];     // ...esto
```
**⚠️ Overflow silencioso** (demostrado con un ejemplo real de "Coding Horror"): iterar un array
de 3 elementos hasta el índice 5 no da error de compilación ni de runtime — simplemente lee
memoria fuera de los límites del array, con valores basura pero direcciones de memoria
válidas y consecutivas. El compilador no protege de esto.

### Usar punteros con clases

```cpp
MyClass obj;
MyClass* obj_ptr = &obj;
obj_ptr->MyFunc();     // equivalente a (*obj_ptr).MyFunc()
```
El operador `->` es azúcar sintáctico sobre dereferenciar y luego acceder con `.`.

### Punteros y polimorfismo

Los punteros se comportan como referencias, pero con propiedades extra: se pueden reasignar,
pueden apuntar "a nada" (`nullptr` — una referencia no puede), y se pueden guardar en
vectores/arrays. Esto los hace la herramienta natural para polimorfismo (Lecture 7):
```cpp
Derived derived;
Base* ptr = &derived;   // un puntero a la base puede apuntar a cualquier derivada
```
**Aplicación directa al patrón Strategy (Lecture 7), con consecuencia práctica para Homework
8:** guardar un puntero a la interfaz `Strategy`, inicializado a `nullptr`, y comprobar que no
es nulo antes de llamar a sus métodos.

```cpp
struct AbstractShape {
  virtual void Print() const = 0;
};
struct Square : public AbstractShape {
  void Print() const override { cout << "Square\n"; }
};
struct Triangle : public AbstractShape {
  void Print() const override { cout << "Triangle\n"; }
};
std::vector<AbstractShape*> shapes;
shapes.push_back(&square);
shapes.push_back(&triangle);
for (const auto& shape : shapes) { shape->Print(); }   // polimorfismo real, resuelto en runtime
```

### El puntero `this`

Toda clase/struct tiene un puntero implícito a sí misma, llamado `this` — palabra reservada
del lenguaje. Permite: devolver una referencia a sí mismo (`return *this;`), crear copias de sí
mismo dentro de una función, y mostrar explícitamente que un miembro pertenece al objeto actual
(`this->x()`) — útil, por ejemplo, cuando un parámetro de una función sombrea (*shadows*) el
nombre de un data member (`x = x;` no compilaría igual que `this->x_ = x;`).

### `const` con punteros — el trabalenguas

Tres combinaciones distintas, y hay que leerlas de derecha a izquierda:

```cpp
const MyType* const_var_ptr = &var;         // NO se puede cambiar el VALOR; SÍ se puede reasignar el puntero
MyType* const var_const_ptr = &var;          // SÍ se puede cambiar el valor; NO se puede reasignar el puntero
const MyType* const const_var_const_ptr = &var;   // ninguna de las dos cosas — solo lectura
```
El profesor lo describe literalmente como *"un trabalenguas"* — recomienda dedicar 5 minutos en
casa a las cuatro combinaciones hasta que tengan sentido, sin frustrarse.

### Stack vs. Heap — el concepto central de toda la lección

El profesor es explícito: *"para mí es más importante que entiendas esta idea que cómo escribir
un puntero a un puntero a un puntero const"* — esta distinción es la base real de la gestión de
memoria en C++.

| | Stack | Heap |
|---|---|---|
| Tipo de memoria | **estática** — resuelta en compile time | **dinámica** — resuelta en runtime |
| Duración | corto plazo (scope de función/clase) | largo plazo (toda la vida del programa) |
| Tamaño | **pequeño y limitado** — típicamente **8 MB en Linux** (verificado: `ulimit -a` → "stack size... 8000 kilobytes") | tan grande como la RAM disponible |
| Velocidad de asignación | rápida — estructura LIFO (push/pop) | más lenta — requiere que el SO busque espacio libre |
| Gestión | automática | **manual** — el programador es responsable |

**Consecuencia directa:** si hay que guardar algo más grande que el límite del stack (una
imagen, una point cloud), **no cabe en el stack** — hay que usar el heap.

**Ejemplo del stack, paso a paso** (slide 20): al entrar en un scope se crea un *stack frame*;
declarar `int ar[size]` empuja 2 elementos; asignar valores los modifica in-place; al salir del
scope, todo lo empujado en ese frame se saca automáticamente (2×`pop()`).

**Heap** (slide 21-23): memoria dinámica, disponible durante todo el runtime; el kernel de
Linux **no la libera automáticamente** al salir de un scope, a diferencia del stack. Se
gestiona con `new`/`delete` (equivalentes a `malloc`/`free` de C). **`new` es una llamada al
sistema operativo** — el SO tiene que buscar espacio libre en RAM, así que es una operación
cara comparada con el stack. **Regla de oro explícita: si un programa hace `new` con
frecuencia, será lento** — no por cómputo, sino porque el SO está ocupado buscando memoria.

```cpp
int* int_ptr = new int;                 // asigna 1 int en el heap, devuelve su dirección
float* float_ptr = new float[number];   // asigna un array en el heap
delete int_ptr;                          // libera — equivalente a free() de C
delete[] float_ptr;                      // liberar arrays requiere delete[], no delete
```
**Contexto histórico dado por el profesor** sobre por qué la gente sigue usando punteros sin
necesidad: en C no existían las referencias, así que pasar cualquier variable sin copiarla
exigía un puntero — herencia que sigue confundiendo a quien aprende C++ hoy. **Regla explícita
del curso: la única razón legítima para usar un puntero es necesitar memoria en el heap — nunca
para "hacer las cosas más rápido" con datos que caben en el stack.** Nunca apuntar a memoria
del stack cuando una referencia normal serviría.

### Memory leak

Memoria reservada en el heap cuya dirección se pierde — nadie puede acceder a ella ni liberarla
hasta que el programa (o el SO) termine.

```
Heap:  [■■■■■■■■]   ← ptr_1 apunta aquí
       [        ]   ← LEAKED (nadie apunta ya aquí — ptr_2 fue reasignado)
ptr_2 = ptr_1;   // ptr_2 ahora apunta a lo mismo que ptr_1; la memoria original de ptr_2 quedó huérfana
```

**Demostración en vivo, con `htop` real:** un programa que pide al usuario cuántos GB de RAM
"consumir", asigna 1 GB por iteración con `new`, y solo llama `delete` **fuera** del bucle (un
error deliberado — el `delete` debería estar dentro). Con 2 GB pedidos, tras el `delete` el
proceso sigue mostrando ~1 GB de uso real en `htop` — el resto quedó leaked. El profesor destaca
que forzar el consumo hasta agotar la RAM (~8 GB en su máquina) hace que el CPU llegue al 100%
— no por cómputo, sino por el coste de buscar memoria libre repetidamente.

**Por qué importa incluso si "al terminar el programa se libera todo":** cierto para programas
cortos, pero **falso en la práctica para software de larga duración** — el ejemplo dado es
explícito: *"para robots, el programa nunca termina"*. Un robot arranca y corre indefinidamente;
cualquier leak durante su ejecución reduce la memoria disponible para siempre, sin que el
programa termine nunca para "limpiarlo". Mismo fenómeno explica por qué un navegador consume
cada vez más memoria cuanto más tiempo lleva abierto.

**Anécdota real del profesor:** un equipo completo dedicado exclusivamente a cazar memory leaks
en un proyecto grande — trivial en un programa de 50 líneas, muy difícil en uno de 50.000.

**Herramientas para detectarlos:** `valgrind ./programa`, flag de compilación
`-fsanitize=address`, o el servicio Stackoverflow como referencia de patrones conocidos de
error (mencionado junto a las otras dos herramientas en la slide, sin detallar más).

### Dangling pointer — el opuesto del memory leak

```cpp
int* ptr_1 = some_heap_address;
int* ptr_2 = some_heap_address;   // dos punteros a la MISMA dirección
delete ptr_1;
ptr_1 = nullptr;
// ¡ptr_2 ya no se puede usar! Comportamiento indefinido.
```
Un dangling pointer apunta a memoria ya liberada. Dereferenciarlo es comportamiento indefinido
— nadie puede predecir qué pasará.

**Peor aún dentro de funciones** (slide 36): pasar un puntero a una función sin que quede claro,
por la firma, si esa función debe liberar la memoria o no —
`void UseDataForBad(const int* const data, int size) { delete[] data; }` libera memoria que la
función que llama no esperaba que se liberara, dejando al llamador con un dangling pointer sin
saberlo. **Diferencia de nombres, según quién liberó la memoria:** si nadie la libera nunca, es
un memory leak; si alguien la libera dentro de una función sin que el resto del programa se
entere, es un dangling pointer.

### RAII (Resource Acquisition Is Initialization)

Idea: un objeto adquiere sus recursos al crearse y los libera al destruirse — *"los objetos
poseen sus datos"*.
```cpp
class MyClass {
 public:
  MyClass() { data_ = new SomeOtherClass; }
  ~MyClass() { delete data_; data_ = nullptr; }
 private:
  SomeOtherClass* data_;
};
```
**⚠️ RAII por sí solo NO resuelve el problema — sigue rompiéndose al copiar.** Demostrado en
vivo: crear `MyClass a;` y luego `MyClass b(a);` (usa el constructor de copia generado por el
compilador) hace una **copia superficial** (*shallow copy*) — `b.data_` apunta a la misma
dirección que `a.data_`. Al terminar el scope, ambos destructores intentan liberar la misma
dirección → error real reproducido: `*** Error in 'raii_example': double free or corruption`.

- **Shallow copy:** copia solo el puntero, no los datos a los que apunta.
- **Deep copy:** copia los datos reales, creando nuevos punteros independientes.
- El constructor de copia y el operador de asignación **generados por el compilador
  implementan shallow copy por defecto** — no deep copy.
- **RAII + shallow copy → dangling pointer.** **RAII + regla de todo-o-nada (definir las 6
  funciones especiales con deep copy) → correcto**, pero laborioso.
- **La solución real, recomendada sin reservas: usar smart pointers en vez de escribir todo
  esto a mano.**

### Smart pointers

**Los "raw pointers son difíciles de querer"** — 5 problemas estructurales enumerados
explícitamente en las slides (42-43), verificados en audio:
1. Su declaración no dice si apunta a un único objeto o a un array.
2. No dice si el puntero **posee** (owns) lo que señala — es decir, si hay que liberarlo.
3. Si hay que liberarlo, no dice cómo (¿`delete` simple? ¿mecanismo dedicado?).
4. Si hay que usar `delete`, no dice si es la forma de objeto único o la de array (`delete[]`)
   — usar la incorrecta es comportamiento indefinido.
5. No hay forma de saber si el puntero está *dangling* (apunta a memoria ya liberada).

**Los smart pointers envuelven un puntero crudo dentro de una clase y gestionan su ciclo de
vida vía RAII.** Son "todo sobre ownership": usarlos siempre que un puntero deba poseer memoria
del heap. **Solo para memoria del heap** — para punteros que no poseen memoria o direcciones
simples, seguir usando raw pointers. `#include <memory>`.

**C++11 introdujo 4 tipos** (slide 45): `auto_ptr` (obsoleto), `unique_ptr`, `shared_ptr`,
`weak_ptr`. **El curso se centra en 2: `unique_ptr` y `shared_ptr`.**

Se comportan como raw pointers en todo lo demás: `*ptr` dereferencia, `ptr->` accede a
métodos, son polimórficos, se pueden poner a `nullptr`. Funciones extra: `ptr.get()` (devuelve
el raw pointer gestionado), `ptr.reset(raw_ptr)` (deja de gestionar el puntero actual,
liberando su memoria si hace falta, y empieza a gestionar uno nuevo).

**`std::unique_ptr`** — el puntero por defecto a usar, según regla explícita del profesor:
```cpp
std::unique_ptr<Vehicle> vehicle_1 = std::make_unique<Bus>(20, 10, "Volkswagen", "LPM_");
std::unique_ptr<Vehicle> vehicle_2 = std::make_unique<Car>(4, 60, "Ford", "Sony");
vehicle_1->Print();   // se usa exactamente igual que un raw pointer
```
- **No tiene constructor de copia.** No se puede copiar, **solo mover**:
  ```cpp
  vehicle_2 = std::move(vehicle_1);
  ```
  Verificado en audio y slide 49: antes del move, `vehicle_1 = 0x56330247ce70`,
  `vehicle_2 = 0x56330247cec0` (direcciones distintas); después del move,
  `vehicle_2 = 0x56330247ce70` (tomó la dirección de vehicle_1) y `vehicle_1 = 0`.
- **Garantía real: la memoria siempre pertenece a un único `unique_ptr`.** Un `unique_ptr` no
  nulo siempre posee lo que apunta.
- **Sin overhead de runtime frente a un raw pointer** — no hay razón de peso para no usarlo.
- Desde C++14: `std::make_unique<Type>(<params>)` — antes había que escribir
  `unique_ptr<Type>(new Type(<params>))` explícitamente.

**`std::shared_ptr`** — cuando varias partes del programa deben compartir la propiedad del
mismo objeto:
```cpp
class MyClass {
 public:
  MyClass() { cout << "I'm alive!\n"; }
  ~MyClass() { cout << "I'm dead... :(\n"; }
};
auto a_ptr = std::make_shared<MyClass>();
cout << a_ptr.use_count() << endl;   // 1
{
  auto b_ptr = a_ptr;                 // copia: incrementa el contador
  cout << a_ptr.use_count() << endl;  // 2
}                                      // b_ptr sale de scope: decrementa el contador
cout << "Back to main scope\n";
cout << a_ptr.use_count() << endl;    // 1 — solo se destruye el objeto cuando llega a 0
```
- Guarda internamente un **contador de uso** y un raw pointer.
- Se puede copiar (a diferencia de `unique_ptr`) — cada copia incrementa el contador; cada
  destrucción lo decrementa. **Cuando el contador llega a 0, el último `shared_ptr` en pie
  libera la memoria.**
- Se puede inicializar a partir de un `unique_ptr`.
- Sintaxis idéntica a `unique_ptr`: `std::make_shared<Type>(<params>)`.

**Cuándo usar cuál (regla resumida del profesor):** usar smart pointers siempre que el puntero
deba gestionar memoria; **por defecto, `unique_ptr`**; si varios objetos deben compartir la
propiedad, `shared_ptr`. **Tratar cualquier `new`/`delete` suelto en el código como un memory
leak o dangling pointer en potencia.** No usar `delete` nunca; asignar memoria con
`make_unique`/`make_shared`; usar `new` directo dentro de un smart pointer solo si de verdad no
se puede usar las funciones de arriba (en la práctica, casi nunca, salvo con compiladores
anteriores a C++14).

### Error típico de principiante — mezclar smart pointer con memoria del stack

```cpp
int a = 42;                 // en el STACK
int* ptr_to_a = &a;
auto a_unique_ptr = std::unique_ptr<int>(ptr_to_a);   // ⚠️ error conceptual
auto a_shared_ptr = std::shared_ptr<int>(ptr_to_a);   // ⚠️ error conceptual
```
Resultado real reproducido: *"Program terminated correctly!!!"* seguido de
`munmap_chunk(): invalid pointer` y abort con core dump. La variable termina siendo "poseída"
tanto por el stack como por el smart pointer — se intenta liberar dos veces. **Nunca crear un
smart pointer a partir de una dirección de una variable del stack.**

### Polimorfismo con smart pointers — ejemplo final consolidado

```cpp
vector<unique_ptr<Rectangle>> shapes;
shapes.emplace_back(make_unique<Rectangle>(10, 15));
shapes.emplace_back(make_unique<Square>(10));
for (const auto& shape : shapes) { shape->Print(); }
```
Mismo ejemplo de Lecture 6/7, ahora resuelto correctamente con smart pointers en vez de raw
pointers.

### ✅ Tareas

- Vídeo corto (~10 min): *"Smart Pointers (short)"*
  ([youtu.be/UOB7-B2MfwA](https://youtu.be/UOB7-B2MfwA), slide 62).
- Vídeo en profundidad (~1h, CppCon 2019, Arthur O'Dwyer — *"Back to Basics: Smart Pointers"*):
  *"Smart Pointers (in deep)"*
  ([youtu.be/xGDLkt-jBJ4](https://youtu.be/xGDLkt-jBJ4), slide 63) — el profesor lo recomienda
  explícitamente y menciona seguir CppCon en general como fuente de calidad.
- **Homework 8** ya publicado en el momento del vídeo.

### Referencias (slide 64)

[cppreference — memory](https://en.cppreference.com/w/cpp/memory) ·
[intro to smart pointers](https://en.cppreference.com/book/intro/smart_pointers) ·
[shared_ptr](https://en.cppreference.com/w/cpp/memory/shared_ptr) ·
[unique_ptr](https://en.cppreference.com/w/cpp/memory/unique_ptr).

**Verificación:** ✅ 4/4 cifras verificadas por grep (8 MB de stack en Linux confirmado con
`ulimit -a`; "1 hour and 40 minutes" de duración de la sesión; "four types" de smart pointers
en C++11; direcciones de memoria antes/después del move de `unique_ptr` coincidentes con la
slide 49) · cobertura: transcript completo (11.416 palabras) + 64/64 páginas de `lecture_8.pdf`
· `large-v3-turbo` (CUDA, NUC9). Sin imágenes: se descartaron 4 memes puramente decorativos
("smart pointers" stickman, Philosoraptor, Roll Safe) y el diagrama de memory leak (slide 25,
solo 2 flechas y una etiqueta — representado en ASCII sin pérdida de información); todo el
código/tablas de la lección se representa igual de bien en texto.
