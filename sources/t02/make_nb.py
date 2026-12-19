import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "02", "Rectilinear Motion & Motion of Several Particles", "Week 1, Session 2 (Wed 6 Jan 2027)",
       "§11.1B (Determining the Motion), §11.2 (Special Cases and Relative Motion), §11.3 (Graphical Solutions)", [
    ("1", "a = f(v) and a = f(x): survey probe and escape velocity (Illustrative Problems 2.2, 2.3)", "k, v₀"),
    ("2", "Free fall from a quay wall (Illustrative Problem 2.4)", "h, v₀"),
    ("3", "Two trucks: relative motion and overtaking (Illustrative Problem 2.6)", "a_A, v_B, gap"),
    ("4", "Crane hoist: dependent motion with n rope parts (Illustrative Problem 2.7)", "n, rope accel., t"),
    ("5", "a–t builder: areas → v–t → x–t (Illustrative Problem 2.8)", "3 phases"),
    ("6", "Practice problems — check your hand solutions", "—"),
    ("7", "**Build it together (last 30 min)** — motion_from_a(), uniform_accel(), dependent_motion()", "—"),
])
setup(nb)

# ---------------- Section 1 ----------------
nb.md(r"""
---
## Section 1 — Integrating a = f(v) and a = f(x)

**1a · Survey probe, a = −k v** (Illustrative Problem 2.2). Separating the variables gives

v = v₀ e^(−kt), x = (v₀/k)(1 − e^(−kt)), v = v₀ − k x

> **Question:** the probe never stops in finite time, yet it never passes x = v₀/k. How can both be true?
""")
nb.code(r"""
# ── 1a: a = −k v ───────────────────────────────────────────────────
w1_k  = widgets.FloatSlider(value=0.5, min=0.1, max=2.0, step=0.05, description='k  (1/s)', style=SL, layout=LAY)
w1_v0 = widgets.FloatSlider(value=10, min=2, max=20, step=0.5, description='v₀  (m/s)', style=SL, layout=LAY)
out1 = widgets.Output()

def plot_probe(k, v0):
    t = np.linspace(0, 8/k, 400)
    v = v0*np.exp(-k*t); x = v0/k*(1 - np.exp(-k*t))
    with out1:
        out1.clear_output(wait=True)
        fig, axs = plt.subplots(1, 3, figsize=(12, 3.2))
        axs[0].plot(t, v, color=BLUE, lw=2); axs[0].set(xlabel='t (s)', ylabel='v (m/s)', title='v(t)')
        axs[1].plot(t, x, color=NAVY, lw=2); axs[1].axhline(v0/k, color=RED, ls='--'); axs[1].set(xlabel='t (s)', ylabel='x (m)', title='x(t)')
        xs = np.linspace(0, v0/k, 100); axs[2].plot(xs, v0 - k*xs, color=GREEN, lw=2); axs[2].set(xlabel='x (m)', ylabel='v (m/s)', title='v(x)')
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'Maximum distance x_max = v0/k = {v0/k:.2f} m   |   time to lose 90% of the speed = ln(10)/k = {np.log(10)/k:.2f} s')

widgets.interactive_output(plot_probe, {'k': w1_k, 'v0': w1_v0})
display(sliders(w1_k, w1_v0), out1)
""")
nb.md(r"""
**1b · Vertically launched probe, a = −gR²/r²** (Illustrative Problem 2.3). From v dv = a dr:

v² = v₀² − 2gR + 2gR²/r  ⇒  r_max = 2gR² / (2gR − v₀²),  v_esc = √(2gR)

The dashed line shows what you would get by (wrongly) assuming g is constant.
""")
nb.code(r"""
# ── 1b: a = −g R² / r² ────────────────────────────────────────────
g, R = 9.81, 6.37e6
w1b = widgets.FloatSlider(value=8.0, min=1.0, max=11.1, step=0.1, description='v₀  (km/s)', style=SL, layout=LAY)
out1b = widgets.Output()

def plot_launch(v0_kms):
    v0 = v0_kms*1e3
    rmax = 2*g*R**2/(2*g*R - v0**2)
    r = np.linspace(R, rmax, 400); v = np.sqrt(np.clip(v0**2 - 2*g*R + 2*g*R**2/r, 0, None))
    h_const = v0**2/(2*g)
    with out1b:
        out1b.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4))
        ax.plot((r - R)/1e3, v/1e3, color=BLUE, lw=2, label='variable g (correct)')
        hc = np.linspace(0, h_const, 200); ax.plot(hc/1e3, np.sqrt(np.clip(v0**2 - 2*g*hc, 0, None))/1e3, '--', color=GRAY, label='constant g (wrong at this scale)')
        ax.set(xlabel='altitude (km)', ylabel='v (km/s)'); ax.legend(frameon=False); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'Maximum altitude = {(rmax - R)/1e3:,.0f} km   (constant-g estimate {h_const/1e3:,.0f} km)')
        print(f'Escape velocity √(2gR) = {np.sqrt(2*g*R)/1e3:.2f} km/s')

widgets.interactive_output(plot_launch, {'v0_kms': w1b})
display(w1b, out1b)
""")

