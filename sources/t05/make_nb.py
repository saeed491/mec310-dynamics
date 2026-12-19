import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "05", "Kinetics of Particles: Work and Energy", "Week 3, Session 5 (Mon 18 Jan 2027)",
       "§13.1 (Work of a Force, Principle of Work and Energy, Power and Efficiency), §13.2 (Potential Energy, Conservation of Energy)", [
    ("1", "Work as the area under F(x): integrate with SymPy", "force, x₁, x₂"),
    ("2", "Parcel on a chute: where the energy goes (Illustrative Problem 5.1)", "μ chute, μ floor, v_A"),
    ("3", "Buffer design: compression and peak force (Illustrative Problem 5.2)", "m, v₀, k, resistance"),
    ("4", "Connected blocks by energy, checked against ΣF = ma (Illustrative Problem 5.4)", "m_A, m_B, μk, θ"),
    ("5", "Hoist power over a full lift cycle (Illustrative Problem 5.5)", "mass, speed, acceleration"),
    ("6", "Conservation of energy: collar and spring; vertical loop (Illustrative Problem 5.6, Your Turn 5.7)", "k; release height"),
    ("7", "Practice problems — check your hand solutions", "—"),
    ("8", "**Build it together (last 30 min)** — work_of_force(), speed_after(), spring_stop()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Work Is the Area under F(x)

Eq. (5–2): U₁₋₂ = ∫ F dx. SymPy integrates the force exactly; the shaded area is the work. Try the spring: the work from x₁ to x₂ is a trapezoid, **½k(x₂² − x₁²)**, not ½k(x₂ − x₁)².
""")
nb.code(r"""
# ── Section 1: work as area ───────────────────────────────────────
g = 9.81
xs = sp.symbols('x', real=True)
FORCES = {'constant 50 N': sp.Integer(50), 'spring, −300x (N)': -300*xs, 'T5.6: 50x − 10x² (N)': 50*xs - 10*xs**2}
w1_f  = widgets.Dropdown(options=list(FORCES), value='spring, −300x (N)', description='force', style=SL, layout=LAY)
w1_x1 = widgets.FloatSlider(value=0.1, min=0, max=3, step=0.05, description='x₁  (m)', style=SL, layout=LAY)
w1_x2 = widgets.FloatSlider(value=0.3, min=0, max=3, step=0.05, description='x₂  (m)', style=SL, layout=LAY)
out1 = widgets.Output()

def plot_work(name, x1, x2):
    F = FORCES[name]; U = sp.integrate(F, (xs, x1, x2)); f0 = sp.lambdify(xs, F, 'numpy'); f = lambda X: np.broadcast_to(f0(X), np.shape(X)).astype(float)
    X = np.linspace(0, 3.2, 300); Xs = np.linspace(min(x1, x2), max(x1, x2), 100)
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(X, f(X), color=NAVY, lw=2); ax.fill_between(Xs, 0, f(Xs), color=BLUE, alpha=0.25)
        ax.axhline(0, color='k', lw=0.6); ax.set(xlabel='x (m)', ylabel='F (N)', title=name); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        display(sp.Eq(sp.Symbol('U_{1 \\to 2}'), sp.Integral(F, (xs, x1, x2))))
        print(f'U = {float(U):.4f} J  ' + ('(the force helps the motion)' if U > 0 else '(the force opposes the motion)' if U < 0 else ''))

widgets.interactive_output(plot_work, {'name': w1_f, 'x1': w1_x1, 'x2': w1_x2})
display(sliders(w1_f, w1_x1, w1_x2), out1)
""")

nb.md(r"""
---
## Section 2 — Parcel on a Chute: Where Does the Energy Go?

Illustrative Problem 5.1. The bars show the parcel's energy account: T_A plus the work of the weight minus the friction work equals T_B. On the floor, T_B is used up by friction over the distance d.
""")
nb.code(r"""
# ── Section 2: parcel on a chute ──────────────────────────────────
w2_m1 = widgets.FloatSlider(value=0.20, min=0, max=0.55, step=0.01, description='μk chute', style=SL, layout=LAY)
w2_m2 = widgets.FloatSlider(value=0.25, min=0.05, max=0.8, step=0.01, description='μk floor', style=SL, layout=LAY)
w2_v  = widgets.FloatSlider(value=1.0, min=0, max=5, step=0.1, description='v_A  (m/s)', style=SL, layout=LAY)
out2 = widgets.Output()
m2, Lc, th2 = 50, 6, np.radians(30)

def plot_chute(mu1, mu2, vA):
    TA = 0.5*m2*vA**2; UW = m2*g*Lc*np.sin(th2); UF = -mu1*m2*g*np.cos(th2)*Lc; TB = TA + UW + UF
    with out2:
        out2.clear_output(wait=True)
        if TB <= 0:
            print('The parcel stops on the chute: T_A + U_W + U_F < 0.'); return
        vB = np.sqrt(2*TB/m2); d = TB/(mu2*m2*g)
        fig, ax = plt.subplots(figsize=(8, 3.4))
        ax.bar(['T_A', 'U_weight', 'U_friction', 'T_B'], [TA, UW, UF, TB], color=[GRAY, GREEN, RED, BLUE])
        ax.axhline(0, color='k', lw=0.6); ax.set_ylabel('J'); ax.grid(alpha=0.3, axis='y'); plt.tight_layout(); plt.show()
        print(f'v_B = {vB:.3f} m/s;  stops {d:.2f} m along the floor;  friction on the chute removes {-UF/(TA + UW)*100:.1f}% of the energy')

widgets.interactive_output(plot_chute, {'mu1': w2_m1, 'mu2': w2_m2, 'vA': w2_v})
display(sliders(w2_m1, w2_m2, w2_v), out2)
""")

nb.md(r"""
---
## Section 3 — Buffer Design

Illustrative Problem 5.2: ½mv₀² = ½k x² + F_r x. The left plot shows how compression and peak force grow with impact speed: **doubling the speed doubles the compression** (no resistance), because energy goes as v².
""")
nb.code(r"""
# ── Section 3: buffer ─────────────────────────────────────────────
w3_m = widgets.FloatSlider(value=2000, min=200, max=20000, step=100, description='m  (kg)', style=SL, layout=LAY)
w3_v = widgets.FloatSlider(value=1.5, min=0.2, max=4, step=0.1, description='v₀  (m/s)', style=SL, layout=LAY)
w3_k = widgets.FloatSlider(value=50, min=5, max=500, step=5, description='k  (kN/m)', style=SL, layout=LAY)
w3_F = widgets.FloatSlider(value=0, min=0, max=5000, step=100, description='resistance  (N)', style=SL, layout=LAY)
out3 = widgets.Output()

def buffer(m, v0, k, F):
    return (-F + np.sqrt(F**2 + k*m*v0**2))/k

def plot_buffer(m, v0, kk, F):
    k = kk*1000; xm = buffer(m, v0, k, F); V = np.linspace(0.1, 4, 100); X = buffer(m, V, k, F)
    with out3:
        out3.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.4))
        axs[0].plot(V, X, color=NAVY, lw=2); axs[0].plot(v0, xm, 'o', color=RED); axs[0].set(xlabel='impact speed (m/s)', ylabel='x_max (m)')
        ax2 = axs[0].twinx(); ax2.plot(V, k*X/1000, color=RED, ls='--'); ax2.set_ylabel('F_peak (kN)', color=RED)
        E0 = 0.5*m*v0**2; axs[1].pie([0.5*k*xm**2, F*xm + 1e-9], labels=['spring', 'resistance'], colors=[BLUE, GRAY], autopct='%1.0f%%')
        axs[1].set_title(f'where the {E0/1000:.2f} kJ goes')
        axs[0].grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'x_max = {xm:.4f} m,  F_peak = {k*xm/1000:.2f} kN,  peak deceleration = {(k*xm + F)/m:.3f} m/s²')

