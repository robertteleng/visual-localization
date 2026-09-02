# Lección 01 · Build and Tools

## De memoria, con el vídeo cerrado

_(qué he entendido, con mis palabras)_

- CMake genera el build system real (Make/Ninja), no compila nada él
  mismo.
- `add_library` + `add_executable` + `target_link_libraries` — cubierto
  en `task_2` (`ipb_arithmetic` como librería, `main` como ejecutable).

## Después de abrir el PDF

_(lo que se me había olvidado — eso es lo que hay que repasar)_

**Auditoría 2026-08-28**: dos temas de la lección solo se vieron pasar en
la demo del profesor, nunca se tocaron con las manos — mismo patrón que
`<random>` en homework 2. Pendientes, no bloquean homework 2 (es un solo
`.cpp` sin librerías propias):

- [ ] Compilación manual en 4 pasos: `clang++ -E main.cpp > main.i`
      (preprocesar) → `-S main.i` (a assembly) → `-c main.s` (a objeto)
      → `main.o -o main` (link). Ver qué contiene cada archivo
      intermedio (`.i`, `.s`, `.o`) con un editor/`nm`.
- [ ] Librería estática a mano, sin CMake: `c++ -c tools.cpp -o tools.o`
      → `ar rcs libtools.a tools.o` → `c++ main.cpp -L . -ltools -o main`.
      Confirmar el error típico si no se enlaza:
      `undefined reference to 'SomeFunc()'`.

## Preguntas

_(las que surgieron mientras veía el vídeo)_

## Registro

- compilado / roto:
- dónde me equivoqué:
