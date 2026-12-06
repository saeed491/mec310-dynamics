import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Arc
NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#555555"; GOLD = "#B8860B"; PURP = "#6C3483"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10}); g = 9.81


def arrow(ax, p, d, col, lab, off=(0.05, 0.05), lw=2, fs=11, ha="left"):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p, arrowprops=dict(arrowstyle="-|>", color=col, lw=lw))
    if lab: ax.text(p[0] + d[0] + off[0], p[1] + d[1] + off[1], lab, color=col, fontsize=fs, fontweight="bold", ha=ha)


def spring(ax, p0, p1, n=8, w=0.12, col="k"):
    p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); u = (p1 - p0)/L; nrm = np.array([-u[1], u[0]])
    s = np.linspace(0, 1, 2*n + 1); pts = [p0 + 0.1*L*u]
    for i, q in enumerate(s[1:-1]): pts.append(p0 + (0.1 + 0.8*q)*L*u + (w if i % 2 == 0 else -w)*nrm)
    pts += [p0 + 0.9*L*u, p1]; pts = np.array([p0] + pts); ax.plot(pts[:, 0], pts[:, 1], color=col, lw=1.3)


def save(fig, name):
    fig.tight_layout(); fig.savefig(name, dpi=220); plt.close(fig); print(name)


# 5-1 work as area under F-x
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.6))
xx = np.linspace(0, 6, 200); F = 40 + 20*np.sin(xx/1.3)
axs[0].plot(xx, F, color=NAVY, lw=2); m_ = (xx > 1.5) & (xx < 4.5); axs[0].fill_between(xx[m_], 0, F[m_], color=BLUE, alpha=0.25)
axs[0].text(3.0, 25, "U₁₋₂ = ∫F dx", ha="center", color=BLUE, fontweight="bold"); axs[0].set(xlabel="x", ylabel="F (along the motion)", title="(a) any force", ylim=(0, 70))
axs[0].set_xticks([1.5, 4.5]); axs[0].set_xticklabels(["x₁", "x₂"])
xs = np.linspace(0, 0.3, 50); axs[1].plot(xs, 300*xs, color=RED, lw=2); m2 = (xs >= 0.1) & (xs <= 0.25)
axs[1].fill_between(xs[m2], 0, 300*xs[m2], color=RED, alpha=0.2); axs[1].text(0.2, 20, "½k(x₂² − x₁²)", color=RED, ha="center", fontweight="bold")
axs[1].set(xlabel="deflection x", ylabel="spring force kx", title="(b) spring: trapezoid"); axs[1].set_xticks([0.1, 0.25]); axs[1].set_xticklabels(["x₁", "x₂"])
for a in axs: a.grid(alpha=0.3)
save(fig, "fig5_1.png")

# 5-2 package on chute and floor (Ex 1.1)
fig, ax = plt.subplots(figsize=(6.2, 2.5)); ax.set_xlim(-0.6, 14); ax.set_ylim(-0.8, 4.2); ax.set_aspect("equal"); ax.axis("off")
th = np.radians(30); A = np.array([0, 3.0]); B = A + 6*np.array([np.cos(th), -np.sin(th)])
ax.plot([A[0], B[0], 13.5], [A[1], B[1], B[1]], "k", lw=2); ax.fill_between([A[0], B[0]], [A[1], B[1]], -0.5, color="#E5E5E5")
ax.add_patch(Arc(B, 2.2, 2.2, theta1=150, theta2=180, color=GOLD)); ax.text(B[0] - 1.6, B[1] + 0.12, "30°", color=GOLD)
u = np.array([np.cos(th), -np.sin(th)]); n = np.array([np.sin(th), np.cos(th)]); c = A + 0.4*u
ax.add_patch(Polygon([c, c + 0.7*u, c + 0.7*u + 0.5*n, c + 0.5*n], fc="#C8A165", ec="k"))
for P_, lab in [(A, "A"), (B, "B")]: ax.plot(*P_, "ko", ms=4); ax.text(P_[0] - 0.1, P_[1] - 0.55, lab, fontweight="bold")
ax.text(10.5, B[1] - 0.55, "C (stops)", fontweight="bold"); ax.plot(10.5, B[1], "ko", ms=4)
ax.text(1.4, 3.4, "6 m chute, μk = 0.20,  v_A = 1 m/s", color=NAVY, fontsize=9); ax.text(6.5, B[1] + 0.3, "floor, μk = 0.25", color=NAVY, fontsize=9)
save(fig, "fig5_2.png")

# 5-3 gantry trolley and buffer (Ex 1.2)
fig, ax = plt.subplots(figsize=(5.6, 2.0)); ax.set_xlim(-0.5, 9); ax.set_ylim(-0.6, 2.4); ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.5, 8.6], [0, 0], color="k", lw=3); ax.add_patch(Rectangle((1.0, 0.25), 2.6, 1.3, fc="#F1C40F", ec="k"))
for cx in (1.5, 3.1): ax.add_patch(Circle((cx, 0.18), 0.18, fc="#555", ec="k"))
ax.text(2.3, 0.85, "2000 kg", ha="center", fontsize=9); arrow(ax, (1.6, 1.85), (1.3, 0), RED, "1.5 m/s", (0.1, -0.1), fs=9)
ax.add_patch(Rectangle((8.2, 0.0), 0.4, 1.6, fc="#999", ec="k", hatch="//")); spring(ax, (5.0, 0.85), (8.2, 0.85), n=7, w=0.25)
ax.add_patch(Rectangle((4.8, 0.45), 0.2, 0.8, fc="#666", ec="k")); ax.text(6.6, 1.35, "k = 50 kN/m", ha="center", fontsize=9, color=NAVY)
save(fig, "fig5_3.png")

