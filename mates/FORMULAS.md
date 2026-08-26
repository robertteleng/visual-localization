# Hoja de fórmulas

Para tener a la vista, no para estudiar. Una cara.

## Matriz 2×2

Las **columnas** son dónde van los vectores base.

```
A = | a  b |     e₁ = (1,0) → (a, c)
    | c  d |     e₂ = (0,1) → (b, d)

A·v = | a  b | | x |  =  x·(a,c) + y·(b,d)
      | c  d | | y |
```

Un producto matriz-vector es **una combinación de las columnas**.

## Composición

`AB·v` significa: primero `B`, después `A`. Se lee de derecha a izquierda.

`AB ≠ BA`. El orden de las transformaciones importa.

## Determinante

```
det | a  b |  =  ad − bc
    | c  d |
```

| Valor | Significado |
|---|---|
| `det = 2` | las áreas se duplican |
| `det = 1` | área intacta — rotaciones |
| `det = 0` | **el plano colapsa a una recta o a un punto** |
| `det < 0` | se invierte la orientación, como un espejo |

`det(AB) = det(A)·det(B)`

`det = 0` ⟺ no hay inversa ⟺ existe espacio nulo no trivial

## Espacio nulo

```
null(A) = { v : Av = 0 }
```

El `0` siempre está. Si hay **algo más**, `det(A) = 0`.

Y al revés: si `det(A) = 0`, hay infinitos vectores que van al origen —
toda una recta o todo un plano.

## Por qué importa en visión

`Ax = 0` es la forma de la DLT, la homografía y la matriz esencial.

Si `x` es solución, `2x` también, y `−x` también. **Nunca hay solución
única.** Por eso siempre se añade la restricción `‖x‖ = 1`, y por eso la
SVD es la herramienta: la última columna de `V` da exactamente ese vector.

## Producto escalar

```
u·v = u₁v₁ + u₂v₂ = ‖u‖‖v‖cos θ
```

`u·v = 0` ⟺ perpendiculares.

## Rotación de θ

```
R = | cos θ   −sen θ |      det(R) = 1
    | sen θ    cos θ |      R⁻¹ = Rᵀ
```

Que la inversa sea la transpuesta es lo que hace baratas las rotaciones, y
reaparece en SO(3) y en toda la geometría 3D.
