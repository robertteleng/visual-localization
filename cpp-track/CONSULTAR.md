# C++ · Compilación y tipos

Referencia de los días 1-2. Lo que Python te escondía.

---

## 0 · Lo mínimo, para arrancar sin pensar

Los dos comandos:

```bash
g++ -Wall -Wextra -fsanitize=address,undefined -g main.cpp -o main && ./main
```

El esqueleto y todo lo que se escribe distinto que en Python:

```cpp
#include <iostream>              // el "import" para poder imprimir

int doble(int x) {               // tipo de retorno delante, tipo de cada parámetro
    return x * 2;
}

int main() {                     // punto de entrada. Uno por programa
    int n = 3;                   // el tipo va SIEMPRE delante del nombre
    double x = 2.5;
    bool ok = true;
    int v[3];                    // array de 3. No sabe su tamaño. Sin inicializar

    if (n > 2) {                 // paréntesis obligatorios
        std::cout << "mayor\n";  // el "print". << encadena
    } else {
        std::cout << "no\n";
    }

    for (int i = 0; i < n; ++i) {    // inicio ; condición ; paso
        std::cout << v[i] << "\n";
    }

    while (n > 0) { --n; }

    return 0;                    // 0 = terminó bien. Al revés de lo que parece
}
```

Las cuatro que se olvidan:

- **Cada sentencia acaba en `;`.** El salto de línea no significa nada
- **El tipo va delante:** `int n = 3`, no `n = 3`
- **`std::` delante de `cout`.** Viene de la biblioteca estándar
- **Un array no conoce su tamaño** y nadie comprueba los límites por ti

---

## 1 · Los dos pasos

```bash
g++ -Wall -Wextra -fsanitize=address,undefined main.cpp -o main   # compilar
./main                                                            # ejecutar
```

O encadenado, que solo ejecuta si compiló bien:

```bash
g++ -Wall -Wextra -fsanitize=address,undefined main.cpp -o main && ./main
```

**Si editas y no recompilas, ejecutas el binario viejo.** Fuente inagotable
de locura.

### Qué es cada flag

| Flag | Momento | Qué hace |
|---|---|---|
| `g++` | — | El compilador. En macOS es en realidad `clang++` |
| `-Wall -Wextra` | **compilación** | Avisa de código sospechoso aunque sea legal |
| `-fsanitize=address` | **ejecución** | Instrumenta el binario: detecta accesos a memoria ajena, fugas, *use after free* |
| `-fsanitize=undefined` | **ejecución** | Detecta comportamiento indefinido: desbordamientos, división por cero, `nullptr` |
| `-o main` | — | Nombre del ejecutable. Sin esto: `a.out` |

La distinción clave: **`-W` avisa al compilar, `-fsanitize` comprueba al
ejecutar.** Dos momentos, dos clases de error.

Los sanitizers ralentizan el binario. Para aprender, siempre puestos. En
producción, fuera.

### `./main` — por qué el `./`

La shell busca los comandos en el `PATH`, y **el directorio actual no está
en esa lista**, a propósito: si lo estuviera, alguien podría dejar un
fichero llamado `ls` en una carpeta compartida y ejecutarías el suyo.

`./main` dice explícitamente: *este* `main`, el de aquí.

---

## 2 · Sintaxis: lo mínimo que cambia respecto a Python

```cpp
#include <iostream>          // trae cout — sin esto no compila

int main() {                 // punto de entrada. Las llaves delimitan
    std::cout << "hola\n";   // cada sentencia acaba en ;
}
```

**`<<` encadena.** Envía una cosa a `cout` y devuelve `cout` otra vez:

```cpp
std::cout << "int " << sizeof(int) << "\n";
//            texto      número       salto
```

**El `;` es lo que marca el final de una sentencia, no el salto de línea.**
C++ ignora espacios, tabulaciones y saltos fuera de las comillas. Podrías
escribir el programa entero en una línea.

Justo lo contrario que Python, donde la indentación *es* sintaxis.

**Trampa del `;` que falta:** el compilador suele señalar la línea
*siguiente*, porque sigue leyendo esperando que la sentencia continúe.
Si un error no tiene sentido donde te lo dice, mira la línea de arriba.

