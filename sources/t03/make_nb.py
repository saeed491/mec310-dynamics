import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "03", "Curvilinear Motion of Particles", "Week 2, Session 3 (Mon 11 Jan 2027)",
       "§11.4 (Rectangular Components, Projectiles, Translating Frames), §11.5 (Tangential–Normal, Radial–Transverse)", [
    ("1", "Path explorer: x(t), y(t) with v and a arrows; a_t, a_n, ρ (Illustrative Problem 3.1)", "t"),
    ("2", "Projectile explorer: water monitor (Illustrative Problem 3.2)", "v₀, θ, h₀"),
    ("3", "Aiming: both launch angles to hit a target (Illustrative Problem 3.3)", "v₀, target x, y"),
    ("4", "Two ships: relative motion and closest approach (Illustrative Problem 3.5)", "speeds, initial gap"),
    ("5", "Tangential–normal: car on a bend; curvature of y = f(x) (Illustrative Problem 3.6)", "v, dv/dt, ρ"),
    ("6", "Radial–transverse: slewing-crane trolley (Illustrative Problem 3.8)", "θ̇, trolley law, t"),
    ("7", "Practice problems — check your hand solutions", "—"),
    ("8", "**Build it together (last 30 min)** — projectile(), nt_components(), polar_components()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Path Explorer: Vectors on a Curved Path

Drone of Illustrative Problem 3.1: **x = 4t, y = 0.5t² − 2t + 10**. Move the time slider and watch **v** (blue, always tangent) and **a** (red, constant and vertical here).
The printout splits a into a_t (along the path) and a_n (across it) and gives the radius of curvature ρ = v²/a_n.
""")
nb.code(r"""
# ── Section 1: path explorer ──────────────────────────────────────
ts = sp.symbols('t', real=True)
X, Y = 4*ts, sp.Rational(1, 2)*ts**2 - 2*ts + 10
VX, VY, AX, AY = sp.diff(X, ts), sp.diff(Y, ts), sp.diff(X, ts, 2), sp.diff(Y, ts, 2)
f = sp.lambdify(ts, [X, Y, VX, VY, AX, AY], 'numpy')
w1 = widgets.FloatSlider(value=3, min=0, max=6, step=0.1, description='t  (s)', style=SL, layout=LAY)
out1 = widgets.Output()

def plot_path(tt):
    T = np.linspace(0, 6, 300); x, y, *_ = f(T)
    x0, y0, vx, vy, ax_, ay = [float(np.broadcast_to(q, ())) for q in f(tt)]
    v = np.hypot(vx, vy); a = np.hypot(ax_, ay); at = (ax_*vx + ay*vy)/v; an = np.sqrt(max(a**2 - at**2, 0))
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(x, y, color=GRAY, lw=2); ax.plot(x0, y0, 'ko')
        ax.quiver(x0, y0, vx, vy, color=BLUE, angles='xy', scale_units='xy', scale=1, width=0.006, label='v')
        ax.quiver(x0, y0, 3*ax_, 3*ay, color=RED, angles='xy', scale_units='xy', scale=1, width=0.006, label='a (×3)')
        ax.set(xlabel='x (m)', ylabel='y (m)', title=f't = {tt:.1f} s'); ax.set_aspect('equal'); ax.legend(); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'v = ({vx:.2f}, {vy:.2f}) m/s, speed {v:.3f} m/s   |   a_t = {at:.3f}, a_n = {an:.3f} m/s²   |   ρ = ' + (f'{v**2/an:.2f} m' if an > 1e-9 else '∞'))

widgets.interactive_output(plot_path, {'tt': w1})
display(w1, out1)
""")

nb.md(r"""
---
## Section 2 — Projectile Explorer

Eqs. (3–6) and (3–7): x = (v₀ cos θ) t, y = h₀ + (v₀ sin θ) t − ½ g t². Defaults reproduce **Illustrative Problem 3.2** (30 m/s, 40°, 4 m).
The dashed curve shows what the **level-ground** formula would assume (h₀ = 0).

> **Question:** with h₀ > 0, is 45° still the angle of maximum range? Try it.
""")
nb.code(r"""
# ── Section 2: projectile explorer ────────────────────────────────
g = 9.81
w2_v = widgets.FloatSlider(value=30, min=5, max=60, step=1, description='v₀  (m/s)', style=SL, layout=LAY)
w2_a = widgets.FloatSlider(value=40, min=0, max=89, step=1, description='θ  (deg)', style=SL, layout=LAY)
w2_h = widgets.FloatSlider(value=4, min=0, max=50, step=0.5, description='h₀  (m)', style=SL, layout=LAY)
out2 = widgets.Output()

def plot_proj(v0, ang, h0):
    th = np.radians(ang); vx, vy = v0*np.cos(th), v0*np.sin(th)
    tf = (vy + np.sqrt(vy**2 + 2*g*h0))/g; t = np.linspace(0, tf, 300)
    angs = np.linspace(1, 89, 177); rng = [v0*np.cos(np.radians(a))*(v0*np.sin(np.radians(a)) + np.sqrt((v0*np.sin(np.radians(a)))**2 + 2*g*h0))/g for a in angs]
    with out2:
        out2.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.6))
        axs[0].plot(vx*t, h0 + vy*t - 0.5*g*t**2, color=BLUE, lw=2, label=f'h₀ = {h0} m')
        tl = 2*vy/g; tt = np.linspace(0, tl, 200); axs[0].plot(vx*tt, vy*tt - 0.5*g*tt**2, '--', color=GRAY, label='h₀ = 0')
        axs[0].axhline(0, color=BLUE, alpha=0.3, lw=4); axs[0].set(xlabel='x (m)', ylabel='y (m)', title='trajectory'); axs[0].legend(frameon=False); axs[0].grid(alpha=0.3)
        axs[1].plot(angs, rng, color=NAVY); axs[1].axvline(ang, color=RED, ls=':'); i = int(np.argmax(rng))
        axs[1].plot(angs[i], rng[i], 'o', color=GREEN); axs[1].set(xlabel='θ (deg)', ylabel='range (m)', title=f'best angle {angs[i]:.1f}° (not 45° if h₀ > 0)'); axs[1].grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'h_max = {h0 + vy**2/(2*g):.2f} m at t = {vy/g:.2f} s;  lands at t = {tf:.3f} s, range {vx*tf:.2f} m;  '
              f'impact {np.hypot(vx, vy - g*tf):.2f} m/s at {np.degrees(np.arctan2(g*tf - vy, vx)):.1f}° below horizontal')

