import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#555555"; GOLD = "#B8860B"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def box(ax, x, y, w, h, text, fc, tc="white", fs=9.5, bold=True):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.03,rounding_size=0.1", fc=fc, ec=NAVY, lw=1.1))
    ax.text(x, y, text, ha="center", va="center", color=tc, fontsize=fs, fontweight="bold" if bold else "normal")


# ---------- Figure 2-1: choosing the integration ----------
fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.set_xlim(0, 12); ax.set_ylim(0, 4.6); ax.axis("off")
box(ax, 6, 4.05, 3.6, 0.6, "Acceleration is known as …", NAVY)
cases = [(2, "a = f(t)", "dv = f(t) dt\ndx = v dt", "v(t), then x(t)"),
         (6, "a = f(x)", "v dv = f(x) dx", "v(x); then dt = dx / v"),
         (10, "a = f(v)", "dt = dv / f(v)\ndx = v dv / f(v)", "t(v) and x(v)")]
for cx, head, sep, res in cases:
    ax.annotate("", xy=(cx, 3.2), xytext=(6, 3.72), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1))
    box(ax, cx, 2.9, 2.6, 0.55, head, BLUE)
    box(ax, cx, 1.85, 3.3, 0.95, sep, "#DCE6F2", NAVY, fs=9.5, bold=False)
    box(ax, cx, 0.75, 3.3, 0.5, res, "#F9E4B7", NAVY, fs=9)
    ax.annotate("", xy=(cx, 2.35), xytext=(cx, 2.62), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.annotate("", xy=(cx, 1.02), xytext=(cx, 1.36), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
ax.text(0.1, 0.12, "Separate the variables, integrate with the initial conditions as limits, then check by differentiating back.", fontsize=8.5, color=GREY, style="italic")
fig.tight_layout(); fig.savefig("fig2_1.png", dpi=220); plt.close(fig)

# ---------- Figure 2-2: Example 1.1 probe, v(t), x(t), v(x) ----------
k, v0 = 0.5, 10.0
t = np.linspace(0, 10, 300); vt = v0*np.exp(-k*t); xt = v0/k*(1 - np.exp(-k*t))
fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.4))
axs[0].plot(t, vt, color=BLUE, lw=2); axs[0].set(xlabel="t (s)", ylabel="v (m/s)", title="v = 10e$^{-0.5t}$")
axs[1].plot(t, xt, color=NAVY, lw=2); axs[1].axhline(20, color=RED, ls="--", lw=1); axs[1].text(0.3, 18.2, "x → 20 m", color=RED, fontsize=8.5)
axs[1].set(xlabel="t (s)", ylabel="x (m)", title="x = 20(1 − e$^{-0.5t}$)")
xs = np.linspace(0, 20, 100); axs[2].plot(xs, 10 - xs/2, color=GREEN, lw=2); axs[2].set(xlabel="x (m)", ylabel="v (m/s)", title="v = 10 − 0.5x")
for a in axs: a.grid(alpha=0.3); a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("fig2_2.png", dpi=220); plt.close(fig)

# ---------- Figure 2-3: relative motion on a line ----------
fig, ax = plt.subplots(figsize=(7.0, 1.7)); ax.set_xlim(-0.8, 10); ax.set_ylim(-1.2, 1.1); ax.axis("off")
ax.annotate("", xy=(9.8, 0), xytext=(-0.6, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.4))
ax.text(9.85, -0.05, "x", fontsize=12, color=NAVY, style="italic", va="center")
ax.plot(0, 0, "o", color=NAVY, ms=6); ax.text(0, -0.42, "O", ha="center", fontsize=11, color=NAVY, fontweight="bold")
for xp, lab, col in [(3.2, "A", BLUE), (7.6, "B", RED)]:
    ax.add_patch(Rectangle((xp - 0.35, 0.02), 0.7, 0.45, fc=col, ec="k", lw=0.8)); ax.text(xp, 0.25, lab, color="white", ha="center", va="center", fontweight="bold")
for x1, x2, y, lab, col in [(0, 3.2, -0.65, "x$_A$", BLUE), (0, 7.6, -1.05, "x$_B$", RED), (3.2, 7.6, 0.85, "x$_{B/A}$ = x$_B$ − x$_A$", GREEN)]:
    ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.1))
    ax.text((x1 + x2)/2, y + 0.08, lab, ha="center", va="bottom", fontsize=9.5, color=col)
fig.tight_layout(); fig.savefig("fig2_3.png", dpi=220); plt.close(fig)

