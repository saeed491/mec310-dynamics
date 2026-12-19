import nbformat as nbf

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# MEC 310 — Dynamics
## Topic 01: Introduction to Dynamics — Week 1, Session 1

**Textbook:** Beer, Johnston & Cornwell, *Vector Mechanics for Engineers: Dynamics*, 12th Ed.
**Sections:** Chapter 11 introduction and §11.1A (Position, Velocity and Acceleration)

---

| Section | Content | Sliders |
|---|---|---|
| 1 | Units, weight and cable tension (Illustrative Problem 1.1) | m, a, planet |
| 2 | Motion explorer — x(t) → v(t), a(t), reversals, distance (Illustrative Problem 1.4) | c₃, c₂, c₁, c₀, t_end |
| 3 | Integrating a(t) — exact vs numerical (Illustrative Problem 1.6) | A, B, v₀, x₀, t_end |
| 4 | Practice problems — check your hand solutions (Your Turn 1.4, 1.6, 1.8) | Problem-specific |
| 5 | **Build it together (last 30 min)** — write functions for the course library `mec310dyn.py` | — |

> **How to use:** Run all cells first (Runtime → Run all). Move any slider and the plots update instantly.
> **Sharing:** File → Save a copy in Drive gives you your own editable copy. The course library you build in Section 5 is saved to your Google Drive and grows every session.
""")

code(r"""
# ── Setup (run once) ──────────────────────────────────────────────
import sys
IN_COLAB = 'google.colab' in sys.modules
if IN_COLAB:
    !pip install ipywidgets --quiet

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, Markdown
from scipy.integrate import solve_ivp

plt.rcParams.update({
    'font.family': 'serif', 'font.size': 11,
    'axes.labelsize': 12, 'axes.titlesize': 13,
    'axes.spines.top': False, 'axes.spines.right': False,
    'figure.dpi': 110,
})

NAVY = '#1F3864'; BLUE = '#2E75B6'; RED = '#C00000'
GREEN = '#375623'; GRAY = '#767676'; LGRAY = '#DDDDDD'

SL  = {'description_width': '140px'}          # slider label style
LAY = widgets.Layout(width='460px')
# ── Your details (used only to log your library saves to the course tracker) ──
STUDENT_ID   = ''      # e.g. '1098765'
STUDENT_NAME = ''      # e.g. 'Fatima Al Mansoori'
TRACK_URL    = 'https://script.google.com/macros/s/AKfycbxmLeyPWhmX5AXpLZPbPy_fpP0KrT-Ju2Pu5wPPVBqGQ05YGlsMbxPC4LluAkRfFoED/exec'   # course tracker (instructor)
print('Setup complete ✓' + ('' if STUDENT_ID else '   ⚠ fill in STUDENT_ID and STUDENT_NAME above, then re-run'))
""")

# ---------------- Section 1 ----------------
md(r"""
---
## Section 1 — Units, Weight and Cable Tension

**Sliders:** mass m, upward acceleration a, and the planet (value of g).
The free-body diagram gives T − mg = ma, so T = m(g + a).

| Equation | Formula |
|---|---|
| Eq. (1-1) | ΣF = m a |
| Eq. (1-3) | W = m g |

> **Question:** By what percentage does the cable tension exceed the weight when a = 0.5 m/s²? What happens when a is negative (the load is lowered and speeding up)?
""")

code(r"""
# ── Section 1: Weight and cable tension calculator ────────────────

G_VALUES = {'Earth (9.81 m/s²)': 9.81, 'Moon (1.62 m/s²)': 1.62, 'Mars (3.71 m/s²)': 3.71}
N_PER_LB = 4.448

w1_m   = widgets.FloatSlider(value=24000, min=100, max=60000, step=100, description='m  (kg)', style=SL, layout=LAY, readout_format='.0f')
w1_a   = widgets.FloatSlider(value=0.50, min=-3.0, max=3.0, step=0.05, description='a upward  (m/s²)', style=SL, layout=LAY, readout_format='.2f')
w1_g   = widgets.Dropdown(options=list(G_VALUES), value='Earth (9.81 m/s²)', description='Planet', style=SL, layout=LAY)
out1   = widgets.Output()