widgets.interactive_output(plot_proj, {'v0': w2_v, 'ang': w2_a, 'h0': w2_h})
display(sliders(w2_v, w2_a, w2_h), out2)
""")

nb.md(r"""
---
## Section 3 — Aiming: Which Angles Hit the Target?

From Eq. (3–9) with 1/cos²θ = 1 + tan²θ: **A tan²θ − x tanθ + (y + A) = 0**, where A = g x²/(2v₀²).
Two real roots → two angles; a negative discriminant → the target is out of reach.
""")
nb.code(r"""
# ── Section 3: aiming ─────────────────────────────────────────────
w3_v = widgets.FloatSlider(value=50, min=10, max=80, step=1, description='v₀  (m/s)', style=SL, layout=LAY)
w3_x = widgets.FloatSlider(value=120, min=10, max=300, step=5, description='target x  (m)', style=SL, layout=LAY)
w3_y = widgets.FloatSlider(value=5, min=-30, max=60, step=1, description='target y  (m)', style=SL, layout=LAY)
out3 = widgets.Output()

def plot_aim(v0, X, Y):
    A = g*X**2/(2*v0**2); disc = X**2 - 4*A*(Y + A)
    with out3:
        out3.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.6)); ax.plot(X, Y, '*', color='goldenrod', ms=16)
        if disc < 0:
            print('Out of reach: the discriminant is negative. Increase v₀.')
        else:
            for u, c in zip(sorted([(X + np.sqrt(disc))/(2*A), (X - np.sqrt(disc))/(2*A)]), [GREEN, RED]):
                th = np.arctan(u); xx = np.linspace(0, X, 200)
                ax.plot(xx, xx*u - g*xx**2/(2*v0**2*np.cos(th)**2), color=c, lw=2, label=f'θ = {np.degrees(th):.1f}°, t = {X/(v0*np.cos(th)):.2f} s')
            ax.legend(frameon=False)
        ax.set(xlabel='x (m)', ylabel='y (m)'); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()

widgets.interactive_output(plot_aim, {'v0': w3_v, 'X': w3_x, 'Y': w3_y})
display(sliders(w3_v, w3_x, w3_y), out3)
""")

nb.md(r"""
---
## Section 4 — Two Ships: Relative Motion and Closest Approach

