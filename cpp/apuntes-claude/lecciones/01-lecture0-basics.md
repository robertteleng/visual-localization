# Lecture 0 — The Basics
*(vídeo `00_Modern C++ The Basics (Lecture 0, I. Vizzo, 2020).mp4` · `lecture_0.pdf`, 67 páginas)*

[← Índice](../apuntes.md)

### Contexto del curso

- **Estructura en 4 partes** (slide 5): I. Herramientas C++ · II. C++ core language · III. Modern
  C++ · IV. Proyecto final.
- **Carga de trabajo:** 180h/semestre totales, 60h en lecturas, 16 semanas →
  `(180-60)/16 ≈ 8 h/semana` (slide 3, confirmado en el audio: *"you will have basically eight
  hours a week [...] it's one day per week for the C++ course"*).
- **10 lecciones + 9 homeworks + proyecto final** (place recognition con Bag of Visual Words,
  en parejas). Varios homeworks alimentan directamente al proyecto final.
- Filosofía del curso: *"Talk is cheap. Show me the code."* (Linus Torvalds, slide 7) — expresar
  ideas en el propio código, no en comentarios extensos.
- Estándar usado en el curso: **C++17** (2017). El profesor aclara que "modern C++" = todo lo
  posterior a **C++11** (2011); antes de eso es simplemente "C++". C++20 estaba por publicarse
  en el momento de grabación pero no se usa por soporte incompleto de compiladores.

### Por qué C++ (y por qué Linux)

- Encuesta Stack Overflow 2018: ~mitad de developers profesionales usa Linux como sistema
  principal; en datos de 2015, C++ era el lenguaje de sistemas más usado, con casi 5 millones
  de usuarios (slide 10).
- Argumento del curso para C++ en robótica: **velocidad + eficiencia de memoria**. En
  dispositivos embebidos (robots, smartphones, wearables) el consumo energético y el footprint
  de memoria importan de forma directa — no es una optimización de escritorio.
- Empresas que usan C++: Google, Microsoft, Apple, Intel, IBM, Amazon, Adobe, Facebook
  (slide 12). Navegadores en C++: Firefox, Chrome, Opera, Safari (slide 13).

### Historia de C++

1. **Assembly** — rápido y con control total del hardware, pero código extenso, difícil de leer
   y **no portable entre arquitecturas** (distinto para AMD/Intel).
2. **C (1972)** — creado por **Kernighan y Ritchie** para poder escribir en un lenguaje de más
   alto nivel y compilarlo a assembly. Rápido, simple, cross-platform. Debilidad: sin objetos ni
   clases, difícil escribir código genérico, tedioso en programas grandes.
3. **C++ (1983, slide 22)** — creado por **Bjarne Stroustrup** (danés) para conservar la
   velocidad y portabilidad de C pero añadiendo semántica de alto nivel (clases, objetos,
   programación genérica).

### Filosofía de diseño de C++ (slide 25)

Multi-paradigma · expresar ideas e intención directamente en el código · seguridad ·
eficiencia · abstracción de coste cero (*zero-cost abstraction*: usar features de alto nivel
sin pagar coste en tiempo de ejecución ni en memoria).

### Conceptos de Linux cubiertos

- **Árbol de directorios** (slide 27): todo cuelga de `/` (root). No hay letras de unidad
  (`C:`, `D:`). El usuario solo tiene acceso a su propia carpeta bajo `/home/<usuario>`.
  ```
  /                (SYSTEM, salvo home/)
  ├── tmp
  ├── opt
  ├── usr
  │   ├── local
  │   ├── include
  │   ├── bin
  │   └── lib
  ├── ... (otras carpetas de sistema)
  └── home            (USER)
      └── ivizzo
  ```
- **Rutas:** las que empiezan por `/` son absolutas; el resto son relativas. Las rutas son
  *case-sensitive*. La extensión de archivo es parte del nombre (a diferencia de Windows) —
  renombrar el archivo basta para cambiarla.
- **Comandos básicos:** `pwd` (print working directory), `cd <dir>`, `ls <dir>`.
- **Estructura de un comando:** `${PATH}/command [options] [parameters]` — un "comando" es
  simplemente un programa localizable vía la variable de entorno `PATH`; no hay magia.
- **Ayuda:** `man <command>` (manual completo), `command -h` / `--help` (resumen).
- **Autocompletado:** `Tab` completa; doble `Tab` muestra coincidencias si son varias.
- **Placeholders/wildcards** (slide 35): `*` cualquier secuencia, `?` un carácter,
  `[a-f]` rango, `[^a-c]` negación. Ejemplo: `ls *.pdf`.
- **Archivos/carpetas:** `mkdir [-p] <dir>`, `rm [-r] <name>`, `cp [-r] <src> <dst>`,
  `mv <src> <dst>`.
- **Encadenar comandos:** `;` ejecuta en secuencia sin condición; `&&` ejecuta el siguiente
  solo si el anterior no dio error; `|` (pipe) conecta el `stdout` de uno al `stdin` del
  siguiente.
- **Cancelar procesos:** `Ctrl+C`, `kill -9 <pid>`, `killall <pname>`, `htop` (con `k` para
  matar procesos desde la interfaz).
- **Historial:** flechas ↑/↓, `Ctrl+R <query>` busca en historial, `!10` repite el comando 10.
- **Instalar software (Ubuntu):** `sudo apt update`, `sudo apt install <programa>`,
  `apt search <programa>`.

### ✅ Tarea para el viernes

- **Obligatorio:** ver *"Beginner's Guide to the Bash Terminal"* (~1h,
  [youtu.be/oxuRxtrO2Ag](https://youtu.be/oxuRxtrO2Ag), slide 49) con una terminal abierta al
  lado, parando el vídeo para ejecutar cada comando a medida que aparece — así es como el
  profesor espera que se aprenda, no viéndolo pasivamente.
- **Opcional (muy recomendado):** *"Linux Command Line Pipes and Redirection"* (~10 min,
  [youtu.be/mV_8GbzwZMM](https://youtu.be/mV_8GbzwZMM), slide 45) — pipes y redirección de
  stdin/stdout/stderr en profundidad.

### Canales estándar de entrada/salida (stdin/stdout/stderr)

Todo proceso en Linux tiene **tres file descriptors** reservados (slide 37):

| Canal | Descriptor | Rol por defecto |
|---|---|---|
| `stdin` | `0` | Entrada — teclado |
| `stdout` | `1` | Salida normal — monitor |
| `stderr` | `2` | Salida de error — monitor |

**Redirección** (sintaxis exacta de las slides 39-42):
```bash
program 1>cout.txt          # redirige stdout a fichero
program 2>cerr.txt          # redirige stderr a fichero
program 1>stdout.txt 2>stderr.txt   # ambos a ficheros separados
program 1>out.txt 2>&1      # stdout Y stderr al mismo fichero
```

El profesor lo demuestra en vivo: al redirigir solo `stdout` a un fichero, el mensaje de
`stderr` sigue apareciendo en pantalla — confirma que son canales independientes.

Por qué separar `stdout`/`stderr` en dos canales (explicación del profesor ante una pregunta
del chat): permite, p. ej., redirigir miles de líneas de logging/debug a un fichero y dejar
solo los errores visibles en pantalla, en vez de tener que buscar el error entre 50.000 líneas
de salida normal.

### El programa `main` y compilación

- **Todo programa C++ empieza en `main`** (slide 55) — no es opcional, no depende del SO, no es
  configurable. `main` devuelve un código de error: `0` = OK, cualquier valor en `[1, 255]` es
  un código de error específico.
- **`#include`** tiene dos variantes (slide 56): `#include <file>` para cabeceras de sistema,
  `#include "file"` para ficheros locales. El profesor lo explica como literalmente "copiar y
  pegar" el contenido del fichero incluido en el punto de la directiva — no hay magia adicional.
- **`iostream`** da acceso a `std::cin` (mapea a `stdin`), `std::cout` (mapea a `stdout`),
  `std::cerr` (mapea a `stderr`).
- **Comentarios** (slide 53): `//` de línea, `/* ... */` de bloque. Todo el contenido comentado
  se ignora igual que el whitespace. Filosofía del curso (citando a Donald Knuth, slide 54):
  *"Programs are meant to be read by humans and only incidentally for computers to execute."*
  Se usa `clang-format` para formato y `cpplint`/Google Code Style Sheet como guía de estilo —
  el profesor advierte que el código que no siga el formato **no pasará los checks de los
  homeworks**.
- **C++ es un lenguaje compilado**, a diferencia de Python o MATLAB (interpretados). Diferencia
  práctica remarcada: en un lenguaje compilado los errores se detectan **antes** de ejecutar
  nada; en uno interpretado, el error solo aparece cuando la ejecución llega a esa línea.
- **Compiladores usados:** Clang (el que usa el curso) y GCC. Comando de compilación y
  ejecución (slide 58):
  ```bash
  c++ -std=c++11 -o hello_world hello_world.cpp
  ./hello_world
  ```

### Hello World

```cpp
#include <iostream>

int main() {
  // Is this your first C++ program?
  std::cout << "Hello World!" << std::endl;
  return 0;
}
```

Ejemplo con entrada/salida por los tres canales (slide 57, reproducido en vivo por el
profesor):
```cpp
#include <iostream>
int main() {
  int some_number;
  std::cout << "please input any number" << std::endl;
  std::cin >> some_number;
  std::cout << "number = " << some_number << std::endl;
  std::cerr << "boring error message" << std::endl;
  return 0;
}
```

### Herramientas recomendadas

- **Editor:** editor de texto moderno (recomendación del profesor: **Visual Studio Code**) en
  vez de un IDE completo (CLion, Qt Creator, Eclipse) — argumento: un IDE oculta lo que pasa
  "detrás de escena", que es justo lo que este curso quiere enseñar; además los IDEs no escalan
  bien a proyectos grandes ni a trabajo remoto en servidores/robots. Para eso último, el
  profesor recomienda aprender **Vim** pese a su curva de aprendizaje.
- **Referencia de la librería estándar:** [cppreference.com](https://en.cppreference.com/w/cpp)
  (slide 62) — "probablemente la mejor referencia que puedes conseguir".
- **Libro de referencia:** *The C++ Programming Language*, Bjarne Stroustrup.
- **Guía de estilo:** [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html).

**Verificación:** ✅ 6/6 cifras verificadas · cobertura 67/67 páginas de `lecture_0.pdf` +
transcript completo (12.376 palabras) · `large-v3-turbo` (CUDA, NUC9).
