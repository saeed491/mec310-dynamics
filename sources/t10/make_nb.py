import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "10", "Plane Motion of Rigid Bodies: Energy and Momentum", "Week 6, Session 11 (Mon 8 Feb 2027)",
       "§17.1 (work and energy, power), §17.2 (impulse and momentum, conservation of angular momentum), §17.3 (eccentric impact)", [
    ("1", "Race down a ramp by energy (Pair 10.2)", "slope, length"),
    ("2", "Falling boom with hook block (Your Turn 10.3)", "boom, hook mass, start angle"),
    ("3", "Slewing crane pulling its load in (Illustrative Problem 10.6)", "I, load, radii, ω"),
    ("4", "Pendulum impact tester (Illustrative Problem 10.7)", "bar, block, e"),
    ("5", "Kerb climbing: minimum speed (Pair 10.8)", "radius, kerb height"),
    ("6", "Practice: check Your Turn 10.1, 10.6 and 10.7", "—"),
    ("7", "**Build it together (last 30 min)** — rigid_KE(), spin_change(), pinned_impact(), kerb_climb()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Race down a Ramp by Energy
Pair 10.2. Rolling without slipping: mgh = ½mv² (1 + Ī/mr²). The more mass far from the axis, the more energy goes into spin and the slower the body.
""")
nb.code(r"""
# ── Section 1: race down a ramp ───────────────────────────────────
GOLD = '#B8860B'
w1_th = widgets.FloatSlider(value=10, min=1, max=45, step=1, description='slope (deg)', style=SL, layout=LAY)
w1_L = widgets.FloatSlider(value=20, min=1, max=50, step=1, description='ramp length (m)', style=SL, layout=LAY)
out1 = widgets.Output()
def plot_race(th, L):
    g = 9.81; h = L*np.sin(np.radians(th)); shapes = {'frictionless block': 0, 'solid sphere': 0.4, 'solid cylinder': 0.5, 'thin pipe': 1.0}
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3))
        names = list(shapes); v = [np.sqrt(2*g*h/(1 + c)) for c in shapes.values()]; spin = [c/(1 + c) for c in shapes.values()]
        ax.barh(names, v, color=[GRAY, GREEN, NAVY, RED]); ax.set_xlabel('speed at the bottom (m/s)')
        for i, (vv, sp_) in enumerate(zip(v, spin)): ax.text(vv + 0.05, i, f'{vv:.3f} m/s  ({100*sp_:.0f}% of T in spin)', va='center', fontsize=9)
        ax.set_xlim(0, max(v)*1.6); plt.tight_layout(); plt.show()
        print(f'h = {h:.3f} m')
widgets.interactive_output(plot_race, {'th': w1_th, 'L': w1_L}); display(sliders(w1_th, w1_L), out1)
""")
nb.md(r"""
---
## Section 2 — Falling Boom with a Hook Block
Your Turn 10.3. Energy, fixed axis: ½ I_O ω² = loss of potential energy. The hook block adds a lot to I_O but also to the falling weight.
""")
nb.code(r"""
# ── Section 2: falling boom ───────────────────────────────────────
w2_m = widgets.FloatSlider(value=4000, min=500, max=20000, step=500, description='boom mass (kg)', style=SL, layout=LAY)
w2_L = widgets.FloatSlider(value=20, min=5, max=60, step=1, description='boom length (m)', style=SL, layout=LAY)
w2_h = widgets.FloatSlider(value=1000, min=0, max=10000, step=250, description='hook block (kg)', style=SL, layout=LAY)
w2_t = widgets.FloatSlider(value=60, min=10, max=85, step=1, description='start angle (deg)', style=SL, layout=LAY)
out2 = widgets.Output()
def plot_boom(mb, L, mh, t0):
    g = 9.81; IO = mb*L**2/3 + mh*L**2; th = np.linspace(t0, 0, 200); r = np.radians
    dV = g*(mb*L/2 + mh*L)*(np.sin(r(t0)) - np.sin(r(th))); w = np.sqrt(2*dV/IO)
    with out2:
        out2.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3)); ax.plot(th, w, color=NAVY, lw=2); ax2 = ax.twinx(); ax2.plot(th, w*L, color=RED, lw=2, ls='--')
        ax.set(xlabel='boom angle (deg)', ylabel='ω (rad/s)', xlim=(t0, 0)); ax2.set_ylabel('tip speed (m/s)', color=RED); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        w30 = np.sqrt(2*g*(mb*L/2 + mh*L)*(np.sin(r(t0)) - np.sin(r(30)))/IO) if t0 > 30 else None
        print(f'I_O = {IO:,.0f} kg·m²;  at the horizontal: ω = {w[-1]:.4f} rad/s, tip {w[-1]*L:.2f} m/s' + (f';  at 30°: ω = {w30:.4f} rad/s' if w30 is not None else ''))