A sails north at v_A, B sails east at v_B, starting a distance d due west of A (Illustrative Problem 3.5).
In A's frame, B moves in a straight line with **v_B/A = v_B − v_A**; the closest point is where r_B/A ⟂ v_B/A.
""")
nb.code(r"""
# ── Section 4: two ships ──────────────────────────────────────────
w4_a = widgets.FloatSlider(value=10, min=1, max=20, step=0.5, description='v_A north (m/s)', style=SL, layout=LAY)
w4_b = widgets.FloatSlider(value=8, min=1, max=20, step=0.5, description='v_B east (m/s)', style=SL, layout=LAY)
w4_d = widgets.FloatSlider(value=3000, min=500, max=8000, step=100, description='B west of A, d (m)', style=SL, layout=LAY)
out4 = widgets.Output()

def plot_ships(vA, vB, d):
    vrel = np.array([vB, -vA]); r0 = np.array([-d, 0.0]); ts_ = -(r0 @ vrel)/(vrel @ vrel); rmin = r0 + vrel*ts_
    t = np.linspace(0, 2*ts_, 200)
    with out4:
        out4.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 4))
        axs[0].plot(0*t, vA*t, color=BLUE, lw=2, label='A'); axs[0].plot(-d + vB*t, 0*t, color=RED, lw=2, label='B')
        axs[0].plot([0, -d + vB*ts_], [vA*ts_, 0], '--', color=GREEN); axs[0].set(title='seen from the shore', xlabel='east (m)', ylabel='north (m)'); axs[0].legend(frameon=False)
        rel = r0[:, None] + vrel[:, None]*t
        axs[1].plot(rel[0], rel[1], color=NAVY, lw=2); axs[1].plot(0, 0, 's', color=BLUE); axs[1].plot([0, rmin[0]], [0, rmin[1]], '--', color=GREEN)
        axs[1].set(title='seen from ship A', xlabel='east (m)', ylabel='north (m)')
        for a in axs: a.set_aspect('equal'); a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'v_B/A = {np.linalg.norm(vrel):.2f} m/s at {np.degrees(np.arctan2(vA, vB)):.1f}° south of east;  closest {np.linalg.norm(rmin):.0f} m at t = {ts_:.1f} s')

widgets.interactive_output(plot_ships, {'vA': w4_a, 'vB': w4_b, 'd': w4_d})
display(sliders(w4_a, w4_b, w4_d), out4)
""")

nb.md(r"""
---
## Section 5 — Tangential and Normal Components

**5a · Car on a bend:** a_t = dv/dt, a_n = v²/ρ (Eq. 3–12). **5b · Curvature of a road y = x²/k** from Eq. (3–13).
""")
nb.code(r"""
# ── 5a: car on a bend ─────────────────────────────────────────────
w5_v = widgets.FloatSlider(value=54, min=10, max=140, step=2, description='speed (km/h)', style=SL, layout=LAY)
w5_t = widgets.FloatSlider(value=-2, min=-6, max=4, step=0.1, description='dv/dt  (m/s²)', style=SL, layout=LAY)
w5_r = widgets.FloatSlider(value=50, min=10, max=500, step=5, description='ρ  (m)', style=SL, layout=LAY)
out5 = widgets.Output()

def plot_nt(vk, at, rho):
    v = vk/3.6; an = v**2/rho; a = np.hypot(at, an)
    with out5:
        out5.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(4.5, 4.5))
        ax.quiver(0, 0, at, 0, color=GREEN, angles='xy', scale_units='xy', scale=1, label=f'a_t = {at:.2f}')
        ax.quiver(0, 0, 0, an, color=RED, angles='xy', scale_units='xy', scale=1, label=f'a_n = {an:.2f}')
        ax.quiver(0, 0, at, an, color=NAVY, angles='xy', scale_units='xy', scale=1, label=f'a = {a:.2f} m/s²')
        L = max(abs(at), an, 1)*1.3; ax.set(xlim=(-L, L), ylim=(-0.3*L, L), xlabel='along e_t', ylabel='along e_n (to centre)'); ax.set_aspect('equal'); ax.legend(frameon=False, loc='upper left'); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()

widgets.interactive_output(plot_nt, {'vk': w5_v, 'at': w5_t, 'rho': w5_r})
display(sliders(w5_v, w5_t, w5_r), out5)
""")
nb.code(r"""
# ── 5b: radius of curvature of y = x²/k (Eq. 3–13) ────────────────
xs = sp.symbols('x', real=True); k = 400
yx = xs**2/k
rho_expr = (1 + sp.diff(yx, xs)**2)**sp.Rational(3, 2)/sp.Abs(sp.diff(yx, xs, 2))
print('ρ(x) =', sp.simplify(rho_expr))
for xv in [0, 50, 100, 200]:
    print(f'  x = {xv:>3} m:  ρ = {float(rho_expr.subs(xs, xv)):8.1f} m')
