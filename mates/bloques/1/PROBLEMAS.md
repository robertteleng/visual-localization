# Bloque 1 · Vectores, matrices y transformaciones

Va con 3Blue1Brown, capítulos 1 a 5.

**Todo a mano, con lápiz.** Números pequeños a propósito: si necesitas
calculadora, te has salido del ejercicio. Después verificas con numpy —
nunca antes.

Cuando termines, foto de la hoja y me la enseñas.

---

## 1 · La matriz es la transformación

Esta es la idea que sostiene todo el bloque.

```
A = | 3   1 |
    | 0   2 |
```

**1.1** ¿Dónde acaba `e₁ = (1,0)`? ¿Y `e₂ = (0,1)`? Léelo de la matriz sin
multiplicar, y explica en una frase por qué se puede leer.

**1.2** Dibuja el cuadrado unidad —vértices `(0,0)`, `(1,0)`, `(1,1)`,
`(0,1)`— y dibuja dónde va después de aplicar `A`.

**1.3** Aplica `A` al vector `(2, -1)`. Primero a mano con la fórmula.
Luego otra vez pensándolo como *"dos veces donde va `e₁`, menos una vez
donde va `e₂`"*. Tienen que salir lo mismo.

**1.4** Inventa una matriz 2×2 que **rote 90° en sentido antihorario**.
Pista: solo tienes que decidir dónde van `e₁` y `e₂`, y escribirlos como
columnas.

---

## 2 · Composición

**2.1** Con la `A` de arriba y

```
B = | 0  -1 |
    | 1   0 |
```

calcula `AB` y `BA` a mano. **No salen iguales.**

**2.2** Explica geométricamente por qué son distintas. ¿Qué hace `B`?
¿Qué significa "primero `B` y luego `A`" frente a lo contrario?

**2.3** Un vector cualquiera, di `(1,1)`. Aplícale `B` y luego `A`.
Después aplícale `AB` directamente. Comprueba que coinciden — y di cuál
de las dos matrices actúa **primero** cuando escribes `AB·v`.

---

## 3 · Determinante

**3.1** Calcula `det(A)` y `det(B)`. Interpreta cada uno como **factor de
área**: ¿el cuadrado unidad crece, encoge o se queda igual?

**3.2** Verifica `det(AB) = det(A)·det(B)` con tus resultados del
ejercicio 2.

**3.3** Escribe una matriz 2×2 con determinante **negativo**. Dibuja qué
le hace al cuadrado unidad y di qué significa el signo.

**3.4**

```
C = | 2   4 |
    | 1   2 |
```

Calcula `det(C)`. Dibuja dónde van `e₁` y `e₂`. **¿Qué le ha pasado al
plano?** Esta es la pregunta importante del bloque.

---

## 4 · Espacio nulo

Sigue con la `C` de arriba.

**4.1** Encuentra un vector `v ≠ 0` tal que `Cv = 0`. Resuelve el sistema
a mano.

**4.2** ¿Cuántos vectores así hay? Descríbelos.

**4.3** Relaciona 4.1 con 3.4: ¿qué tiene que ver el determinante cero con
que exista un vector no nulo que va a parar al origen?

**4.4** ¿Tiene `A` un espacio nulo no trivial? Contesta **sin calcular**,
solo mirando su determinante.

---

## 5 · La conexión con lo tuyo

**5.1** En `aria-core` y en cualquier sistema de visión aparece `Ax = 0`
constantemente — la DLT, la homografía, la matriz esencial. En todos, la
solución que se busca es un vector del espacio nulo.

Con lo del ejercicio 4: **¿por qué la solución de `Ax = 0` nunca es única?**
¿Y qué restricción extra habría que poner para que lo fuera?

*(Esta última la vas a ver resuelta en las transparencias de Stachniss,
en `Ax=0 via SVD`. Contéstala ahora con lo que sabes, y compara después.)*

---

## Verificación

Cuando estén todos hechos **a mano**, y no antes:

```python
import numpy as np
A = np.array([[3,1],[0,2]])
B = np.array([[0,-1],[1,0]])
C = np.array([[2,4],[1,2]])
# comprueba: A@B, B@A, np.linalg.det(...), scipy.linalg.null_space(C)
```

Lo que no coincida es lo que hay que mirar.

## Cerrado cuando

- [ ] Sé leer de una matriz dónde va cada vector base, sin multiplicar
- [ ] Sé explicar por qué `AB ≠ BA` en términos geométricos
- [ ] Sé qué mide el determinante, y qué significa que sea 0 o negativo
- [ ] Sé encontrar el espacio nulo de una 2×2 y decir cuándo es no trivial
- [ ] Sé por qué `Ax = 0` no tiene solución única