widgets.interactive_output(plot_boom, {'mb': w2_m, 'L': w2_L, 'mh': w2_h, 't0': w2_t}); display(sliders(w2_m, w2_L, w2_h, w2_t), out2)
""")
nb.md(r"""
---
## Section 3 — Slewing Crane Pulling Its Load In
Illustrative Problem 10.6. With no moment about the slewing axis, (I + mr²)ω stays constant. Kinetic energy is not conserved: it grows as the trolley does work pulling the load in.
""")
nb.code(r"""
# ── Section 3: slewing crane ──────────────────────────────────────
w3_I = widgets.FloatSlider(value=2.0, min=0.2, max=20, step=0.1, description='crane I (10⁶ kg·m²)', style=SL, layout=LAY)
w3_m = widgets.FloatSlider(value=20, min=1, max=60, step=1, description='load (t)', style=SL, layout=LAY)
w3_r = widgets.FloatSlider(value=30, min=5, max=60, step=1, description='start radius (m)', style=SL, layout=LAY)
w3_w = widgets.FloatSlider(value=0.2, min=0.01, max=0.5, step=0.01, description='start ω (rad/s)', style=SL, layout=LAY)
out3 = widgets.Output()
def plot_slew(I6, mt, r1, w1):
    I, m = I6*1e6, mt*1000; rs = np.linspace(r1, 2, 200); H = (I + m*r1**2)*w1; w = H/(I + m*rs**2); T = 0.5*(I + m*rs**2)*w**2
    with out3:
        out3.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.plot(rs, w, color=NAVY, lw=2); a1.set(xlabel='load radius (m)', ylabel='ω (rad/s)', xlim=(r1, 2)); a1.grid(alpha=0.3)
        a2.plot(rs, T/1000, color=RED, lw=2); a2.set(xlabel='load radius (m)', ylabel='T (kJ)', xlim=(r1, 2)); a2.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'H = {H:,.0f} kg·m²/s;  at r = 2 m: ω = {w[-1]:.4f} rad/s ({w[-1]/w1:.2f}×), T from {T[0]/1000:.0f} to {T[-1]/1000:.0f} kJ')
widgets.interactive_output(plot_slew, {'I6': w3_I, 'mt': w3_m, 'r1': w3_r, 'w1': w3_w}); display(sliders(w3_I, w3_m, w3_r, w3_w), out3)
""")
nb.md(r"""
---
## Section 4 — Pendulum Impact Tester
Illustrative Problem 10.7. Released from the horizontal, the bar hits the block when vertical. H about the pin is conserved through the impact; e fixes how the contact-point speeds separate.
""")
nb.code(r"""
# ── Section 4: pendulum impact tester ─────────────────────────────
w4_mb = widgets.FloatSlider(value=10, min=1, max=50, step=1, description='bar mass (kg)', style=SL, layout=LAY)
w4_L = widgets.FloatSlider(value=1.2, min=0.3, max=3, step=0.1, description='bar length (m)', style=SL, layout=LAY)
w4_mk = widgets.FloatSlider(value=5, min=0.5, max=50, step=0.5, description='block mass (kg)', style=SL, layout=LAY)
w4_e = widgets.FloatSlider(value=0.5, min=0, max=1, step=0.05, description='e', style=SL, layout=LAY)
out4 = widgets.Output()
def plot_pend(mb, L, mk, e):
    g = 9.81; IO = mb*L**2/3; w1 = np.sqrt(mb*g*L/IO)
    def solve(ee):
        A = np.array([[IO, mk*L], [-L, 1.0]]); b = np.array([IO*w1, ee*L*w1]); return np.linalg.solve(A, b)
    es = np.linspace(0, 1, 50); res = np.array([solve(x) for x in es])
    with out4:
        out4.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3)); ax.plot(es, res[:, 1], color=RED, lw=2, label='block v₂ (m/s)'); ax.plot(es, res[:, 0]*L, color=NAVY, lw=2, label='bar tip after (m/s)')
        ax.axvline(e, color=GRAY, ls=':'); ax.set(xlabel='e'); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        w2, v2 = solve(e); T1 = 0.5*IO*w1**2; T2 = 0.5*IO*w2**2 + 0.5*mk*v2**2
        print(f'ω₁ = {w1:.3f} rad/s;  after: ω₂ = {w2:.4f} rad/s, v₂ = {v2:.3f} m/s;  energy lost {T1 - T2:.2f} J ({100*(T1 - T2)/T1:.0f}%)')
