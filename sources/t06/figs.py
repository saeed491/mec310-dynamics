import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyBboxPatch
NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#555555"; GOLD = "#B8860B"; PURP = "#6C3483"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10}); g = 9.81


def arrow(ax, p, d, col, lab, off=(0.05, 0.05), lw=2, fs=10, ha="left"):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p, arrowprops=dict(arrowstyle="-|>", color=col, lw=lw))
    if lab: ax.text(p[0] + d[0] + off[0], p[1] + d[1] + off[1], lab, color=col, fontsize=fs, fontweight="bold", ha=ha)


def save(fig, name):
    fig.tight_layout(); fig.savefig(name, dpi=220); plt.close(fig); print(name)


# 6-1 same impulse, different pulses
t = np.linspace(0, 0.1, 400); Imp = 10.0
fig, ax = plt.subplots(figsize=(6.2, 2.5))
for T, shape, col, lab in [(0.1, "rect", BLUE, "long, soft: 0.10 s"), (0.04, "tri", GREEN, "triangle: 0.04 s"), (0.02, "sine", RED, "hard: 0.02 s")]:
    if shape == "rect": F = np.where(t <= T, Imp/T, 0)
    elif shape == "tri": F = np.where(t <= T, (2*Imp/T)*(1 - np.abs(2*t/T - 1)), 0)
    else: F = np.where(t <= T, (np.pi*Imp/(2*T))*np.sin(np.pi*t/T), 0)
    ax.plot(t*1000, F, color=col, lw=2, label=f"{lab}, peak {F.max():.0f} N"); ax.fill_between(t*1000, 0, F, color=col, alpha=0.12)
ax.set(xlabel="t (ms)", ylabel="F (N)", title="three impacts with the same impulse, 10 N·s"); ax.legend(frameon=False, fontsize=8.5); ax.grid(alpha=0.3)
save(fig, "fig6_1.png")

# 6-2 crate pushed by P = 25t (Ex 1.2)
tt = np.linspace(0, 6, 400); m, mus, muk = 20, 0.4, 0.3; P = 25*tt; t1 = mus*m*g/25
Fr = np.where(tt < t1, P, muk*m*g); v = np.where(tt < t1, 0, (12.5*(tt**2 - t1**2) - muk*m*g*(tt - t1))/m)
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.5))
axs[0].plot(tt, P, color=PURP, lw=2, label="P = 25t"); axs[0].plot(tt, Fr, color=RED, lw=2, label="friction"); axs[0].axvline(t1, color=GREY, ls=":")
axs[0].text(t1 + 0.1, 20, f"starts\n{t1:.2f} s", fontsize=8.5); axs[0].set(xlabel="t (s)", ylabel="N"); axs[0].legend(frameon=False, fontsize=8.5)
axs[1].plot(tt, v, color=BLUE, lw=2); axs[1].set(xlabel="t (s)", ylabel="v (m/s)", title="v = 7.92 m/s at 6 s"); axs[1].plot(6, v[-1], "o", color=NAVY)
for a in axs: a.grid(alpha=0.3)
save(fig, "fig6_2.png")

# 6-3 pallet dropped on wagon (Ex 2.2)
fig, ax = plt.subplots(figsize=(5.2, 2.2)); ax.set_xlim(0, 10); ax.set_ylim(-0.4, 4); ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 10], [0, 0], "k", lw=3); ax.add_patch(Rectangle((2, 0.35), 5, 0.6, fc="#7F8C8D", ec="k"))
for cx in (2.7, 6.3): ax.add_patch(Circle((cx, 0.22), 0.22, fc="#333"))
ax.text(4.5, 0.55, "6 t wagon", ha="center", color="w", fontsize=9); arrow(ax, (7.3, 0.65), (1.4, 0), RED, "1.5 m/s", (0.1, -0.1))
ax.add_patch(Rectangle((3.6, 2.4), 1.8, 1.0, fc="#C8A165", ec="k")); ax.text(4.5, 2.8, "2 t pallet", ha="center", fontsize=9)
arrow(ax, (4.5, 2.35), (0, -1.0), NAVY, "dropped, v_x = 0", (0.15, 0.25), fs=9)
save(fig, "fig6_3.png")

# 6-4 direct central impact (Ex 3.1)
fig, axs = plt.subplots(2, 1, figsize=(5.4, 2.8))
for ax, title, (va, vb) in zip(axs, ["before", "after (e = 0.6)"], [(6, -2), (-1.68, 3.12)]):
    ax.set_xlim(-1, 11); ax.set_ylim(-1, 1.6); ax.set_aspect("equal"); ax.axis("off"); ax.axhline(0, color=GREY, ls=":", lw=0.8)
    xa, xb = 3.0, 7.0
    ax.add_patch(Circle((xa, 0), 0.7, fc=BLUE, ec="k")); ax.add_patch(Circle((xb, 0), 0.85, fc=GOLD, ec="k"))
    ax.text(xa, -0.15, "A", color="w", ha="center", fontweight="bold"); ax.text(xb, -0.15, "B", ha="center", fontweight="bold")
    s_ = 0.3
    arrow(ax, (xa, 1.0), (s_*va, 0), RED, f"{va:+g} m/s", (-0.3 if va > 0 else 0.3, 0.1), fs=9, ha="center")
    arrow(ax, (xb, 1.1), (s_*vb, 0), RED, f"{vb:+g} m/s", (0.3 if vb < 0 else -0.3, 0.1), fs=9, ha="center")
    ax.text(-0.9, -0.1, title, fontsize=9.5, color=NAVY, fontweight="bold")
