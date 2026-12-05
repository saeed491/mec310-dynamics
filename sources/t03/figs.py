import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Arc

NAVY = "#1F3864"; BLUE = "#2E5D9B"; RED = "#C0392B"; GREEN = "#2D6A1F"; GREY = "#555555"; GOLD = "#B8860B"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
g = 9.81


def arrow(ax, p, d, col, lab, off=(0.05, 0.05), lw=2, fs=11):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p, arrowprops=dict(arrowstyle="-|>", color=col, lw=lw))
    ax.text(p[0] + d[0] + off[0], p[1] + d[1] + off[1], lab, color=col, fontsize=fs, fontweight="bold")


# ---------- Figure 3-1: position, velocity, acceleration on a curved path ----------
fig, ax = plt.subplots(figsize=(6.6, 3.4)); ax.set_xlim(-0.3, 10); ax.set_ylim(-0.4, 5.2); ax.set_aspect("equal"); ax.axis("off")
s = np.linspace(0, 1, 200); X = 1 + 8*s; Y = 0.6 + 3.6*np.sin(np.pi*s*0.9)
ax.plot(X, Y, color=GREY, lw=2); ax.text(8.6, 1.6, "path", color=GREY, style="italic")
ax.annotate("", xy=(9.8, -0.1), xytext=(-0.2, -0.1), arrowprops=dict(arrowstyle="-|>", color="k")); ax.text(9.7, -0.38, "x")
ax.annotate("", xy=(-0.1, 5.1), xytext=(-0.1, -0.2), arrowprops=dict(arrowstyle="-|>", color="k")); ax.text(-0.28, 4.95, "y")
i = 70; P = (X[i], Y[i]); dX, dY = np.gradient(X)[i], np.gradient(Y)[i]; T = np.array([dX, dY]); T /= np.linalg.norm(T); ax.annotate("", xy=P, xytext=(-0.1, -0.1), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6)); ax.text(P[0]/2 - 0.5, P[1]/2 + 0.1, "r", color=NAVY, fontsize=12, fontweight="bold")
ax.plot(*P, "o", color="k", ms=6); ax.text(P[0] - 0.4, P[1] + 0.25, "P", fontsize=11)
arrow(ax, P, 2.2*T, BLUE, "v (tangent)", (0.05, 0.1))
ac = 0.9*T + 1.5*np.array([T[1], -T[0]])
arrow(ax, P, ac, RED, "a", (0.08, -0.25))
ax.text(5.2, 0.2, "v is always tangent to the path;\na points to the inside of the curve", fontsize=8.5, color=GREY, style="italic")
fig.tight_layout(); fig.savefig("fig3_1.png", dpi=220); plt.close(fig)

# ---------- Figure 3-2: Example 2.1 water-monitor jet ----------
v0, th, h0 = 30, np.radians(40), 4
tf = (v0*np.sin(th) + np.sqrt((v0*np.sin(th))**2 + 2*g*h0))/g
t = np.linspace(0, tf, 300); x = v0*np.cos(th)*t; y = h0 + v0*np.sin(th)*t - 0.5*g*t**2
ta = v0*np.sin(th)/g; xa, ya = v0*np.cos(th)*ta, h0 + (v0*np.sin(th))**2/(2*g)
fig, ax = plt.subplots(figsize=(6.8, 2.9))
ax.fill_between([-5, 105], -3, 0, color="#BFD7EA"); ax.text(80, -2, "water", color=BLUE)
ax.add_patch(Rectangle((-4, 0), 5, h0, fc="#888", ec="k")); ax.text(-3.6, h0 + 0.8, "tug", fontsize=8.5)
ax.plot(x, y, color=BLUE, lw=2.2)
ax.plot(xa, ya, "o", color=GREEN); ax.annotate(f"h_max = {ya:.1f} m", (xa, ya), (xa + 4, ya + 1.5), color=GREEN, fontsize=9)
ax.plot(x[-1], 0, "o", color=RED); ax.annotate(f"R = {x[-1]:.1f} m", (x[-1], 0), (x[-1] - 22, 4), color=RED, fontsize=9)
arrow(ax, (0.5, h0), (9*np.cos(th), 9*np.sin(th)), NAVY, "v₀ = 30 m/s, 40°", (-6, 1.2), fs=9)
ax.set(xlim=(-5, 105), ylim=(-3, 28), xlabel="x (m)", ylabel="y (m)"); ax.spines[["top", "right"]].set_visible(False); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig("fig3_2.png", dpi=220); plt.close(fig)

