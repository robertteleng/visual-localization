# Día 1 — Vectores, span, base, y la matriz como transformación lineal

**Semana 1 · Lunes 10 de agosto · 6 h**

---

## A. OBJETIVO

Al terminar hoy debes poder:

1. Explicar qué es un vector sin recurrir a "una flecha" ni a "una lista de números".
2. Decir qué es el span de un conjunto de vectores y cuándo añadir un vector no aporta nada.
3. Determinar si tres vectores en ℝ³ son linealmente independientes, y decir qué significa que no lo sean.
4. **Mirar una matriz y leer directamente qué hace, sin multiplicar nada** — porque sus columnas te lo dicen.
5. Derivar la matriz de rotación 2D desde cero, sin recordarla.

El punto 4 es el objetivo real del día. Todo lo demás lo sostiene.

---

## B. RECURSOS EXACTOS

**Input principal (~50 min):**
- 3Blue1Brown, *Essence of Linear Algebra*
  - Cap. 1 — *Vectors, what even are they?* (~10 min)
  - Cap. 2 — *Linear combinations, span, and basis vectors* (~10 min)
  - Cap. 3 — *Linear transformations and matrices* (~11 min)
  - URL: `https://www.3blue1brown.com/topics/linear-algebra`

**Texto (~40 min):**
- Deisenroth, Faisal & Ong, *Mathematics for Machine Learning* — `https://mml-book.github.io`
  - Cap. 2, secciones sobre espacios vectoriales, independencia lineal, bases y aplicaciones lineales.
  - *Aviso honesto: te doy la numeración de memoria y no la he verificado en la edición actual. Localiza las secciones por título, no por número.*

**Alternativa si quieres más profundidad (opcional hoy):**
- MIT OCW 18.06 (Strang), Lecture 1 — *The Geometry of Linear Equations*
- Boyd & Vandenberghe, *VMLS*, capítulos 1-3 — `https://web.stanford.edu/~boyd/vmls/`

**Dónde reaparece esto más adelante (léelo, no lo estudies aún):**
- La matriz de intrínsecos **K** y la de rotación **R** son exactamente esto.
- Una homografía **H** es una matriz 3×3 actuando sobre coordenadas homogéneas.
- Una capa densa de una red es una matriz.
- Comparar dos descriptores es un producto escalar.

---

## C. APUNTES

### C.1 — Qué es un vector, de verdad

Hay tres respuestas culturales al "¿qué es un vector?":

| Quién | Respuesta |
|---|---|
| Físico | Una flecha en el espacio: dirección y magnitud |
| Informático | Una lista ordenada de números |
| Matemático | **Cualquier cosa que se pueda sumar y escalar consistentemente** |

Las tres son útiles, pero la del matemático es la que te salva más tarde. Un vector no es la flecha ni la lista: es **un objeto de un conjunto donde están definidas dos operaciones** — suma y multiplicación por escalar — y esas operaciones cumplen ciertas reglas.

Por eso un descriptor SIFT de 128 dimensiones es un vector. No puedes dibujarlo. Puedes sumarlo, escalarlo y medir ángulos entre dos. Con eso basta.

**Las dos operaciones fundamentales, y no hay más:**

```
Suma:      v + w         (poner una flecha a continuación de la otra)
Escalado:  c · v         (estirar, encoger, o invertir si c < 0)
```

Todo el álgebra lineal sale de combinar estas dos.

### C.2 — Combinación lineal

Una **combinación lineal** de v y w es cualquier cosa de la forma:

```
    a·v + b·w        con a, b ∈ ℝ
```

**Definición de variables:**
- `v, w` — vectores
- `a, b` — escalares (números reales)

**Intuición.** Fija v y w. Ahora gira los mandos a y b. ¿A qué puntos del plano puedes llegar?

Ese conjunto de puntos alcanzables tiene nombre.

### C.3 — Span

El **span** de un conjunto de vectores es el conjunto de *todas* sus combinaciones lineales.

```
    span{v, w} = { a·v + b·w  :  a, b ∈ ℝ }
```

**Casos en ℝ² (dos vectores):**

```
  Caso 1: v y w apuntan en direcciones distintas
  
        w ↑
          |    ┌─────────────────┐
          |    │  span = TODO ℝ² │
          └──→ └─────────────────┘
             v
  Girando a y b llegas a cualquier punto del plano.


  Caso 2: w es un múltiplo de v   (w = 2v)
  
        ────•────•────•────→
              v      w
        
        span = una RECTA que pasa por el origen
        
  w no aporta nada. Todo lo que alcanzas con w
  ya lo alcanzabas con v solo.


  Caso 3: v = w = 0
  
        span = { 0 }     un único punto
```