widgets.interactive_output(plot_buffer, {'m': w3_m, 'v0': w3_v, 'kk': w3_k, 'F': w3_F})
display(sliders(w3_m, w3_v, w3_k, w3_F), out3)
""")

nb.md(r"""
---
## Section 4 — Connected Blocks: Energy vs Newton

Illustrative Problem 5.4. One energy equation for the whole system gives v(s). Newton's law (Topic 04) gives a, and v² = 2as. The two curves must coincide.
""")
nb.code(r"""
# ── Section 4: connected blocks ───────────────────────────────────
w4_a = widgets.FloatSlider(value=20, min=5, max=100, step=5, description='m_A on ramp (kg)', style=SL, layout=LAY)
w4_b = widgets.FloatSlider(value=30, min=5, max=100, step=5, description='m_B hanging (kg)', style=SL, layout=LAY)
w4_m = widgets.FloatSlider(value=0.20, min=0, max=0.6, step=0.01, description='μk', style=SL, layout=LAY)
w4_t = widgets.FloatSlider(value=30, min=0, max=60, step=1, description='θ  (deg)', style=SL, layout=LAY)
out4 = widgets.Output()

def plot_blocks(mA, mB, mu, th):
    t = np.radians(th); s = np.linspace(0, 3, 100)
    U = (mB*g - mA*g*np.sin(t) - mu*mA*g*np.cos(t))*s
    with out4:
        out4.clear_output(wait=True)
        if U[-1] <= 0:
            print('B is too light to pull A up the ramp (assuming it starts moving at all).'); return
        v_energy = np.sqrt(2*U/(mA + mB)); a = (mB*g - mA*g*np.sin(t) - mu*mA*g*np.cos(t))/(mA + mB)
        fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(s, v_energy, color=BLUE, lw=4, label='work–energy'); ax.plot(s, np.sqrt(2*a*s), '--', color=RED, label='ΣF = ma, then v² = 2as')
        ax.set(xlabel='distance moved (m)', ylabel='v (m/s)'); ax.legend(frameon=False); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'v after 2 m = {np.sqrt(2*a*2):.3f} m/s;  a = {a:.3f} m/s²')