def plot_tension(m, a, planet):
    g = G_VALUES[planet]
    W = m * g
    T = m * (g + a)
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(6.5, 3.2))
        bars = ax.barh(['Weight  W = mg', 'Tension  T = m(g + a)'], [W/1e3, T/1e3], color=[RED, BLUE])
        for b, val in zip(bars, [W/1e3, T/1e3]):
            ax.text(b.get_width(), b.get_y() + b.get_height()/2, f'  {val:,.1f} kN', va='center')
        ax.set_xlabel('Force (kN)'); ax.set_title(f'{planet}:  m = {m:,.0f} kg,  a = {a:+.2f} m/s²')
        ax.set_xlim(0, max(W, T, 1)/1e3 * 1.3)
        plt.tight_layout(); plt.show()
        print(f'W = {W:,.0f} N = {W/1e3:,.1f} kN = {W/N_PER_LB:,.0f} lb')
        print(f'T = {T:,.0f} N = {T/1e3:,.1f} kN      T/W = {T/W:.3f}')
        if T < 0:
            print('⚠  T < 0: a cable cannot push — the load would be in free fall (a ≤ −g).')

ui1 = widgets.interactive_output(plot_tension, {'m': w1_m, 'a': w1_a, 'planet': w1_g})
display(widgets.VBox([w1_m, w1_a, w1_g]), out1)
""")

# ---------------- Section 2 ----------------
md(r"""
---
## Section 2 — Motion Explorer: x(t) → v(t) and a(t)

**Sliders:** the coefficients of x(t) = c₃t³ + c₂t² + c₁t + c₀ and the end time.
SymPy differentiates x(t) exactly; the code finds every reversal point (v = 0) and adds |Δx| over each sub-interval to get the **total distance**.

| Equation | Formula |
|---|---|
| Eq. (1-4) | v = dx/dt |
| Eq. (1-5) | a = dv/dt = d²x/dt² |

Default values reproduce **Illustrative Problem 1.4**: x = 2t³ − 15t² + 24t + 4, 0 ≤ t ≤ 5 s.

> **Question:** Set c₃ = 0. Why can the particle now reverse at most once?
""")

code(r"""
# ── Section 2: Motion explorer ────────────────────────────────────

t_sym = sp.symbols('t', real=True)

def analyse_motion(c3, c2, c1, c0, t_end):
    # Return symbolic v, a and the reversal analysis for x(t) = c3 t³ + c2 t² + c1 t + c0
    x_expr = c3*t_sym**3 + c2*t_sym**2 + c1*t_sym + c0
    v_expr = sp.diff(x_expr, t_sym)
    a_expr = sp.diff(v_expr, t_sym)
    roots = sorted(float(r) for r in sp.solve(sp.Eq(v_expr, 0), t_sym)
                   if r.is_real and 0 < float(r) < t_end)
    x_f = sp.lambdify(t_sym, x_expr, 'numpy')
    pts = [0.0] + roots + [float(t_end)]
    legs = [abs(x_f(b) - x_f(a)) for a, b in zip(pts[:-1], pts[1:])]
    return dict(x=x_expr, v=v_expr, a=a_expr, roots=roots, pts=pts, legs=legs,
                disp=x_f(t_end) - x_f(0), dist=sum(legs))

w2_c3 = widgets.FloatSlider(value=2,   min=-5,  max=5,  step=0.5, description='c₃  (m/s³)', style=SL, layout=LAY)
w2_c2 = widgets.FloatSlider(value=-15, min=-30, max=30, step=0.5, description='c₂  (m/s²)', style=SL, layout=LAY)
w2_c1 = widgets.FloatSlider(value=24,  min=-50, max=50, step=1,   description='c₁  (m/s)',  style=SL, layout=LAY)
w2_c0 = widgets.FloatSlider(value=4,   min=-20, max=20, step=1,   description='c₀  (m)',    style=SL, layout=LAY)
w2_T  = widgets.FloatSlider(value=5,   min=1,   max=10, step=0.5, description='t_end  (s)', style=SL, layout=LAY)
out2  = widgets.Output()