# ---------------- Section 2 ----------------
nb.md(r"""
---
## Section 2 — Uniformly Accelerated Motion: Stone from a Quay Wall

y up from the water, a = −g. Eqs. (2–5) to (2–7): v = v₀ − gt, y = h + v₀t − ½gt², v² = v₀² − 2g(y − h).

> **Question:** set v₀ = 0. Does the time to reach the water depend on the mass of the stone?
""")
nb.code(r"""
# ── Section 2: free fall ──────────────────────────────────────────
w2_h  = widgets.FloatSlider(value=10, min=0, max=50, step=1, description='h above water (m)', style=SL, layout=LAY)
w2_v0 = widgets.FloatSlider(value=15, min=-20, max=30, step=0.5, description='v₀ up (m/s)', style=SL, layout=LAY)
out2 = widgets.Output()

def plot_stone(h, v0):
    g = 9.81
    t_hit = (v0 + np.sqrt(v0**2 + 2*g*h))/g
    t = np.linspace(0, t_hit, 300); y = h + v0*t - 0.5*g*t**2
    with out2:
        out2.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4))
        ax.plot(t, y, color=NAVY, lw=2); ax.axhline(0, color=BLUE, lw=3, alpha=0.4); ax.text(0.02*t_hit, 0.3, 'water', color=BLUE)
        if v0 > 0:
            ax.plot(v0/g, h + v0**2/(2*g), 'o', color=GREEN); ax.annotate(f'y_max = {h + v0**2/(2*g):.2f} m', (v0/g, h + v0**2/(2*g)), (v0/g + 0.1, h + v0**2/(2*g) - 3), color=GREEN)
        ax.set(xlabel='t (s)', ylabel='y (m)'); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'Hits the water at t = {t_hit:.3f} s with v = {v0 - g*t_hit:.2f} m/s   (check √(v₀² + 2gh) = {np.sqrt(v0**2 + 2*g*h):.2f} m/s)')

widgets.interactive_output(plot_stone, {'h': w2_h, 'v0': w2_v0})
display(sliders(w2_h, w2_v0), out2)
""")

# ---------------- Section 3 ----------------
nb.md(r"""
---
## Section 3 — Relative Motion: Container Truck Catching a Slower Truck

Truck A starts from rest at the gate with acceleration a_A; truck B is d ahead at constant v_B.
The gap is x_B/A = x_B − x_A (Eq. 2–8). It is largest when v_B/A = 0 and closes to zero when A overtakes.
""")
nb.code(r"""
# ── Section 3: two trucks ─────────────────────────────────────────
w3_a = widgets.FloatSlider(value=1.2, min=0.2, max=3, step=0.1, description='a_A  (m/s²)', style=SL, layout=LAY)
w3_v = widgets.FloatSlider(value=8, min=0, max=20, step=0.5, description='v_B  (m/s)', style=SL, layout=LAY)
w3_d = widgets.FloatSlider(value=60, min=0, max=200, step=5, description='B ahead by d  (m)', style=SL, layout=LAY)
out3 = widgets.Output()

def plot_trucks(aA, vB, d):
    tc = (vB + np.sqrt(vB**2 + 2*aA*d))/aA            # 0.5 aA t² = d + vB t
    t = np.linspace(0, 1.15*tc, 400); xA = 0.5*aA*t**2; xB = d + vB*t
    with out3:
        out3.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.4))
        axs[0].plot(t, xA, color=BLUE, lw=2, label='A'); axs[0].plot(t, xB, color=RED, lw=2, label='B')
        axs[0].plot(tc, 0.5*aA*tc**2, 'o', color=GREEN); axs[0].set(xlabel='t (s)', ylabel='x (m)', title='positions'); axs[0].legend(frameon=False)
        axs[1].plot(t, xB - xA, color=NAVY, lw=2); axs[1].axhline(0, color=GRAY); axs[1].set(xlabel='t (s)', ylabel='x_B/A (m)', title='gap')
        tg = vB/aA; axs[1].plot(tg, d + vB*tg - 0.5*aA*tg**2, 'o', color=GREEN)
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'A overtakes at t = {tc:.2f} s, x = {0.5*aA*tc**2:.1f} m;  v_A/B then = {aA*tc - vB:.2f} m/s')
        print(f'Largest gap = {d + vB*tg - 0.5*aA*tg**2:.1f} m at t = {tg:.2f} s (where v_B/A = 0)')

widgets.interactive_output(plot_trucks, {'aA': w3_a, 'vB': w3_v, 'd': w3_d})
display(sliders(w3_a, w3_v, w3_d), out3)
""")

