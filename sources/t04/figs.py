import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Arc
NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#555555"; GOLD = "#B8860B"; PURP = "#6C3483"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
g = 9.81


def arrow(ax, p, d, col, lab, off=(0.05, 0.05), lw=2, fs=11, ha="left"):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p, arrowprops=dict(arrowstyle="-|>", color=col, lw=lw))
    if lab: ax.text(p[0] + d[0] + off[0], p[1] + d[1] + off[1], lab, color=col, fontsize=fs, fontweight="bold", ha=ha)


def rot(v, a):
    c, s = np.cos(a), np.sin(a); return np.array([c*v[0] - s*v[1], s*v[0] + c*v[1]])


def save(fig, name):
    fig.tight_layout(); fig.savefig(name, dpi=220); plt.close(fig); print(name)


# ---------- 4-1: FBD = kinetic diagram ----------
fig, ax = plt.subplots(figsize=(6.4, 2.6)); ax.set_xlim(0, 12.5); ax.set_ylim(-0.6, 4.4); ax.set_aspect("equal"); ax.axis("off")
th = np.radians(20)
def block(cx, cy):
    c = np.array([cx, cy]); u = rot([1, 0], th); n = rot([0, 1], th)
    pts = [c - 0.8*u, c + 0.8*u, c + 0.8*u + 1.0*n, c - 0.8*u + 1.0*n]; ax.add_patch(Polygon(pts, fc="#D6E4F0", ec="k")); return c + 0.5*n, u, n
c, u, n = block(2.6, 1.0)
arrow(ax, c, (0, -1.6), NAVY, "W = mg", (0.1, -0.1)); arrow(ax, c, 1.5*n, GREEN, "N", (0.05, 0.05))
arrow(ax, c - 0.5*n, -1.4*u, RED, "F", (-0.35, -0.1)); arrow(ax, c, 1.6*u, PURP, "P", (0.05, 0.05))
ax.text(2.4, 3.9, "Free-body diagram", ha="center", fontweight="bold", color=NAVY)
ax.text(5.6, 2.0, "=", fontsize=26, ha="center", va="center")
c2, _, _ = block(8.4, 1.0); arrow(ax, c2, 1.8*u, RED, "ma", (0.05, 0.05), lw=3)
ax.text(8.4, 3.9, "Kinetic diagram", ha="center", fontweight="bold", color=NAVY)
ax.text(11.0, 0.9, "ΣF = ma", fontsize=13, color=RED, fontweight="bold")
save(fig, "fig4_1.png")

# ---------- 4-2: crate on stern ramp (Ex 1.1) ----------
fig, ax = plt.subplots(figsize=(6.0, 2.7)); ax.set_xlim(-0.5, 11); ax.set_ylim(-0.6, 5); ax.set_aspect("equal"); ax.axis("off")
L = 10; ax.add_patch(Polygon([[0, 0], [L*np.cos(th), L*np.sin(th)], [L*np.cos(th), 0]], fc="#E5E5E5", ec="k"))
ax.add_patch(Rectangle((L*np.cos(th), 0), 0.6, 4.2, fc="#B0B8C4", ec="k")); ax.text(L*np.cos(th) + 0.75, 3.5, "ship", rotation=90, color=GREY)
ax.add_patch(Arc((0, 0), 3.2, 3.2, theta1=0, theta2=20, color=GOLD)); ax.text(1.75, 0.18, "20°", color=GOLD)
c = np.array([5*np.cos(th), 5*np.sin(th)]); u = rot([1, 0], th); n = rot([0, 1], th)
ax.add_patch(Polygon([c - 0.9*u, c + 0.9*u, c + 0.9*u + 1.2*n, c - 0.9*u + 1.2*n], fc="#C8A165", ec="k")); ax.text(*(c + 0.6*n - 0.35*u), "120 kg", fontsize=8.5)
arrow(ax, c - 2.5*u + 0.6*n, 1.6*u, PURP, "", (0, 0)); ax.text(*(c - 2.6*u + 0.05*n), "P", color=PURP, fontsize=11, fontweight="bold", ha="right")
ax.text(0.5, 4.4, "μs = 0.30,  μk = 0.25", color=NAVY); ax.text(6.2, -0.5, "quay", color=GREY)
save(fig, "fig4_2.png")

