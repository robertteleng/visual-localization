# Tutorial 2 — clang-tools
*(vídeo `02t_Modern C++ Course clang-tools (Tutorial 2, I. Vizzo, 2020).mp4`, sin slides
propias — demo en vivo)*

[← Índice](../apuntes.md)

Dos herramientas del toolchain LLVM (release 10, la misma versión instalada en Tutorial 0):
**clang-format** (formatea código automáticamente) y **clang-tidy** (análisis estático). El
profesor explica que cambió de GCC a LLVM específicamente por este ecosistema de herramientas,
no por el compilador en sí — son utilidades independientes del toolchain que se pueden usar
con GCC también, pero para él tenía más sentido usar el conjunto completo de LLVM.

### Por qué importa (contexto explícito del profesor)

Estas herramientas se integran en **todas partes**: shell, editor de texto, CI, bot de
corrección de homeworks — a diferencia de la funcionalidad de un IDE, que normalmente no se
puede compartir ni reutilizar fuera del propio IDE. El profesor lo presenta como la forma
"moderna" de desarrollar software, y predice que en pocos años será estándar tanto en industria
como en academia.

### Configuración inicial

1. Descargar dos ficheros de configuración desde la wiki del curso ("Clang tools config
   file"): `.clang-format` y `.clang-tidy`.
2. Colocarlos en la raíz del repo de homeworks — **deben empezar con un punto** para quedar
   ocultos (`ls -la` para verlos).
3. Añadirlos al repositorio con git y hacer push — así el feedback del bot de corrección
   coincide exactamente con el que se obtiene en local.

**Nota del profesor sobre la config dada:** advierte de un error en la configuración que
compartió — la opción de *header insertion* (autocompletar `#include` al escribir, p. ej.
`std::string` → inserta `<string>` automáticamente) — y pide desactivarla porque "no quiero que
la herramienta haga cosas por ti que te impidan aprender".

### clang-format

**Uso manual (modo difícil, vía terminal):**
```bash
clang-format task1.cpp              # imprime la versión formateada a stdout
clang-format -i task1.cpp           # -i = "interactive": formatea el fichero in-place
clang-format --dry-run -Werror task1.cpp   # solo reporta error si no está formateado, sin tocar el fichero
```

**Modo fácil (recomendado):** con la configuración de VS Code dada en Tutorial 0, activar
*"format on save"* — cada `Ctrl+S` formatea automáticamente. Se puede desactivar si no gusta,
pero entonces hay que acordarse de formatear manualmente antes de entregar.

**Gate de corrección explícito:** el bot de homeworks comprueba el formato **antes que
cualquier otra cosa** — ni siquiera intenta compilar si el código no está formateado
correctamente. Verificado en vivo: al hacer push de un fichero mal formateado, la wiki reporta
inmediatamente *"Format correct: no"*.

**Cambiar de estilo:** clang-format trae estilos predefinidos (p. ej. `webkit`). El profesor
no exige usar su estilo concreto, solo que el código esté formateado de forma consistente con
*algún* estilo válido:
```bash
clang-format --style=webkit --dump-config > .clang-format
```
Tras cambiar el estilo y reformatear, `git diff` muestra el cambio real de formato en el
código.

### clang-tidy

Herramienta de análisis estático — detecta problemas que compilan pero son sospechosos (p. ej.
variables sin usar/sin inicializar). Requiere un `CMakeLists.txt` con la generación de
`compile_commands.json` activada (visto en Lecture 1):
```cmake
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
```
clang-tidy usa ese fichero para saber exactamente cómo se compila cada fichero del proyecto.

**Ejemplo en vivo:** declarar `int a;` sin usarla dispara un warning de clang-tidy
("variable is not being initialized") visible tanto en el editor (feedback inmediato, gracias
a Clang-D) como por línea de comandos:
```bash
clang-tidy -p <build_dir> task1.cpp
```
Y el mismo error aparece también en la wiki de corrección tras el push — el profesor lo destaca
como la ventaja clave frente a un IDE: **el mismo aviso aparece en los tres sitios** (editor,
terminal local, CI del bot) porque es la misma herramienta con la misma configuración, no una
funcionalidad atada a un IDE concreto.

**Integración en CMake** (vía la plantilla de utilidades que da el profesor, descargada del
zip de "Homework 2" en la web del curso):
```cmake
include(cmake/static_analyzers.cmake)
```
Con esto, `make` falla directamente si clang-tidy encuentra un problema — en la demo, la build
falla explícitamente por la variable `a` no inicializada (reportado como *CPP Core Guidelines*
warning), sumado a un segundo warning independiente del propio compilador (`-Wall` activo,
"unused variable").

### Clang-D y el editor

El profesor menciona que el autocompletado de C++ nativo de VS Code está **completamente
desactivado** en su configuración — lo sustituye **Clang-D**, que da autocompletado real basado
en cómo se compila el proyecto (lee `compile_commands.json`), no en heurísticas genéricas del
editor.

### ✅ Tarea implícita

Aplicar `.clang-format` y `.clang-tidy` al repositorio de homeworks desde ya (no es una tarea
con vídeo recomendado como en otras lecciones, sino una instrucción operativa directa para
todos los homeworks futuros): sin esto, ningún homework pasará el gate de corrección
automática.

**Verificación:** ✅ 1/1 cifra verificada por grep (LLVM release 10, coincide con Clang version
10 de Tutorial 0) · cobertura: transcript completo (2.731 palabras) · sin PDF de slides
(tutorial solo en vídeo) · `large-v3-turbo` (CUDA, NUC9). Sin imágenes: todo el contenido
(comandos, configuración, mensajes de error) se representa igual de bien como texto.