widgets.interactive_output(plot_pend, {'mb': w4_mb, 'L': w4_L, 'mk': w4_mk, 'e': w4_e}); display(sliders(w4_mb, w4_L, w4_mk, w4_e), out4)
""")
nb.md(r"""
---
## Section 5 — Kerb Climbing
Pair 10.8. H about the kerb corner is conserved through the impact; then the body must have enough energy to lift G by h. Which shape climbs most easily?
""")
nb.code(r"""
# ── Section 5: kerb climbing ──────────────────────────────────────
w5_r = widgets.FloatSlider(value=0.5, min=0.1, max=1.5, step=0.05, description='radius (m)', style=SL, layout=LAY)
w5_h = widgets.FloatSlider(value=0.1, min=0.01, max=0.6, step=0.01, description='kerb h (m)', style=SL, layout=LAY)
out5 = widgets.Output()
def plot_kerb(r, h):
    g = 9.81; shapes = {'solid sphere': 0.4, 'solid cylinder': 0.5, 'thin pipe': 1.0}
    with out5:
        out5.clear_output(wait=True)
        if h >= r:
            print('The kerb must be lower than the radius.'); return
        hs = np.linspace(0.001, 0.95*r, 200); fig, ax = plt.subplots(figsize=(8, 3))
        for (nm, c), col in zip(shapes.items(), [GREEN, NAVY, RED]):
            k = ((r - hs) + c*r)/((c + 1)*r**2); vmin = np.sqrt(2*g*hs/((c + 1)*r**2))/k
            ax.plot(hs, vmin, color=col, lw=2, label=nm)
            kk = ((r - h) + c*r)/((c + 1)*r**2); print(f'{nm:15s}: v_min = {np.sqrt(2*g*h/((c + 1)*r**2))/kk:.3f} m/s')
        ax.axvline(h, color=GRAY, ls=':'); ax.set(xlabel='kerb height h (m)', ylabel='minimum speed (m/s)', ylim=(0, None)); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