# ---------- 4-3: block A on deck, movable pulley B (Ex 1.2) ----------
fig, ax = plt.subplots(figsize=(5.6, 3.3)); ax.set_xlim(-0.5, 9); ax.set_ylim(-3.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-0.5, -0.3), 6.5, 0.3, fc="#E5E5E5", ec="k", hatch="//"))
ax.add_patch(Rectangle((1.2, 0), 1.8, 1.2, fc="#D6E4F0", ec="k")); ax.text(2.1, 0.5, "A\n50 kg", ha="center", va="center", fontsize=9)
P1 = np.array([6.3, 0.6]); ax.add_patch(Circle(P1, 0.35, fc="w", ec="k")); ax.plot([6.0, 6.3], [0.0, 0.6], "k", lw=1.2)
ax.plot([3.0, 6.3], [0.95, 0.95], "k", lw=1.2)
B = np.array([7.0, -1.6]); ax.add_patch(Circle(B, 0.35, fc="w", ec="k"))
ax.plot([6.65, 6.65], [0.6, -1.6], "k", lw=1.2); ax.plot([7.35, 7.35], [-1.6, 2.2], "k", lw=1.2); ax.plot([6.6, 8.2], [2.2, 2.2], "k", lw=3)
ax.add_patch(Rectangle((6.5, -3.2), 1.0, 1.0, fc="#D6E4F0", ec="k")); ax.plot([7.0, 7.0], [-1.6, -2.2], "k", lw=1.2); ax.text(7.0, -2.7, "B\n40 kg", ha="center", va="center", fontsize=9)
arrow(ax, (1.0, 1.6), (1.2, 0), RED, "x_A", (0.1, -0.15), lw=1.4, fs=10); arrow(ax, (8.0, -2.2), (0, -1.0), RED, "y_B", (0.1, 0.3), lw=1.4, fs=10)
ax.text(-0.3, -1.0, "μk = 0.20 between A and the deck", color=NAVY, fontsize=9)
save(fig, "fig4_3.png")

# ---------- 4-4: ROV with quadratic drag (Ex 2.1) ----------
tt = np.linspace(0, 8, 300); v = 5*np.tanh(0.5*tt); x = 10*np.log(np.cosh(0.5*tt))
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.6))
axs[0].plot(tt, v, color=BLUE, lw=2); axs[0].axhline(5, color=RED, ls="--"); axs[0].text(5.3, 4.55, "v_t = 5 m/s", color=RED)
axs[0].plot(3.66, 4.75, "o", color=NAVY); axs[0].annotate("95% at 3.66 s", (3.66, 4.75), (4.0, 2.4), arrowprops=dict(arrowstyle="->"))
axs[0].set(xlabel="t (s)", ylabel="v (m/s)", title="speed of descent"); axs[0].grid(alpha=0.3)
axs[1].plot(tt, x, color=NAVY, lw=2); axs[1].plot(tt, 5*tt - 10*np.log(2), ":", color=GREY); axs[1].text(0.4, 25, "x → 5t − 6.93", color=GREY, fontsize=8.5)
axs[1].set(xlabel="t (s)", ylabel="x (m)", title="depth"); axs[1].grid(alpha=0.3)
save(fig, "fig4_4.png")

# ---------- 4-5: container swinging on crane cable (Ex 3.1) ----------
fig, ax = plt.subplots(figsize=(4.8, 3.5)); ax.set_xlim(-3.5, 5); ax.set_ylim(-6.6, 0.6); ax.set_aspect("equal"); ax.axis("off")
ax.plot([-3, 3], [0.2, 0.2], color="k", lw=4); O = np.array([0, 0.2]); ph = np.radians(20); Lc = 5.5
P = O + Lc*np.array([np.sin(ph), -np.cos(ph)]); ax.plot([O[0], P[0]], [O[1], P[1]], "k", lw=1.4); ax.plot([0, 0], [0.2, -5.6], "--", color=GREY, lw=0.8)
ax.add_patch(Arc(O, 2.4, 2.4, theta1=270, theta2=290, color=GOLD)); ax.text(0.25, -1.55, "θ = 20°", color=GOLD)
ax.add_patch(Rectangle(P - [0.7, 0.45], 1.4, 0.9, fc="#C0392B", ec="k", alpha=0.85))
et = np.array([np.cos(ph), np.sin(ph)]); en = (O - P)/Lc
arrow(ax, P, (0, -1.6), NAVY, "W", (0.1, 0)); arrow(ax, P, 1.6*en, GREEN, "T", (0.1, 0.05))
arrow(ax, P + [0.9, -0.2], 1.2*et, PURP, "e_t", (0.05, 0), lw=1.3, fs=9); arrow(ax, P + [0.9, -0.2], 1.0*en, PURP, "e_n", (0.05, 0), lw=1.3, fs=9)
ax.text(-3.4, -6.4, "L = 12 m,  m = 20 t", color=NAVY, fontsize=9)
save(fig, "fig4_5.png")