**Comentarios:** `//` hasta fin de línea, `/* ... */` para bloques.

**Salida sin `\n` final:** zsh lo marca con un `%` al final. No es tuyo.

---

## 3 · Tipos y tamaños

`sizeof` devuelve **bytes**, se calcula en compilación y **nunca evalúa su
argumento** — solo mira el tipo. `sizeof(*p)` con `p` a `nullptr` es válido.

| Tipo | Bytes (macOS ARM64) | Nota |
|---|---|---|
| `int` | 4 | ~±2.100 millones |
| `float` | 4 | mismos bytes que `int`, codificación distinta |
| `double` | 8 | |
| `long` | 8 | **4 en Windows** — por eso existe `<cstdint>` |
| `bool` | 1 | ← sorpresa |
| `char` | 1 | |
| puntero | 8 | ← sorpresa |

### Las dos sorpresas

**`bool` ocupa 1 byte, no 1 bit.** La memoria se direcciona por bytes: no
existe una dirección para un bit suelto. Si `bool` ocupara un bit no
podrías hacer `&mi_bool`.

**El puntero ocupa 8 bytes**, apunte a lo que apunte. `int*`, `double*` y
`char*` miden todos 8: un puntero es una dirección, y en una máquina de 64
bits una dirección son 64 bits.

### Portabilidad

`int` y `long` cambian de tamaño según plataforma. Cuando el tamaño
importa de verdad — formatos binarios, protocolos, píxeles — usa
`<cstdint>`: `int32_t`, `uint8_t`, `int64_t`. Dicen exactamente lo que
miden.

### `auto`

`auto` no es "sin tipo". Es "dedúcelo tú, compilador". El tipo queda fijo
en compilación:

```cpp
auto x = 5;     // int
auto y = 5.0;   // double
```

---

## 4 · Desbordamiento

**Con signo → comportamiento indefinido.** UBSan lo caza.

```cpp
#include <limits>
int max = std::numeric_limits<int>::max();
max + 1;   // UB — el compilador puede hacer cualquier cosa
```

**Sin signo → da la vuelta, y está definido.** No salta nada.

```cpp
unsigned int u = 0;
u - 1;     // no es -1: es 4294967295
```

Esa asimetría es **pregunta de entrevista**. En Python un entero crece
hasta donde haga falta; en C++ son 32 bits fijos y se acabó. Con píxeles y
acumuladores, muerde.

---

## 5 · Memoria: el modelo mental

```cpp
int v[3];     // v[0], v[1], v[2]
v[7] = 1;     // compila. No es "una posición que no existe"
```

**`v[i]` ES `*(v + i)`.** Aritmética de punteros pura: coge la dirección de
`v`, avanza `i` enteros, escribe ahí. El compilador no comprueba nada
porque **un array no lleva su tamaño encima**.

```
offset  │ 32 │ 36 │ 40 │ 44 │ 48 │ 52 │ 56 │ 60 │
        │v[0]│v[1]│v[2]│                    │ ← dirección de retorno
        └──── tuyo ────┘
```

Escribir en `v[7]` machaca la dirección de retorno de `main`. El programa
imprime tan tranquilo y **revienta al volver** — lejos de la causa, con un
`bus error` que no dice nada.

Ese es el patrón que hace difícil C++: **el fallo ocurre lejos del error.**
Y el caso peor no es que reviente: es que corrompa algo en silencio y
devuelva números incorrectos durante semanas.

### Leer un informe de AddressSanitizer

```
[32, 44) 'v' <== Memory access at offset 60 overflows this variable
```

`v` ocupa de 32 a 44 (12 bytes, 3 enteros). Escribiste en el 60. Del
inicio de `v` son 28 bytes = `7 × 4` = elemento 7.

Te da la variable, su rango, y a cuánto te fuiste. Eso es lo que el `bus
error` no te decía.

---

## Para el recall

1. ¿Diferencia entre un aviso del compilador y un error del sanitizer?
2. ¿Por qué un array no conoce su tamaño?
3. ¿Por qué `bool` ocupa un byte?
4. ¿Cuánto ocupa un puntero a `double`, y por qué?
5. Desbordamiento con signo y sin signo: ¿en qué se diferencian?
6. ¿Por qué `bus error` no dice dónde está el fallo?