def plot_motion(c3, c2, c1, c0, t_end):
    R = analyse_motion(c3, c2, c1, c0, t_end)
    t = np.linspace(0, t_end, 500)
    fx, fv, fa = (sp.lambdify(t_sym, R[k], 'numpy') for k in ('x', 'v', 'a'))
    xs, vs, as_ = (np.broadcast_to(f(t), t.shape) for f in (fx, fv, fa))
    with out2:
        out2.clear_output(wait=True)
        fig, axs = plt.subplots(3, 1, figsize=(7.5, 7), sharex=True)
        for ax, y, lab, col in zip(axs, [xs, vs, as_], ['x (m)', 'v (m/s)', 'a (m/s²)'], [NAVY, BLUE, RED]):
            ax.plot(t, y, color=col, lw=2); ax.axhline(0, color=GRAY, lw=0.8); ax.set_ylabel(lab)
            for r in R['roots']:
                ax.axvline(r, color=GREEN, ls='--', lw=1)
        axs[1].fill_between(t, vs, 0, where=vs >= 0, color=BLUE, alpha=0.15)
        axs[1].fill_between(t, vs, 0, where=vs < 0, color=RED, alpha=0.15)
        for r in R['roots']:
            axs[0].plot(r, fx(r), 'o', color=GREEN)
        axs[2].set_xlabel('t (s)')
        axs[0].set_title('x(t) = ' + str(sp.nsimplify(R['x'])))
        plt.tight_layout(); plt.show()
        print(f"v(t) = {sp.nsimplify(R['v'])}      a(t) = {sp.nsimplify(R['a'])}")
        if R['roots']:
            for r in R['roots']:
                print(f'  reversal at t = {r:.3f} s:  x = {fx(r):.3f} m,  a = {float(fa(r)):.3f} m/s²')
        else:
            print('  no reversal in this interval')
        print(f"Displacement = {R['disp']:.3f} m      Total distance = {R['dist']:.3f} m")

ui2 = widgets.interactive_output(plot_motion, {'c3': w2_c3, 'c2': w2_c2, 'c1': w2_c1, 'c0': w2_c0, 't_end': w2_T})
display(widgets.VBox([w2_c3, w2_c2, w2_c1, w2_c0, w2_T]), out2)
""")

# ---------------- Section 3 ----------------
md(r"""
---
## Section 3 — Integrating the Acceleration: a = A + Bt

**Sliders:** A, B, the initial conditions v₀ and x₀, and the end time.
The **exact** solution (by hand integration) is drawn as a line; a **numerical** solution (SciPy `solve_ivp`) is drawn as dots. They must agree.

Exact solution with the initial conditions as limits:

v = v₀ + At + ½Bt²  x = x₀ + v₀t + ½At² + ⅙Bt³

Default values reproduce **Illustrative Problem 1.6**: a = 6t, v₀ = 2 m/s, x₀ = 0, t = 3 s.
""")

code(r"""
# ── Section 3: Exact vs numerical integration of a(t) ─────────────

w3_A  = widgets.FloatSlider(value=0,  min=-10, max=10, step=0.5, description='A  (m/s²)',  style=SL, layout=LAY)
w3_B  = widgets.FloatSlider(value=6,  min=-10, max=10, step=0.5, description='B  (m/s³)',  style=SL, layout=LAY)
w3_v0 = widgets.FloatSlider(value=2,  min=-20, max=20, step=0.5, description='v₀  (m/s)',  style=SL, layout=LAY)
w3_x0 = widgets.FloatSlider(value=0,  min=-20, max=20, step=0.5, description='x₀  (m)',    style=SL, layout=LAY)
w3_T  = widgets.FloatSlider(value=3,  min=0.5, max=10, step=0.5, description='t_end  (s)', style=SL, layout=LAY)
out3  = widgets.Output()

def exact_va(A, B, v0, x0, t):
    v = v0 + A*t + 0.5*B*t**2
    x = x0 + v0*t + 0.5*A*t**2 + B*t**3/6
    return v, x

def plot_integration(A, B, v0, x0, t_end):
    t = np.linspace(0, t_end, 300)
    v, x = exact_va(A, B, v0, x0, t)
    sol = solve_ivp(lambda tt, y: [y[1], A + B*tt], (0, t_end), [x0, v0],
                    t_eval=np.linspace(0, t_end, 16), rtol=1e-9, atol=1e-12)
    with out3:
        out3.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
        axs[0].plot(t, v, color=BLUE, lw=2, label='exact'); axs[0].plot(sol.t, sol.y[1], 'o', color=RED, ms=5, label='numerical')
        axs[1].plot(t, x, color=NAVY, lw=2, label='exact'); axs[1].plot(sol.t, sol.y[0], 'o', color=RED, ms=5, label='numerical')
        axs[0].set(xlabel='t (s)', ylabel='v (m/s)', title='Velocity'); axs[1].set(xlabel='t (s)', ylabel='x (m)', title='Position')
        for ax in axs: ax.legend(frameon=False); ax.axhline(0, color=GRAY, lw=0.8)
        plt.tight_layout(); plt.show()
        vT, xT = exact_va(A, B, v0, x0, t_end)
        print(f'At t = {t_end:.2f} s:  v = {vT:.3f} m/s,  x = {xT:.3f} m')
        print(f'Numerical:          v = {sol.y[1][-1]:.3f} m/s,  x = {sol.y[0][-1]:.3f} m')

