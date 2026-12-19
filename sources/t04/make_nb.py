import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "04", "Kinetics of Particles: Newton's Second Law", "Week 2, Session 4 (Wed 13 Jan 2027)",
       "§12.1 (Newton's Second Law, Equations of Motion, Dynamic Equilibrium), §12.2 (Angular Momentum, Radial–Transverse Equations, Gravitation)", [
    ("1", "Incline explorer: stick or slip? friction and acceleration (Illustrative Problem 4.1)", "θ, μs, μk, P"),
    ("2", "Connected bodies with a movable pulley, solved with SymPy (Illustrative Problem 4.2)", "m_A, m_B, μk"),
    ("3", "ROV with drag: exact solution vs numerical simulation (Illustrative Problem 4.4)", "c, net weight"),
    ("4", "Tangential–normal: swinging crane load; banked-curve speed window (Illustrative Problems 4.5, 4.6)", "θ₀, L; R, μs"),
    ("5", "Radial–transverse: collar on a rotating rod; puck on a string (Illustrative Problems 4.7, 4.8)", "θ̇, r₀"),
    ("6", "Practice problems — check your hand solutions", "—"),
    ("7", "**Build it together (last 30 min)** — incline_block(), banked_curve(), simulate_force()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Incline Explorer: Stick or Slip?

Illustrative Problem 4.1: a 120 kg crate on a ramp. **First** find the friction needed to hold the crate and compare it with μs N; **only if** it is too small does the crate slide, with friction μk N against the motion.
The right-hand plot shows the acceleration for every ramp angle: the flat part is where friction holds the crate.
""")
nb.code(r"""
# ── Section 1: incline explorer ───────────────────────────────────
g = 9.81
def block_on_ramp(m, th_deg, mus, muk, P=0.0):
    th = np.radians(th_deg); N = m*g*np.cos(th); Fx = P - m*g*np.sin(th)     # x up the ramp, P parallel to it
    if abs(Fx) <= mus*N:
        return N, -Fx, 0.0, False
    F = -np.sign(Fx)*muk*N
    return N, F, (Fx + F)/m, True

w1_m  = widgets.FloatSlider(value=120, min=10, max=500, step=10, description='m  (kg)', style=SL, layout=LAY)
w1_th = widgets.FloatSlider(value=20, min=0, max=60, step=1, description='θ  (deg)', style=SL, layout=LAY)
w1_s  = widgets.FloatSlider(value=0.30, min=0, max=1, step=0.01, description='μs', style=SL, layout=LAY)
w1_k  = widgets.FloatSlider(value=0.25, min=0, max=1, step=0.01, description='μk', style=SL, layout=LAY)
w1_P  = widgets.FloatSlider(value=0, min=0, max=2000, step=10, description='P up the ramp (N)', style=SL, layout=LAY)
out1 = widgets.Output()

def plot_ramp(m, th, mus, muk, P):
    muk = min(muk, mus)
    N, F, a, slides = block_on_ramp(m, th, mus, muk, P)
    ths = np.linspace(0, 60, 241); A = [block_on_ramp(m, q, mus, muk, P)[2] for q in ths]
    with out1:
        out1.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.6))
        names = ['mg sinθ', 'P', 'friction', 'μs N (limit)']; vals = [-m*g*np.sin(np.radians(th)), P, F, mus*N]
        axs[0].barh(names, vals, color=[NAVY, BLUE, RED, LGRAY]); axs[0].axvline(0, color='k', lw=0.8)
        axs[0].set(xlabel='force along the ramp (N), + up', title='forces along the ramp')
        axs[1].plot(ths, A, color=NAVY, lw=2); axs[1].axvline(th, color=RED, ls=':'); axs[1].axhline(0, color='k', lw=0.6)
        axs[1].set(xlabel='ramp angle θ (deg)', ylabel='a (m/s²), + up', title='acceleration vs ramp angle'); axs[1].grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        state = ('SLIDES ' + ('up' if a > 0 else 'down') + f' the ramp, a = {a:+.3f} m/s²') if slides else 'HOLDS (static friction is enough), a = 0'
        print(f'N = {N:.1f} N | friction needed to hold = {m*g*np.sin(np.radians(th)) - P:+.1f} N, limit μs N = {mus*N:.1f} N  →  {state}')

