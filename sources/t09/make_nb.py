import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "09", "Plane Motion of Rigid Bodies: Forces and Accelerations", "Week 5, Session 10 (Wed 3 Feb 2027)",
       "§16.1 (equations of motion, angular momentum, kinetic diagram), §16.2 (fixed-axis rotation, rolling); Appendix B (moments of inertia)", [
    ("1", "Moment of inertia explorer: boom and hook block (Pair 9.1)", "boom mass and length, hook mass"),
    ("2", "Sliding or tipping on an accelerating trailer (Illustrative Problem 9.2)", "width, height, μ_s"),
    ("3", "Hoist drum: acceleration and tension against motor torque (Pair 9.3)", "Ī, r, load, torque"),
    ("4", "Falling hatch cover: α, ω and the hinge reaction (Illustrative Problem 9.5)", "mass, width"),
    ("5", "Rolling or slipping on a ramp (Pairs 9.6–9.7)", "slope, μ_s, μ_k, shape"),
    ("6", "Practice: check Your Turn 9.2, 9.4 and 9.8", "—"),
    ("7", "**Build it together (last 30 min)** — inertia(), parallel_axis(), pin_reaction(), rolling_incline()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Moment of Inertia: Boom and Hook Block
Pair 9.1. Mass far from the axis counts as r². Move the hook block out along the boom and watch I_O grow.
""")
nb.code(r"""
# ── Section 1: moment of inertia explorer ─────────────────────────
w1_m = widgets.FloatSlider(value=4000, min=500, max=20000, step=500, description='boom mass (kg)', style=SL, layout=LAY)
w1_L = widgets.FloatSlider(value=20, min=5, max=60, step=1, description='boom length (m)', style=SL, layout=LAY)
w1_h = widgets.FloatSlider(value=1000, min=0, max=10000, step=250, description='hook block (kg)', style=SL, layout=LAY)
out1 = widgets.Output()
def plot_inertia(mb, L, mh):
    Ig = mb*L**2/12; IOb = Ig + mb*(L/2)**2; xs = np.linspace(0, L, 100); IO = IOb + mh*xs**2
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.plot(xs, IO/1000, color=NAVY, lw=2); ax.axhline(IOb/1000, color=GRAY, ls=':', label='boom alone')
        ax.set(xlabel='hook-block position from O (m)', ylabel='I_O (t·m²)'); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'Ī boom = {Ig:,.0f};  I_O boom = {IOb:,.0f} (= mL²/3 ✓ {mb*L**2/3:,.0f});  with hook at the tip: {IO[-1]:,.0f} kg·m²;  k_O = {np.sqrt(IO[-1]/(mb + mh)):.2f} m')
widgets.interactive_output(plot_inertia, {'mb': w1_m, 'L': w1_L, 'mh': w1_h}); display(sliders(w1_m, w1_L, w1_h), out1)
""")
nb.md(r"""
---
## Section 2 — Sliding or Tipping?
Illustrative Problem 9.2. The crate slides when ā > μ_s g and tips when ā > g b/h. Whichever limit is lower happens first.
""")
nb.code(r"""
# ── Section 2: sliding or tipping ─────────────────────────────────
w2_b = widgets.FloatSlider(value=1.2, min=0.2, max=3, step=0.1, description='length b (m)', style=SL, layout=LAY)
w2_h = widgets.FloatSlider(value=2.0, min=0.2, max=4, step=0.1, description='height h (m)', style=SL, layout=LAY)
w2_mu = widgets.FloatSlider(value=0.5, min=0.05, max=1.2, step=0.05, description='μ_s', style=SL, layout=LAY)
out2 = widgets.Output()
def plot_tip(b, h, mu):
    g = 9.81; a_s, a_t = mu*g, g*b/h; mus = np.linspace(0.05, 1.2, 100)
    with out2:
        out2.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.plot(mus, mus*g, color=BLUE, lw=2, label='slides at μ_s g'); ax.axhline(a_t, color=RED, lw=2, label='tips at g b/h')
        ax.fill_between(mus, 0, np.minimum(mus*g, a_t), color=GREEN, alpha=0.15, label='stays put'); ax.axvline(mu, color=GRAY, ls=':')
        ax.set(xlabel='μ_s', ylabel='trailer acceleration (m/s²)'); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'slides at {a_s:.3f} m/s², tips at {a_t:.3f} m/s²  →  it {"slides" if a_s < a_t else "tips"} first, at {min(a_s, a_t):.3f} m/s²')