**Observación crucial:** el span **siempre contiene el origen**. Tomando a = b = 0 obtienes el vector cero. Esto no es un detalle: es la razón por la que más adelante `Ax = 0` es un problema especial y por la que la homografía sale "salvo escala".

### C.4 — Dependencia e independencia lineal

Un conjunto de vectores es **linealmente dependiente** si al menos uno de ellos se puede escribir como combinación lineal de los otros. Equivalentemente: si uno de ellos **no amplía el span**.

**Definición formal (la que hay que usar):**

Los vectores `v₁, …, vₙ` son linealmente **independientes** si la única solución de

```
    c₁·v₁ + c₂·v₂ + … + cₙ·vₙ = 0
```

es `c₁ = c₂ = … = cₙ = 0`.

**Definición de variables:**
- `vᵢ` — los vectores en cuestión
- `cᵢ` — escalares
- `0` — el vector cero (no el número cero)

**Por qué esta definición y no la informal.** La informal ("uno es combinación de los otros") obliga a comprobar cada vector uno a uno. La formal es una sola ecuación. Y — esto importa — **esa ecuación es exactamente `Ac = 0`**, donde A es la matriz cuyas columnas son los `vᵢ`. Es el mismo objeto que resolverás el día 3 (espacio nulo), el día 5 (sistema homogéneo) y en la semana 7 (DLT de la homografía). Guárdalo.

**Ejemplo concreto.**

```
v₁ = (1, 2),   v₂ = (2, 4)

¿c₁·(1,2) + c₂·(2,4) = (0,0)  tiene solución no trivial?

   c₁ + 2c₂ = 0
  2c₁ + 4c₂ = 0     ← es la primera ecuación ×2, no aporta

  c₁ = −2c₂

Toma c₂ = 1  →  c₁ = −2.
Comprobación: −2(1,2) + 1(2,4) = (−2,−4) + (2,4) = (0,0) ✓

Hay solución no trivial → DEPENDIENTES.
```

Geométricamente: v₂ = 2v₁. Están alineados. El span es una recta, no el plano.

### C.5 — Base y dimensión

Una **base** de un espacio vectorial es un conjunto de vectores que:

1. es linealmente independiente, **y**
2. su span es todo el espacio.

Dicho de otro modo: **los mínimos vectores necesarios para alcanzarlo todo.** Quita uno y ya no llegas a todo; añade uno y sobra.

La **dimensión** es el número de vectores de una base. Es la misma para toda base del mismo espacio — ese es un teorema, no una definición.

**La base canónica de ℝ²:**

```
    e₁ = (1, 0)        e₂ = (0, 1)
```

Cualquier vector se escribe como combinación de ellos:

```
    (3, −2) = 3·e₁ + (−2)·e₂
```

Esto parece trivial. **No lo es.** Es la bisagra de todo el día. Sigue leyendo.

### C.6 — La matriz ES una transformación lineal

Aquí está el concepto del día.

Una **transformación lineal** es una función que toma vectores y devuelve vectores, cumpliendo dos propiedades:

```
    (1)  T(v + w) = T(v) + T(w)          aditividad
    (2)  T(c·v)   = c·T(v)               homogeneidad
```

**Qué significan visualmente, en ℝ²:**

- Las rectas siguen siendo rectas (no se curvan).
- El origen se queda donde está.
- Las rectas paralelas siguen paralelas y equiespaciadas — la cuadrícula se deforma **uniformemente**.

```
   ANTES (cuadrícula original)      DESPUÉS (transformación lineal)

   ┌───┬───┬───┐                     ╱───╱───╱───╱
   ├───┼───┼───┤                    ╱───╱───╱───╱
   ├───┼───┼───┤        ──→        ╱───╱───╱───╱
   └───┴───┴───┘                  ╱───╱───╱───╱
   
   origen fijo, líneas rectas, paralelas siguen paralelas
```

Lo que **no** es lineal: doblar la cuadrícula, mover el origen, espaciar las líneas de forma desigual.

### C.7 — El resultado clave: las columnas te lo dicen todo

Toma un vector cualquiera `v = (x, y)`. Escríbelo en la base canónica:

```
    v = x·e₁ + y·e₂
```

Aplica T y usa las dos propiedades de linealidad:

```
    T(v) = T(x·e₁ + y·e₂)
         = T(x·e₁) + T(y·e₂)         ← por aditividad (1)
         = x·T(e₁) + y·T(e₂)         ← por homogeneidad (2)
```

**Lee esa última línea despacio.**

Para saber a dónde va *cualquier* vector, solo necesitas saber **a dónde van e₁ y e₂**. Nada más. Dos vectores determinan la transformación entera.

Y una matriz no es otra cosa que **esos dos vectores puestos en columnas**:

```
         ┌            ┐
    A =  │  ↑     ↑   │
         │ T(e₁) T(e₂)│
         │  ↓     ↓   │
         └            ┘
```

Por eso `A·v` se calcula así, y por eso la fórmula tiene la forma que tiene:

```
    ┌ a  b ┐ ┌ x ┐     ┌ a ┐     ┌ b ┐     ┌ ax + by ┐
    │      │ │   │ = x │   │ + y │   │  =  │         │
    └ c  d ┘ └ y ┘     └ c ┘     └ d ┘     └ cx + dy ┘
```

**La multiplicación matriz-vector no es una regla arbitraria. Es "escala las columnas por las coordenadas y súmalas".** Si hoy solo te llevas una frase, llévate esa.

### C.8 — Leer una matriz sin multiplicar nada

Aplicación inmediata: puedes mirar una matriz y saber qué hace.

```
┌ 1  0 ┐   IDENTIDAD          e₁ → (1,0)   e₂ → (0,1)
└ 0  1 ┘   no toca nada       nada se mueve

┌ 2  0 ┐   ESCALADO           e₁ → (2,0)   e₂ → (0,3)
└ 0  3 ┘   x×2, y×3           estira horizontal y vertical

┌ 0 −1 ┐   ROTACIÓN 90°       e₁ → (0,1)   e₂ → (−1,0)
└ 1  0 ┘   antihorario        el eje x sube, el eje y va a la izquierda

┌ 1  1 ┐   CIZALLA (shear)    e₁ → (1,0)   e₂ → (1,1)
└ 0  1 ┘   inclina            e₁ quieto, e₂ se inclina a la derecha

┌ 1  0 ┐   PROYECCIÓN         e₁ → (1,0)   e₂ → (0,0)
└ 0  0 ┘   sobre el eje x     ★ e₂ COLAPSA al origen

┌ 1  2 ┐   COLAPSO            e₁ → (1,2)   e₂ → (2,4) = 2·(1,2)
└ 2  4 ┘   a una recta        ★ ambas columnas son la misma dirección
```

Las dos últimas marcadas con ★ son las importantes. **Algo se ha perdido.** Vectores distintos acaban en el mismo sitio, y la transformación no se puede deshacer. Eso es rango deficiente y es el Día 3. Hoy solo necesitas *verlo*.

### C.9 — Derivación: la matriz de rotación

Esto lo harás a mano en el tramo de papel. Aquí está el razonamiento para que lo verifiques después, no antes.

**Problema:** rotar todo el plano un ángulo θ en sentido antihorario. ¿Cuál es la matriz?

**Método:** por C.7, solo hace falta saber dónde acaban e₁ y e₂.

```
   e₁ = (1,0) está sobre el eje x, a distancia 1 del origen.
   Al rotarlo θ, sigue a distancia 1, con ángulo θ:

                    T(e₁) = (cos θ, sin θ)

   e₂ = (0,1) está a 90° de e₁.
   Al rotar, sigue a 90° de T(e₁), es decir con ángulo θ + 90°:

        cos(θ + 90°) = −sin θ
        sin(θ + 90°) =  cos θ

                    T(e₂) = (−sin θ, cos θ)
```

Ponlos en columnas:

```
         ┌ cos θ   −sin θ ┐
    R =  │                │
         └ sin θ    cos θ ┘
```

**Comprobación con θ = 90°:** cos 90° = 0, sin 90° = 1.

```
    R = ┌ 0  −1 ┐     ← coincide con C.8 ✓
        └ 1   0 ┘
```

**Definición de variables:**
- `θ` — ángulo de rotación, en radianes, positivo = antihorario
- las columnas son las imágenes de e₁ y e₂

**Dónde aparece más adelante.** Esta matriz, extendida a 3×3, es la parte `R` de los extrínsecos `[R|t]` de una cámara. Cuando en la semana 6 escribas `x = K[R|t]X`, esa R es esto mismo con un eje más. No la memorices: derívala.

