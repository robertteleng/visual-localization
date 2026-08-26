"""
Día 1 — La matriz como transformación lineal.

Este fichero es VERIFICACIÓN, no descubrimiento.
No lo ejecutes hasta haber hecho F.1–F.5 en papel.

Uso:
    python day01_transformations.py           # todo
    python day01_transformations.py --f1      # solo las 4 matrices de F.1
    python day01_transformations.py --checks  # solo verificaciones numéricas
    python day01_transformations.py --anim    # animación de la rotación
"""

import argparse

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

RNG = np.random.default_rng(0)

# Cuadrado unidad, cerrado (el último punto repite el primero).
UNIT_SQUARE = np.array(
    [
        [0.0, 1.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 1.0, 0.0],
    ]
)


# ---------------------------------------------------------------------------
# Dibujo
# ---------------------------------------------------------------------------


def draw_transformation(A, titulo, ax=None):
    """Dibuja el cuadrado unidad, su imagen bajo A, y las columnas de A.

    Las flechas verde y magenta son T(e1) y T(e2) — es decir, literalmente
    las columnas de A. Que coincidan con los lados de la figura roja
    es el contenido entero del día.
    """
    propio = ax is None
    if propio:
        _, ax = plt.subplots(figsize=(5, 5))

    imagen = A @ UNIT_SQUARE

    ax.plot(UNIT_SQUARE[0], UNIT_SQUARE[1], "b--", lw=1.2, label="original")
    ax.plot(imagen[0], imagen[1], "r-", lw=1.8, label="transformado")
    ax.quiver(0, 0, A[0, 0], A[1, 0], color="g", angles="xy",
              scale_units="xy", scale=1, label="T(e1) = col 1")
    ax.quiver(0, 0, A[0, 1], A[1, 1], color="m", angles="xy",
              scale_units="xy", scale=1, label="T(e2) = col 2")

    det = np.linalg.det(A)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_title(f"{titulo}   det = {det:.2f}")
    ax.legend(fontsize=7, loc="best")

    if propio:
        plt.tight_layout()
        plt.show()
    return ax