axs[0].text(8.4, -0.85, "m_A = 2 kg, m_B = 3 kg", fontsize=8.5)
save(fig, "fig6_4.png")

# 6-5 oblique impact (Ex 4.1)
fig, ax = plt.subplots(figsize=(5.6, 2.9)); ax.set_xlim(-3.2, 4.4); ax.set_ylim(-1.6, 2.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Circle((0, 0), 0.5, fc=BLUE, ec="k", alpha=0.85)); ax.add_patch(Circle((1.0, 0), 0.5, fc=GOLD, ec="k", alpha=0.85))
ax.text(0, -0.12, "A", color="w", ha="center", fontweight="bold"); ax.text(1.0, -0.12, "B", ha="center", fontweight="bold")
ax.plot([-3, 4.2], [0, 0], "--", color=GREY, lw=0.8); ax.text(4.0, 0.08, "n", color=GREY); ax.plot([0.5, 0.5], [-1.4, 1.6], "--", color=GREY, lw=0.8); ax.text(0.55, 1.5, "t", color=GREY)
a = np.radians(30); arrow(ax, (-0.6*4*np.cos(a)/1.6 - 0.4, -0.6*4*np.sin(a)/1.6), (0.6*4*np.cos(a)/1.6*1.0, 0.6*4*np.sin(a)/1.6*1.0), RED, "", lw=2)
ax.text(-2.9, -1.2, "v_A = 4 m/s at 30° to n", color=RED, fontsize=9)
arrow(ax, (0, 0.55), (0.6*0.346, 0.6*2.0), PURP, "v_A′ = 2.03 m/s at 80.2°", (-1.2, 0.12), fs=9)
arrow(ax, (1.5, 0), (0.6*3.118, 0), GREEN, "", (0, 0)); ax.text(1.8, -0.45, "v_B′ = 3.12 m/s along n", color=GREEN, fontsize=9, fontweight="bold")
save(fig, "fig6_5.png")

# 6-6 bouncing ball (Ex 4.2 + drop test)
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.5))
ax = axs[0]; ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.3, 2.4); ax.set_aspect("equal"); ax.axis("off"); ax.plot([-0.5, 4.5], [0, 0], "k", lw=3)
P0 = np.array([2, 0.1]); a = np.radians(40); arrow(ax, P0 - 1.8*np.array([np.cos(a), -np.sin(a)])*1.0, 1.8*np.array([np.cos(a), -np.sin(a)]), RED, "", lw=2)
ax.text(0.1, 1.45, "10 m/s\n40° to floor", color=RED, fontsize=8.5); b = np.radians(26.7)
arrow(ax, P0, 1.55*np.array([np.cos(b), np.sin(b)]), BLUE, "8.58 m/s\n26.7°", (0.05, 0.0), fs=8.5); ax.add_patch(Circle(P0, 0.1, fc=NAVY))
ax.text(-0.4, 2.15, "(a) smooth floor, e = 0.6", fontsize=9, color=NAVY)
ax = axs[1]; h = [2.0]; e = 0.775
for i in range(5): h.append(h[-1]*e**2)
ax.bar(range(6), h, color=[NAVY] + [BLUE]*5); ax.set(xlabel="bounce", ylabel="height (m)", title="(b) h₁/h₀ = e² (drop test)"); ax.grid(alpha=0.3, axis="y")
save(fig, "fig6_6.png")

# 6-7 pile driver stages (Ex 5.1)
fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.7))
for i, (ax, title, sub) in enumerate(zip(axs, ["1  hammer falls 2 m", "2  plastic impact", "3  pile penetrates"], ["energy", "momentum", "work–energy"])):
    ax.set_xlim(-1.5, 1.5); ax.set_ylim(-2.2, 3.2); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(Rectangle((-1.5, -2.2), 3, 1.6, fc="#D5C4A1", ec="none")); ax.add_patch(Rectangle((-0.25, -1.4 - (0.3 if i == 2 else 0)), 0.5, 2.0, fc="#7F8C8D", ec="k"))
    yh = 2.2 if i == 0 else 0.6 - (0.3 if i == 2 else 0); ax.add_patch(Rectangle((-0.45, yh), 0.9, 0.7, fc=NAVY, ec="k"))
    ax.set_title(title, fontsize=9); ax.text(0, -2.05, sub, ha="center", fontsize=9, color=RED, fontweight="bold")
    if i == 0: arrow(ax, (0.6, 2.5), (0, -1.4), RED, "6.26 m/s", (0.05, 0.3), fs=8.5)
    if i == 1: arrow(ax, (0.6, 1.0), (0, -1.0), RED, "5.22 m/s", (0.05, 0.3), fs=8.5)
    if i == 2: ax.text(0.35, -0.55, "R = 150 kN\nd = 56.7 mm", fontsize=8.5, color=NAVY)
axs[0].text(-1.4, 3.0, "500 kg", fontsize=8.5); axs[0].text(0.35, -0.3, "100 kg\npile", fontsize=8.5)
save(fig, "fig6_7.png")