### C.10 — Por qué esto importa en el pipeline

Cuatro conexiones, para que no estudies esto en el vacío:

1. **Intrínsecos K.** Es una matriz 3×3 que transforma coordenadas de cámara en píxeles. Sus columnas son imágenes de vectores base. Cuando la semana 6 te pregunte qué le pasa a K al hacer resize de la imagen, la respuesta sale de aquí.

2. **Rotación R.** La derivación de C.9, con tres ejes.

3. **Homografía H.** Una matriz 3×3 actuando sobre coordenadas homogéneas. Que sea *lineal en homogéneas* es precisamente lo que la hace tratable — y por eso la semana 6 empieza por coordenadas homogéneas.

4. **Capa densa.** `y = Wx + b`. La W es una matriz. La no linealidad de una red **no está en la capa**: está en la activación que viene después. Sin activación, apilar 10 capas densas equivale a una sola matriz — porque la composición de transformaciones lineales es lineal. Esa es una pregunta de entrevista real.

### C.11 — Errores comunes

| Error | Corrección |
|---|---|
| "Una matriz es una tabla de números" | Es una transformación. La tabla es cómo la escribes |
| "La multiplicación matriz-vector es filas por columnas" | Es *columnas escaladas por las coordenadas y sumadas*. Da lo mismo, pero la segunda te deja razonar y la primera no |
| Confundir el span con el conjunto de vectores | El span es infinito; los vectores son unos pocos |
| Olvidar que el span contiene el origen | Base de todo lo homogéneo que viene después |
| "Independencia = perpendicularidad" | Falso. (1,0) y (1,1) son independientes y no perpendiculares |
| "Base = base canónica" | La canónica es *una* base. Hay infinitas |
| Memorizar la matriz de rotación | Derívala desde e₁ y e₂ en 20 segundos, siempre |
| Creer que una traslación es lineal | **No lo es** — mueve el origen. Por eso existen las coordenadas homogéneas. Semana 6 |

---

## D. QUÉ DEBO MEMORIZAR

Solo esto. Seis cosas.

1. Un vector es algo que se puede sumar y escalar. Suma y escalado son las dos únicas operaciones.
2. **Span** = todas las combinaciones lineales. Siempre contiene el origen.
3. **Independencia lineal:** `Σcᵢvᵢ = 0` solo con todos los `cᵢ = 0`.
4. **Base** = independiente + genera todo. **Dimensión** = tamaño de la base.
5. **Las columnas de una matriz son las imágenes de los vectores base.** ← la del día
6. Las dos propiedades de linealidad: `T(v+w) = T(v)+T(w)` y `T(cv) = cT(v)`.

---

## E. QUÉ DEBO ENTENDER, NO MEMORIZAR

- **La derivación de C.7.** Que `T(v) = x·T(e₁) + y·T(e₂)` sale de aplicar las dos propiedades. Si entiendes esto, la definición de producto matriz-vector deja de ser arbitraria para siempre.
- **La derivación de la matriz de rotación.** No la fórmula: el procedimiento "¿dónde acaban e₁ y e₂?".
- **Por qué la cuadrícula se deforma uniformemente.** Es la consecuencia visual de las dos propiedades.
- **Por qué una traslación no es lineal.** Prepara la necesidad de coordenadas homogéneas.
- **Qué se pierde cuando las columnas son dependientes.** Es la intuición de rango deficiente que formalizas el día 3.

---

## F. PRÁCTICA

### Papel (2 h) — primero, sin código

**F.1 (30 min).** Para cada una de estas cuatro matrices: calcula a mano dónde van e₁ y e₂, dibuja el cuadrado unidad transformado, y escribe con palabras qué hace.

```
    A = ┌ 3  0 ┐     B = ┌ 1  2 ┐     C = ┌ 0  1 ┐     D = ┌ 2  1 ┐
        └ 0  1 ┘         └ 0  1 ┘         └ 1  0 ┘         └ 4  2 ┘
```

*(Pista sobre D: mira bien las columnas antes de dibujar.)*

**F.2 (25 min).** Deriva la matriz de rotación de C.9 tú mismo, sin mirar. Después verifícala con θ = 0°, θ = 90° y θ = 180°.

**F.3 (25 min).** Determina si cada terna es linealmente independiente, usando la definición formal (`Σcᵢvᵢ = 0`). No a ojo.

