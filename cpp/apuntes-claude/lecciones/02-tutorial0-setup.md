# Tutorial 0 — Setting up the C++ dev box
*(vídeo `00t_...Setting up C++ dev box in GNU Linux (Tutorial 0 for Linux users).mp4`, sin
slides propias — demo en vivo)*

[← Índice](../apuntes.md)

Screencast de instalación en Ubuntu, sin conceptos de C++. El profesor desaconseja
explícitamente usar máquinas virtuales para el curso (recomienda instalar Linux nativo,
haciendo backup antes) — lo demuestra él mismo en una VM y advierte de lo lento que va.

### Pasos de instalación (orden real del vídeo)

1. **Cuenta GitLab** del instituto (login con cuenta Uni-Bonn) — ahí se entregan los homeworks.
2. **Herramientas base**, vía terminal (`Activities` → `terminal`):
   ```bash
   sudo apt install git build-essential cmake cppcheck
   ```
   (el profesor comete un typo al dictar el comando en el vídeo y lo corrige en vivo — usar el
   comando de arriba, no transcribir literalmente lo dictado).
3. **Toolchain LLVM/Clang** — descargar el script `install_llvm_toolchain` (enlazado en la wiki
   del curso), darle permisos de ejecución y ejecutarlo. Sustituye al toolchain tradicional
   GNU/GCC. El profesor aclara que **no es obligatorio para empezar a compilar C++**, pero sí
   recomendado porque integra mejor las herramientas de feedback que se usarán más adelante en
   el curso.
4. **Visual Studio Code:**
   ```bash
   sudo snap install code
   ```
5. **Verificar la instalación:**
   ```bash
   c++ --version
   ```
   Debe reportar **Clang version 10** — el compilador/toolchain que usa el curso.
6. **Extensiones de VS Code** — vía un segundo script (`bs_code_extensions` o similar, también
   en la wiki): incluye la extensión de C++, linters, y Live Share (para poder compartir
   pantalla/código con el profesor en Discord). Tras instalarlas, copiar el bloque de
   configuración que da el profesor dentro de `settings.json` de VS Code (`Ctrl+,` → *Open
   Settings (JSON)*).
7. **Prueba final (opcional):** crear `main.cpp` con un hello world y compilar con
   `c++ main.cpp` desde una terminal abierta en VS Code, para confirmar que todo el setup
   funciona end-to-end.

### ✅ Tarea

El profesor pide dedicar las **dos semanas antes del inicio del semestre** a: instalar Linux
(con backup previo de datos), seguir este tutorial paso a paso, y completar el resto de la
wiki de setup ("Teaching and Math Hub Tools") — no solo lo cubierto en el vídeo.

**Verificación:** ✅ 1/1 cifra verificada (Clang version 10) · cobertura: transcript completo
(1.630 palabras) · sin PDF de slides (tutorial solo en vídeo) · `large-v3-turbo` (CUDA, NUC9).