widgets.interactive_output(plot_tip, {'b': w2_b, 'h': w2_h, 'mu': w2_mu}); display(sliders(w2_b, w2_h, w2_mu), out2)
""")
nb.md(r"""
---
## Section 3 — Hoist Drum and Load
Pair 9.3. Drum: M − Tr = Īα; load: T − mg = ma; cable: a = rα. Below the holding torque mgr the load comes down.
""")
nb.code(r"""
# ── Section 3: hoist drum ─────────────────────────────────────────
w3_I = widgets.FloatSlider(value=24, min=1, max=200, step=1, description='drum Ī (kg·m²)', style=SL, layout=LAY)
w3_r = widgets.FloatSlider(value=0.4, min=0.1, max=1.0, step=0.05, description='drum r (m)', style=SL, layout=LAY)
w3_m = widgets.FloatSlider(value=200, min=10, max=2000, step=10, description='load (kg)', style=SL, layout=LAY)
w3_M = widgets.FloatSlider(value=1000, min=0, max=8000, step=50, description='motor torque (N·m)', style=SL, layout=LAY)
out3 = widgets.Output()
def plot_hoist(I, r, m, M):
    g = 9.81; Ms = np.linspace(0, 8000, 200); a = r*(Ms - m*g*r)/(I + m*r**2); T = m*(g + a)
    a0 = r*(M - m*g*r)/(I + m*r**2)
    with out3:
        out3.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.plot(Ms, a, color=NAVY, lw=2); a1.axhline(0, color='k', lw=0.5); a1.axvline(M, color=RED, ls=':'); a1.set(xlabel='M (N·m)', ylabel='load a (m/s², + up)'); a1.grid(alpha=0.3)
        a2.plot(Ms, T, color=RED, lw=2); a2.axhline(m*g, color=GRAY, ls=':', label='weight'); a2.axvline(M, color=RED, ls=':'); a2.set(xlabel='M (N·m)', ylabel='T (N)'); a2.legend(fontsize=8); a2.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'α = {a0/r:.3f} rad/s²;  a = {a0:.3f} m/s²;  T = {m*(g + a0):.1f} N;  holding torque mgr = {m*g*r:.1f} N·m')
widgets.interactive_output(plot_hoist, {'I': w3_I, 'r': w3_r, 'm': w3_m, 'M': w3_M}); display(sliders(w3_I, w3_r, w3_m, w3_M), out3)
""")
nb.md(r"""
---
## Section 4 — Falling Hatch Cover
Illustrative Problem 9.5. We integrate ΣM_O = I_O α step by step from the horizontal and compute the hinge reaction R = mā − W at every angle. Note how R climbs from mg/4 to 2.5 mg.
""")
nb.code(r"""
# ── Section 4: falling hatch cover ────────────────────────────────
w4_m = widgets.FloatSlider(value=900, min=100, max=5000, step=50, description='mass (kg)', style=SL, layout=LAY)
w4_b = widgets.FloatSlider(value=3.0, min=0.5, max=8, step=0.1, description='width b (m)', style=SL, layout=LAY)
out4 = widgets.Output()
def plot_hatch(m, b):
    g = 9.81; IO = m*b**2/3; rb = b/2
    def rhs(t, y):                           # y = [θ (below horizontal), ω]
        return [y[1], m*g*rb*np.cos(y[0])/IO]
    def vertical(t, y): return y[0] - np.pi/2
    vertical.terminal = True                 # stop when the cover hangs vertically
    sol = solve_ivp(rhs, [0, 20], [0, 0], max_step=0.002, events=vertical)
    th, w = sol.y; al = m*g*rb*np.cos(th)/IO
    e = np.array([np.cos(th), -np.sin(th)]); tdir = np.array([-np.sin(th), -np.cos(th)])   # unit along OG; direction of motion of G
    aG = rb*al*tdir - rb*w**2*e; R = m*aG + np.array([0, m*g])[:, None]; Rmag = np.hypot(*R)
    with out4:
        out4.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.plot(np.degrees(th), w, color=NAVY, lw=2, label='ω (rad/s)'); a1.plot(np.degrees(th), al, color=GREEN, lw=2, label='α (rad/s²)'); a1.set(xlabel='θ below horizontal (deg)'); a1.legend(fontsize=8); a1.grid(alpha=0.3)
        a2.plot(np.degrees(th), Rmag/(m*g), color=RED, lw=2); a2.set(xlabel='θ (deg)', ylabel='|R| / mg'); a2.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'release: α = {al[0]:.3f} rad/s², R = {Rmag[0]:.0f} N ({Rmag[0]/(m*g):.2f} mg);  vertical: ω = {w[-1]:.3f} rad/s, R = {Rmag[-1]:.0f} N ({Rmag[-1]/(m*g):.2f} mg);  time to fall {sol.t[-1]:.2f} s')