```
    (a)  (1,0,0), (0,1,0), (0,0,1)
    (b)  (1,2,3), (2,4,6), (1,1,1)
    (c)  (1,1,0), (0,1,1), (1,0,−1)
```

Para las dependientes, escribe explícitamente la combinación que da cero.

**F.4 (20 min).** Escribe con tus palabras, en media página: por qué las columnas de una matriz son las imágenes de los vectores base. Como si se lo explicaras a alguien que sabe multiplicar matrices pero nunca se lo ha preguntado.

**F.5 (20 min).** Demuestra que una traslación `T(v) = v + t` con `t ≠ 0` **no** es lineal. Encuentra cuál de las dos propiedades falla y da un contraejemplo numérico.

### Código (1,5 h) — después, para verificar

```python
import numpy as np
import matplotlib.pyplot as plt

def dibuja_transformacion(A, titulo):
    """Dibuja el cuadrado unidad, su imagen bajo A, y las columnas de A."""
    cuadrado = np.array([[0,1,1,0,0],
                         [0,0,1,1,0]])
    imagen = A @ cuadrado

    fig, ax = plt.subplots(figsize=(5,5))
    ax.plot(cuadrado[0], cuadrado[1], 'b--', label='original')
    ax.plot(imagen[0], imagen[1], 'r-', label='transformado')

    # las columnas de A = imagenes de e1 y e2
    ax.quiver(0, 0, A[0,0], A[1,0], color='g', angles='xy',
              scale_units='xy', scale=1, label='T(e1) = col 1')
    ax.quiver(0, 0, A[0,1], A[1,1], color='m', angles='xy',
              scale_units='xy', scale=1, label='T(e2) = col 2')

    ax.set_aspect('equal'); ax.grid(True); ax.legend()
    ax.set_title(f'{titulo}   det = {np.linalg.det(A):.2f}')
    ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5)
    plt.show()

# Las cuatro de F.1 — compara con tus dibujos a mano
dibuja_transformacion(np.array([[3.,0.],[0.,1.]]), 'A')
dibuja_transformacion(np.array([[1.,2.],[0.,1.]]), 'B')
dibuja_transformacion(np.array([[0.,1.],[1.,0.]]), 'C')
dibuja_transformacion(np.array([[2.,1.],[4.,2.]]), 'D')
```

**Añade tú:**

1. Verifica numéricamente que `A @ e1` es exactamente la primera columna de A. Para cinco matrices aleatorias.
2. Genera la matriz de rotación para θ = 0, 30, 45, 90, 180 grados con tu derivación. Anima el cuadrado unidad rotando.
3. Comprueba `T(v+w) == T(v)+T(w)` y `T(cv) == c·T(v)` numéricamente para una matriz aleatoria y vectores aleatorios. Usa `np.allclose`, no `==`.
4. **Intenta lo mismo con la traslación `T(v) = v + t`.** Observa cómo falla. Guarda el número.

---

## G. OUTPUT

Al terminar el día debes tener, verificable:

- [ ] Hoja de papel con los 4 cuadrados transformados dibujados a mano, cada uno con su descripción
- [ ] La derivación de la matriz de rotación, escrita por ti
- [ ] Las tres ternas de F.3 resueltas con la definición formal
- [ ] Media página explicando por qué las columnas son las imágenes de la base
- [ ] La demostración de que la traslación no es lineal
- [ ] `dia01_transformaciones.py` con las 4 gráficas y las 4 verificaciones numéricas
- [ ] Una línea en tu registro: qué te costó más hoy

---

## H. ACTIVE RECALL (1 h, en voz alta, en inglés, sin notas)

1. What is a vector, in the mathematician's sense?
2. What is the span of a set of vectors, and why does it always contain the origin?
3. State the formal definition of linear independence. Why is it preferable to the informal one?
4. What is a basis? What is dimension?
5. What are the two properties that define a linear transformation?
6. What do the columns of a matrix represent? Derive it.
7. Why is matrix-vector multiplication computed the way it is?
8. Derive the 2D rotation matrix from scratch.
9. Why is translation *not* a linear transformation?
10. If two columns of a matrix are multiples of each other, what happens to the plane?

---

## I. PREGUNTAS DE ENTREVISTA

**Básica**
1. What do the columns of a transformation matrix represent?
2. What does it mean for a set of vectors to be linearly dependent?

**Intermedia**
3. A camera rotation matrix R — where does it come from, and why is it orthogonal?
4. Why is a translation not representable as a matrix multiplication in Cartesian coordinates? What do we do about it?