# 5-4 incline + hanging block (Ex 2.1)
fig, ax = plt.subplots(figsize=(5.4, 2.8)); ax.set_xlim(-0.3, 7.5); ax.set_ylim(-1.8, 3.6); ax.set_aspect("equal"); ax.axis("off")
L = 6; top = np.array([L*np.cos(th), L*np.sin(th)]); ax.add_patch(Polygon([[0, 0], top, [top[0], 0]], fc="#E5E5E5", ec="k"))
ax.add_patch(Arc((0, 0), 2.2, 2.2, theta1=0, theta2=30, color=GOLD)); ax.text(1.25, 0.15, "30°", color=GOLD)
u = np.array([np.cos(th), np.sin(th)]); n = np.array([-np.sin(th), np.cos(th)]); c = 2.5*u
ax.add_patch(Polygon([c, c + 0.9*u, c + 0.9*u + 0.6*n, c + 0.6*n], fc="#D6E4F0", ec="k")); ax.text(*(c + 0.25*u + 0.15*n), "A", fontweight="bold")
P_ = top + 0.3*n; ax.add_patch(Circle(P_, 0.3, fc="w", ec="k")); ax.plot(*np.c_[c + 0.9*u + 0.3*n, P_ - 0.3*u + 0.0*n + 0.0], "k", lw=1.2)
ax.plot([P_[0] + 0.3, P_[0] + 0.3], [P_[1], -0.9], "k", lw=1.2); ax.add_patch(Rectangle((P_[0] - 0.15, -1.7), 0.9, 0.8, fc="#D6E4F0", ec="k")); ax.text(P_[0] + 0.15, -1.45, "B", fontweight="bold")
ax.text(-0.2, -1.2, "m_A = 20 kg (μk = 0.20)\nm_B = 30 kg", color=NAVY, fontsize=9)
save(fig, "fig5_4.png")

# 5-5 hoist power profile (Ex 3.1)
m = 30000; a0 = 0.3; t1, t2, t3 = 4, 14, 18; t = np.linspace(0, t3, 400)
v = np.where(t < t1, a0*t, np.where(t < t2, 1.2, 1.2 - a0*(t - t2))); a = np.where(t < t1, a0, np.where(t < t2, 0, -a0)); P = m*(g + a)*v/1000
fig, ax = plt.subplots(figsize=(6.0, 2.5)); ax.plot(t, P, color=RED, lw=2, label="P = m(g + a)v"); ax.axhline(353.2, color=GREY, ls=":")
ax.text(6.5, 300, "353 kW at constant 1.2 m/s", color=GREY, fontsize=9); ax.plot(4, 364.0, "o", color=NAVY); ax.text(4.3, 368, "peak 364 kW", color=NAVY, fontsize=9)
ax2 = ax.twinx(); ax2.plot(t, v, color=BLUE, ls="--", label="v"); ax2.set_ylabel("v (m/s)", color=BLUE); ax2.set_ylim(0, 2.2)
ax.set(xlabel="t (s)", ylabel="power (kW)", ylim=(0, 420)); ax.grid(alpha=0.3)
save(fig, "fig5_5.png")

# 5-6 collar on vertical rod with spring + energy bars (Ex 4.1)
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(width_ratios=[1, 1.3]))
ax = axs[0]; ax.set_xlim(-0.65, 0.25); ax.set_ylim(-0.5, 0.15); ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 0], [0.12, -0.48], color=GREY, lw=5); O = np.array([-0.4, 0]); ax.plot(*O, "ko"); ax.add_patch(Rectangle((-0.46, -0.03), 0.04, 0.06, fc="#999"))
spring(ax, O, (0, -0.3), n=6, w=0.02, col=RED); ax.plot([O[0], 0], [0, 0], "--", color=GREY, lw=0.8)
for y, lab in [(0, "A"), (-0.3, "B")]: ax.add_patch(Rectangle((-0.03, y - 0.025), 0.06, 0.05, fc=NAVY, ec="k")); ax.text(0.05, y - 0.01, lab, fontweight="bold")
ax.annotate("", xy=(0.17, -0.3), xytext=(0.17, 0), arrowprops=dict(arrowstyle="<|-|>", lw=0.9)); ax.text(0.19, -0.16, "0.3 m", fontsize=8.5)
ax.annotate("", xy=(0, 0.06), xytext=(-0.4, 0.06), arrowprops=dict(arrowstyle="<|-|>", lw=0.9)); ax.text(-0.25, 0.08, "0.4 m", fontsize=8.5)
ax.text(-0.63, -0.45, "2 kg collar, smooth rod\nk = 300 N/m, L₀ = 0.4 m", fontsize=8, color=NAVY)
ax = axs[1]; labs = ["at A", "at B"]; T = [0, 4.386]; Vg = [5.886, 0]; Ve = [0, 1.5]
ax.bar(labs, T, color=BLUE, label="T"); ax.bar(labs, Vg, bottom=T, color=GREEN, label="V_g (datum B)"); ax.bar(labs, Ve, bottom=np.add(T, Vg), color=RED, label="V_e")
ax.axhline(5.886, color="k", ls=":", lw=0.8); ax.set_ylabel("energy (J)"); ax.set_title("T + V stays 5.89 J", fontsize=10); ax.legend(frameon=False, fontsize=8, loc="upper right"); ax.set_ylim(0, 8)
save(fig, "fig5_6.png")