# ---------- 4-6: banked curve FBD (Ex 3.2) ----------
fig, ax = plt.subplots(figsize=(5.4, 2.9)); ax.set_xlim(-2.5, 6.5); ax.set_ylim(-0.8, 4.0); ax.set_aspect("equal"); ax.axis("off")
b = np.radians(15); Lr = 6.5
ax.add_patch(Polygon([[-0.5, 0], [-0.5 + Lr*np.cos(b), Lr*np.sin(b)], [-0.5 + Lr*np.cos(b), 0]], fc="#DDD", ec="k"))
ax.add_patch(Arc((-0.5, 0), 2.6, 2.6, theta1=0, theta2=15, color=GOLD)); ax.text(0.9, 0.08, "15°", color=GOLD)
u = rot([1, 0], b); n = rot([0, 1], b); c0 = np.array([-0.5, 0]) + 3.2*u
ax.add_patch(Polygon([c0 - 0.6*u, c0 + 0.6*u, c0 + 0.6*u + 0.5*n, c0 - 0.6*u + 0.5*n], fc=BLUE, ec="k")); G = c0 + 0.25*n
arrow(ax, G, (0, -1.3), NAVY, "W", (0.1, 0)); arrow(ax, G + 0.25*n, 1.5*n, GREEN, "N", (0.05, 0.05)); arrow(ax, c0 - 0.6*u + 0.05*n, -1.3*u, RED, "F", (-0.1, 0.12), fs=10, ha="right"); ax.text(2.2, -0.65, "friction F shown for v > v_design", color=RED, fontsize=8.5)
arrow(ax, (-1.0, 3.2), (-1.3, 0), PURP, "a_n = v²/R", (-0.2, 0.15), fs=10, ha="right"); ax.text(-2.4, 2.65, "to centre, R = 80 m", color=PURP, fontsize=8.5)
save(fig, "fig4_6.png")

# ---------- 4-7: collar on rotating rod; puck through hole (Ex 4.1, 4.2) ----------
fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
ax = axs[0]; ax.set_xlim(-0.4, 1.0); ax.set_ylim(-0.25, 0.85); ax.set_aspect("equal"); ax.axis("off")
a = np.radians(30); d = np.array([np.cos(a), np.sin(a)]); e = np.array([-np.sin(a), np.cos(a)])
ax.plot([0, 0.95*d[0]], [0, 0.95*d[1]], color=GREY, lw=6, solid_capstyle="round"); ax.plot(0, 0, "ko", ms=7)
C = 0.55*d; ax.add_patch(Rectangle(C - 0.05*d - 0.035*e, 0.1, 0.07, angle=30, fc=NAVY, ec="k"))
arrow(ax, C, 0.22*e, RED, "F_θ", (0.0, 0.02), fs=10); arrow(ax, C + 0.06*d - 0.07*e, 0.2*d, BLUE, "ṙ", (0.02, -0.07), fs=10, lw=2.5)
ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=-15, theta2=55, color=GOLD)); ax.annotate("", xy=(0.25*np.cos(np.radians(57)), 0.25*np.sin(np.radians(57))), xytext=(0.25*np.cos(np.radians(50)), 0.25*np.sin(np.radians(50))), arrowprops=dict(arrowstyle="-|>", color=GOLD))
ax.text(0.27, -0.05, "θ̇ = 4 rad/s", color=GOLD, fontsize=9); ax.text(-0.35, 0.78, "(a) top view: smooth rod", fontsize=9, color=NAVY)
ax = axs[1]; ax.set_xlim(-1.0, 1.0); ax.set_ylim(-1.0, 1.0); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Circle((0, 0), 0.8, fc="none", ec=GREY, ls="--")); ax.add_patch(Circle((0, 0), 0.4, fc="none", ec=BLUE, ls="--"))
ax.plot(0, 0, "o", mfc="w", mec="k", ms=8); ax.plot([0, 0.8], [0, 0], "k", lw=1); ax.plot(0.8, 0, "o", color=NAVY, ms=9)
arrow(ax, (0.8, 0), (0, 0.4), RED, "v₁", (0.03, 0), fs=10); arrow(ax, (0, 0), (0, -0.45), GREEN, "pull", (0.04, 0), fs=9, lw=1.4)
ax.text(0.3, 0.06, "r₁", fontsize=9); ax.text(-0.42, 0.45, "r₂", color=BLUE, fontsize=9); ax.text(-0.95, 0.88, "(b) puck on a smooth table", fontsize=9, color=NAVY)
save(fig, "fig4_7.png")