def f1_the_four():
    """F.1 — compara con tus dibujos a mano ANTES de mirar esto."""
    casos = [
        (np.array([[3.0, 0.0], [0.0, 1.0]]), "A  estira x×3"),
        (np.array([[1.0, 2.0], [0.0, 1.0]]), "B  cizalla"),
        (np.array([[0.0, 1.0], [1.0, 0.0]]), "C  refleja en y=x"),
        (np.array([[2.0, 1.0], [4.0, 2.0]]), "D  colapso ★"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(10, 10))
    for (A, titulo), ax in zip(casos, axes.ravel()):
        draw_transformation(A, titulo, ax=ax)
    fig.suptitle("F.1 — det = 0 significa que el área colapsó", fontsize=13)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------------------
# Rotación — derivada, no memorizada
# ---------------------------------------------------------------------------


def rotation(theta):
    """R(theta), construida poniendo T(e1) y T(e2) en columnas.

        e1 = (1,0)  --rota θ-->  (cos θ, sin θ)
        e2 = (0,1)  --rota θ-->  (-sin θ, cos θ)

    Nota que está escrita como column_stack de las dos imágenes,
    no como una fórmula recordada. Esa es la diferencia.
    """
    c, s = np.cos(theta), np.sin(theta)
    T_e1 = np.array([c, s])
    T_e2 = np.array([-s, c])
    return np.column_stack([T_e1, T_e2])


def anima_rotation():
    """El cuadrado unidad rotando de 0 a 360°."""
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.plot(UNIT_SQUARE[0], UNIT_SQUARE[1], "b--", lw=1, alpha=0.4)

    (linea,) = ax.plot([], [], "r-", lw=2)
    q1 = ax.quiver(0, 0, 1, 0, color="g", angles="xy", scale_units="xy", scale=1)
    q2 = ax.quiver(0, 0, 0, 1, color="m", angles="xy", scale_units="xy", scale=1)

    def frame(i):
        th = np.deg2rad(i * 3)
        R = rotation(th)
        img = R @ UNIT_SQUARE
        linea.set_data(img[0], img[1])
        q1.set_UVC(R[0, 0], R[1, 0])
        q2.set_UVC(R[0, 1], R[1, 1])
        ax.set_title(f"θ = {i * 3}°")
        return linea, q1, q2

    _anim = FuncAnimation(fig, frame, frames=120, interval=50, blit=False)
    plt.show()


# ---------------------------------------------------------------------------
# Verificaciones numéricas
# ---------------------------------------------------------------------------


def check_columnas_son_imagenes(n=5):
    """(1) A @ e_j ES la columna j de A. Para n matrices aleatorias."""
    print("\n[1] ¿A @ e_j == columna j de A?")
    e1, e2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    for k in range(n):
        A = RNG.normal(size=(2, 2))
        ok1 = np.allclose(A @ e1, A[:, 0])
        ok2 = np.allclose(A @ e2, A[:, 1])
        print(f"    matriz {k}:  e1 -> {ok1}   e2 -> {ok2}")
    print("    Conclusión: la columna j no *representa* T(e_j). ES T(e_j).")


def check_rotacion_conocidas():
    """(2) La rotación derivada contra los casos que sabes de memoria."""
    print("\n[2] Rotación derivada vs. valores conocidos")
    esperados = {
        0: np.array([[1.0, 0.0], [0.0, 1.0]]),
        90: np.array([[0.0, -1.0], [1.0, 0.0]]),
        180: np.array([[-1.0, 0.0], [0.0, -1.0]]),
    }
    for grados, esperado in esperados.items():
        R = rotation(np.deg2rad(grados))
        print(f"    θ={grados:3d}°  coincide: {np.allclose(R, esperado)}")

    print("\n    Propiedades de toda rotación:")
    for grados in (0, 30, 45, 90, 180):
        R = rotation(np.deg2rad(grados))
        ortogonal = np.allclose(R.T @ R, np.eye(2))
        det_uno = np.isclose(np.linalg.det(R), 1.0)
        inversa_es_traspuesta = np.allclose(np.linalg.inv(R), R.T)
        print(f"    θ={grados:3d}°  RᵀR=I: {ortogonal}   det=+1: {det_uno}"
              f"   R⁻¹=Rᵀ: {inversa_es_traspuesta}")
    print("    Por eso invertir una rotación es gratis. (Pregunta de entrevista.)")


def check_linealidad():
    """(3) Las dos propiedades, numéricamente. np.allclose, no ==."""
    print("\n[3] ¿Es v -> A@v lineal?")
    A = RNG.normal(size=(2, 2))
    v, w = RNG.normal(size=2), RNG.normal(size=2)
    c = float(RNG.normal())

    aditiva = np.allclose(A @ (v + w), A @ v + A @ w)
    homogenea = np.allclose(A @ (c * v), c * (A @ v))
    origen = np.allclose(A @ np.zeros(2), np.zeros(2))

    print(f"    T(v+w) == T(v)+T(w) : {aditiva}")
    print(f"    T(cv)  == c·T(v)    : {homogenea}")
    print(f"    T(0)   == 0         : {origen}")


def check_traslacion_no_es_lineal():
    """(4) La traslación falla. Guarda el número — ese es el punto."""
    print("\n[4] ¿Es v -> v + t lineal?  (t != 0)")
    t = np.array([3.0, -1.0])

    def T(v):
        return v + t

    v, w = RNG.normal(size=2), RNG.normal(size=2)
    c = float(RNG.normal())

    izq_ad, der_ad = T(v + w), T(v) + T(w)
    izq_ho, der_ho = T(c * v), c * T(v)

    print(f"    T(v+w) = {izq_ad}")
    print(f"    T(v)+T(w) = {der_ad}")
    print(f"    ¿iguales? {np.allclose(izq_ad, der_ad)}   "
          f"desfase = {der_ad - izq_ad}   <-- es exactamente t")
    print(f"\n    T(cv) = {izq_ho}")
    print(f"    c·T(v) = {der_ho}")
    print(f"    ¿iguales? {np.allclose(izq_ho, der_ho)}")
    print(f"\n    T(0) = {T(np.zeros(2))}  != 0   <-- falla la homogeneidad")
    print("    Fallan LAS DOS, y ambas por lo mismo: el origen se movió.")
    print("    Por eso existen las coordenadas homogéneas. Semana 6.")


def check_columnas_dependientes():
    """Extra: qué se pierde cuando las columnas son múltiplos.

    Precursor del rango deficiente (día 3) y de las configuraciones
    degeneradas en RANSAC (semana 7).
    """
    print("\n[extra] D = [[2,1],[4,2]] — columnas dependientes")
    D = np.array([[2.0, 1.0], [4.0, 2.0]])
    print(f"    det = {np.linalg.det(D):.2e}   (el área colapsa a cero)")

    u = np.array([1.0, 0.0])
    v = np.array([-1.0, 2.0])
    print(f"    D @ {u} = {D @ u}")
    print(f"    D @ {v} = {D @ v}")
    print("    Dos vectores distintos, misma imagen -> no se puede deshacer.")

    s = np.linalg.svd(D, compute_uv=False)
    print(f"    valores singulares: {s}")
    print(f"    número de condición: {s[0] / s[1]:.2e}  (infinito en la práctica)")
    print("    El plano entero se aplastó sobre la recta y = 2x.")


# ---------------------------------------------------------------------------


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--f1", action="store_true", help="solo las 4 matrices de F.1")
    p.add_argument("--checks", action="store_true", help="solo verificaciones")
    p.add_argument("--anim", action="store_true", help="animación de la rotación")
    args = p.parse_args()

    hacer_todo = not (args.f1 or args.checks or args.anim)

    if args.checks or hacer_todo:
        print("=" * 66)
        print("Día 1 — verificación numérica")
        print("=" * 66)
        check_columnas_son_imagenes()
        check_rotacion_conocidas()
        check_linealidad()
        check_traslacion_no_es_lineal()
        check_columnas_dependientes()
        print()

    if args.f1 or hacer_todo:
        f1_the_four()

    if args.anim or hacer_todo:
        anima_rotation()


if __name__ == "__main__":
    main()