widgets.interactive_output(plot_ramp, {'m': w1_m, 'th': w1_th, 'mus': w1_s, 'muk': w1_k, 'P': w1_P})
display(sliders(w1_m, w1_th, w1_s, w1_k, w1_P), out1)
""")

nb.md(r"""
---
## Section 2 — Connected Bodies with a Movable Pulley

Illustrative Problem 4.2. Unknowns a_A, a_B, T. Three equations: Newton for A, Newton for B, and the **cable constraint** a_A = 2a_B (Topic 02). SymPy solves them together.
""")
nb.code(r"""
# ── Section 2: connected bodies ───────────────────────────────────
aA, aB, T = sp.symbols('a_A a_B T')
w2_a = widgets.FloatSlider(value=50, min=5, max=200, step=5, description='m_A  (kg)', style=SL, layout=LAY)
w2_b = widgets.FloatSlider(value=40, min=5, max=200, step=5, description='m_B  (kg)', style=SL, layout=LAY)
w2_k = widgets.FloatSlider(value=0.20, min=0, max=0.8, step=0.01, description='μk (and μs) for A', style=SL, layout=LAY)
out2 = widgets.Output()

def solve_pulley(mA, mB, mu):
    with out2:
        out2.clear_output(wait=True)
        if mB*g/2 <= mu*mA*g:       # static check: the pull 2T = mB g at rest cannot overcome friction
            print(f'No motion: at rest T = m_B g/2 = {mB*g/2:.1f} N ≤ μ m_A g = {mu*mA*g:.1f} N'); return
        eqs = [sp.Eq(T - mu*mA*g, mA*aA), sp.Eq(mB*g - 2*T, mB*aB), sp.Eq(aA, 2*aB)]
        sol = sp.solve(eqs, [aA, aB, T])
        for e in eqs: display(e)
        print(f'a_A = {float(sol[aA]):.3f} m/s²,  a_B = {float(sol[aB]):.3f} m/s²,  T = {float(sol[T]):.1f} N')

widgets.interactive_output(solve_pulley, {'mA': w2_a, 'mB': w2_b, 'mu': w2_k})
display(sliders(w2_a, w2_b, w2_k), out2)
""")

nb.md(r"""
---
## Section 3 — ROV with Drag: Exact vs Numerical

Illustrative Problem 4.4: m dv/dt = W_net − c v². The exact answer v = v_t tanh(…) exists for this force, but most real forces (drag plus a tether, a thrust that varies with time …) have no formula.
**solve_ivp** integrates the equation of motion numerically for any force; the two curves should lie on top of each other.
""")
nb.code(r"""
# ── Section 3: drag ───────────────────────────────────────────────
w3_m = widgets.FloatSlider(value=200, min=20, max=1000, step=10, description='m  (kg)', style=SL, layout=LAY)
w3_W = widgets.FloatSlider(value=500, min=50, max=3000, step=50, description='W − buoyancy (N)', style=SL, layout=LAY)
w3_c = widgets.FloatSlider(value=20, min=1, max=100, step=1, description='c  (N·s²/m²)', style=SL, layout=LAY)
out3 = widgets.Output()

def plot_drag(m, W, c):
    vt = np.sqrt(W/c); k = np.sqrt(W*c)/m; tend = 4/k
    sol = solve_ivp(lambda t, y: [y[1], (W - c*y[1]*abs(y[1]))/m], (0, tend), [0, 0], t_eval=np.linspace(0, tend, 200), rtol=1e-9)
    with out3:
        out3.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.4))
        axs[0].plot(sol.t, sol.y[1], color=BLUE, lw=3, label='solve_ivp'); axs[0].plot(sol.t, vt*np.tanh(k*sol.t), '--', color=RED, label='exact v_t tanh(kt)')
        axs[0].axhline(vt, color=GRAY, ls=':'); axs[0].set(xlabel='t (s)', ylabel='v (m/s)'); axs[0].legend(frameon=False)
        axs[1].plot(sol.t, sol.y[0], color=NAVY, lw=2); axs[1].set(xlabel='t (s)', ylabel='depth x (m)')
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        t95 = np.arctanh(0.95)/k
        print(f'v_t = √(W/c) = {vt:.3f} m/s;  95% of v_t at t = {t95:.3f} s, depth {m/c*np.log(np.cosh(k*t95)):.2f} m')

widgets.interactive_output(plot_drag, {'m': w3_m, 'W': w3_W, 'c': w3_c})
display(sliders(w3_m, w3_W, w3_c), out3)
""")

nb.md(r"""
---
## Section 4 — Tangential and Normal Components

