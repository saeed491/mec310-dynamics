import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "06", "Kinetics of Particles: Impulse, Momentum and Impact", "Week 3, Session 6 (Wed 20 Jan 2027)",
       "§13.3 (Impulse and Momentum, Impulsive Motion), §13.4 (Direct and Oblique Central Impact, Multiple Principles)", [
    ("1", "Impulse as area: same impulse, different pulses and peak forces", "impulse, contact time"),
    ("2", "Crate pushed by P = 25t: stick, then slip (Illustrative Problem 6.2)", "μs, μk, rate"),
    ("3", "Conservation of momentum: pallet dropped on a wagon (Illustrative Problem 6.4)", "masses, speed"),
    ("4", "Direct impact explorer: velocities and energy loss vs e (Illustrative Problem 6.5)", "m, v, e"),
    ("5", "Oblique impact: vector diagram (Illustrative Problem 6.6)", "angle, e, masses"),
    ("6", "Bouncing ball and the drop test", "h₀, e"),
    ("7", "Pile driver: energy → momentum → work–energy (Illustrative Problem 6.8)", "drop, masses, resistance"),
    ("8", "Practice problems and midterm review checks", "—"),
    ("9", "**Build it together (last 30 min of teaching)** — impulse_of_force(), direct_impact(), oblique_impact()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Impulse Is the Area under F(t)

Three force pulses with the **same impulse**: a long soft one, a triangle and a short hard one. The body's change in velocity is the same for all three (Eq. 6–2), but the peak force is not. Shorten the contact time and watch the peak force grow.
""")
nb.code(r"""
# ── Section 1: same impulse, different pulses ─────────────────────
g = 9.81
GOLD, PURPLE = '#B8860B', '#6C3483'
w1_I = widgets.FloatSlider(value=10, min=1, max=50, step=1, description='impulse (N·s)', style=SL, layout=LAY)
w1_T = widgets.FloatSlider(value=20, min=2, max=200, step=1, description='hard contact (ms)', style=SL, layout=LAY)
w1_m = widgets.FloatSlider(value=0.45, min=0.05, max=5, step=0.05, description='mass (kg)', style=SL, layout=LAY)
out1 = widgets.Output()

def plot_pulses(I, Tms, m):
    T = Tms/1000; t = np.linspace(0, 0.25, 1000)
    pulses = {f'rectangle, {5*Tms:.0f} ms': np.where(t <= 5*T, I/(5*T), 0),
              f'triangle, {2*Tms:.0f} ms': np.where(t <= 2*T, (I/T)*(1 - np.abs(t/T - 1)), 0),
              f'half-sine, {Tms:.0f} ms': np.where(t <= T, (np.pi*I/(2*T))*np.sin(np.pi*np.clip(t, 0, T)/T), 0)}
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(9, 3.4))
        for (lab, F), c in zip(pulses.items(), [BLUE, GREEN, RED]):
            ax.plot(t*1000, F, color=c, lw=2, label=f'{lab}: peak {F.max():.0f} N, area {np.trapezoid(F, t):.2f} N·s'); ax.fill_between(t*1000, 0, F, color=c, alpha=0.1)
        ax.set(xlabel='t (ms)', ylabel='F (N)', xlim=(0, min(250, 6*Tms))); ax.legend(frameon=False); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'Every pulse changes the velocity of a {m} kg body by Δv = Imp/m = {I/m:.2f} m/s')

widgets.interactive_output(plot_pulses, {'I': w1_I, 'Tms': w1_T, 'm': w1_m})
display(sliders(w1_I, w1_T, w1_m), out1)
""")

nb.md(r"""
---
## Section 2 — Crate Pushed by a Growing Force

Illustrative Problem 6.2: P = 25t on a 20 kg crate. Nothing moves until P reaches μs mg; after that, impulse and momentum from t₁ gives v(t). The numerical solution (solve_ivp) must agree.
""")
nb.code(r"""
# ── Section 2: stick, then slip ───────────────────────────────────
w2_s = widgets.FloatSlider(value=0.40, min=0.05, max=1.0, step=0.01, description='μs', style=SL, layout=LAY)
w2_k = widgets.FloatSlider(value=0.30, min=0.0, max=1.0, step=0.01, description='μk', style=SL, layout=LAY)
w2_r = widgets.FloatSlider(value=25, min=5, max=100, step=1, description='P = c·t,  c (N/s)', style=SL, layout=LAY)
out2 = widgets.Output()
m2 = 20