# ---------------- Section 4 ----------------
nb.md(r"""
---
## Section 4 — Dependent Motion: Crane Hoist with n Rope Parts

With n parts of rope supporting the hook block, the constraint is n·y_B + s = const, so
v_B = −ṡ/n and a_B = −s̈/n (Eq. 2–11). More parts → slower hoisting, smaller rope force.
""")
nb.code(r"""
# ── Section 4: crane hoist ────────────────────────────────────────
w4_n = widgets.IntSlider(value=2, min=1, max=6, description='rope parts n', style=SL, layout=LAY)
w4_a = widgets.FloatSlider(value=0.6, min=0.1, max=2.0, step=0.1, description='rope accel. s̈ (m/s²)', style=SL, layout=LAY)
w4_t = widgets.FloatSlider(value=4, min=0.5, max=10, step=0.5, description='time t (s)', style=SL, layout=LAY)
out4 = widgets.Output()

def plot_hoist(n, a_s, T):
    t = np.linspace(0, T, 200); s_dot = a_s*t; vB = s_dot/n; rise = 0.5*a_s*t**2/n
    with out4:
        out4.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.2))
        axs[0].plot(t, s_dot, color=GREEN, lw=2, label='rope speed ṡ'); axs[0].plot(t, vB, color=BLUE, lw=2, label='container speed (up)')
        axs[0].set(xlabel='t (s)', ylabel='speed (m/s)'); axs[0].legend(frameon=False)
        axs[1].plot(t, 0.5*a_s*t**2, color=GREEN, lw=2, label='rope reeled in s'); axs[1].plot(t, rise, color=BLUE, lw=2, label='container rise')
        axs[1].set(xlabel='t (s)', ylabel='length (m)'); axs[1].legend(frameon=False)
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'Constraint: {n}·y_B + s = const  →  a_B = −{a_s}/{n} = {-a_s/n:.3f} m/s² (up)')
        print(f'At t = {T} s: rope speed {a_s*T:.2f} m/s, container {a_s*T/n:.2f} m/s up, risen {0.5*a_s*T**2/n:.2f} m')

widgets.interactive_output(plot_hoist, {'n': w4_n, 'a_s': w4_a, 'T': w4_t})
display(sliders(w4_n, w4_a, w4_t), out4)
""")