**4a · Swinging crane load (Illustrative Problem 4.5).** The tangential equation gives the pendulum motion, θ̈ = −(g/L) sin θ; the normal equation then gives the cable tension **T = m(g cos θ + Lθ̇²)**. Watch the tension peak each time the load passes the bottom.

**4b · Banked curve (Illustrative Problem 4.6).** The speed window between v_min and v_max for each bank angle.
""")
nb.code(r"""
# ── 4a: swinging load ─────────────────────────────────────────────
w4_L  = widgets.FloatSlider(value=12, min=3, max=40, step=1, description='cable L  (m)', style=SL, layout=LAY)
w4_t0 = widgets.FloatSlider(value=20, min=0, max=45, step=1, description='angle θ₀  (deg)', style=SL, layout=LAY)
w4_v0 = widgets.FloatSlider(value=1.2, min=0, max=5, step=0.1, description='speed at θ₀ (m/s)', style=SL, layout=LAY)
out4 = widgets.Output()
mC = 20000

def plot_swing(L, th0, v0):
    sol = solve_ivp(lambda t, y: [y[1], -g/L*np.sin(y[0])], (0, 3*2*np.pi*np.sqrt(L/g)), [np.radians(th0), v0/L],
                    t_eval=np.linspace(0, 3*2*np.pi*np.sqrt(L/g), 600), rtol=1e-9)
    th, w = sol.y; T = mC*(g*np.cos(th) + L*w**2)
    with out4:
        out4.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.4))
        axs[0].plot(sol.t, np.degrees(th), color=NAVY); axs[0].set(xlabel='t (s)', ylabel='θ (deg)', title='swing angle')
        axs[1].plot(sol.t, T/1000, color=RED); axs[1].axhline(mC*g/1000, color=GRAY, ls=':', label='static weight')
        axs[1].set(xlabel='t (s)', ylabel='T (kN)', title='cable tension'); axs[1].legend(frameon=False)
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'At θ₀: T = {T[0]/1000:.1f} kN, a_t = {-g*np.sin(np.radians(th0)):.3f} m/s²;   peak T = {T.max()/1000:.1f} kN = {T.max()/(mC*g):.3f} × weight')

widgets.interactive_output(plot_swing, {'L': w4_L, 'th0': w4_t0, 'v0': w4_v0})
display(sliders(w4_L, w4_t0, w4_v0), out4)
""")
nb.code(r"""
# ── 4b: banked-curve speed window ─────────────────────────────────
w4_R  = widgets.FloatSlider(value=80, min=20, max=400, step=10, description='R  (m)', style=SL, layout=LAY)
w4_mu = widgets.FloatSlider(value=0.25, min=0, max=0.9, step=0.01, description='μs', style=SL, layout=LAY)
out4b = widgets.Output()

def plot_bank(R, mu):
    b = np.radians(np.linspace(0, 40, 161)); s, c = np.sin(b), np.cos(b)
    vd = np.sqrt(g*R*np.tan(b)); vmin = np.sqrt(np.clip(g*R*(s - mu*c)/(c + mu*s), 0, None))
    den = c - mu*s; vmax = np.where(den > 0, np.sqrt(g*R*(s + mu*c)/np.where(den > 0, den, 1)), np.nan)
    with out4b:
        out4b.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.6))
        ax.fill_between(np.degrees(b), vmin*3.6, vmax*3.6, color=GREEN, alpha=0.15, label='no sliding')
        ax.plot(np.degrees(b), vd*3.6, color=NAVY, lw=2, label='design speed (no friction)')
        ax.plot(np.degrees(b), vmax*3.6, color=RED, label='v_max'); ax.plot(np.degrees(b), vmin*3.6, color=BLUE, label='v_min')
        ax.set(xlabel='bank angle (deg)', ylabel='speed (km/h)', ylim=(0, 250)); ax.legend(frameon=False); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()

widgets.interactive_output(plot_bank, {'R': w4_R, 'mu': w4_mu})
display(sliders(w4_R, w4_mu), out4b)
""")

nb.md(r"""
---
## Section 5 — Radial–Transverse Components and Angular Momentum