widgets.interactive_output(plot_hatch, {'m': w4_m, 'b': w4_b}); display(sliders(w4_m, w4_b), out4)
""")
nb.md(r"""
---
## Section 5 — Rolling or Slipping on a Ramp
Pairs 9.6–9.7. Assume rolling: ā = g sin θ /(1 + Ī/mr²). It rolls if the friction needed, F = (Ī/r²)ā, is at most μ_s N; otherwise it slips with F = μ_k N.
""")
nb.code(r"""
# ── Section 5: rolling or slipping ────────────────────────────────
w5_th = widgets.FloatSlider(value=10, min=1, max=60, step=1, description='slope θ (deg)', style=SL, layout=LAY)
w5_ms = widgets.FloatSlider(value=0.15, min=0.0, max=1.0, step=0.01, description='μ_s', style=SL, layout=LAY)
w5_mk = widgets.FloatSlider(value=0.12, min=0.0, max=1.0, step=0.01, description='μ_k', style=SL, layout=LAY)
out5 = widgets.Output()
def plot_ramp(th_deg, ms, mk):
    g = 9.81; ths = np.radians(np.linspace(1, 60, 200)); shapes = {'solid sphere': 0.4, 'solid cylinder': 0.5, 'thin pipe': 1.0}
    mk = min(mk, ms)
    def acc(t, c):
        a_roll = g*np.sin(t)/(1 + c); need = c*a_roll/(g*np.cos(t))
        return np.where(need <= ms, a_roll, g*(np.sin(t) - mk*np.cos(t)))
    with out5:
        out5.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.2))
        for (nm, c), col in zip(shapes.items(), [GREEN, NAVY, RED]):
            ax.plot(np.degrees(ths), acc(ths, c), color=col, lw=2, label=nm)
            tc = np.degrees(np.arctan(ms*(1 + c)/c)); ax.axvline(tc, color=col, ls=':', lw=1)
        ax.plot(np.degrees(ths), g*np.sin(ths), color=GRAY, ls='--', lw=1, label='frictionless block'); ax.axvline(th_deg, color='k', lw=0.8)
        ax.set(xlabel='slope θ (deg)', ylabel='ā (m/s²)', ylim=(0, None)); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        t = np.radians(th_deg)
        for nm, c in shapes.items():
            a_roll = g*np.sin(t)/(1 + c); need = c*a_roll/(g*np.cos(t))
            print(f'{nm:15s}: needs μ ≥ {need:.4f} → ' + (f'rolls, ā = {a_roll:.4f} m/s²' if need <= ms else f'slips, ā = {g*(np.sin(t) - mk*np.cos(t)):.4f} m/s²'))