# ---------------- Section 5 ----------------
nb.md(r"""
---
## Section 5 — Graphical Method: Build v–t and x–t from an a–t Record

Three phases of constant acceleration. The code integrates numerically with the **trapezoidal rule** — exactly "area under the curve".
Defaults reproduce **Illustrative Problem 2.8** (the lift): 1.2 m/s² for 2 s, 0 for 6 s, −0.8 m/s² for 3 s.
""")
nb.code(r"""
# ── Section 5: a–t builder ────────────────────────────────────────
ws = [widgets.FloatSlider(value=v, min=lo, max=hi, step=st, description=d, style=SL, layout=LAY) for v, lo, hi, st, d in [
    (1.2, -3, 3, 0.1, 'a₁ (m/s²)'), (2, 0.5, 20, 0.5, 'duration 1 (s)'),
    (0.0, -3, 3, 0.1, 'a₂ (m/s²)'), (6, 0, 30, 0.5, 'duration 2 (s)'),
    (-0.8, -3, 3, 0.1, 'a₃ (m/s²)'), (3, 0.5, 20, 0.5, 'duration 3 (s)')]]
out5 = widgets.Output()

def plot_at(a1, d1, a2, d2, a3, d3):
    T = d1 + d2 + d3; t = np.linspace(0, T, 1500)
    a = np.where(t < d1, a1, np.where(t < d1 + d2, a2, a3))
    v = np.concatenate([[0], np.cumsum((a[1:] + a[:-1])/2*np.diff(t))])
    x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1])/2*np.diff(t))])
    dist = np.concatenate([[0], np.cumsum(np.abs((v[1:] + v[:-1])/2)*np.diff(t))])
    with out5:
        out5.clear_output(wait=True)
        fig, axs = plt.subplots(3, 1, figsize=(8, 6.5), sharex=True)
        axs[0].plot(t, a, color=RED, lw=2); axs[0].fill_between(t, a, 0, color=RED, alpha=0.12); axs[0].set_ylabel('a (m/s²)')
        axs[1].plot(t, v, color=BLUE, lw=2); axs[1].fill_between(t, v, 0, color=BLUE, alpha=0.12); axs[1].set_ylabel('v (m/s)')
        axs[2].plot(t, x, color=NAVY, lw=2); axs[2].set_ylabel('x (m)'); axs[2].set_xlabel('t (s)')
        for ax in axs: ax.axhline(0, color=GRAY, lw=0.8); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'v_max = {v.max():.2f} m/s,  v at end = {v[-1]:.2f} m/s,  displacement = {x[-1]:.2f} m,  distance = {dist[-1]:.2f} m')

widgets.interactive_output(plot_at, dict(zip(['a1', 'd1', 'a2', 'd2', 'a3', 'd3'], ws)))
display(sliders(*ws), out5)
""")

# ---------------- Section 6 ----------------
nb.md(r"""
---
## Section 6 — Practice Problems

Solve **by hand first**, then run these cells to check.

| Cell | Problem |
|---|---|
| 6a | More Practice M2.2 — coasting car, a = −(0.4 + 0.0012v²) |
| 6b | Your Turn 2.4 — stone in a mine shaft with sound delay |
| 6c | Your Turn 2.6 — two cars on a highway |
""")
nb.code(r"""
# ── 6a: coasting car — integrate numerically and symbolically ─────
p, q, v0 = 0.4, 0.0012, 30.0
dist, _ = quad(lambda v: v/(p + q*v**2), 0, v0)      # dx = v dv / (−a)
time, _ = quad(lambda v: 1/(p + q*v**2), 0, v0)      # dt = dv / (−a)
print(f'Distance to stop = {dist:.1f} m,  time to stop = {time:.2f} s')
v = sp.symbols('v', positive=True)
print('Symbolic distance:', sp.simplify(sp.integrate(v/(sp.Rational(2, 5) + sp.Rational(3, 2500)*v**2), (v, 0, 30))))
""")
nb.code(r"""
# ── 6b: mine shaft — total time = fall + sound ────────────────────
from scipy.optimize import brentq
H, c, g = 45.0, 340.0, 9.81
t_fall = np.sqrt(2*H/g)
print(f'(a) fall {t_fall:.3f} s + sound {H/c:.3f} s = {t_fall + H/c:.3f} s')
v0 = brentq(lambda v0: (-v0 + np.sqrt(v0**2 + 2*g*H))/g + H/c - 2.5, 0, 50)
print(f'(b) throw down at v0 = {v0:.2f} m/s')
""")
nb.code(r"""
# ── 6c: two cars ──────────────────────────────────────────────────
vA, vB0, aB = 90/3.6, 54/3.6, 1.5
t = sp.symbols('t', positive=True)
tc = sp.solve(sp.Eq(vA*t, vB0*t + aB*t**2/2), t)[0]
print(f't = {float(tc):.2f} s, x = {vA*float(tc):.1f} m, v_B = {vB0 + aB*float(tc):.1f} m/s, v_B/A = {vB0 + aB*float(tc) - vA:.1f} m/s')
""")