# ---------- Figure 3-3: Example 2.2 two aiming angles ----------
v0, X, Y = 50, 120, 5
A = g*X**2/(2*v0**2); us = np.roots([A, -X, Y + A])
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for u, col in zip(sorted(us), [GREEN, RED]):
    th = np.arctan(u); xx = np.linspace(0, X, 200); yy = xx*u - g*xx**2/(2*v0**2*np.cos(th)**2)
    ax.plot(xx, yy, color=col, lw=2, label=f"θ = {np.degrees(th):.1f}°")
ax.add_patch(Rectangle((X - 6, 0), 14, Y, fc="#DCE6F2", ec=NAVY)); ax.plot(X, Y, "*", color=GOLD, ms=14); ax.text(X - 12, Y + 6, "target deck", fontsize=9, color=NAVY)
ax.set(xlabel="x (m)", ylabel="y (m)", xlim=(-2, 130)); ax.legend(frameon=False, loc="upper left"); ax.grid(alpha=0.25); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("fig3_3.png", dpi=220); plt.close(fig)

# ---------- Figure 3-4: Example 3.1 two ships, relative motion ----------
vA = np.array([0, 10.0]); vB = np.array([8.0, 0]); rA0 = np.array([0, 0.0]); rB0 = np.array([-3000.0, 0])
vrel = vB - vA; ts = -((rB0 - rA0) @ vrel)/(vrel @ vrel)
tt = np.linspace(0, 400, 200)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
ax = axs[0]
ax.plot(rA0[0] + vA[0]*tt, rA0[1] + vA[1]*tt, color=BLUE, lw=2, label="ship A (north, 10 m/s)")
ax.plot(rB0[0] + vB[0]*tt, rB0[1] + vB[1]*tt, color=RED, lw=2, label="ship B (east, 8 m/s)")
pa, pb = rA0 + vA*ts, rB0 + vB*ts
ax.plot(*pa, "o", color=BLUE); ax.plot(*pb, "o", color=RED); ax.plot([pa[0], pb[0]], [pa[1], pb[1]], "--", color=GREEN)
ax.text((pa[0] + pb[0])/2 - 600, (pa[1] + pb[1])/2 + 200, f"closest\n{np.linalg.norm(pb - pa):.0f} m", color=GREEN, fontsize=8.5)
ax.set(xlabel="east (m)", ylabel="north (m)", title="seen from the shore"); ax.legend(frameon=False, fontsize=7.5, loc="upper left"); ax.set_aspect("equal"); ax.grid(alpha=0.25)
ax = axs[1]
rel = (rB0 - rA0)[:, None] + vrel[:, None]*tt
ax.plot(rel[0], rel[1], color=NAVY, lw=2); ax.plot(0, 0, "s", color=BLUE, ms=9); ax.text(80, 80, "A", color=BLUE)
pr = (rB0 - rA0) + vrel*ts; ax.plot([0, pr[0]], [0, pr[1]], "--", color=GREEN); ax.plot(*pr, "o", color=GREEN)
ax.annotate("", xy=rel[:, 60], xytext=rel[:, 40], arrowprops=dict(arrowstyle="-|>", color=NAVY))
ax.set(xlabel="east (m)", ylabel="north (m)", title="seen from ship A (r_B/A)"); ax.set_aspect("equal"); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig("fig3_4.png", dpi=220); plt.close(fig)