ui3 = widgets.interactive_output(plot_integration, {'A': w3_A, 'B': w3_B, 'v0': w3_v0, 'x0': w3_x0, 't_end': w3_T})
display(widgets.VBox([w3_A, w3_B, w3_v0, w3_x0, w3_T]), out3)
""")

# ---------------- Section 4 ----------------
md(r"""
---
## Section 4 — Practice Problems (Interactive)

Solve each problem **by hand first**, then use these cells to check your answers.

| Problem | Topic |
|---|---|
| 4a | Your Turn 1.4 — reversal points and total distance for x = t³ − 9t² + 24t |
| 4b | Your Turn 1.6 — a = 4 − 2t from rest |
| 4c | Your Turn 1.8 — a = −kx, using a = v dv/dx |
""")

code(r"""
# ── Practice 4a: reuse the Section 2 analysis ─────────────────────
# Change the numbers below to match your problem, then run the cell.

R = analyse_motion(c3=1, c2=-9, c1=24, c0=0, t_end=6)
print('x(t) =', R['x'])
print('v(t) =', sp.factor(R['v']), '     a(t) =', R['a'])
print('v = 0 at t =', [round(r, 3) for r in R['roots']], 's')
print(f"Displacement = {R['disp']:.2f} m,  total distance = {R['dist']:.2f} m")
""")

code(r"""
# ── Practice 4b: reuse the Section 3 exact solution ───────────────
A, B, v0, x0 = 4, -2, 0, 0               # a = 4 − 2t, starts from rest at x = 0
t = np.linspace(0, 6, 601)
v, x = exact_va(A, B, v0, x0, t)
i_max = np.argmax(v)
t_rest = t[1:][np.isclose(v[1:], 0, atol=1e-9)]
print(f'v_max = {v[i_max]:.2f} m/s at t = {t[i_max]:.2f} s')
print(f'next at rest at t = {t_rest[0]:.2f} s,  x = {exact_va(A, B, v0, x0, t_rest[0])[1]:.2f} m')
""")

code(r"""
# ── Practice 4c: a = −k x, released from rest at x₀ ───────────────
# v dv = a dx  →  ½v² = ½k(x₀² − x²)  →  v = √(k(x₀² − x²))

w4c_k  = widgets.FloatSlider(value=4.0, min=0.5, max=10, step=0.5, description='k  (1/s²)', style=SL, layout=LAY)
w4c_x0 = widgets.FloatSlider(value=0.5, min=0.1, max=2.0, step=0.1, description='x₀  (m)',  style=SL, layout=LAY)
out4c  = widgets.Output()

def solve_4c(k, x0):
    x = np.linspace(-x0, x0, 400)
    v = np.sqrt(np.clip(k*(x0**2 - x**2), 0, None))
    with out4c:
        out4c.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(6.5, 3.2))
        ax.plot(x, v, color=BLUE, lw=2); ax.plot(x, -v, color=BLUE, lw=2, ls='--')
        ax.set(xlabel='x (m)', ylabel='v (m/s)', title='Phase plot: v versus x')
        ax.axhline(0, color=GRAY, lw=0.8); ax.axvline(0, color=GRAY, lw=0.8)
        plt.tight_layout(); plt.show()
        print(f'Speed at x = 0:  v = √k · x₀ = {np.sqrt(k)*x0:.3f} m/s')

ui4c = widgets.interactive_output(solve_4c, {'k': w4c_k, 'x0': w4c_x0})
display(widgets.VBox([w4c_k, w4c_x0]), out4c)
""")

# ---------------- Section 5 ----------------
md(r"""
---
## Section 5 — Build It Together (last 30 minutes) 🛠️