widgets.interactive_output(plot_ramp, {'th_deg': w5_th, 'ms': w5_ms, 'mk': w5_mk}); display(sliders(w5_th, w5_ms, w5_mk), out5)
""")
nb.md(r"""
---
## Section 6 — Practice (Your Turn checks)
| Cell | Problem |
|---|---|
| 6a | Your Turn 9.2 — truck braking: axle loads |
| 6b | Your Turn 9.4 — gangway plank pushed at one end |
| 6c | Your Turn 9.8 — reel pulled by a falling weight (solve the 4 equations with SymPy) |
""")
nb.code(r"""
# ── 6a ────────────────────────────────────────────────────────────
m, g, a = 12000, 9.81, 5.0
Nf = (m*g*3 + m*a*1.5)/5; print(f'N_f = {Nf/1000:.2f} kN, N_r = {(m*g - Nf)/1000:.2f} kN  (at rest: {m*g*3/5/1000:.2f} and {m*g*2/5/1000:.2f} kN)')
""")
nb.code(r"""
# ── 6b ────────────────────────────────────────────────────────────
m, L, P = 120, 4, 300; I = m*L**2/12; a = P/m; al = P*L/2/I
print(f'ā = {a:.2f} m/s², α = {al:.2f} rad/s², a_B = {a - al*L/2:.2f} m/s², zero-acceleration point {a/al:.3f} m from G')
""")
nb.code(r"""
# ── 6c ────────────────────────────────────────────────────────────
ab, al, T, F = sp.symbols('abar alpha T F')
M, r, mw, g = 200, sp.Rational(1, 2), 50, sp.Rational(981, 100)
sol = sp.solve([T + F - M*ab, (T - F)*r - sp.Rational(1, 2)*M*r**2*al, ab - r*al, mw*g - T - mw*2*ab], [ab, al, T, F], dict=True)[0]
print({k: float(v) for k, v in sol.items()})
""")

todo = r'''
def inertia(shape, m, **dims):
    """Centroidal Ī (Eq. 9-1). shape: 'rod' (L), 'disk' (r), 'ring' (r), 'plate' (a, b), 'sphere' (r).
    Raise ValueError for an unknown shape.  Example: inertia('rod', 4000, L=20)."""
    # TODO
    raise NotImplementedError


def parallel_axis(I_G, m, d):
    """Eq. 9-2: I = Ī + m d²."""
    # TODO
    raise NotImplementedError


def pin_reaction(m, I_G, rbar, theta_deg, omega=0.0, g=9.81):
    """Body pinned at O, turning in a vertical plane under its weight. OG has length rbar at theta_deg above horizontal.
    Returns dict: I_O, alpha (anticlockwise +), a_G (array), R (pin force on the body, array)."""
    # TODO 1: I_O by parallel axes; α = (moment of the weight about O) / I_O
    # TODO 2: a_G = α k × r̄ − ω² r̄   (Topic 08)
    # TODO 3: R = m a_G − W
    raise NotImplementedError


def rolling_incline(m, r, I_G, theta_deg, mu_s, mu_k=None, g=9.81):
    """Round body released on a slope. Assume rolling, check F ≤ μ_s N; if not, slipping with F = μ_k N.
    Returns dict: rolls, a_G, alpha, F, N, mu_needed."""
    # TODO
    raise NotImplementedError
'''
tests = r'''    def _raises(f):                       # passes only if f raises ValueError
        try:
            f()
        except ValueError:
            return True
        return False
    tests = {
        'inertia (rod, disk, ring)':          lambda: abs(inertia('rod', 4000, L=20) - 133333.333) < 1e-2 and abs(inertia('disk', 30, r=0.4) - 2.4) < 1e-9 and abs(inertia('ring', 120, r=0.4) - 19.2) < 1e-9,
        'inertia (unknown shape)':            lambda: _raises(lambda: inertia('banana', 1, r=1)),
        'parallel_axis (boom 9.1)':           lambda: abs(parallel_axis(133333.333, 4000, 10) - 533333.333) < 1e-2,
        'pin_reaction (hatch released 9.5)':  lambda: abs(pin_reaction(900, 675, 1.5, 0)['alpha'] + 4.905) < 1e-9 and abs(pin_reaction(900, 675, 1.5, 0)['R'][1] - 2207.25) < 1e-6,
        'pin_reaction (hatch vertical 9.5)':  lambda: abs(pin_reaction(900, 675, 1.5, -90, np.sqrt(9.81))['R'][1] - 22072.5) < 1e-3,
        'rolling_incline (rolls, 9.6)':       lambda: rolling_incline(2000, 0.8, 640, 10, 1.0)['rolls'] and abs(rolling_incline(2000, 0.8, 640, 10, 1.0)['a_G'] - 1.13571) < 1e-4,
        'rolling_incline (slips, 9.7)':       lambda: (not rolling_incline(500, 0.4, 40, 30, 0.15, 0.12)['rolls']) and abs(rolling_incline(500, 0.4, 40, 30, 0.15, 0.12)['alpha'] - 5.0974) < 1e-3,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.inertia, mec310dyn.parallel_axis, mec310dyn.pin_reaction, mec310dyn.rolling_incline))
use = r'''
print('Pair 9.1 (boom I_O):', mec310dyn.parallel_axis(mec310dyn.inertia('rod', 4000, L=20), 4000, 10))
print('Illustrative 9.5 (hatch released):', mec310dyn.pin_reaction(900, 675, 1.5, 0))
print('Your Turn 9.7 (coil at 20°):', mec310dyn.rolling_incline(1500, 0.7, 367.5, 20, 0.10, 0.08))
'''
build_section(nb, 7, "S10", "Topic 09: Rigid Bodies — Forces and Accelerations", [
    ("inertia(shape, m, **dims)", "shape name, mass, dimensions", "Ī (kg·m²)"),
    ("parallel_axis(I_G, m, d)", "Ī, mass, axis offset", "I"),
    ("pin_reaction(m, I_G, rbar, theta_deg, omega=0)", "pinned body, angle of OG, ω", "I_O, α, a_G, R"),
    ("rolling_incline(m, r, I_G, theta_deg, mu_s, mu_k=None)", "round body on a slope", "rolls?, a_G, α, F, N, μ needed"),
], todo, tests, ref, ["inertia", "parallel_axis", "pin_reaction", "rolling_incline"], use,
    "Your library holds Sessions 1–9; these are added below them. pin_reaction() reuses the k × r idea from last session.")
nb.md(r"""
---
**Next session (Mon 8 Feb): Topic 10 — Energy and Momentum Methods for Rigid Bodies.** Assignment 5 is due at 13:30.
""")
nb.save("Topic09_RigidBodyKinetics.ipynb")
