"""
Visualizador dinámico del Producto Escalar y Producto Vectorial.

Muestra en dos paneles interactivos con sliders:
  1. Panel Izquierdo: Producto Escalar (u · v = ||u|| ||v|| cos θ) y proyección ortogonal.
  2. Panel Derecho: Producto Vectorial (u × v = ||u|| ||v|| sin θ n) con el paralelogramo y vector normal.

Uso:
  python day01/interactive_products.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Polygon


def main():
    fig = plt.figure(figsize=(14, 7))
    fig.canvas.manager.set_window_title("Geometría Dinámica: Producto Escalar y Vectorial")

    # Ajustamos layout para dejar espacio abajo a los sliders
    plt.subplots_adjust(left=0.08, bottom=0.25, right=0.95, top=0.90, wspace=0.3)

    # Subplots
    ax_dot = fig.add_subplot(1, 2, 1)
    ax_cross = fig.add_subplot(1, 2, 2)

    # Estado inicial
    init_mag_u = 2.5
    init_mag_v = 2.0
    init_theta_deg = 45.0

    def get_vectors(mag_u, mag_v, theta_deg):
        u = np.array([mag_u, 0.0])
        theta_rad = np.deg2rad(theta_deg)
        v = np.array([mag_v * np.cos(theta_rad), mag_v * np.sin(theta_rad)])
        return u, v, theta_rad

    def draw_plots(mag_u, mag_v, theta_deg):
        ax_dot.clear()
        ax_cross.clear()

        u, v, theta_rad = get_vectors(mag_u, mag_v, theta_deg)
        cos_th = np.cos(theta_rad)
        sin_th = np.sin(theta_rad)

        dot_val = np.dot(u, v)
        cross_mag = np.linalg.norm(np.cross(np.append(u, 0), np.append(v, 0)))
        cross_z = u[0] * v[1] - u[1] * v[0]

        # ==========================
        # 1. PRODUCTO ESCALAR (DOT)
        # ==========================
        proj_len = mag_v * cos_th
        proj_v = np.array([proj_len, 0.0])

        ax_dot.set_title(
            f"PRODUCTO ESCALAR (Escalar / Número)\n"
            f"u · v = ‖u‖ ‖v‖ cos({theta_deg:.0f}°) = {dot_val:+.2f}",
            fontsize=11,
            fontweight="bold",
        )

        # Ejes y rejilla
        ax_dot.axhline(0, color="gray", lw=0.8, alpha=0.5)
        ax_dot.axvline(0, color="gray", lw=0.8, alpha=0.5)
        ax_dot.grid(True, linestyle="--", alpha=0.4)

        # Proyección punteada
        ax_dot.plot([v[0], proj_v[0]], [v[1], proj_v[1]], "y--", lw=1.5, label="Línea de proyección")

        # Vector proyección (sombra)
        ax_dot.quiver(
            0, 0, proj_v[0], proj_v[1],
            color="goldenrod", angles="xy", scale_units="xy", scale=1,
            width=0.015, label=f"Proyección de v sobre u ({proj_len:+.2f})"
        )

        # Vectores u y v
        ax_dot.quiver(0, 0, u[0], u[1], color="dodgerblue", angles="xy", scale_units="xy", scale=1, width=0.012, label=f"u (‖u‖={mag_u:.1f})")
        ax_dot.quiver(0, 0, v[0], v[1], color="crimson", angles="xy", scale_units="xy", scale=1, width=0.012, label=f"v (‖v‖={mag_v:.1f})")

        # Arco de ángulo
        arc_angles = np.linspace(0, theta_rad, 40)
        ax_dot.plot(0.5 * np.cos(arc_angles), 0.5 * np.sin(arc_angles), "k-", lw=1.2)
        ax_dot.text(0.6 * np.cos(theta_rad / 2), 0.6 * np.sin(theta_rad / 2), f"θ={theta_deg:.0f}°", fontsize=10)

        # Caja de estado
        sign_txt = "Positivo (>0): Cooperan" if dot_val > 0.05 else ("Cero (0): Ortogonales 90°" if abs(dot_val) <= 0.05 else "Negativo (<0): Opuestos")
        color_box = "lightgreen" if dot_val > 0.05 else ("lightyellow" if abs(dot_val) <= 0.05 else "salmon")
        ax_dot.text(
            0.05, 0.05,
            f"cos(θ) = {cos_th:+.3f}\nLongitud sombra = {proj_len:+.2f}\nEstado: {sign_txt}",
            transform=ax_dot.transAxes,
            bbox=dict(boxstyle="round,pad=0.5", facecolor=color_box, alpha=0.3)
        )

        ax_dot.set_xlim(-4, 4)
        ax_dot.set_ylim(-4, 4)
        ax_dot.set_aspect("equal")
        ax_dot.legend(loc="upper left", fontsize=8)

        # ==========================
        # 2. PRODUCTO VECTORIAL (CROSS)
        # ==========================
        ax_cross.set_title(
            f"PRODUCTO VECTORIAL (Vector / Área)\n"
            f"‖u × v‖ = ‖u‖ ‖v‖ |sin({theta_deg:.0f}°)| = Área = {cross_mag:.2f} u²",
            fontsize=11,
            fontweight="bold",
        )

        ax_cross.axhline(0, color="gray", lw=0.8, alpha=0.5)
        ax_cross.axvline(0, color="gray", lw=0.8, alpha=0.5)
        ax_cross.grid(True, linestyle="--", alpha=0.4)

        # Paralelogramo (Área)
        poly_pts = np.array([[0, 0], [u[0], u[1]], [u[0] + v[0], u[1] + v[1]], [v[0], v[1]]])
        poly = Polygon(poly_pts, closed=True, facecolor="mediumseagreen", edgecolor="green", alpha=0.3, linestyle="--", label=f"Área = {cross_mag:.2f}")
        ax_cross.add_patch(poly)

        # Vectores u y v
        ax_cross.quiver(0, 0, u[0], u[1], color="dodgerblue", angles="xy", scale_units="xy", scale=1, width=0.012, label="u")
        ax_cross.quiver(0, 0, v[0], v[1], color="crimson", angles="xy", scale_units="xy", scale=1, width=0.012, label="v")

        # Indicador 3D del vector normal (Z)
        if abs(cross_z) > 0.05:
            z_dir = "⊙ Sale hacia ti (+Z)" if cross_z > 0 else "⊗ Entra a la pantalla (-Z)"
            marker = "o" if cross_z > 0 else "X"
            ax_cross.plot(0, 0, marker=marker, markersize=14, color="darkgreen", label=f"u × v: {z_dir}")
        else:
            ax_cross.text(0.1, -0.3, "Vector Nulo (0)", color="darkgreen", fontweight="bold")

        # Arco de ángulo
        ax_cross.plot(0.5 * np.cos(arc_angles), 0.5 * np.sin(arc_angles), "k-", lw=1.2)
        ax_cross.text(0.6 * np.cos(theta_rad / 2), 0.6 * np.sin(theta_rad / 2), f"θ={theta_deg:.0f}°", fontsize=10)

        # Caja de estado
        ax_cross.text(
            0.05, 0.05,
            f"sin(θ) = {sin_th:+.3f}\n"
            f"Dirección normal: {'+Z (Saliente)' if cross_z > 0 else ('-Z (Entrante)' if cross_z < 0 else 'Vector Cero')}\n"
            f"Antisimetría: u × v = -(v × u)",
            transform=ax_cross.transAxes,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgreen", alpha=0.3)
        )

        ax_cross.set_xlim(-4, 4)
        ax_cross.set_ylim(-4, 4)
        ax_cross.set_aspect("equal")
        ax_cross.legend(loc="upper left", fontsize=8)

        fig.canvas.draw_idle()

    # Sliders axes
    ax_s_u = plt.axes([0.15, 0.14, 0.65, 0.03])
    ax_s_v = plt.axes([0.15, 0.09, 0.65, 0.03])
    ax_s_th = plt.axes([0.15, 0.04, 0.65, 0.03])

    s_u = Slider(ax_s_u, "‖u‖", 0.5, 3.5, valinit=init_mag_u, color="dodgerblue")
    s_v = Slider(ax_s_v, "‖v‖", 0.5, 3.5, valinit=init_mag_v, color="crimson")
    s_th = Slider(ax_s_th, "Ángulo θ (°)", 0.0, 360.0, valinit=init_theta_deg, valstep=1.0, color="purple")

    def update(val):
        draw_plots(s_u.val, s_v.val, s_th.val)

    s_u.on_changed(update)
    s_v.on_changed(update)
    s_th.on_changed(update)

    # Botones presets
    ax_b0 = plt.axes([0.83, 0.14, 0.12, 0.03])
    ax_b90 = plt.axes([0.83, 0.09, 0.12, 0.03])
    ax_b180 = plt.axes([0.83, 0.04, 0.12, 0.03])

    b0 = Button(ax_b0, "θ = 0°")
    b90 = Button(ax_b90, "θ = 90°")
    b180 = Button(ax_b180, "θ = 180°")

    def set_0(event): s_th.set_val(0)
    def set_90(event): s_th.set_val(90)
    def set_180(event): s_th.set_val(180)

    b0.on_clicked(set_0)
    b90.on_clicked(set_90)
    b180.on_clicked(set_180)

    draw_plots(init_mag_u, init_mag_v, init_theta_deg)
    plt.show()


if __name__ == "__main__":
    main()