widgets.interactive_output(plot_blocks, {'mA': w4_a, 'mB': w4_b, 'mu': w4_m, 'th': w4_t})
display(sliders(w4_a, w4_b, w4_m, w4_t), out4)
""")

nb.md(r"""
---
## Section 5 — Hoist Power over a Lift Cycle

Illustrative Problem 5.5: accelerate at a, hoist at constant v, decelerate at a. P = Tv = m(g + a)v. The motor is sized for the **peak**, which comes at the end of the acceleration.
""")
nb.code(r"""
# ── Section 5: hoist power ────────────────────────────────────────
w5_m = widgets.FloatSlider(value=30, min=5, max=65, step=1, description='container (t)', style=SL, layout=LAY)
w5_v = widgets.FloatSlider(value=1.2, min=0.3, max=3, step=0.1, description='hoist speed (m/s)', style=SL, layout=LAY)
w5_a = widgets.FloatSlider(value=0.3, min=0.05, max=1.0, step=0.05, description='a  (m/s²)', style=SL, layout=LAY)
w5_e = widgets.FloatSlider(value=0.85, min=0.5, max=1.0, step=0.01, description='efficiency η', style=SL, layout=LAY)
out5 = widgets.Output()

def plot_hoist(mt, vmax, a, eta):
    m = mt*1000; ta = vmax/a; tc = 10; T = 2*ta + tc; t = np.linspace(0, T, 500)
    v = np.where(t < ta, a*t, np.where(t < ta + tc, vmax, vmax - a*(t - ta - tc))); acc = np.where(t < ta, a, np.where(t < ta + tc, 0, -a))
    P = m*(g + acc)*v/1000; E = np.trapezoid(P, t)
    with out5:
        out5.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(t, P, color=RED, lw=2, label='at the hook'); ax.plot(t, P/eta, color=GRAY, ls='--', label='electrical input')
        ax.set(xlabel='t (s)', ylabel='power (kW)'); ax.legend(frameon=False); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        Pk = m*(g + a)*vmax/1000
        print(f'steady {m*g*vmax/1000:.1f} kW, peak {Pk:.1f} kW at the hook (end of acceleration), {Pk/eta:.1f} kW electrical;  lift energy {E:.0f} kJ (= m g h = {m*g*np.trapezoid(v, t)/1000:.0f} kJ)')

widgets.interactive_output(plot_hoist, {'mt': w5_m, 'vmax': w5_v, 'a': w5_a, 'eta': w5_e})
display(sliders(w5_m, w5_v, w5_a, w5_e), out5)
""")

nb.md(r"""
---
## Section 6 — Conservation of Energy