def plot_crate(mus, muk, c):
    muk = min(muk, mus); t1 = mus*m2*g/c; t = np.linspace(0, 10, 500)
    v_exact = np.where(t < t1, 0, (0.5*c*(t**2 - t1**2) - muk*m2*g*(t - t1))/m2)
    sol = solve_ivp(lambda tt, y: [(c*tt - muk*m2*g)/m2 if tt >= t1 else 0.0], (0, 10), [0], t_eval=t, max_step=0.01)
    with out2:
        out2.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(t, v_exact, color=BLUE, lw=4, label='impulse–momentum'); ax.plot(sol.t, sol.y[0], '--', color=RED, label='solve_ivp')
        ax.axvline(t1, color=GRAY, ls=':'); ax.set(xlabel='t (s)', ylabel='v (m/s)'); ax.legend(frameon=False); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'starts at t₁ = {t1:.3f} s;  v(6 s) = {np.interp(6, t, v_exact):.3f} m/s')

widgets.interactive_output(plot_crate, {'mus': w2_s, 'muk': w2_k, 'c': w2_r})
display(sliders(w2_s, w2_k, w2_r), out2)
""")

nb.md(r"""
---
## Section 3 — Conservation of Momentum: Pallet on a Wagon

Illustrative Problem 6.4. Horizontal momentum is conserved; kinetic energy is not. The lost energy goes into friction while the pallet is brought up to the wagon's speed.
""")
nb.code(r"""
# ── Section 3: pallet on a wagon ──────────────────────────────────
w3_W = widgets.FloatSlider(value=6, min=1, max=40, step=1, description='wagon (t)', style=SL, layout=LAY)
w3_P = widgets.FloatSlider(value=2, min=0.5, max=40, step=0.5, description='pallet (t)', style=SL, layout=LAY)
w3_v = widgets.FloatSlider(value=1.5, min=0.2, max=4, step=0.1, description='wagon speed (m/s)', style=SL, layout=LAY)
out3 = widgets.Output()

def plot_pallet(W, Pm, v):
    W, Pm = W*1000, Pm*1000; v2 = W*v/(W + Pm); T1 = 0.5*W*v**2; T2 = 0.5*(W + Pm)*v2**2
    with out3:
        out3.clear_output(wait=True)
        fig, axs = plt.subplots(1, 2, figsize=(10, 3.2))
        axs[0].bar(['before', 'after'], [W*v, (W + Pm)*v2], color=[NAVY, BLUE]); axs[0].set(ylabel='momentum (kg·m/s)', title='momentum: conserved')
        axs[1].bar(['before', 'after'], [T1/1000, T2/1000], color=[NAVY, RED]); axs[1].set(ylabel='kJ', title=f'kinetic energy: {100*(T1 - T2)/T1:.0f}% lost')
        plt.tight_layout(); plt.show()
        print(f'v = {v2:.4f} m/s;  energy lost {(T1 - T2)/1000:.3f} kJ = m_pallet/(m_total) × T₁')

widgets.interactive_output(plot_pallet, {'W': w3_W, 'Pm': w3_P, 'v': w3_v})
display(sliders(w3_W, w3_P, w3_v), out3)
""")

nb.md(r"""
---
## Section 4 — Direct Central Impact Explorer

