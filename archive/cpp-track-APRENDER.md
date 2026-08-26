# C++ · el camino por learncpp.com

Curso: **https://www.learncpp.com** — gratis, por capítulos, con quiz al
final de cada uno.

Son 28 capítulos. **No hacen falta todos.** Este es el camino hasta
`unique_ptr` y `std::move`, que es lo que preguntan en entrevista y lo que
necesito para reescribir `aria-core`.

## Ritmo

**Lecciones, no capítulos.** Una lección de learncpp son 10-25 minutos.
En el bloque de 1,5 h entran entre tres y cinco, con los ejercicios.

Al final de cada capítulo hay un **summary and quiz**. Ese quiz es el
recall del día: se hace en voz alta y sin mirar, y si no sale, el capítulo
no está cerrado.

## Lo que ya está hecho

| Lección | Cuándo | Qué salió |
|---|---|---|
| 0.11 · Warning and error levels | D01 | Aviso ≠ error. Sin `-Wall -Wextra` el aviso no aparece |
| 1.6 · Uninitialized variables and undefined behavior | D01 | Sin sanitizers el UB no revienta: devuelve basura y dice que todo fue bien |
| 17.9 · Pointer arithmetic and subscripting | D01 | `dirección = base + índice × tamaño`, deducido de un volcado de ASan |

La 17.9 llega mucho más adelante en el temario. Cuando la lea otra vez en
su sitio, ya la sabrá — y eso es exactamente lo que quiero que pase.

## El camino

### Bloque 1 · fundamentos

| Cap | Título | Por qué |
|---|---|---|
| 0 | Introduction / Getting Started | Compilador, enlazador, flags. **0.5 y 0.11 son las que importan** |
| 1 | C++ Basics | Sentencias, variables, `cout`. **1.6 ya hecha** |
| 2 | Functions and Files | Declaración vs definición, `.h`, guardas. Esto es el enlazador |
| 4 | Fundamental Data Types | **4.3 `sizeof`**, enteros con y sin signo, `char`, `bool` |

### Bloque 2 · estructura

| Cap | Título | Por qué |
|---|---|---|
| 7 | Scope, Duration, Linkage | Dónde vive cada cosa y cuánto dura. Prepara la pila |
| 8 | Control Flow | `if`, `switch`, bucles. Rápido: ya sabes programar |
| 5 | Constants and Strings | `const`, `constexpr`, `std::string` |

### Bloque 3 · el núcleo

| Cap | Título | Por qué |
|---|---|---|
| 12 | References and Pointers | **El capítulo más importante del camino** |
| 13 | Enums and Structs | Tipos propios |
| 16 | std::vector | Por qué existe frente al array de C |
| 17 | std::array y arrays de C | **17.7 a 17.9**: decay y aritmética de punteros |
| 20.2 | The stack and the heap | Los dos sitios donde vive la memoria |
| 19 | Dynamic Allocation | `new` / `delete`, y por qué casi nunca se usan a pelo |

### Bloque 4 · propiedad — lo que preguntan

| Cap | Título | Por qué |
|---|---|---|
| 14 | Introduction to Classes | Constructores |
| 15 | More on Classes | **15.4 destructores**. Aquí aparece RAII |
| 22 | Move Semantics and Smart Pointers | `unique_ptr`, `shared_ptr`, `weak_ptr`, `std::move` |

## Lo que me salto, y por qué

Capítulos 3, 6, 9, 10, 11, 18, 21, 23, 24, 25, 26, 27, 28, O, F.

Sobrecarga de operadores, herencia, funciones virtuales, plantillas
avanzadas, excepciones. **No es que sobren en C++** — es que no están en
el camino a `unique_ptr` y no aparecen en `aria-core`. Se vuelve a por
ellos cuando hagan falta, no antes.

El 3 (depuración) merece una pasada rápida cuando algo no salga.

## El método encima del curso

learncpp explica. Lo que añado yo, y no está en el sitio:

**Predicción antes de ejecutar.** Escrita a mano, en `notes.md`. Qué creo
que hace y por qué. Luego compilo y veo cuánto me equivoqué.

**Sanitizers siempre puestos**, sobre todo en los capítulos 12, 17, 19 y
20.2:

```
g++ -Wall -Wextra -fsanitize=address,undefined -g main.cpp -o main
```

**El quiz del capítulo, en voz alta y en inglés.** Si no sale, no está
cerrado.

**La IA no escribe el C++.** Yo lo intento, compila o revienta, y
*después* pregunto por qué.

## Prueba de salida

Abrir `aria-core/src/adapters/cpu/EkfFusion.cpp` y entender cada línea.
No escribirla — entenderla.

Con el bloque 4 terminado debería salir. Si no sale, faltan capítulos, no
esfuerzo.