**Avanzada**
5. If you stack ten dense layers with no activation between them, what do you get? Why?
6. Two columns of your 3×3 matrix are nearly parallel. What does that mean numerically, and why should you worry?

**System design**
7. In a vision pipeline you compose several transforms: image → camera → body → world. What does composition order mean geometrically, and what happens if you get it wrong?

---

## J. RESPUESTAS ESPERADAS

**1.** Las imágenes de los vectores base bajo la transformación. La columna j es `T(eⱼ)`. Consecuencia: puedes leer qué hace una matriz mirándola, sin multiplicar. Una respuesta fuerte deriva `T(v) = Σ xⱼ T(eⱼ)` en el sitio.

**2.** Que existe una combinación lineal no trivial que da cero — es decir, `Ac = 0` con `c ≠ 0`. Geométricamente: al menos uno de los vectores no amplía el span. Una respuesta fuerte menciona que esa ecuación es la misma que definirá el espacio nulo, y que por eso la dependencia lineal y el rango deficiente son el mismo fenómeno.

**3.** R viene de dónde van los ejes del frame original al aplicar la rotación: sus columnas son los ejes rotados. Es ortogonal (`RᵀR = I`, `det R = +1`) porque una rotación preserva longitudes y ángulos, y por tanto los ejes siguen siendo ortonormales tras rotar. Consecuencia práctica: `R⁻¹ = Rᵀ`, invertir una rotación es gratis. Una respuesta fuerte añade que en código conviene reortonormalizar cada cierto tiempo, porque el error numérico acumulado saca la matriz de SO(3).

**4.** Porque una transformación lineal fija el origen, y una traslación lo mueve. Formalmente falla la homogeneidad: `T(0) = t ≠ 0`. La solución es pasar a **coordenadas homogéneas**: añadir una dimensión y representar la traslación como una matriz 4×4 (o 3×3 en 2D) que sí es lineal en el espacio ampliado. Eso es exactamente por qué `[R|t]` funciona y por qué la semana 6 empieza ahí.

**5.** Una sola matriz. La composición de transformaciones lineales es lineal: `W₁₀···W₁ = W`. Toda la capacidad expresiva de una red profunda viene de las no linealidades entre capas, no de apilar matrices. Una respuesta fuerte lo conecta con el coste: has gastado 10× los parámetros para nada.

**6.** Que la matriz está cerca de ser singular. El determinante es casi cero, el número de condición es enorme, y resolver un sistema con ella amplifica el ruido de entrada. En una homografía estimada eso significa una configuración degenerada — por ejemplo puntos casi colineales — y la pose que salga será inestable aunque los residuos parezcan pequeños. Una respuesta fuerte dice que se detecta mirando la razón entre el mayor y el menor valor singular, no solo el determinante.

**7.** Componer transformaciones es multiplicar matrices, y **el orden importa porque no conmutan**: `AB ≠ BA`. La convención habitual es leer de derecha a izquierda — la transformación más a la derecha se aplica primero. Equivocarse produce un error silencioso: el pipeline corre, no lanza excepción, y la pose sale sistemáticamente mal. Una respuesta fuerte dice cómo se detecta: proyectar puntos conocidos y mirar el error de reproyección, o comprobar con una configuración sintética de ground truth conocido.

---

## K. RED FLAGS

Respuestas que demuestran que no lo has entendido:

- **"Una matriz es una tabla de números que multiplicas por filas."** Describe el mecanismo sin el concepto. No podrás razonar sobre nada geométrico.
- **"Independientes significa perpendiculares."** Confunde independencia con ortogonalidad. Son cosas distintas y ambas aparecen más adelante.
- **Recitar la matriz de rotación sin poder derivarla.** Delata memorización. La pregunta de seguimiento ("¿y en 3D alrededor del eje y?") te hunde.
- **"La traslación es lineal, es una matriz."** Lo es en homogéneas, no en cartesianas. Decirlo sin la distinción demuestra que has aprendido `[R|t]` como receta.
- **"Diez capas densas son más expresivas que una."** Error conceptual sobre qué aporta la no linealidad. Es de las que se preguntan para descartar.
- **"El determinante mide el tamaño de la matriz."** No. Mide el factor de cambio de área/volumen, con signo.
- **No poder decir qué se pierde cuando dos columnas son dependientes.** Es el precursor directo de rango deficiente, de configuraciones degeneradas en RANSAC y de por qué una homografía puede ser basura con residuos bajos.