**5a · Collar on a rotating smooth rod (Illustrative Problem 4.7).** No radial force, so r̈ = rθ̇² and r = r₀ cosh(θ̇t). The rod must push sideways with F_θ = 2mṙθ̇ (Coriolis).
**5b · Puck on a string pulled through a hole (Illustrative Problem 4.8).** r v = constant, so v = r₁v₁/r and T = mv²/r ∝ 1/r³.
""")
nb.code(r"""
# ── 5a: collar on a rod ───────────────────────────────────────────
w5_w = widgets.FloatSlider(value=4, min=0.5, max=10, step=0.5, description='θ̇  (rad/s)', style=SL, layout=LAY)
w5_r = widgets.FloatSlider(value=0.2, min=0.05, max=0.5, step=0.05, description='r₀  (m)', style=SL, layout=LAY)
out5 = widgets.Output()
mc, Lrod = 0.5, 0.6

def plot_collar(w, r0):
    tend = np.arccosh(Lrod/r0)/w; t = np.linspace(0, tend, 200); r = r0*np.cosh(w*t); rd = r0*w*np.sinh(w*t)
    with out5:
        out5.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.4))
        th = w*t; axs[0].plot(r*np.cos(th), r*np.sin(th), color=NAVY, lw=2); axs[0].plot(0, 0, 'ko')
        axs[0].set(title='path of the collar (top view)', xlabel='x (m)', ylabel='y (m)'); axs[0].set_aspect('equal')
        axs[1].plot(t, 2*mc*rd*w, color=RED, lw=2, label='F_θ = 2m ṙ θ̇'); axs[1].plot(t, rd, color=BLUE, label='ṙ (m/s)')
        axs[1].set(xlabel='t (s)'); axs[1].legend(frameon=False)
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'Reaches r = {Lrod} m at t = {tend:.4f} s with ṙ = {rd[-1]:.3f} m/s; F_θ = {2*mc*rd[-1]*w:.3f} N')

widgets.interactive_output(plot_collar, {'w': w5_w, 'r0': w5_r})
display(sliders(w5_w, w5_r), out5)
""")
nb.code(r"""
# ── 5b: puck pulled through a hole ────────────────────────────────
m_p, r1, v1 = 0.3, 0.8, 2.0
r = np.linspace(0.2, 0.8, 200); v = r1*v1/r; Tn = m_p*v**2/r
fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(r, v, color=BLUE, lw=2, label='v (m/s)'); ax2 = ax.twinx(); ax2.plot(r, Tn, color=RED, lw=2, label='T (N)')
ax.set(xlabel='r (m)', ylabel='v (m/s)'); ax2.set_ylabel('T (N)', color=RED); ax.invert_xaxis(); ax.grid(alpha=0.3); fig.legend(loc='upper left', frameon=False); plt.tight_layout(); plt.show()
print(f'r = 0.4 m: v = {r1*v1/0.4:.2f} m/s, T = {m_p*(r1*v1/0.4)**2/0.4:.2f} N  (T at 0.8 m = {m_p*v1**2/r1:.2f} N)')
""")

nb.md(r"""
---
## Section 6 — Practice Problems

| Cell | Problem |
|---|---|
| 6a | Your Turn 4.1 — drum pulled up a ramp |
| 6b | Your Turn 4.4 — falling ball with drag (numerical) |
| 6c | More Practice M4.9 — satellite in a circular orbit |
""")
nb.code(r"""
# ── 6a: drum on a ramp ────────────────────────────────────────────
N, F, a, slides = block_on_ramp(40, 30, 0.40, 0.30, P=350)
print(f'N = {N:.1f} N, friction = {F:.1f} N, slides = {slides}, a = {a:.3f} m/s²;  v after 2 m = {np.sqrt(2*a*2):.3f} m/s')
""")
nb.code(r"""
# ── 6b: falling ball with drag, solved numerically ────────────────
m_b, c_b = 0.5, 0.05
sol = solve_ivp(lambda t, y: [y[1], g - c_b*y[1]**2/m_b], (0, 5), [0, 0], dense_output=True, rtol=1e-9,
                events=lambda t, y: y[1] - 0.9*np.sqrt(m_b*g/c_b))