""")

nb.md(r"""
---
## Section 6 — Radial and Transverse Components: Slewing-Crane Trolley

Illustrative Problem 3.8: **θ̇ = 0.15 rad/s, r = 10 + 2t²**. The plot separates the four acceleration terms of Eq. (3–15) — watch the **Coriolis term 2ṙθ̇** grow as the trolley speeds up.
""")
nb.code(r"""
# ── Section 6: crane trolley ──────────────────────────────────────
w6_w = widgets.FloatSlider(value=0.15, min=0.0, max=0.6, step=0.01, description='θ̇  (rad/s)', style=SL, layout=LAY)
w6_c = widgets.FloatSlider(value=2.0, min=0.0, max=4.0, step=0.1, description='trolley r = 10 + c t²,  c', style=SL, layout=LAY)
w6_t = widgets.FloatSlider(value=2.0, min=0.0, max=4.0, step=0.1, description='t  (s)', style=SL, layout=LAY)
out6 = widgets.Output()

def plot_polar(w, c, T):
    t = np.linspace(0, 4, 300); r = 10 + c*t**2; rd = 2*c*t; rdd = 2*c
    terms = {'r̈': rdd + 0*t, '−rθ̇²': -r*w**2, 'rθ̈': 0*t, '2ṙθ̇ (Coriolis)': 2*rd*w}
    with out6:
        out6.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.6))
        for (k_, v_), col in zip(terms.items(), [NAVY, BLUE, GRAY, RED]): ax.plot(t, v_, lw=2, color=col, label=k_)
        ax.axvline(T, color=GREEN, ls=':'); ax.set(xlabel='t (s)', ylabel='m/s²'); ax.legend(frameon=False, ncol=4); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        rT, rdT = 10 + c*T**2, 2*c*T
        vr, vth, ar, ath = rdT, rT*w, rdd - rT*w**2, 2*rdT*w
        print(f't = {T} s:  v_r = {vr:.3f}, v_θ = {vth:.3f}, |v| = {np.hypot(vr, vth):.3f} m/s;   a_r = {ar:.3f}, a_θ = {ath:.3f}, |a| = {np.hypot(ar, ath):.3f} m/s²')

widgets.interactive_output(plot_polar, {'w': w6_w, 'c': w6_c, 'T': w6_t})
display(sliders(w6_w, w6_c, w6_t), out6)
""")

nb.md(r"""
---
## Section 7 — Practice Problems

