# Lecture 1 — Build and Tools
*(vídeo `01_Modern C++ Build and Tools (Lecture 1, I. Vizzo, 2020).mp4` · `lecture_1.pdf`,
44 páginas)*

[← Índice](../apuntes.md)

Última lección de "herramientas" antes de entrar en C++ puro — **sin código C++ nuevo**. El
profesor insiste en que entender el build system de un proyecto es la vía más rápida para
entender el proyecto en sí, y que la mayoría de la gente que "se le da mal C++" en realidad
tiene problemas con el build system, no con el lenguaje.

### Ecosistema de desarrollo de software (slide 1)

El código fuente es solo el centro; alrededor hay: editor de texto, linters, tests, análisis
estático de código, formateadores, CI/CD, toolchain, build system, SO, gestores de paquetes,
debugger, control de versiones (git). El curso no cubre todos en profundidad, pero los nombra
para que se sepa que existen.

### El proceso de compilación — 4 pasos exactos

![Pipeline de compilación: source code → Pre-Processor (main.i) → Compiler (main.s) → Assembler (main.o, con Libraries entrando aquí) → Linker → Executable](img/lecture1-p06-pipeline.png)

Comando manual paso a paso (equivalente a `clang++ main.cpp`, pero desglosado):
```bash
clang++ -E main.cpp > main.i     # 1. Preprocess
clang++ -S main.i                # 2. Compile → main.s
clang++ -c main.s                # 3. Assembly → main.o
clang++ main.o -o main            # 4. Link → ejecutable
```

- **Preprocesador:** expande `#include` (copia y pega el contenido del fichero incluido),
  expande macros, y **elimina todos los comentarios**. Demostrado en vivo: un `main.cpp`
  trivial con `#include <iostream>` genera **~28.000 líneas** tras el preprocesado — casi
  todo proveniente de la cabecera estándar, no del código propio.
- **Compilador:** traduce el código preprocesado a **assembly** (`main.s`).
- **Assembler:** convierte el assembly a **código objeto binario** (`main.o`) — no legible por
  humanos (formato ELF).
- **Linker:** resuelve las "promesas" (declaraciones de función sin implementación) contra los
  ficheros objeto/librerías disponibles, y produce el ejecutable final.

### Flags de compilación (slide 13)

| Flag | Efecto |
|---|---|
| `-std=c++17` | estándar del lenguaje (visto en Lecture 0) |
| `-Wall`, `-Wextra` | activa warnings |
| `-Werror` | trata warnings como errores (aborta compilación) |
| `-O0` | sin optimización (**default**) |
| `-O3` / `-Ofast` | optimización completa |
| `-g` | conserva símbolos de debug en el binario |

