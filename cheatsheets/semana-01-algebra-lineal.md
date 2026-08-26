# Semana 1 — Álgebra lineal: fundamentos

> **Hoja de repaso.** Definiciones, fórmulas finales y criterios. **No hay derivaciones**
> — esas van en papel, según la regla de oro. Esto es para el recall del viernes y el
> repaso del sábado.

---

## Día 1 · Vectores, span, base, la matriz como transformación

**Vector** (sentido formal): elemento de un espacio vectorial — un conjunto cerrado bajo
suma y bajo producto por escalar, con sus axiomas. Ni "flecha" ni "lista de números": esas
son *representaciones* en una base concreta.

**Combinación lineal** de `v₁…vₙ`: `a₁v₁ + … + aₙvₙ` con `aᵢ` escalares.

**Span**: el conjunto de todas las combinaciones lineales. Siempre contiene el origen
(tomando todos los `aᵢ = 0`).

**Independencia lineal** (definición formal): `v₁…vₙ` son independientes si
`a₁v₁ + … + aₙvₙ = 0` ⟹ todos los `aᵢ = 0`.
Preferible a "ninguno es combinación de los otros" porque es verificable directamente:
resuelves el sistema homogéneo y miras si hay solución no trivial.

**Base**: conjunto independiente que genera el espacio. **Dimensión**: cardinal de
cualquier base (todas tienen el mismo).

**Transformación lineal** — las dos propiedades que la definen:
- `T(u + v) = T(u) + T(v)`
- `T(av) = a·T(v)`

Consecuencia inmediata: `T(0) = 0`. Por eso **la traslación no es lineal** (mueve el origen);
es afín. Y por eso las coordenadas homogéneas existen — semana 6.

**La matriz ES la transformación.** Las columnas de `A` son las imágenes de los vectores
de la base: la columna `j` es `T(eⱼ)`. Leer una matriz = leer adónde van `e₁, e₂, …`.

**Rotación 2D** (resultado final; la derivación desde `e₁`, `e₂` va en papel):

```
R(θ) = ⎡cos θ   −sin θ⎤
       ⎣sin θ    cos θ⎦
```

---

## Día 2 · Producto matricial, inversa, determinante

**Producto = composición.** `(AB)v = A(Bv)`: primero actúa `B`, luego `A`. De ahí que
**`AB ≠ BA`** en general — componer rotación y escalado en distinto orden da resultados
distintos.

**Inversa**: `A⁻¹A = AA⁻¹ = I`. Existe ⟺ `det(A) ≠ 0` ⟺ rango completo ⟺ espacio nulo
trivial ⟺ columnas independientes. (Todas son la misma condición dicha de formas distintas.)

**Determinante**: factor de escala del área (2D) / volumen (3D), **con signo**.
- `det > 0` → preserva orientación
- `det < 0` → la invierte (reflexión)
- **`det = 0` → colapsa dimensión.** La transformación aplasta el espacio a un subespacio
  de dimensión menor. Información destruida ⟹ no hay inversa.

**Propiedad clave:** `det(AB) = det(A)·det(B)`. Coherente con la lectura geométrica: escalas
de área que se multiplican al componer.

| Determinante | Qué le pasa al cuadrado unidad |
|---|---|
| `det = 2` | Área ×2, orientación intacta |
| `det = 1` | Área intacta (rotación, cizalla) |
| `det = 0` | Colapsa a segmento o punto |
| `det = −1` | Área intacta, orientación invertida |

---

## Día 3 · Los cuatro subespacios, rango, espacio nulo

Para `A` de tamaño `m × n`:

| Subespacio | Definición | Vive en | Dimensión |
|---|---|---|---|
| Espacio columna (imagen) | span de las columnas | `ℝᵐ` | `r` |
| Espacio nulo (kernel) | `{x : Ax = 0}` | `ℝⁿ` | `n − r` |
| Espacio fila | span de las filas | `ℝⁿ` | `r` |
| Nulo por la izquierda | `{y : Aᵀy = 0}` | `ℝᵐ` | `m − r` |

**Rango `r`**: dimensión del espacio columna = dimensión del espacio fila (son iguales
siempre — el rango por filas y por columnas coinciden).

**Teorema rango-nulidad**: `rango(A) + dim(nulo(A)) = n` (número de **columnas**).
Lo que dice de verdad: cada dimensión de la entrada o sobrevive a la transformación
(cuenta para el rango) o se aplasta a cero (cuenta para el nulo). No hay tercera opción.

**Rango deficiente** (`r < min(m,n)`): la transformación colapsa dimensiones. El espacio
nulo te dice *exactamente qué direcciones* desaparecen — son las que `A` manda al 0.

> **Por qué importa aquí:** en la semana 7, la matriz `A` de la DLT tiene rango deficiente
> a propósito, y la solución que buscas vive en su espacio nulo. Este día es el cimiento.

