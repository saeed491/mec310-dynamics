import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#404040"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})

# ---------- Figure 1-1: branches of mechanics ----------
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.axis("off")
def box(x, y, w, h, text, fc, tc="white", fs=9.5, bold=True):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc=fc, ec=NAVY, lw=1.2))
    ax.text(x, y, text, ha="center", va="center", color=tc, fontsize=fs, fontweight="bold" if bold else "normal")
def line(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=NAVY, lw=1.2)
box(5, 3.75, 2.2, 0.55, "Mechanics", NAVY)
tops = [(1.8, "Rigid bodies"), (5, "Deformable bodies"), (8.2, "Fluids")]
line(5, 3.47, 5, 3.2); line(1.8, 3.2, 8.2, 3.2)
for x, t in tops:
    line(x, 3.2, x, 2.95); box(x, 2.7, 2.4, 0.5, t, BLUE)
line(1.8, 2.45, 1.8, 2.2); line(0.9, 2.2, 2.9, 2.2)
line(0.9, 2.2, 0.9, 1.95); line(2.9, 2.2, 2.9, 1.95)
box(0.9, 1.7, 1.5, 0.48, "Statics", "#DCE6F2", NAVY)
box(2.9, 1.7, 1.6, 0.48, "Dynamics", "#F9E4B7", NAVY)
line(2.9, 1.46, 2.9, 1.2); line(1.85, 1.2, 4.05, 1.2)
line(1.85, 1.2, 1.85, 0.95); line(4.05, 1.2, 4.05, 0.95)
box(1.85, 0.62, 2.0, 0.6, "Kinematics\ngeometry of motion", "#FFFFFF", NAVY, fs=8.5)
box(4.05, 0.62, 2.0, 0.6, "Kinetics\nforces → motion", "#FFFFFF", NAVY, fs=8.5)
ax.text(6.2, 1.25, "MEC 310 covers the shaded branch:\nkinematics and kinetics of\nparticles and rigid bodies",
        fontsize=8.5, color=GREY, va="center", style="italic")
fig.tight_layout(); fig.savefig("fig1_1.png", dpi=220); plt.close(fig)

# ---------- Figure 1-2: particle on a straight line ----------
fig, ax = plt.subplots(figsize=(7.0, 1.7))
ax.set_xlim(-1.5, 9.5); ax.set_ylim(-1.0, 1.2); ax.axis("off")
ax.annotate("", xy=(9.3, 0), xytext=(-1.3, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.4))
ax.text(9.35, -0.05, "x", fontsize=12, color=NAVY, va="center", style="italic")
ax.plot(0, 0, "o", color=NAVY, ms=6); ax.text(0, -0.45, "O", ha="center", fontsize=11, color=NAVY, fontweight="bold")
for xp, lab, col in [(3, "P (time t)", BLUE), (6.5, "P′ (time t + Δt)", RED)]:
    ax.plot(xp, 0, "o", color=col, ms=10); ax.text(xp, 0.35, lab, ha="center", fontsize=9, color=col)
ax.annotate("", xy=(3, -0.6), xytext=(0, -0.6), arrowprops=dict(arrowstyle="<|-|>", color=GREY, lw=1))
ax.text(1.5, -0.88, "x", ha="center", fontsize=10, style="italic", color=GREY)
ax.annotate("", xy=(6.5, -0.6), xytext=(3, -0.6), arrowprops=dict(arrowstyle="<|-|>", color=GREY, lw=1))
ax.text(4.75, -0.88, "Δx", ha="center", fontsize=10, style="italic", color=GREY)
ax.text(7.6, 0.85, "+ direction →", fontsize=9, color=GREEN)
fig.tight_layout(); fig.savefig("fig1_2.png", dpi=220); plt.close(fig)

# ---------- Figure 1-3: container FBD + kinetic diagram ----------
fig, ax = plt.subplots(figsize=(5.2, 2.9))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
def container(cx):
    ax.add_patch(plt.Rectangle((cx - 1.3, 2.2), 2.6, 1.4, fc="#DCE6F2", ec=NAVY, lw=1.4))
    ax.text(cx, 2.9, "m = 24 000 kg", ha="center", va="center", fontsize=8, color=NAVY)
container(2.5); container(7.5)
ax.annotate("", xy=(2.5, 5.6), xytext=(2.5, 3.6), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
ax.text(2.75, 4.9, "T", fontsize=12, color=BLUE, style="italic", fontweight="bold")
ax.annotate("", xy=(2.5, 0.4), xytext=(2.5, 2.2), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2))
ax.text(2.75, 0.9, "W = mg", fontsize=11, color=RED, style="italic")
ax.text(5.0, 2.9, "=", fontsize=22, ha="center", va="center", color=NAVY)
ax.annotate("", xy=(7.5, 5.2), xytext=(7.5, 3.6), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2))
ax.text(7.75, 4.5, "ma", fontsize=12, color=GREEN, style="italic", fontweight="bold")
ax.text(2.5, 0.0, "Free-body diagram", ha="center", fontsize=9, color=GREY)
ax.text(7.5, 0.0, "Kinetic diagram", ha="center", fontsize=9, color=GREY)
ax.annotate("", xy=(9.5, 5.3), xytext=(9.5, 4.3), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1))
ax.text(9.2, 4.0, "+", fontsize=11, color=GREY)
fig.tight_layout(); fig.savefig("fig1_3.png", dpi=220); plt.close(fig)

# ---------- Figure 1-4: x-t, v-t, a-t for Example 2.1 ----------
t = np.linspace(0, 5, 400)
x = 2*t**3 - 15*t**2 + 24*t + 4
v = 6*t**2 - 30*t + 24
a = 12*t - 30
fig, axs = plt.subplots(3, 1, figsize=(6.4, 6.4), sharex=True)
for axx, y, lab, col in zip(axs, [x, v, a], ["x (m)", "v (m/s)", "a (m/s²)"], [NAVY, BLUE, RED]):
    axx.plot(t, y, color=col, lw=2); axx.axhline(0, color="#999999", lw=0.8)
    axx.set_ylabel(lab); axx.grid(alpha=0.3)
    for tv in (1, 4): axx.axvline(tv, color=GREEN, lw=0.9, ls="--")
    axx.axvline(2.5, color="#999999", lw=0.8, ls=":")
axs[1].fill_between(t, v, 0, where=v >= 0, color=BLUE, alpha=0.15)
axs[1].fill_between(t, v, 0, where=v < 0, color=RED, alpha=0.15)
axs[0].plot([1, 4], [15, -12], "o", color=GREEN)
axs[0].annotate("x = 15 m (reversal)", (1, 15), (1.25, 22), fontsize=8, color=GREEN)
axs[0].annotate("x = −12 m (reversal)", (4, -12), (2.55, -22), fontsize=8, color=GREEN)
axs[1].annotate("v = 0", (1, 0), (0.25, -10), fontsize=8, color=GREEN)
axs[1].annotate("v = 0", (4, 0), (4.15, -10), fontsize=8, color=GREEN)
axs[1].annotate("v_min = −13.5 m/s at t = 2.5 s", (2.5, -13.5), (2.65, -20), fontsize=8, color=GREY)
axs[1].set_ylim(-24, 28); axs[0].set_ylim(-28, 32)
axs[2].annotate("a = 0 at t = 2.5 s", (2.5, 0), (2.65, -20), fontsize=8, color=GREY)
axs[2].set_xlabel("t (s)")
fig.tight_layout(); fig.savefig("fig1_4.png", dpi=220); plt.close(fig)
print("figures done")