**6a · Collar on a vertical rod (Illustrative Problem 5.6).** T + V_g + V_e is constant; the plot shows how energy moves between the three as the collar falls. Raise k and the collar stops before B.
**6b · Vertical loop (Your Turn 5.7).** Energy gives v at every angle; ΣF_n = mv²/R then gives N. Where N would be negative the ball leaves the track.
""")
nb.code(r"""
# ── 6a: collar and spring ─────────────────────────────────────────
w6_k = widgets.FloatSlider(value=300, min=0, max=3000, step=50, description='k  (N/m)', style=SL, layout=LAY)
out6 = widgets.Output()
mc, d6, L0 = 2.0, 0.4, 0.4

def plot_collar(k):
    y = np.linspace(0, 0.6, 300)                          # distance fallen below A
    Vg = mc*g*(0.3 - y); Ve = 0.5*k*(np.sqrt(d6**2 + y**2) - L0)**2; E = mc*g*0.3; T = E - Vg - Ve
    with out6:
        out6.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4))
        ax.plot(y, T, color=BLUE, lw=2, label='T'); ax.plot(y, Vg, color=GREEN, label='V_g (datum B)'); ax.plot(y, Ve, color=RED, label='V_e')
        ax.axvline(0.3, color=GRAY, ls=':'); ax.axhline(0, color='k', lw=0.6); ax.set(xlabel='distance below A (m)', ylabel='J', ylim=(-3, 10)); ax.legend(frameon=False); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        stop = y[np.argmax(T < 0)] if (T[1:] < 0).any() else None
        print(f'v_B = {np.sqrt(max(T[np.searchsorted(y, 0.3)], 0)*2/mc):.3f} m/s' + (f';  the collar stops {stop:.3f} m below A' if stop else ''))

widgets.interactive_output(plot_collar, {'k': w6_k})
display(w6_k, out6)
""")
nb.code(r"""
# ── 6b: vertical loop ─────────────────────────────────────────────
w6_h = widgets.FloatSlider(value=1.0, min=0.5, max=2.0, step=0.05, description='release height h (m)', style=SL, layout=LAY)
out6b = widgets.Output()
mb, R6 = 0.2, 0.4

def plot_loop(h):
    phi = np.linspace(0, 2*np.pi, 361)                     # angle round the loop from the bottom
    z = R6*(1 - np.cos(phi)); v2 = 2*g*(h - z); N = mb*(v2/R6 + g*np.cos(phi))
    with out6b:
        out6b.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(np.degrees(phi), N, color=NAVY, lw=2); ax.axhline(0, color=RED, ls='--')
        ax.fill_between(np.degrees(phi), N, 0, where=N < 0, color=RED, alpha=0.2)
        ax.set(xlabel='angle round the loop from the bottom (deg)', ylabel='N (N)'); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'N at the bottom = {N[0]:.3f} N, at the top = {N[180]:.3f} N  →  ' + ('stays on the track ✓' if N.min() >= -1e-9 else f'leaves the track at {np.degrees(phi[np.argmax(N < 0)]):.0f}°') + f';  minimum h = 2.5R = {2.5*R6} m')

widgets.interactive_output(plot_loop, {'h': w6_h})
display(w6_h, out6b)
""")

nb.md(r"""
---
## Section 7 — Practice Problems

| Cell | Problem |
|---|---|
| 7a | More Practice M5.1 — braking distance on level road and downhill |
| 7b | Your Turn 5.5 — car climbing a 6% grade |
| 7c | More Practice M5.8 and Your Turn 5.8 — escape velocity |
""")
nb.code(r"""
# ── 7a: braking distance ──────────────────────────────────────────
v0, mu = 20, 0.70
for slope in [0, 5]:
    a = np.radians(slope); d = v0**2/(2*g*(mu*np.cos(a) - np.sin(a)))
    print(f'slope {slope}° down: stopping distance {d:.2f} m')
""")
nb.code(r"""
# ── 7b: power on a hill ───────────────────────────────────────────
m, v, R = 1500, 90/3.6, 600
s = 0.06/np.sqrt(1 + 0.06**2)
print(f'P = (mg sin θ + R) v = ({m*g*s:.1f} + {R}) × {v} = {(m*g*s + R)*v/1000:.2f} kW')
""")
nb.code(r"""
# ── 7c: escape velocity, v = √(2GM/r) ─────────────────────────────
R_E = 6.37e6; GM = g*R_E**2
for h in [0, 500e3]:
    print(f'altitude {h/1000:.0f} km: v_esc = {np.sqrt(2*GM/(R_E + h))/1000:.3f} km/s')