widgets.interactive_output(plot_kerb, {'r': w5_r, 'h': w5_h}); display(sliders(w5_r, w5_h), out5)
""")
nb.md(r"""
---
## Section 6 — Practice (Your Turn checks)
| Cell | Problem |
|---|---|
| 6a | Your Turn 10.1 — hatch cover falling onto its stop |
| 6b | Your Turn 10.6 — clutch engaging a winch drum |
| 6c | Your Turn 10.7 — block striking a plank on ice (3 equations) |
""")
nb.code(r"""
# ── 6a ────────────────────────────────────────────────────────────
dh = 1.5*np.sin(np.radians(60)); w = np.sqrt(2*900*9.81*dh/2700); print(f'ω = {w:.3f} rad/s, edge speed {3*w:.3f} m/s')
""")
nb.code(r"""
# ── 6b ────────────────────────────────────────────────────────────
w1 = 1500*2*np.pi/60; w2 = 4*w1/16; T1, T2 = 0.5*4*w1**2, 0.5*16*w2**2
print(f'{w2*60/(2*np.pi):.0f} rpm;  {T1 - T2:.0f} J lost ({100*(T1 - T2)/T1:.0f}%)')
""")
nb.code(r"""
# ── 6c ────────────────────────────────────────────────────────────
A = np.array([[2, 40, 0], [2*2, 0, 40*16/12], [1, -1, -2]]); b = np.array([10, 20, 0])
vp, vbar, w = np.linalg.solve(A, b); print(f"v' = {vp:.4f}, v̄ = {vbar:.4f} m/s, ω = {w:.4f} rad/s")
""")

todo = r'''
def rigid_KE(m, I_G, v_G, omega):
    """Eq. 10-1: T = ½ m v̄² + ½ Ī ω². v_G may be a number or a vector (x, y). Returns dict: T, T_trans, T_rot."""
    # TODO (hint: np.dot(v_G, v_G) works for both)
    raise NotImplementedError


def spin_change(I1, omega1, I2):
    """Eq. 10-8: I1 ω1 = I2 ω2. Returns dict: omega2, H, T1, T2, dT (= T2 − T1). Raise ValueError if I2 ≤ 0."""
    # TODO
    raise NotImplementedError


def pinned_impact(I_O, m, d, omega1, v1, e):
    """Body pinned at O meets a particle m at distance d (Illustrative Problem 10.7).
    H about O:     I_O ω1 + m v1 d = I_O ω2 + m v2 d
    restitution:   v2 − d ω2 = −e (v1 − d ω1)
    Returns dict: omega2, v2, T_loss."""
    # TODO: two linear equations → np.linalg.solve
    raise NotImplementedError


def kerb_climb(m, r, I_G, h, v1, g=9.81):
    """Round body rolling at v1 hits a kerb of height h (Pair 10.8). Returns dict: omega2, climbs, v_min, T_loss.
    Raise ValueError unless 0 ≤ h < r."""
    # TODO 1: H about the corner before and I_P after → ω2
    # TODO 2: climbs if ½ I_P ω2² ≥ m g h;  v_min from the equality
    raise NotImplementedError
'''
tests = r'''    def _raises(f):                       # passes only if f raises ValueError
        try:
            f()
        except ValueError:
            return True
        return False
    tests = {
        'rigid_KE (rolling coil)':            lambda: abs(rigid_KE(2000, 640, 6.74, 6.74/0.8)['T'] - 0.75*2000*6.74**2) < 1e-6,
        'rigid_KE (vector v_G)':              lambda: abs(rigid_KE(2, 0, (3, 4), 0)['T'] - 25) < 1e-12,
        'spin_change (slewing crane 10.6)':   lambda: abs(spin_change(20e6, 0.2, 6.5e6)['omega2'] - 0.615385) < 1e-6,
        'spin_change (bad I2)':               lambda: _raises(lambda: spin_change(1, 1, 0)),
        'pinned_impact (tester 10.7)':        lambda: abs(pinned_impact(4.8, 5, 1.2, np.sqrt(24.525), 0, 0.5)['v2'] - 3.56564) < 1e-4,
        'kerb_climb (reel 10.8)':             lambda: abs(kerb_climb(100, 0.5, 12.5, 0.1, 1.0)['v_min'] - 1.319629) < 1e-5,
        'kerb_climb (kerb too high)':         lambda: _raises(lambda: kerb_climb(1, 0.5, 0.1, 0.6, 1)),
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.rigid_KE, mec310dyn.spin_change, mec310dyn.pinned_impact, mec310dyn.kerb_climb))
use = r'''
print('Illustrative 10.6 (slewing):', mec310dyn.spin_change(20e6, 0.2, 6.5e6))
print('Illustrative 10.7 (tester):', mec310dyn.pinned_impact(4.8, 5, 1.2, np.sqrt(24.525), 0, 0.5))
print('Your Turn 10.8 (pipe):', mec310dyn.kerb_climb(50, 0.4, 8, 0.05, 0.75))
print('Your library now has', len([n for n in dir(mec310dyn) if not n.startswith('_')]), 'public names — well done.')
'''
build_section(nb, 7, "S11", "Topic 10: Rigid Bodies — Energy and Momentum", [
    ("rigid_KE(m, I_G, v_G, omega)", "mass, Ī, velocity of G, ω", "T, T_trans, T_rot"),
    ("spin_change(I1, omega1, I2)", "I and ω before, I after", "ω₂, H, T₁, T₂, ΔT"),
    ("pinned_impact(I_O, m, d, omega1, v1, e)", "pinned body, particle, e", "ω₂, v₂, energy lost"),
    ("kerb_climb(m, r, I_G, h, v1)", "rolling body, kerb height, speed", "ω₂, climbs?, v_min, energy lost"),
], todo, tests, ref, ["rigid_KE", "spin_change", "pinned_impact", "kerb_climb"], use,
    "This completes your course library: Sessions 1–11. Keep it — the same functions will serve you in Mechanics of Machines and Vibrations.")
nb.md(r"""
---
**Next session (Wed 10 Feb): project presentations and the final exam.** Assignment 6 and project reports are due at 13:30.
""")
nb.save("Topic10_RigidBodyEnergyMomentum.ipynb")