# ---------- Figure 3-5: tangential and normal components ----------
fig, ax = plt.subplots(figsize=(5.6, 3.4)); ax.set_xlim(-1, 9); ax.set_ylim(-0.5, 6); ax.set_aspect("equal"); ax.axis("off")
C = (4, 6.0); R = 5.0; phi = np.linspace(np.radians(200), np.radians(340), 200)
ax.plot(C[0] + R*np.cos(phi), C[1] + R*np.sin(phi), color=GREY, lw=6, alpha=0.35); ax.plot(C[0] + R*np.cos(phi), C[1] + R*np.sin(phi), color=GREY, lw=1)
p = np.radians(250); P = np.array([C[0] + R*np.cos(p), C[1] + R*np.sin(p)])
et = np.array([-np.sin(p), np.cos(p)]); en = np.array([C[0], C[1]]) - P; en /= np.linalg.norm(en)
ax.add_patch(Rectangle((P[0] - 0.35, P[1] - 0.2), 0.7, 0.4, angle=0, fc=BLUE, ec="k"))
ax.plot([P[0], C[0]], [P[1], C[1]], ":", color=GREY); ax.plot(*C, "+", color=GREY, ms=10); ax.text(C[0] + 0.15, C[1] - 0.45, "centre of\ncurvature", fontsize=7.5, color=GREY)
ax.text((P[0] + C[0])/2 - 0.45, (P[1] + C[1])/2 + 0.2, "ρ", fontsize=12, color=GREY)
arrow(ax, P, -1.4*et, GREEN, "a_t = dv/dt", (-1.9, -0.25), fs=9.5)
arrow(ax, P, 2.0*en, RED, "a_n = v²/ρ", (0.35, -0.35), fs=9.5)
a = -1.4*et + 2.0*en; arrow(ax, P, a, NAVY, "a", (-0.35, 0.1), lw=2.4)
arrow(ax, P, 1.0*et, GREY, "e_t", (0.05, -0.35), lw=1.2, fs=9);
fig.tight_layout(); fig.savefig("fig3_5.png", dpi=220); plt.close(fig)

# ---------- Figure 3-6: radial and transverse components (slewing crane) ----------
fig, ax = plt.subplots(figsize=(5.4, 3.6)); ax.set_xlim(-1, 9); ax.set_ylim(-1, 6.2); ax.set_aspect("equal"); ax.axis("off")
O = np.array([0.6, 0.4]); th = np.radians(32)
ax.add_patch(Circle(O, 0.35, fc="#888", ec="k")); ax.text(O[0] - 0.5, O[1] - 0.8, "slewing\ncentre O", fontsize=7.5, color=GREY)
er = np.array([np.cos(th), np.sin(th)]); eth = np.array([-np.sin(th), np.cos(th)])
end = O + 8.2*er; ax.plot([O[0], end[0]], [O[1], end[1]], color="#999", lw=7, solid_capstyle="round"); ax.text(*(O + 7.0*er + 0.35*eth), "jib", color=GREY, fontsize=8.5)
P = O + 5.0*er; ax.add_patch(Rectangle((P[0] - 0.3, P[1] - 0.3), 0.6, 0.6, fc="#F9E4B7", ec=NAVY, lw=1.4)); ax.text(P[0] + 0.15, P[1] - 0.8, "trolley", fontsize=8.5, color=NAVY)
ax.plot([O[0], O[0] + 3], [O[1], O[1]], "--", color=GREY, lw=0.8)
ax.add_patch(Arc(O, 2.6, 2.6, theta1=0, theta2=np.degrees(th), color=GOLD)); ax.text(O[0] + 1.45, O[1] + 0.22, "θ", color=GOLD, fontsize=12)
ax.annotate("", xy=O + 4.7*er - 0.5*eth, xytext=O - 0.5*eth, arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1)); ax.text(*(O + 2.2*er - 0.95*eth), "r", color=NAVY, fontsize=12)
arrow(ax, P, 1.4*er, RED, "e_r", (0.05, -0.1), fs=10)
arrow(ax, P, 1.4*eth, GREEN, "e_θ", (-0.2, 0.1), fs=10)
fig.tight_layout(); fig.savefig("fig3_6.png", dpi=220); plt.close(fig)
print("T03 figures done")