Illustrative Problem 6.5. Momentum (Eq. 6–5) + restitution (Eq. 6–6) give two linear equations, solved here by SymPy. The right-hand plot shows how the velocities after impact and the energy loss change as e goes from 0 (plastic) to 1 (elastic).
""")
nb.code(r"""
# ── Section 4: direct impact ──────────────────────────────────────
w4_mA = widgets.FloatSlider(value=2, min=0.1, max=10, step=0.1, description='m_A (kg)', style=SL, layout=LAY)
w4_vA = widgets.FloatSlider(value=6, min=-10, max=10, step=0.5, description='v_A (m/s)', style=SL, layout=LAY)
w4_mB = widgets.FloatSlider(value=3, min=0.1, max=10, step=0.1, description='m_B (kg)', style=SL, layout=LAY)
w4_vB = widgets.FloatSlider(value=-2, min=-10, max=10, step=0.5, description='v_B (m/s)', style=SL, layout=LAY)
w4_e  = widgets.FloatSlider(value=0.6, min=0, max=1, step=0.05, description='e', style=SL, layout=LAY)
out4 = widgets.Output()
a2, b2 = sp.symbols("v_A' v_B'")

def plot_direct(mA, vA, mB, vB, e):
    with out4:
        out4.clear_output(wait=True)
        if vA <= vB:
            print('A is not catching up with B (v_A ≤ v_B): no impact.'); return
        sol = sp.solve([sp.Eq(mA*vA + mB*vB, mA*a2 + mB*b2), sp.Eq(b2 - a2, e*(vA - vB))], [a2, b2])
        E = np.linspace(0, 1, 101); VA = (mA*vA + mB*vB - mB*E*(vA - vB))/(mA + mB); VB = VA + E*(vA - vB)
        loss = 0.5*mA*vA**2 + 0.5*mB*vB**2 - 0.5*mA*VA**2 - 0.5*mB*VB**2
        fig, axs = plt.subplots(1, 2, figsize=(11, 3.3))
        axs[0].plot(E, VA, color=BLUE, label="v_A'"); axs[0].plot(E, VB, color=GOLD, label="v_B'"); axs[0].axvline(e, color=RED, ls=':'); axs[0].legend(frameon=False); axs[0].set(xlabel='e', ylabel='m/s')
        axs[1].plot(E, loss, color=RED); axs[1].axvline(e, color=RED, ls=':'); axs[1].set(xlabel='e', ylabel='energy lost (J)')
        for a in axs: a.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        vA2, vB2 = float(sol[a2]), float(sol[b2])
        print(f"v_A' = {vA2:+.3f} m/s,  v_B' = {vB2:+.3f} m/s,  energy lost {0.5*mA*vA**2 + 0.5*mB*vB**2 - 0.5*mA*vA2**2 - 0.5*mB*vB2**2:.3f} J")

widgets.interactive_output(plot_direct, {'mA': w4_mA, 'vA': w4_vA, 'mB': w4_mB, 'vB': w4_vB, 'e': w4_e})
display(sliders(w4_mA, w4_vA, w4_mB, w4_vB, w4_e), out4)
""")

nb.md(r"""
---
## Section 5 — Oblique Impact

Illustrative Problem 6.6. Resolve along n (line of centres) and t. The t-components do not change; along n use momentum and e. With **equal masses and e = 1**, the two spheres always leave at 90° to each other — try it.
""")
nb.code(r"""
# ── Section 5: oblique impact ─────────────────────────────────────
w5_a = widgets.FloatSlider(value=30, min=0, max=80, step=1, description='angle of v_A to n (deg)', style=SL, layout=LAY)
w5_e = widgets.FloatSlider(value=0.8, min=0, max=1, step=0.05, description='e', style=SL, layout=LAY)
w5_r = widgets.FloatSlider(value=1.0, min=0.2, max=5, step=0.1, description='m_B / m_A', style=SL, layout=LAY)
out5 = widgets.Output()

def plot_oblique(ang, e, ratio):
    mA, mB, vA = 0.2, 0.2*ratio, 4.0; a = np.radians(ang); An, At = vA*np.cos(a), vA*np.sin(a)
    An2 = (mA*An - mB*e*An)/(mA + mB); Bn2 = An2 + e*An
    with out5:
        out5.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.add_patch(plt.Circle((0, 0), 0.5, color=BLUE, alpha=0.6)); ax.add_patch(plt.Circle((1, 0), 0.5, color=GOLD, alpha=0.6))
        ax.quiver(-An/2, -At/2, An/2, At/2, angles='xy', scale_units='xy', scale=1, color=RED, label='v_A before', width=0.008)
        ax.quiver(0, 0, An2/2, At/2, angles='xy', scale_units='xy', scale=1, color=PURPLE, label="v_A' after", width=0.008)
        ax.quiver(1, 0, Bn2/2, 0, angles='xy', scale_units='xy', scale=1, color=GREEN, label="v_B' after", width=0.008)
        ax.axhline(0, color=GRAY, ls='--', lw=0.8); ax.set(xlim=(-2.5, 3), ylim=(-1.5, 2)); ax.set_aspect('equal'); ax.legend(frameon=False, loc='upper left'); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        angA = np.degrees(np.arctan2(At, An2))
        print(f"v_A' = {np.hypot(An2, At):.3f} m/s at {angA:.1f}° to n;  v_B' = {Bn2:.3f} m/s along n;  angle between them {angA:.1f}°")