---

## Día 4 · Ortogonalidad, proyección, normas

**Producto escalar**: `u·v = uᵀv = ‖u‖‖v‖cos θ`. Es la operación base de una capa densa
(cada neurona es un producto escalar + sesgo) y de la comparación de descriptores.

**Ortogonalidad**: `u·v = 0`. En dimensión alta, dos vectores aleatorios son *casi siempre*
casi ortogonales — dato que reaparece en la semana 8 al hablar de espacios de descriptores.

**Proyección sobre un vector** `u`:
```
proj_u(v) = (u·v / u·u) · u
```

**Proyección sobre un subespacio** con base en las columnas de `U`:
```
proj_U(v) = U(UᵀU)⁻¹Uᵀ v
```
Si las columnas son ortonormales, `UᵀU = I` y se reduce a `UUᵀv`.

**Similitud coseno**: `cos θ = (u·v)/(‖u‖‖v‖)`. Mide *dirección*, ignora magnitud — por eso
se usa con descriptores: importa el patrón, no la intensidad.

**Normas:**

| Norma | Fórmula | Se usa en |
|---|---|---|
| L1 (Manhattan) | `Σ|xᵢ|` | Regularización dispersa (semana 4) |
| L2 (euclídea) | `√(Σxᵢ²)` | Descriptores float: SIFT (semana 7) |
| Hamming | nº de bits distintos | Descriptores binarios: ORB (semana 7) |

**Por qué Hamming con ORB:** el descriptor es binario, y contar bits distintos es un XOR +
popcount — una instrucción de CPU. Barato en embarcado. L2 sobre floats es órdenes de
magnitud más caro.

---

## Día 5 · Mínimos cuadrados, pseudoinversa, `Ax = 0`

### Sistema sobredeterminado `Ax = b` (`m > n`, sin solución exacta)

**Ecuaciones normales:** `AᵀA x̂ = Aᵀb`  ⟹  `x̂ = (AᵀA)⁻¹Aᵀ b`

**Pseudoinversa:** `A⁺ = (AᵀA)⁻¹Aᵀ` (cuando `A` tiene rango completo por columnas).

**Por qué es una proyección:** `x̂` minimiza `‖Ax − b‖²`. El residuo `b − Ax̂` es ortogonal
al espacio columna de `A` — que es justo la condición `Aᵀ(b − Ax̂) = 0`, o sea las
ecuaciones normales. `Ax̂` es la proyección ortogonal de `b` sobre el espacio columna.

**Fragilidad ante outliers:** el error va al **cuadrado**, así que un punto lejano domina
la suma y arrastra el ajuste. Esta es la razón exacta de que RANSAC exista (semana 7).

### Sistema homogéneo `Ax = 0` con `‖x‖ = 1`

**Es otro problema.** `x = 0` siempre es solución y es inútil, por eso se impone `‖x‖ = 1`.
Las ecuaciones normales **no sirven**: no hay `b` al que proyectar; buscas el espacio nulo,
no una proyección.

**Solución:** el vector singular derecho asociado al **menor** valor singular de `A`
(semana 2, día 4). Es el `x` unitario que minimiza `‖Ax‖`.

> **Este es el puente.** La DLT de la homografía (semana 7) es exactamente un `Ax = 0`.
> Si el día 5 de esta semana y el día 4 de la semana 2 no encajan, la semana 7 no ocurre.

| Problema | Forma | Solución |
|---|---|---|
| Sobredeterminado | `Ax ≈ b` | Ecuaciones normales / pseudoinversa |
| Homogéneo | `Ax = 0`, `‖x‖=1` | Último vector singular derecho (SVD) |

---

## Recall — viernes, en voz alta, en inglés, sin notas

1. Why does a matrix *be* a linear transformation rather than just represent one?
2. What does the determinant measure, and what does det = 0 imply?
3. What is the null space and what does rank deficiency mean geometrically?
4. State the rank-nullity theorem and explain what it actually says.
5. What is an orthogonal projection and how do you compute it?
6. Why is the least-squares solution a projection, and why doesn't that work for `Ax = 0`?

---

## Errores caros

- **Confundir "no lineal" con "no afín".** La traslación no es lineal porque mueve el
  origen. Es afín. Coordenadas homogéneas la convierten en lineal en dimensión superior.
- **Creer que `det = 0` significa "matriz pequeña".** Significa colapso dimensional.
- **Aplicar ecuaciones normales a `Ax = 0`.** Da `x = 0`. Problema distinto, herramienta
  distinta.
- **Olvidar que rango-nulidad cuenta columnas** (`n`), no filas.
- **Comparar descriptores binarios con L2.** Funciona numéricamente, pero desperdicia la
  ventaja de coste que justifica usar ORB.