Every session ends with us writing **small, tested Python functions** for that session's topic. They are saved to one file in your Google Drive — the **course library** `mec310dyn.py`. By Week 6 this library holds the whole course, and it becomes the engine of the MEC 310 web app.

**Today's three functions:**

| Function | Input | Output |
|---|---|---|
| `weight(m, g=9.81)` | mass (kg) | weight (N) |
| `kinematics_from_x(x_expr)` | x(t) as a SymPy expression | (v(t), a(t)) |
| `total_distance(x_expr, t0, t1)` | x(t) and a time interval | total distance (m) |

**Steps:** 5.1 connect your Drive → 5.2 write the functions together → 5.3 run the tests → 5.4 save to the library (each save is logged to the course tracker under your student ID).

> Lost your library, or missed a session? Run `!pip install -q git+https://github.com/saeed491/mec310-dynamics` to get the reference version.
""")

code(r"""
# ── 5.1 Connect Google Drive and locate the course library ────────
import os
if IN_COLAB:
    from google.colab import drive
    drive.mount('/content/drive')
    LIB_DIR = '/content/drive/MyDrive/MEC310'
else:
    LIB_DIR = os.path.abspath('MEC310')
os.makedirs(LIB_DIR, exist_ok=True)
LIB_FILE = os.path.join(LIB_DIR, 'mec310dyn.py')
if LIB_DIR not in sys.path:
    sys.path.append(LIB_DIR)
print('Course library:', LIB_FILE, '(exists)' if os.path.exists(LIB_FILE) else '(will be created)')
""")

code(r'''
# ── 5.2 Write the functions together ──────────────────────────────
# Fill in each TODO in class. Keep the docstrings: they become the app's help text.

def weight(m, g=9.81):
    """Weight W = m g (Eq. 1-3). m in kg, g in m/s² → W in N."""
    # TODO: return the weight
    raise NotImplementedError


def kinematics_from_x(x_expr, t=sp.symbols('t', real=True)):
    """Given x(t) as a SymPy expression, return (v, a) by differentiation (Eqs. 1-4, 1-5)."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # given: accept sp.symbols("t") too
    # TODO: v = dx/dt and a = dv/dt
    raise NotImplementedError