widgets.interactive_output(plot_oblique, {'ang': w5_a, 'e': w5_e, 'ratio': w5_r})
display(sliders(w5_a, w5_e, w5_r), out5)
""")

nb.md(r"""
---
## Section 6 — Bouncing Ball and the Drop Test

Each bounce off a fixed floor multiplies the rebound speed by e, so each height by e². The ball comes to rest after a finite time T = (1 + e)/(1 − e) × √(2h₀/g) — a geometric series.
""")
nb.code(r"""
# ── Section 6: bouncing ball ──────────────────────────────────────
w6_h = widgets.FloatSlider(value=2.0, min=0.2, max=5, step=0.1, description='h₀ (m)', style=SL, layout=LAY)
w6_e = widgets.FloatSlider(value=0.775, min=0.1, max=0.95, step=0.005, description='e', style=SL, layout=LAY)
out6 = widgets.Output()

def plot_bounce(h0, e):
    t_all, y_all = [], []; t0 = 0; v = np.sqrt(2*g*h0); tf = np.sqrt(2*h0/g)
    tt = np.linspace(0, tf, 60); t_all += list(tt); y_all += list(h0 - 0.5*g*tt**2); t0 = tf
    for n in range(12):
        v *= e; T = 2*v/g; tt = np.linspace(0, T, 60); t_all += list(t0 + tt); y_all += list(v*tt - 0.5*g*tt**2); t0 += T
    with out6:
        out6.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(9, 3.2)); ax.plot(t_all, y_all, color=NAVY); ax.set(xlabel='t (s)', ylabel='height (m)'); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'rebound heights: ' + ', '.join(f'{h0*e**(2*k):.3f}' for k in range(1, 6)) + ' m ...;  comes to rest at T = {:.3f} s'.format((1 + e)/(1 - e)*np.sqrt(2*h0/g)))
        print(f'drop test: rebound to {h0*e**2:.3f} m from {h0} m  →  e = √(h₁/h₀) = {e:.3f}')

widgets.interactive_output(plot_bounce, {'h0': w6_h, 'e': w6_e})
display(sliders(w6_h, w6_e), out6)
""")

nb.md(r"""
---
## Section 7 — Pile Driver: One Principle per Stage

Illustrative Problem 6.8. Energy for the fall, momentum for the impact (e), work–energy for the penetration. Compare with the **wrong** method that uses energy straight through the impact.
""")
nb.code(r"""
# ── Section 7: pile driver ────────────────────────────────────────
w7_h = widgets.FloatSlider(value=2.0, min=0.2, max=5, step=0.1, description='drop (m)', style=SL, layout=LAY)
w7_H = widgets.FloatSlider(value=500, min=100, max=3000, step=50, description='hammer (kg)', style=SL, layout=LAY)
w7_P = widgets.FloatSlider(value=100, min=20, max=2000, step=10, description='pile (kg)', style=SL, layout=LAY)
w7_R = widgets.FloatSlider(value=150, min=20, max=1000, step=10, description='resistance (kN)', style=SL, layout=LAY)
out7 = widgets.Output()

def pile(h, mH, mP, R):
    vH = np.sqrt(2*g*h); v = mH*vH/(mH + mP); net = R*1000 - (mH + mP)*g
    return vH, v, (0.5*(mH + mP)*v**2/net if net > 0 else np.inf), (0.5*mH*vH**2/net if net > 0 else np.inf)

