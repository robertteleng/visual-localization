"""
Day 1 — The matrix as a linear transformation.

This file is VERIFICATION, not discovery.
Don't touch it until F.1-F.5 are done on paper.

Given: draw_transformation() — it comes with the day's material.
Yours to write: everything else.
"""

import numpy as np
import matplotlib.pyplot as plt

# Unit square, closed (last point repeats the first).
UNIT_SQUARE = np.array(
    [
        [0.0, 1.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 1.0, 0.0],
    ]
)


def draw_transformation(A, title):
    """Draw the unit square, its image under A, and the columns of A.

    Look at the green and magenta arrows: they are T(e1) and T(e2) —
    that is, literally the columns of A. The fact that they line up with
    the sides of the red figure is the whole content of the day.
    """
    image = A @ UNIT_SQUARE

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(UNIT_SQUARE[0], UNIT_SQUARE[1], "b--", label="original")
    ax.plot(image[0], image[1], "r-", label="transformed")

    # the columns of A = images of e1 and e2
    ax.quiver(0, 0, A[0, 0], A[1, 0], color="g", angles="xy",
              scale_units="xy", scale=1, label="T(e1) = col 1")
    ax.quiver(0, 0, A[0, 1], A[1, 1], color="m", angles="xy",
              scale_units="xy", scale=1, label="T(e2) = col 2")

    ax.set_aspect("equal")
    ax.grid(True)
    ax.legend()
    ax.set_title(f"{title}   det = {np.linalg.det(A):.2f}")
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    plt.show()


# ---------------------------------------------------------------------------
# F.1 — the four matrices. Compare against your hand drawings.
# ---------------------------------------------------------------------------

draw_transformation(np.array([[3.0, 0.0], [0.0, 1.0]]), "A")
draw_transformation(np.array([[1.0, 2.0], [0.0, 1.0]]), "B")
draw_transformation(np.array([[0.0, 1.0], [1.0, 0.0]]), "C")
draw_transformation(np.array([[2.0, 1.0], [4.0, 2.0]]), "D")


# ---------------------------------------------------------------------------
# YOUR TURN — the four items from the material.
#
# Rule: write down what you expect to happen first. Then run it.
# If it surprises you, you hadn't understood it — and that's information.
# ---------------------------------------------------------------------------

# (1) Verify numerically that `A @ e1` is exactly the first column of A.
#     For five random matrices.
#
#     Hints: np.random.default_rng(0) so it's reproducible.
#            What do you compare against? Think before you type ==.


# (2) Build the rotation matrix for theta = 0, 30, 45, 90, 180 degrees
#     using YOUR derivation (the one from F.2, not a copied formula).
#     Animate the unit square rotating.
#
#     Hints: np.deg2rad. For the animation,
#            from matplotlib.animation import FuncAnimation.
#     Once you have it: check R.T @ R and np.linalg.det(R).
#     Whatever comes out is an interview question — why?


# (3) Check `T(v+w) == T(v)+T(w)` and `T(cv) == c*T(v)` numerically
#     for a random matrix and random vectors.
#     Use np.allclose, not ==.
#
#     Hint: why not ==? If you don't know, try it with == and look.


# (4) Try the same with the translation T(v) = v + t.
#     Watch it fail. KEEP THE NUMBER.
#
#     Hints: define T as a function, not as a matrix.
#            When it fails, don't stop at the False:
#            subtract the two sides and look at what's left.
#            That number is not random.