# ---------------- Section 7: build ----------------
todo = r'''
def motion_from_a(a_expr, var, v0=0, x0=0):
    """Integrate a known acceleration (§11.1B, Eqs. 2-1 to 2-3).
    var is the symbol t, x or v:  a = f(t) → (v(t), x(t));  a = f(x) → v²(x);  a = f(v) → (t(v), x(v))."""
    u = sp.Dummy('u', real=True)
    case = str(var)
    if case == 't':
        # TODO: v = v0 + ∫₀ᵗ a du,  then  x = x0 + ∫₀ᵗ v du
        raise NotImplementedError
    if case == 'x':
        # TODO: v² = v0² + 2 ∫ from x0 to x of a du
        raise NotImplementedError
    if case == 'v':
        # TODO: t = ∫ from v0 to v of du / a,   x = x0 + ∫ from v0 to v of u du / a
        raise NotImplementedError
    raise ValueError('name the variable symbol t, x or v')


def uniform_accel(x0, v0, a, t=None, x=None):
    """Uniformly accelerated motion (Eqs. 2-5 to 2-7).
    Give t → (x, v).   Give x → list of (t, v) for every t ≥ 0 at which the particle is at x."""
    if t is not None:
        # TODO: Eqs. 2-6 and 2-5
        raise NotImplementedError
    # TODO: solve x0 + v0 t + ½ a t² = x for t (quadratic formula; a = 0 is a special case); keep t ≥ 0
    raise NotImplementedError


def dependent_motion(constraints, known):
    """Dependent motion (Eq. 2-11). constraints: one dict {name: coefficient} per cable (Σ c·x = const).
    known: dict of known velocities (or accelerations). Returns the unknown ones."""
    if isinstance(constraints, dict):
        constraints = [constraints]
    # TODO: 1) list the unknown names  2) one equation Σ c·v = 0 per cable  3) sp.solve  4) return a dict of floats
    raise NotImplementedError
'''
tests = r'''    t, x, v = sp.symbols('t x v', real=True)
    tests = {
        'motion_from_a: a = f(t)': lambda: sp.simplify(motion_from_a(6*t, t, v0=2)[0] - (3*t**2 + 2)) == 0
                                           and sp.simplify(motion_from_a(6*t, t, v0=2)[1] - (t**3 + 2*t)) == 0,
        'motion_from_a: a = f(x)': lambda: abs(float(motion_from_a(-16*x, x, v0=0, x0=sp.Rational(1, 4)).subs(x, 0)) - 1) < 1e-9,
        'motion_from_a: a = f(v)': lambda: abs(float(motion_from_a(-v/2, v, v0=10)[0].subs(v, 1)) - 2*np.log(10)) < 1e-9
                                           and abs(float(motion_from_a(-v/2, v, v0=10)[1].subs(v, 1)) - 18) < 1e-9,
        'uniform_accel (t given)': lambda: np.allclose(uniform_accel(10, 15, -9.81, t=1), (20.095, 5.19)),
        'uniform_accel (x given)': lambda: abs(uniform_accel(10, 15, -9.81, x=0)[0][0] - 3.6211) < 1e-3,
        'dependent_motion':        lambda: abs(dependent_motion({'B': 2, 's': 1}, {'s': 2.4})['B'] + 1.2) < 1e-9
                                           and abs(dependent_motion({'A': 2, 'B': 2, 'C': 1}, {'A': 0.3, 'C': -0.2})['B'] + 0.2) < 1e-9,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.motion_from_a, mec310dyn.uniform_accel, mec310dyn.dependent_motion))
use = r'''
t, x, v = sp.symbols('t x v', real=True)
print('Illustrative Problem 2.2:', mec310dyn.motion_from_a(-v/2, v, v0=10))
print('Illustrative Problem 2.4:', mec310dyn.uniform_accel(10, 15, -9.81, x=0))
print('Illustrative Problem 2.7:', mec310dyn.dependent_motion({'B': 2, 's': 1}, {'s': 2.4}))
print('Session 1 functions still there:', mec310dyn.weight(1500), 'N')
'''
build_section(nb, 7, "S02", "Topic 02: Rectilinear Motion & Several Particles", [
    ("motion_from_a(a_expr, var, v0, x0)", "a as f(t), f(x) or f(v)", "v(t), x(t) · v²(x) · t(v), x(v)"),
    ("uniform_accel(x0, v0, a, t=…, x=…)", "constant a; a time or a position", "(x, v) or every (t, v) at x"),
    ("dependent_motion(constraints, known)", "cable equations; known velocities", "the unknown velocities"),
], todo, tests, ref, ["motion_from_a", "uniform_accel", "dependent_motion"], use,
    "Your library already holds Session 1's functions; these are added below them.")

nb.md(r"""
---
**Next session:** Topic 03 — Curvilinear Motion of Particles, §11.4–11.5 (Mon 11 Jan). Read these sections before the next lecture.
**Assignment 1 is due at 13:30 on Monday 11 January** — Problems 3–5 use today's material; Problem 7 uses your library.
""")
nb.save("Topic02_RectilinearMotion.ipynb")