def total_distance(x_expr, t0, t1, t=sp.symbols('t', real=True)):
    """Total distance travelled between t0 and t1.
    Find the reversal times (v = 0) inside (t0, t1), then add |Δx| over each sub-interval."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # given: accept sp.symbols("t") too
    # TODO: 1) v = dx/dt   2) real roots of v in (t0, t1)   3) sum of |x(b) − x(a)|
    raise NotImplementedError
''')

code(r'''
# ── 5.3 Tests: every function must pass before it is saved ────────
def run_tests():
    t = sp.symbols('t', real=True)
    x = 2*t**3 - 15*t**2 + 24*t + 4                     # Illustrative Problem 1.4
    tests = {
        'weight':            lambda: abs(weight(24000) - 235440) < 1e-6,
        'kinematics_from_x': lambda: sp.simplify(kinematics_from_x(x, t)[0] - (6*t**2 - 30*t + 24)) == 0
                                     and sp.simplify(kinematics_from_x(x, t)[1] - (12*t - 30)) == 0,
        'total_distance':    lambda: abs(total_distance(x, 0, 5, t) - 49) < 1e-9,
    }
    results = {}
    for name, test in tests.items():
        try:
            results[name] = bool(test())
            print(('✅ ' if results[name] else '❌ ') + name)
        except NotImplementedError:
            results[name] = False; print('⏳ ' + name + ' — not written yet')
        except Exception as e:
            results[name] = False; print('❌ ' + name + f' — {type(e).__name__}: {e}')
    return all(results.values()), sum(results.values()), len(results)

ALL_PASS, N_PASS, N_TOTAL = run_tests()
''')

code(r'''
# ── 5.4 Save today's functions to the course library ──────────────
import inspect

def save_to_library(funcs, session='S01', passed=3, total=3):
    """Append (or replace) functions in mec310dyn.py, grouped by session."""
    existing = open(LIB_FILE).read() if os.path.exists(LIB_FILE) else (
        '"""mec310dyn — MEC 310 Dynamics course library, built in class session by session."""\n'
        'import numpy as np\nimport sympy as sp\n')
    for f in funcs:                                  # drop an older copy of the same function
        start = existing.find(f'\ndef {f.__name__}(')
        if start != -1:
            nxt = existing.find('\ndef ', start + 1)
            nxt_hdr = existing.find('\n# ===', start + 1)
            ends = [e for e in (nxt, nxt_hdr) if e != -1]
            existing = existing[:start] + (existing[min(ends):] if ends else '\n')
    block = f'\n\n# ===== {session} — Topic 01: Introduction to Dynamics =====\n' + '\n\n'.join(inspect.getsource(f) for f in funcs)
    with open(LIB_FILE, 'w') as fh:
        fh.write(existing.rstrip() + block + '\n')
    print(f'Saved {[f.__name__ for f in funcs]} → {LIB_FILE}')
    log_save(session, [f.__name__ for f in funcs], passed=passed, total=total)


def log_save(session, functions, passed, total):
    """Append one row (time, ID, name, session, functions, tests) to the course tracker sheet."""
    import json, datetime, urllib.request
    if not TRACK_URL or not STUDENT_ID:
        print('   (not logged: STUDENT_ID or TRACK_URL missing in the setup cell)'); return
    row = {'timestamp': datetime.datetime.now().isoformat(timespec='seconds'), 'student_id': STUDENT_ID,
           'student_name': STUDENT_NAME, 'session': session, 'functions': ', '.join(functions),
           'tests_passed': passed, 'tests_total': total}
    req = urllib.request.Request(TRACK_URL, data=json.dumps(row).encode(),
                                 headers={'Content-Type': 'application/json'}, method='POST')
    try:
        urllib.request.urlopen(req, timeout=15); print(f'   Logged for {STUDENT_ID} ✓')
    except Exception as e:
        print(f'   (tracker not reached: {type(e).__name__})')

ok, n_pass, n_total = run_tests()
if ok:
    save_to_library([weight, kinematics_from_x, total_distance], passed=n_pass, total=n_total)
else:
    print('\nNot saved: finish the functions until every test shows ✅.')
''')

md(r"""
---
### 5.5 Instructor reference (run after class, or if you get stuck)
""")

code(r'''
# ── Reference solutions ───────────────────────────────────────────
def weight(m, g=9.81):
    """Weight W = m g (Eq. 1-3). m in kg, g in m/s² → W in N."""
    return m * g


def kinematics_from_x(x_expr, t=sp.symbols('t', real=True)):
    """Given x(t) as a SymPy expression, return (v, a) by differentiation (Eqs. 1-4, 1-5)."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    v = sp.diff(x_expr, t)
    a = sp.diff(v, t)
    return v, a


def total_distance(x_expr, t0, t1, t=sp.symbols('t', real=True)):
    """Total distance travelled between t0 and t1.
    Find the reversal times (v = 0) inside (t0, t1), then add |Δx| over each sub-interval."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    v = sp.diff(x_expr, t)
    roots = sorted(float(r) for r in sp.solve(sp.Eq(v, 0), t)
                   if r.is_real and t0 < float(r) < t1)
    pts = [t0] + roots + [t1]
    x = sp.lambdify(t, x_expr, 'math')
    return sum(abs(x(b) - x(a)) for a, b in zip(pts[:-1], pts[1:]))


ok, n_pass, n_total = run_tests()
if ok:
    save_to_library([weight, kinematics_from_x, total_distance], passed=n_pass, total=n_total)
''')

code(r'''
# ── 5.6 Use the library like any other Python package ─────────────
import importlib, mec310dyn
importlib.reload(mec310dyn)

t = sp.symbols('t', real=True)
print('W of a 1500 kg car =', mec310dyn.weight(1500), 'N')
print('Your Turn 1.4 distance =', mec310dyn.total_distance(t**3 - 9*t**2 + 24*t, 0, 6), 'm')
''')

md(r"""
---
**Next session:** Topic 02 — Rectilinear motion and motion of several particles, §11.1B–§11.2.
Read these sections before the next lecture. We will add `motion_from_a()` (a = f(t), f(x), f(v)) and `uniform_acceleration()` to the library.
""")

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata = {"colab": {"provenance": []}, "kernelspec": {"name": "python3", "display_name": "Python 3"},
               "language_info": {"name": "python"}}
nbf.write(nb, "Topic01_IntroDynamics.ipynb")
print("notebook written,", len(cells), "cells")