""")

todo = r'''
x = sp.symbols('x', real=True)

def work_of_force(F_expr, x1, x2, x=sp.symbols('x', real=True)):
    """U = ∫ F dx from x1 to x2 (Eq. 5-2). F_expr: number or SymPy expression in x. Returns a float."""
    x = next((s for s in sp.sympify(F_expr).free_symbols if s.name == x.name), x)  # given: accept sp.symbols("x") too
    # TODO: sp.integrate(sp.sympify(F_expr), (x, x1, x2)), then float(...)
    raise NotImplementedError


def speed_after(m, v1, U):
    """T1 + U(1→2) = T2 (Eq. 5-7). U is a number or a list of works. Returns v2; ValueError if T2 < 0."""
    # TODO 1: total = sum of the works (np.sum handles both a number and a list)
    # TODO 2: T2 = ½ m v1² + total; raise ValueError if T2 < 0
    # TODO 3: return v2 = √(2 T2 / m)
    raise NotImplementedError


def spring_stop(m, v0, k, F_resist=0.0):
    """½ m v0² = ½ k x² + F_resist·x. Returns dict: x_max, F_peak, a_peak, E_spring, E_resist."""
    # TODO: positive root of the quadratic in x
    raise NotImplementedError
'''
tests = r'''    def _raises(f):                       # passes only if f raises ValueError
        try:
            f()
        except ValueError:
            return True
        return False
    tests = {
        'work_of_force (spring)':       lambda: abs(work_of_force(-300*x, 0.1, 0.3) + 12.0) < 1e-9,
        'work_of_force (T5.6)':         lambda: abs(work_of_force(50*x - 10*x**2, 0, 3) - 135.0) < 1e-9,
        'speed_after (Illustrative Problem 5.1)':    lambda: abs(speed_after(50, 1, [1471.5, -509.7426]) - 6.2825) < 1e-3,
        'speed_after stops → error':    lambda: _raises(lambda: speed_after(50, 1, -1e4)),
        'spring_stop (Illustrative Problem 5.2)':    lambda: abs(spring_stop(2000, 1.5, 50000)['x_max'] - 0.3) < 1e-9 and abs(spring_stop(2000, 1.5, 50000, 500)['x_max'] - 0.29017) < 1e-4,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.work_of_force, mec310dyn.speed_after, mec310dyn.spring_stop))
use = r'''
x = sp.symbols('x', real=True)
print('Spring work 0.1 → 0.3 m (k = 300):', mec310dyn.work_of_force(-300*x, 0.1, 0.3), 'J')
print('Illustrative Problem 5.1 v_B =', round(mec310dyn.speed_after(50, 1, [50*9.81*3, -0.2*50*9.81*np.cos(np.radians(30))*6]), 3), 'm/s')
print('Illustrative Problem 5.2:', mec310dyn.spring_stop(2000, 1.5, 50000, 500))
print('Functions in your library so far:', [n for n in dir(mec310dyn) if not n.startswith('_') and callable(getattr(mec310dyn, n)) and n not in ('np', 'sp')])
'''
build_section(nb, 8, "S05", "Topic 05: Work and Energy", [
    ("work_of_force(F, x1, x2)", "force as a SymPy expression in x, limits", "work U (J)"),
    ("speed_after(m, v1, U)", "mass, initial speed, work or list of works", "final speed v2"),
    ("spring_stop(m, v0, k, F_resist)", "impact mass and speed, stiffness, resistance", "x_max, F_peak, a_peak, energies"),
], todo, tests, ref, ["work_of_force", "speed_after", "spring_stop"], use,
    "Your library already holds Sessions 1–4; these are added below them.")

nb.md(r"""
---
**Next session (Wed 20 Jan):** Topic 06 — Impulse, Momentum and Impact, §13.3–13.4. **Midterm review in the last 30 minutes.**
**Assignment 3** (Topics 05–06) is due on Monday 25 January at 13:30, the start of the Midterm session.
""")
nb.save("Topic05_WorkEnergy.ipynb")