| Cell | Problem |
|---|---|
| 7a | Illustrative Problem 3.4 — does the ball clear the wall? |
| 7b | More Practice M3.4 — rain on a moving ship |
| 7c | Your Turn 3.8 — collar on a rotating rod (symbolic) |
""")
nb.code(r"""
# ── 7a: clearing a wall ───────────────────────────────────────────
v0, th, X, H = 22, np.radians(35), 30, 6.0
t = X/(v0*np.cos(th)); y = v0*np.sin(th)*t - 0.5*g*t**2
print(f't = {t:.3f} s,  y at wall = {y:.3f} m  →  ' + (f'clears by {y - H:.2f} m' if y > H else f'hits the wall {H - y:.2f} m below the top'))
""")
nb.code(r"""
# ── 7b: rain relative to the ship ─────────────────────────────────
v_rain, v_ship = np.array([0, -8.0]), np.array([6.0, 0])
v_rel = v_rain - v_ship
print(f'v_rain/ship = {v_rel} m/s, {np.linalg.norm(v_rel):.2f} m/s at {np.degrees(np.arctan2(abs(v_rel[0]), abs(v_rel[1]))):.1f}° from vertical (coming from ahead)')
""")
nb.code(r"""
# ── 7c: collar on a rotating rod ──────────────────────────────────
t = sp.symbols('t', real=True)
r, th = 1 + sp.Rational(1, 5)*t, t**2/2
rd, rdd, thd, thdd = sp.diff(r, t), sp.diff(r, t, 2), sp.diff(th, t), sp.diff(th, t, 2)
comp = {'v_r': rd, 'v_θ': r*thd, 'a_r': rdd - r*thd**2, 'a_θ': r*thdd + 2*rd*thd}
for k_, e in comp.items(): print(f'{k_:4} = {sp.simplify(e)}  →  at t = 2 s: {float(e.subs(t, 2)):.3f}')
""")

todo = r'''
def projectile(v0, angle_deg, h0=0.0, g=9.81, y_land=0.0):
    """Projectile from height h0 at speed v0 and angle (deg). Returns dict: t_apex, h_max, t_flight, range, v_impact, angle_impact_deg."""
    th = np.radians(angle_deg)
    vx, vy = v0 * np.cos(th), v0 * np.sin(th)
    # TODO 1: time to the top (vy − g t = 0, but not negative) and h_max
    # TODO 2: landing time from y_land = h0 + vy t − ½ g t²  (positive root)
    # TODO 3: range, impact speed and angle (use np.hypot and np.degrees(np.arctan2(...)))
    raise NotImplementedError


def nt_components(v, dvdt, rho):
    """a_t = dv/dt, a_n = v²/ρ (Eq. 3-12). Returns dict: a_t, a_n, a, angle_deg (between a and the tangent)."""
    # TODO
    raise NotImplementedError


def polar_components(r_expr, th_expr, at=None, t=sp.symbols('t', real=True)):
    """v_r = ṙ, v_θ = rθ̇, a_r = r̈ − rθ̇², a_θ = rθ̈ + 2ṙθ̇ (Eqs. 3-14, 3-15). Expressions, or numbers (+ v, a) at time `at`."""
    t = next((s for s in (sp.sympify(r_expr).free_symbols | sp.sympify(th_expr).free_symbols) if s.name == t.name), t)  # given: accept sp.symbols("t") too
    # TODO 1: derivatives of r and θ with sp.diff
    # TODO 2: the four components in a dict
    # TODO 3: if `at` is given, substitute and add the magnitudes v and a
    raise NotImplementedError
'''
tests = r'''    t = sp.symbols('t', real=True)
    tests = {
        'projectile (Illustrative Problem 3.2)':   lambda: abs(projectile(30, 40, h0=4)['range'] - 94.888) < 1e-2 and abs(projectile(30, 40, h0=4)['h_max'] - 22.953) < 1e-2,
        'projectile (level ground)':  lambda: abs(projectile(20, 45)['range'] - 400/9.81) < 1e-6 and abs(projectile(20, 45)['v_impact'] - 20) < 1e-9,
        'nt_components (Illustrative Problem 3.6)': lambda: abs(nt_components(15, -2, 50)['a'] - 4.9244) < 1e-3,
        'polar_components (Ex. 5.1)':  lambda: abs(polar_components(10 + 2*t**2, 0.15*t, at=2, t=t)['a'] - 4.3225) < 1e-3
                                               and abs(polar_components(10 + 2*t**2, 0.15*t, at=2, t=t)['a_theta'] - 2.4) < 1e-9,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.projectile, mec310dyn.nt_components)) + "\n\n" + \
      inspect.getsource(mec310dyn.polar_components).replace("def polar_components(r_expr, th_expr, at=None, t=t):", "def polar_components(r_expr, th_expr, at=None, t=sp.symbols('t', real=True)):")
use = r'''
t = sp.symbols('t', real=True)
print('Illustrative Problem 3.2:', {k: round(v, 3) for k, v in mec310dyn.projectile(30, 40, h0=4).items()})
print('Illustrative Problem 3.6:', mec310dyn.nt_components(15, -2, 50))
print('Illustrative Problem 3.8:', mec310dyn.polar_components(10 + 2*t**2, 0.15*t, at=2, t=t))
print('Functions in your library so far:', [n for n in dir(mec310dyn) if not n.startswith('_') and callable(getattr(mec310dyn, n)) and n not in ('np', 'sp')])
'''
build_section(nb, 8, "S03", "Topic 03: Curvilinear Motion of Particles", [
    ("projectile(v0, angle_deg, h0, g, y_land)", "launch speed, angle, height", "t_apex, h_max, t_flight, range, impact"),
    ("nt_components(v, dvdt, rho)", "speed, its rate, radius of curvature", "a_t, a_n, a, angle"),
    ("polar_components(r, θ, at)", "r(t), θ(t) as SymPy expressions", "v_r, v_θ, a_r, a_θ (and |v|, |a|)"),
], todo, tests, ref, ["projectile", "nt_components", "polar_components"], use,
    "Your library already holds Sessions 1–2; these are added below them.")

nb.md(r"""
---
**Next session (Wed 13 Jan):** Topic 04 — Newton's Second Law, §12.1–12.2. **Quiz 1 (Topics 01–03) in the first 30 minutes.**
**Assignment 2** (Topics 03–04) is due Monday 18 January, 13:30.
""")
nb.save("Topic03_CurvilinearMotion.ipynb")