t90 = sol.t_events[0][0]; x90, v90 = sol.sol(t90)
print(f'v_t = {np.sqrt(m_b*g/c_b):.3f} m/s;  90% at t = {t90:.3f} s after falling {x90:.3f} m')
""")
nb.code(r"""
# ── 6c: circular orbit, GM = gR² ──────────────────────────────────
R_E = 6.37e6; GM = g*R_E**2; r_o = R_E + 500e3
v_o = np.sqrt(GM/r_o)
print(f'v = {v_o/1000:.3f} km/s, period = {2*np.pi*r_o/v_o/60:.1f} min')
""")

todo = r'''
def incline_block(m, theta_deg, mu_s, mu_k, P=0.0, P_angle_deg=0.0, g=9.81):
    """Block starting from rest on an incline; push P up the slope at P_angle_deg above it. x is up the slope.
    Returns dict: N, F_needed, friction, slides, a (+ up the slope)."""
    th, al = np.radians(theta_deg), np.radians(P_angle_deg)
    # TODO 1: N from ΣF_y = 0 (raise ValueError if N < 0)
    # TODO 2: Fx = all forces along x except friction
    # TODO 3: if |Fx| ≤ μs N → holds: friction = −Fx, a = 0
    # TODO 4: else friction = −sign(Fx) μk N and a = (Fx + friction)/m
    raise NotImplementedError


def banked_curve(R, theta_deg, mu_s=0.0, g=9.81):
    """Returns dict: v_design, v_min (0 if it never slides down), v_max (inf if it never slides out)."""
    # TODO
    raise NotImplementedError


def simulate_force(m, F, x0=0.0, v0=0.0, t_end=10.0, n=401):
    """Integrate m dv/dt = F(t, x, v) with scipy's solve_ivp. Returns (t, x, v) arrays."""
    from scipy.integrate import solve_ivp
    # TODO: state y = [x, v]; dy/dt = [v, F(t, x, v)/m]
    raise NotImplementedError
'''
tests = r'''    tests = {
        'incline_block (Ex. 1.1a slides)': lambda: incline_block(120, 20, 0.30, 0.25)['slides'] and abs(incline_block(120, 20, 0.30, 0.25)['a'] + 1.0506) < 1e-3,
        'incline_block (holds)':           lambda: (not incline_block(120, 10, 0.30, 0.25)['slides']) and incline_block(120, 10, 0.30, 0.25)['a'] == 0,
        'incline_block (pushed up)':       lambda: abs(incline_block(40, 30, 0.40, 0.30, P=350)['a'] - 1.2963) < 1e-3,
        'banked_curve (Ex. 3.2)':          lambda: abs(banked_curve(80, 15, 0.25)['v_max'] - 20.873) < 1e-2 and abs(banked_curve(80, 15)['v_design'] - 14.501) < 1e-2,
        'simulate_force (Ex. 2.1)':        lambda: abs(simulate_force(200, lambda t, x, v: 500 - 20*v*abs(v), t_end=8)[2][-1] - 5*np.tanh(4)) < 1e-4,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.incline_block, mec310dyn.banked_curve, mec310dyn.simulate_force))
use = r'''
print('Illustrative Problem 4.1:', mec310dyn.incline_block(120, 20, 0.30, 0.25))
print('Illustrative Problem 4.6:', mec310dyn.banked_curve(80, 15, 0.25))
t_, x_, v_ = mec310dyn.simulate_force(200, lambda t, x, v: 500 - 20*v*abs(v), t_end=8)
print(f'Illustrative Problem 4.4: v(8 s) = {v_[-1]:.4f} m/s, depth {x_[-1]:.2f} m')
print('Functions in your library so far:', [n for n in dir(mec310dyn) if not n.startswith('_') and callable(getattr(mec310dyn, n)) and n not in ('np', 'sp')])
'''
build_section(nb, 7, "S04", "Topic 04: Newton's Second Law", [
    ("incline_block(m, θ, μs, μk, P, P_angle)", "mass, ramp angle, friction, push", "N, friction, slides, a"),
    ("banked_curve(R, θ, μs)", "radius, bank angle, friction", "v_design, v_min, v_max"),
    ("simulate_force(m, F, x0, v0, t_end)", "mass and any force F(t, x, v)", "arrays t, x, v"),
], todo, tests, ref, ["incline_block", "banked_curve", "simulate_force"], use,
    "Your library already holds Sessions 1–3; these are added below them.")

nb.md(r"""
---
**Next session (Mon 18 Jan):** Topic 05 — Work and Energy, Chapter 13. **Assignment 2 is due at 13:30; Assignment 3 is issued.**
""")
nb.save("Topic04_NewtonsSecondLaw.ipynb")