# ---------- Figure 2-4: quay crane hoist (two-part line) ----------
from matplotlib.patches import Arc
fig, ax = plt.subplots(figsize=(5.4, 3.7)); ax.set_xlim(0.5, 9.5); ax.set_ylim(0.2, 7); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((1.2, 6.2), 7.2, 0.35, fc="#BBBBBB", ec=GREY)); ax.text(2.0, 6.72, "crane boom", fontsize=8.5, color=GREY)
F = (4.35, 5.6); r = 0.4
ax.plot([F[0], F[0]], [F[1], 6.2], color=GREY, lw=1.5)
ax.add_patch(Circle(F, r, fc="white", ec=NAVY, lw=1.5)); ax.text(F[0] + 0.55, 5.45, "fixed\nsheave", fontsize=7.5, color=GREY)
H = (5.2, 2.9); rh = 0.45
ax.add_patch(Circle(H, rh, fc="white", ec=NAVY, lw=1.5)); ax.add_patch(Arc(H, 2*rh, 2*rh, theta1=180, theta2=360, color="k", lw=1.4))
ax.add_patch(Arc(F, 2*r, 2*r, theta1=0, theta2=180, color="k", lw=1.4))
ax.plot([H[0] + rh, H[0] + rh], [H[1], 6.2], color="k", lw=1.3); ax.plot(H[0] + rh, 6.2, "v", color=GREY, ms=8); ax.text(H[0] + rh + 0.12, 5.95, "anchor", fontsize=7.5, color=GREY)
ax.plot([H[0] - rh, H[0] - rh], [H[1], F[1]], color="k", lw=1.3)
D = (3.4, 1.5); rd = 0.55
ax.plot([F[0] - r, F[0] - r], [F[1], D[1]], color="k", lw=1.3)
ax.add_patch(Circle(D, rd, fc="#F9E4B7", ec=NAVY, lw=1.5)); ax.text(D[0], D[1], "winch\ndrum", ha="center", va="center", fontsize=7.5)
ax.text(0.7, 0.55, "s = rope wound onto the drum", color=GREEN, fontsize=8.5)
ax.plot([H[0], H[0]], [H[1] - rh, 1.55], color="k", lw=1.2)
ax.add_patch(Rectangle((H[0] - 0.95, 0.65), 1.9, 0.9, fc="#DCE6F2", ec=NAVY, lw=1.5)); ax.text(H[0], 1.1, "B", ha="center", va="center", fontsize=11, color=NAVY, fontweight="bold")
ax.text(H[0] + rh + 0.15, 2.7, "hook\nblock", fontsize=7.5, color=GREY)
ax.annotate("", xy=(8.0, H[1]), xytext=(8.0, 6.2), arrowprops=dict(arrowstyle="-|>", color=RED)); ax.text(8.15, 4.4, "y$_B$", color=RED, fontsize=11)
ax.plot([H[0] + rh + 0.05, 8.1], [H[1], H[1]], color=GREY, lw=0.6, ls=":")
fig.tight_layout(); fig.savefig("fig2_4.png", dpi=220); plt.close(fig)

# ---------- Figure 2-5: elevator a-t, v-t, y-t (Example 4.1) ----------
t = np.linspace(0, 11, 1101)
a = np.where(t < 2, 1.2, np.where(t < 8, 0.0, -0.8))
v = np.concatenate([[0], np.cumsum((a[1:] + a[:-1])/2*np.diff(t))])
y = np.concatenate([[0], np.cumsum((v[1:] + v[:-1])/2*np.diff(t))])
fig, axs = plt.subplots(3, 1, figsize=(6.4, 5.6), sharex=True)
axs[0].plot(t, a, color=RED, lw=2); axs[0].set_ylabel("a (m/s²)"); axs[0].axhline(0, color="#999", lw=0.8)
axs[0].fill_between(t, a, 0, color=RED, alpha=0.12); axs[0].text(0.3, 0.45, "area = +2.4", fontsize=8.5, color=RED); axs[0].text(8.6, -0.55, "area = −2.4", fontsize=8.5, color=RED)
axs[1].plot(t, v, color=BLUE, lw=2); axs[1].fill_between(t, v, 0, color=BLUE, alpha=0.12); axs[1].set_ylabel("v (m/s)")
axs[1].text(4.2, 1.0, "area = 20.4 m", fontsize=9, color=BLUE)
axs[2].plot(t, y, color=NAVY, lw=2); axs[2].set_ylabel("y (m)"); axs[2].set_xlabel("t (s)")
for tv, yv in [(2, 2.4), (8, 16.8), (11, 20.4)]: axs[2].plot(tv, yv, "o", color=GREEN); axs[2].annotate(f"{yv} m", (tv, yv), (tv - 1.4, yv + 2.2), fontsize=8, color=GREEN)
for ax_ in axs: ax_.grid(alpha=0.3); ax_.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("fig2_5.png", dpi=220); plt.close(fig)
print("T02 figures done")