def plot_pile(h, mH, mP, R):
    vH, v, d, d_wrong = pile(h, mH, mP, R); ratios = np.linspace(0.05, 2, 100)
    with out7:
        out7.clear_output(wait=True)
        if not np.isfinite(d):
            print('The resistance is smaller than the weight of hammer + pile: the pile keeps sinking.'); return
        fig, ax = plt.subplots(figsize=(8, 3.2)); eff = 1/(1 + ratios)
        ax.plot(ratios, eff*100, color=NAVY, lw=2); ax.axvline(mP/mH, color=RED, ls=':'); ax.set(xlabel='pile mass / hammer mass', ylabel='% of fall energy kept after impact'); ax.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'v_hammer = {vH:.3f} m/s → after impact v = {v:.3f} m/s;  set per blow d = {d*1000:.1f} mm  (energy straight through would say {d_wrong*1000:.1f} mm)')

widgets.interactive_output(plot_pile, {'h': w7_h, 'mH': w7_H, 'mP': w7_P, 'R': w7_R})
display(sliders(w7_h, w7_H, w7_P, w7_R), out7)
""")

nb.md(r"""
---
## Section 8 — Practice and Midterm Review Checks

| Cell | Problem |
|---|---|
| 8a | Your Turn 6.1 — impulse and average forces |
| 8b | T6.1 — half-sine pulse (symbolic impulse) |
| 8c | Midterm review R1–R6 — one line each |
""")
nb.code(r"""
# ── 8a: impulse and average forces ────────────────────────────────
print(f'(a) Imp = {0.45*25:.2f} N·s, F_avg = {0.45*25/0.01:.0f} N;   (b) F_avg = {1200*100/3.6/8:.0f} N')
""")
nb.code(r"""
# ── 8b: half-sine pulse ───────────────────────────────────────────
t = sp.symbols('t', real=True)
Imp = sp.integrate(60*sp.sin(sp.pi*t/sp.Rational(5, 100)), (t, 0, sp.Rational(5, 100)))
print(f'Imp = {sp.nsimplify(Imp)} = {float(Imp):.4f} N·s;  v₂ = (0.2(−3) + Imp)/0.2 = {(-0.6 + float(Imp))/0.2:.3f} m/s')
""")
nb.code(r"""
# ── 8c: midterm review R1–R6 ──────────────────────────────────────
print('R1  x =', round(50*np.log(4), 2), 'm,  t =', 50*(1/2 - 1/8), 's')
tc = np.sqrt(40/g); print('R2  x =', round(25*tc, 2), 'm,  v =', round(np.hypot(25, g*tc), 2), 'm/s at', round(np.degrees(np.arctan(g*tc/25)), 1), '°')
print('R3  v =', round(np.hypot(20, 500*0.04), 2), 'm/s,  a =', round(np.hypot(1 - 500*0.04**2, 500*0.002 + 2*20*0.04), 3), 'm/s²')
N = 80*g - 400*np.sin(np.radians(20)); print('R4  N =', round(N, 1), 'N,  a =', round((400*np.cos(np.radians(20)) - 0.25*N)/80, 3), 'm/s²')
f = 0.3*0.5*g; print('R5  v =', round(np.sqrt(2*(10 - f*0.2)/0.5), 3), 'm/s,  total distance', round(10/f, 3), 'm')
vA2 = (3*5 - 2*0.5*5)/5; print('R6  v_A\' =', vA2, ', v_B\' =', vA2 + 2.5, ' m/s,  loss', 37.5 - 0.5*3*vA2**2 - 0.5*2*(vA2 + 2.5)**2, 'J')
""")

todo = r'''
def impulse_of_force(F_expr, t1, t2, t=sp.symbols('t', real=True)):
    """Imp = ∫ F dt from t1 to t2 (Eq. 6-1), N·s. F_expr: number or SymPy expression in t."""
    t = next((s for s in sp.sympify(F_expr).free_symbols if s.name == t.name), t)  # given: accept sp.symbols("t") too
    # TODO: integrate and return a float
    raise NotImplementedError


def direct_impact(mA, vA, mB, vB, e):
    """Direct central impact (signed velocities). Returns dict: vA2, vB2, T_loss, impulse_on_B."""
    # TODO 1: momentum  mA vA + mB vB = mA vA2 + mB vB2
    # TODO 2: restitution  vB2 − vA2 = e (vA − vB)
    # TODO 3: solve the two equations (by hand: substitute vB2 = vA2 + e(vA − vB))
    # TODO 4: kinetic energy lost and the impulse on B
    raise NotImplementedError


def oblique_impact(mA, vA, angA_deg, mB, vB, angB_deg, e):
    """Smooth spheres; angles from the line of impact n. Returns dict: vA2, angA2_deg, vB2, angB2_deg, T_loss."""
    # TODO 1: n and t components of both velocities
    # TODO 2: n-components through direct_impact(); t-components unchanged
    # TODO 3: recombine into speeds and angles (np.hypot, np.degrees(np.arctan2(t, n)))
    raise NotImplementedError
'''
tests = r'''    t = sp.symbols('t', real=True)
    tests = {
        'impulse_of_force (ramp, A3 P5)':   lambda: abs(impulse_of_force(5000*t, 0, 60) - 9.0e6) < 1e-3,
        'impulse_of_force (Ex. 1.2)':       lambda: abs(impulse_of_force(25*t - 0.3*20*9.81, 3.1392, 6) - 158.4311) < 1e-3,
        'direct_impact (Ex. 3.1)':          lambda: abs(direct_impact(2, 6, 3, -2, 0.6)['vA2'] + 1.68) < 1e-9 and abs(direct_impact(2, 6, 3, -2, 0.6)['T_loss'] - 24.576) < 1e-9,
        'direct_impact (elastic, no loss)': lambda: abs(direct_impact(2, 6, 3, -2, 1.0)['T_loss']) < 1e-9,
        'oblique_impact (Ex. 4.1)':         lambda: abs(oblique_impact(0.2, 4, 30, 0.2, 0, 0, 0.8)['vA2'] - 2.02978) < 1e-4 and abs(oblique_impact(0.2, 4, 30, 0.2, 0, 0, 0.8)['vB2'] - 3.11769) < 1e-4,
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.impulse_of_force, mec310dyn.direct_impact, mec310dyn.oblique_impact)).replace(
    'def impulse_of_force(F_expr, t1, t2, t=sp.symbols("t", real=True)):', "def impulse_of_force(F_expr, t1, t2, t=sp.symbols('t', real=True)):")
use = r'''
t = sp.symbols('t', real=True)
print('A3 P5 ramp impulse:', mec310dyn.impulse_of_force(5000*t, 0, 60), 'N·s')
print('Illustrative Problem 6.5:', mec310dyn.direct_impact(2, 6, 3, -2, 0.6))
print('Illustrative Problem 6.6:', {k: round(v, 3) for k, v in mec310dyn.oblique_impact(0.2, 4, 30, 0.2, 0, 0, 0.8).items()})
print('Functions in your library so far:', [n for n in dir(mec310dyn) if not n.startswith('_') and callable(getattr(mec310dyn, n)) and n not in ('np', 'sp')])
'''
build_section(nb, 9, "S06", "Topic 06: Impulse, Momentum and Impact", [
    ("impulse_of_force(F, t1, t2)", "force as a SymPy expression in t, time limits", "impulse (N·s)"),
    ("direct_impact(mA, vA, mB, vB, e)", "masses, signed velocities, e", "vA2, vB2, T_loss, impulse_on_B"),
    ("oblique_impact(mA, vA, angA, mB, vB, angB, e)", "speeds and angles to the line of impact", "speeds, angles, T_loss"),
], todo, tests, ref, ["impulse_of_force", "direct_impact", "oblique_impact"], use,
    "Your library already holds Sessions 1–5; these are added below them. This completes Chapters 11–13 — your library now covers the whole midterm.")

nb.md(r"""
---
**Next session (Mon 25 Jan): Midterm Exam (Chapters 11–13) and Project Launch.** Assignment 3 is due at 13:30.
Your course library now has a function for every type of midterm problem: use it to **check** your practice answers, not to replace the working.
""")
nb.save("Topic06_ImpulseMomentum.ipynb")