Herramienta recomendada para experimentar con flags/optimización: [Compiler Explorer](https://godbolt.org/).

### Librerías: declaración vs. definición

- **Declaración** (interfaz/"promesa"): `void FuncName(int param);` — va en el `.hpp`.
- **Definición** (implementación real): va en el `.cpp`. Puede quedar oculta al usuario de la
  librería.
- **Por qué separar:** si se pone la implementación directamente en el header, cada `.cpp` que
  lo incluya copia toda la implementación — el linker deja de usarse, la compilación se vuelve
  mucho más lenta, y en proyectos grandes puede agotar la memoria de la máquina de build. El
  profesor lo describe como "tirar una de las herramientas del toolchain a la basura".
- Patrón estándar de organización:
  ```
  folder/
    --- tools.hpp   # declaraciones (#pragma once al principio)
    --- tools.cpp   # definiciones (#include "tools.hpp")
    --- main.cpp    # #include "tools.hpp", usa las funciones
  ```

Ejemplo completo usado en la demo en vivo (`tools.hpp` / `tools.cpp` / `main.cpp`):
```cpp
// tools.hpp
#pragma once
void MakeItSunny();
void MakeItRain();

// tools.cpp
#include "tools.hpp"
#include <iostream>
void MakeItRain() {
  std::cout << "Here! Now it rains! Happy?\n";
}
void MakeItSunny() { std::cerr << "Not available\n"; }

// main.cpp
#include "tools.hpp"
int main() {
  MakeItRain();
  MakeItSunny();
  return 0;
}
```

**Error típico** al intentar compilar directamente `clang++ -std=c++17 program.cpp -o main`
sin enlazar la librería: `undefined reference to 'SomeFunc()'` — es un **error del linker**,
no del compilador; el preprocesador y el compilador pasan sin problema porque solo necesitan
la declaración, pero el linker no encuentra la implementación.

### Tipos de librerías

| Tipo | Nombre | Cuándo se resuelve | Trade-off |
|---|---|---|---|
| Estática | `lib*.a` | **Compile time** — pasa a formar parte del binario | Más rápida, pero binario más grande |
| Dinámica | `lib*.so` | **Runtime** — el programa busca el símbolo al ejecutarse | Más lenta, pero el binario es más pequeño y la librería se puede compartir/actualizar sin recompilar |

- Regla mnemotécnica del profesor: **"static" = antes de ejecutar el programa; "dynamic" =
  mientras el programa ya está corriendo"**. Un error de símbolo faltante en una librería
  estática aparece **en tiempo de compilación**; el mismo error en una dinámica solo aparece
  **en tiempo de ejecución** — más difícil de detectar.
- Las librerías dinámicas del sistema viven en `/usr/lib` (ficheros `.so`).

**Construir una librería a mano** (3 pasos, demostrado en vivo):
```bash
c++ -std=c++17 -c tools.cpp -o tools.o        # 1. compilar el módulo
ar rcs libtools.a tools.o                      # 2. archivar en librería estática
c++ -std=c++17 main.cpp -L . -ltools -o main   # 3. enlazar contra la librería
```
`ar` es literalmente un archivador (como `zip`/`tar`) — una librería estática no es más que un
paquete de ficheros objeto. El comando `nm` permite inspeccionar los símbolos de un `.o`/`.a`.

### Por qué build systems: de shell script a CMake

Progresión histórica que da el profesor: **shell scripts** (frágiles, hay que editar a mano
cada vez que cambia un nombre de fichero) → **Makefiles** (uno de los primeros build systems
reales, aún muy usado) → **meta-build systems como CMake**, que no compilan nada por sí mismos
sino que **generan** el build system real (Make, Ninja).

- Construir el ejemplo `tools`/`main` a mano necesitó **3 comandos** para solo 2 símbolos — el
  argumento explícito del profesor de por qué esto no escala a proyectos reales.

### CMake — lo esencial

`CMakeLists.txt` mínimo (correspondiente al ejemplo `tools`/`main` de arriba):
```cmake
cmake_minimum_required(VERSION 3.1)     # obligatorio
project(first_project)                   # obligatorio
set(CMAKE_CXX_STANDARD 17)               # aplica -std=c++17 a TODOS los ficheros

add_library(tools tools.cpp)             # genera libtools.a
add_executable(main main.cpp)            # genera main.o
target_link_libraries(main tools)        # enlaza main con tools
```

Nota de verificación local: el profesor dicta "version 3.1" al leer la slide pero, comprobando
en su propia máquina en vivo, corrige a **CMake 3.10** como la versión realmente instalada —
ambas cifras aparecen en el audio; `3.1` es el mínimo requerido en el script, `3.10` es lo que
tenía instalado, no una contradicción.

**Flujo de build estándar** (desde la carpeta del proyecto):
```bash
mkdir build && cd build
cmake ..
make            # o: make -j2  (paraleliza con 2 cores)
```

**Build limpio** si algo se rompe — dos formas equivalentes:
```bash
cd project/build && make clean && rm -rf *
# o, más simple, desde project/:
rm -rf build/
```

**Encontrar librerías externas** (p. ej. OpenCV, que se usará en el proyecto final):
```cmake
find_package(some_pkg)
include_directories(${some_pkg_INCLUDE_DIRS})
target_link_libraries(main ${some_pkg_LIBRARIES})
```
`find_package(<pkg>)` internamente llama a `find_path` + `find_library`, y requiere un fichero
`Find<pkg>.cmake` disponible (predefinido para librerías populares como OpenCV o libpng).

**Estructura de proyecto típica recomendada** (slide 31):
```
project_name/
├── CMakeLists.txt
├── build/            # todo lo generado por el build (no se versiona)
├── include/           # API pública del proyecto
│   └── project_name/library_api.hpp
├── src/
│   ├── CMakeLists.txt
│   └── project_name/  # tools.hpp, tools.cpp, tools_demo.cpp
├── tests/              # tests del código
└── README.md
```

También se puede generar `compile_commands.json` (flag `cmake -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`
mencionado en el vídeo, sin detallar aún en slides) — usado por herramientas de tooling que se
verán en tutoriales futuros; el profesor lo inspecciona en vivo y confirma que su contenido es
"exactamente" las mismas líneas de compilación vistas más arriba, sin magia adicional.

### Librería precompilada (sin código fuente)

```cmake
find_library(TOOLS
             NAMES tools
             PATHS ${LIBRARY_OUTPUT_PATH})
target_link_libraries(<some_binary> ${TOOLS})
```
Caso de uso explícito: cuando alguien distribuye una librería sin dar el código fuente (p. ej.
drivers de NVIDIA), solo se recibe el header (`.hpp`) y el objeto compilado (`.a`/`.so`).

### Enlazado estático vs. dinámico en la práctica (Q&A)

Pregunta del chat sobre "tipos de linking": el profesor remite a la slide 15 y resume que la
diferencia clave a memorizar es **cuándo** pasa cada cosa — estático = antes de correr el
programa, dinámico = durante su ejecución. Como ejercicio sugerido (no resuelto en el vídeo):
convertir la librería del ejemplo en `.so` y quitar una implementación — con estática daría
error de compilación; con dinámica, el mismo error solo aparecería al ejecutar el programa.

### ✅ Tareas

- Para el primer homework: construir el ejemplo `tools`/`main` **a mano** (los 3 comandos de
  arriba) — es el primer ejercicio de la tarea B, según el profesor.
- Familiarizarse con `CMakeLists.txt` — el homework incluye un ejercicio específico de CMake.
- Ver *"100 seconds of git"* ([youtu.be/hwP7WQkmECE](https://youtu.be/hwP7WQkmECE), slide 41) y
  *"Introduction to Git"* ([youtu.be/OZEGnam2M9s](https://youtu.be/OZEGnam2M9s), slide 42) —
  git no se explicará en profundidad en las clases teóricas.
- Opcional: *"Free software, free society"* de Richard Stallman
  ([youtu.be/Ag1AKII_2GM](https://youtu.be/Ag1AKII_2GM), slide 43).

### Referencias (slide 44)

CMake Documentation (`cmake.org/cmake/help/v3.10/`) · GCC Manual (`gcc.gnu.org`, GCC 9.3.0) ·
Clang Manual (`releases.llvm.org/10.0.0/tools/clang/docs/`).

**Verificación:** ✅ 5/5 cifras verificadas por grep (28.000 líneas tras preprocesar, Clang 10,
"100 seconds" del vídeo de git, CMake 3.1/3.10, GCC 9.3.0 confirmado en slide) · cobertura:
transcript completo (9.153 palabras) + 44/44 páginas de `lecture_1.pdf` · `large-v3-turbo`
(CUDA, NUC9). 1 imagen embebida (`img/lecture1-p06-pipeline.png`, slide 6) — el pipeline de
compilación con sus 4 flechas y el punto donde Libraries se une al Linker; se descartó el resto
(estructura de proyecto, tablas de flags) por ser representable en texto sin pérdida.
