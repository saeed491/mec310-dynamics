import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "07", "Kinetics of Systems of Particles", "Week 4, Session 8 (Wed 27 Jan 2027)",
       "§14.1 (Newton's law for a system, momentum, mass centre), §14.2 (energy and impulse–momentum for systems), §14.3 (steady streams, variable mass)", [
    ("1", "Burst shell: fragments and the mass-centre parabola (Illustrative Problem 7.1)", "fragment mass, burst velocity"),
    ("2", "Walking on a barge: G stays put (Illustrative Problem 7.2)", "masses, walk"),
    ("3", "Energy split ½mv̄² + T′ in a coupling (Pairs 7.4–7.5)", "masses, speeds, e"),
    ("4", "Jet on a vane: force against turning angle (Pair 7.6)", "diameter, speed, angle"),
    ("5", "Rocket: v(t) and a(t) during the burn (Pair 7.8)", "m₀, propellant, ṁ, u"),
    ("6", "Practice: check Your Turn 7.1, 7.3 and 7.8", "—"),
    ("7", "**Build it together (last 30 min)** — mass_centre(), system_momentum(), stream_force(), rocket_velocity()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Burst Shell: the Mass Centre Ignores the Burst
Illustrative Problem 7.1. A 30 kg shell at the top of its flight (200 m/s, 400 m up) bursts. Change how the fragments fly apart: their paths change, but the mass centre (gold) follows the unburst parabola while both are in the air.
""")
nb.code(r"""
# ── Section 1: burst shell ────────────────────────────────────────
g = 9.81
w1_m = widgets.FloatSlider(value=10, min=2, max=28, step=1, description='m_A (kg)', style=SL, layout=LAY)
w1_vx = widgets.FloatSlider(value=0, min=-200, max=300, step=10, description='A: v_x (m/s)', style=SL, layout=LAY)
w1_vy = widgets.FloatSlider(value=100, min=-100, max=200, step=10, description='A: v_y (m/s)', style=SL, layout=LAY)
out1 = widgets.Output()
def plot_burst(mA, vx, vy):
    M, V, H = 30.0, np.array([200.0, 0.0]), 400.0; mB = M - mA
    vA = np.array([vx, vy]); vB = (M*V - mA*vA)/mB
    def path(v):
        tf = (v[1] + np.sqrt(v[1]**2 + 2*g*H))/g; t = np.linspace(0, tf, 200); return v[0]*t, H + v[1]*t - 0.5*g*t**2, tf
    xa, ya, ta = path(vA); xb, yb, tb = path(vB); xg, yg, tg = path(V)
    T = min(ta, tb); t = np.linspace(0, T, 100); xG = (mA*vA[0]*t + mB*vB[0]*t)/M; yG = H + (mA*vA[1] + mB*vB[1])/M*t - 0.5*g*t**2
    with out1:
        out1.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3.4))
        ax.plot(xa, ya, color=BLUE, label=f'A ({mA:.0f} kg)'); ax.plot(xb, yb, color=RED, label=f'B ({mB:.0f} kg)')
        ax.plot(xg, yg, ':', color=GOLD, lw=2, label='unburst shell'); ax.plot(xG, yG, color=GOLD, lw=3, alpha=0.6, label='mass centre (both airborne)')
        ax.set(xlabel='x (m)', ylabel='y (m)', ylim=(0, None)); ax.legend(fontsize=8); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'v_B = ({vB[0]:.1f}, {vB[1]:.1f}) m/s;  energy released by the burst = {(0.5*mA*vA@vA + 0.5*mB*vB@vB - 0.5*M*V@V)/1000:.1f} kJ')
widgets.interactive_output(plot_burst, {'mA': w1_m, 'vx': w1_vx, 'vy': w1_vy}); display(sliders(w1_m, w1_vx, w1_vy), out1)
""")
nb.md(r"""
---
## Section 2 — Walking on a Barge
Illustrative Problem 7.2. No horizontal external force: the mass centre of person + barge cannot move. Move the slider to walk.
""")
nb.code(r"""
# ── Section 2: walking on a barge ─────────────────────────────────
w2_mp = widgets.FloatSlider(value=80, min=40, max=200, step=5, description='person (kg)', style=SL, layout=LAY)
w2_mb = widgets.FloatSlider(value=400, min=50, max=2000, step=25, description='barge (kg)', style=SL, layout=LAY)
w2_s = widgets.FloatSlider(value=6, min=0, max=10, step=0.25, description='walked on barge (m)', style=SL, layout=LAY)
out2 = widgets.Output()
def plot_barge(mp, mb, s):
    xb = -mp*s/(mp + mb); xp = 0 + s + xb; G0 = (mp*0 + mb*5)/(mp + mb)
    with out2:
        out2.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 2.2)); ax.fill_between([-4, 14], -1, 0, color='#BFD7EA')
        ax.add_patch(plt.Polygon([[xb, 0], [xb + 10, 0], [xb + 10.6, 0.8], [xb - 0.6, 0.8]], fc='#7F8C8D', ec='k'))
        ax.plot([xp, xp], [0.8, 1.6], color=RED, lw=4); ax.plot(xp, 1.8, 'o', color=RED, ms=10)
        ax.plot(G0, 0.4, 'P', color=GOLD, ms=12, mec='k'); ax.set(xlim=(-4, 14), ylim=(-1, 2.4)); ax.axis('off'); plt.show()
        print(f'barge moves {xb:+.3f} m;  person moves {xp:+.3f} m relative to the water;  G stays at x = {G0:.3f} m')
widgets.interactive_output(plot_barge, {'mp': w2_mp, 'mb': w2_mb, 's': w2_s}); display(sliders(w2_mp, w2_mb, w2_s), out2)
""")
nb.md(r"""
---
## Section 3 — Kinetic Energy of a System: ½mv̄² + T′
Pairs 7.4–7.5. Two bodies collide with restitution e. The energy of G's motion is untouched; only T′ (motion relative to G) can be lost — all of it when e = 0.
""")
nb.code(r"""
# ── Section 3: energy split ───────────────────────────────────────
w3_mA = widgets.FloatSlider(value=200, min=10, max=1000, step=10, description='m_A (t)', style=SL, layout=LAY)
w3_mB = widgets.FloatSlider(value=800, min=10, max=1000, step=10, description='m_B (t)', style=SL, layout=LAY)
w3_vA = widgets.FloatSlider(value=2.0, min=-3, max=3, step=0.1, description='v_A (m/s)', style=SL, layout=LAY)
w3_vB = widgets.FloatSlider(value=0.0, min=-3, max=3, step=0.1, description='v_B (m/s)', style=SL, layout=LAY)
out3 = widgets.Output()
def plot_split(mA, mB, vA, vB):
    mA, mB = mA*1000, mB*1000; m = mA + mB; vbar = (mA*vA + mB*vB)/m
    T = 0.5*mA*vA**2 + 0.5*mB*vB**2; TG = 0.5*m*vbar**2; Tp = T - TG
    es = np.linspace(0, 1, 50); lost = [mec310dyn.direct_impact(mA, vA, mB, vB, e)['T_loss'] for e in es] if vA > vB else [0]*50
    with out3:
        out3.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.bar(['½mv̄²', "T′"], [TG/1000, Tp/1000], color=[GOLD, BLUE]); a1.set_ylabel('kJ'); a1.set_title('Before the impact')
        a2.plot(es, np.array(lost)/1000, color=RED, lw=2); a2.axhline(Tp/1000, color=BLUE, ls=':', label="T′ (the most that can be lost)")
        a2.set(xlabel='e', ylabel='energy lost (kJ)'); a2.legend(fontsize=8); a2.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'v̄ = {vbar:.3f} m/s;  T = {T/1000:.1f} kJ = {TG/1000:.1f} + {Tp/1000:.1f} kJ' + ('' if vA > vB else '   (they do not meet: v_A ≤ v_B)'))
widgets.interactive_output(plot_split, {'mA': w3_mA, 'mB': w3_mB, 'vA': w3_vA, 'vB': w3_vB}); display(sliders(w3_mA, w3_mB, w3_vA, w3_vB), out3)
""")
nb.md(r"""
---
## Section 4 — Jet on a Vane
Pair 7.6. A water jet is turned through an angle β. The force on the vane grows from zero (β = 0) to 2ṁv (β = 180°, the jet turned straight back).
""")
nb.code(r"""
# ── Section 4: jet on a vane ──────────────────────────────────────
w4_d = widgets.FloatSlider(value=50, min=10, max=150, step=5, description='jet d (mm)', style=SL, layout=LAY)
w4_v = widgets.FloatSlider(value=25, min=5, max=60, step=1, description='jet v (m/s)', style=SL, layout=LAY)
w4_b = widgets.FloatSlider(value=120, min=0, max=180, step=5, description='turn β (deg)', style=SL, layout=LAY)
out4 = widgets.Output()
def plot_vane(d_mm, v, beta):
    md = 1000*np.pi*(d_mm/1000)**2/4*v; bs = np.linspace(0, 180, 181)
    F = [mec310dyn.stream_force(md, (v, 0), (v*np.cos(np.radians(b)), v*np.sin(np.radians(b))))['magnitude'] for b in bs]
    r = mec310dyn.stream_force(md, (v, 0), (v*np.cos(np.radians(beta)), v*np.sin(np.radians(beta))))
    with out4:
        out4.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(8, 3)); ax.plot(bs, np.array(F)/1000, color=NAVY, lw=2); ax.axvline(beta, color=RED, ls=':')
        ax.set(xlabel='turning angle β (deg)', ylabel='force on vane (kN)'); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'ṁ = {md:.2f} kg/s;  force on the vane = ({r["F_on_device"][0]:.0f}, {r["F_on_device"][1]:.0f}) N, |F| = {r["magnitude"]:.0f} N')
widgets.interactive_output(plot_vane, {'d_mm': w4_d, 'v': w4_v, 'beta': w4_b}); display(sliders(w4_d, w4_v, w4_b), out4)
""")
nb.md(r"""
---
## Section 5 — Rocket
Pair 7.8. The thrust ṁu is constant, but the rocket gets lighter, so its acceleration grows until burnout.
""")
nb.code(r"""
# ── Section 5: rocket ─────────────────────────────────────────────
w5_m0 = widgets.FloatSlider(value=10000, min=500, max=50000, step=500, description='m₀ (kg)', style=SL, layout=LAY)
w5_f = widgets.FloatSlider(value=0.6, min=0.1, max=0.9, step=0.05, description='propellant fraction', style=SL, layout=LAY)
w5_md = widgets.FloatSlider(value=60, min=1, max=500, step=1, description='ṁ (kg/s)', style=SL, layout=LAY)
w5_u = widgets.FloatSlider(value=2500, min=500, max=4500, step=100, description='u (m/s)', style=SL, layout=LAY)
out5 = widgets.Output()
def plot_rocket(m0, f, md, u):
    tb = f*m0/md
    with out5:
        out5.clear_output(wait=True)
        if md*u <= m0*g:
            print(f'Thrust {md*u/1000:.1f} kN ≤ weight {m0*g/1000:.1f} kN: the rocket does not lift off.'); return
        ts = np.linspace(0, tb, 200); R = [mec310dyn.rocket_velocity(u, m0, md, t) for t in ts]
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.plot(ts, [r['v'] for r in R], color=NAVY, lw=2); a1.set(xlabel='t (s)', ylabel='v (m/s)'); a1.grid(alpha=0.3)
        a2.plot(ts, [r['a'] for r in R], color=RED, lw=2); a2.set(xlabel='t (s)', ylabel='a (m/s²)'); a2.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'thrust {md*u/1000:.1f} kN;  burn time {tb:.1f} s;  burnout velocity {R[-1]["v"]:.0f} m/s')
widgets.interactive_output(plot_rocket, {'m0': w5_m0, 'f': w5_f, 'md': w5_md, 'u': w5_u}); display(sliders(w5_m0, w5_f, w5_md, w5_u), out5)
""")
nb.md(r"""
---
## Section 6 — Practice (Your Turn checks)
| Cell | Problem |
|---|---|
| 6a | Your Turn 7.1 — firework shell: where the pieces and G land |
| 6b | Your Turn 7.3 — two-particle system |
| 6c | Your Turn 7.8 — sounding rocket |
""")
nb.code(r"""
# ── 6a ────────────────────────────────────────────────────────────
tf = np.sqrt(2*150/g); print(f'pieces land at 0 and {160*tf:.1f} m; G at {80*tf:.1f} m;  mass_centre →', mec310dyn.mass_centre([6, 6], [(0, 0), (160*tf, 0)]))
""")
nb.code(r"""
# ── 6b ────────────────────────────────────────────────────────────
print(mec310dyn.mass_centre([4, 6], [(0, 3), (2, 0)]), mec310dyn.system_momentum([4, 6], [(2, 1), (-1, 3)], [(0, 3), (2, 0)]))
""")
nb.code(r"""
# ── 6c ────────────────────────────────────────────────────────────
print(mec310dyn.rocket_velocity(1800, 500, 5, 0), mec310dyn.rocket_velocity(1800, 500, 5, 60), ' minimum ṁ =', round(500*g/1800, 3), 'kg/s')
""")

todo = r'''
def mass_centre(masses, positions):
    """r̄ = Σ m_i r_i / Σ m_i (Eq. 7-3). positions: list of (x, y) tuples. Returns a numpy array."""
    # TODO: turn the lists into numpy arrays, weight each position by its mass, sum, divide by the total mass
    raise NotImplementedError


def system_momentum(masses, velocities, positions=None):
    """L = Σ m v, v_G = L / m, and (2D) H_O = Σ m (x v_y − y v_x). Returns dict: L, v_G, m_total, H_O (if positions)."""
    # TODO 1: L and v_G
    # TODO 2: if positions is not None, add H_O
    raise NotImplementedError


def stream_force(m_dot, v_in, v_out):
    """Steady stream (Eq. 7-10): force ON the fluid = ṁ (v_out − v_in). Returns dict: F_on_fluid, F_on_device, magnitude."""
    # TODO
    raise NotImplementedError


def rocket_velocity(u, m0, m_dot, t, g=9.81, v0=0.0):
    """Vertical burn (Eq. 7-12): v = v0 + u ln(m0/(m0 − ṁt)) − g t. Returns dict: v, m, thrust, a. Raise ValueError if m ≤ 0."""
    # TODO
    raise NotImplementedError
'''
tests = r'''    tests = {
        'mass_centre (three masses)':        lambda: np.allclose(mass_centre([20, 5, 15], [(0, 0), (4, 0), (2, 3)]), [1.25, 1.125]),
        'system_momentum (Illustrative 7.3)': lambda: np.allclose(system_momentum([2, 3, 5], [(3, 0), (0, -2), (1, 1)], [(1, 0), (0, 2), (2, 1)])['L'], [11, -1]) and abs(system_momentum([2, 3, 5], [(3, 0), (0, -2), (1, 1)], [(1, 0), (0, 2), (2, 1)])['H_O'] - 5) < 1e-9,
        'stream_force (monitor 7.6)':         lambda: abs(stream_force(500, (0, 0), (45, 0))['magnitude'] - 22500) < 1e-6,
        'stream_force (jet turned back)':     lambda: abs(stream_force(10, (20, 0), (-20, 0))['F_on_device'][0] - 400) < 1e-9,
        'rocket_velocity (7.8)':              lambda: abs(rocket_velocity(2500, 10000, 60, 100)['v'] - 1309.7268) < 1e-3,
        'rocket_velocity (burnt out)':        lambda: _raises(lambda: rocket_velocity(2500, 1000, 60, 20)),
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn.mass_centre, mec310dyn.system_momentum, mec310dyn.stream_force, mec310dyn.rocket_velocity))
use = r'''
print('Illustrative 7.1 (v_G after the burst):', mec310dyn.system_momentum([10, 20], [(0, 100), (300, -50)])['v_G'])
print('Illustrative 7.6 (monitor recoil):', mec310dyn.stream_force(500, (0, 0), (45, 0))['F_on_device'], 'N')
print('Illustrative 7.8 (burnout):', mec310dyn.rocket_velocity(2500, 10000, 60, 100))
'''
build_section(nb, 7, "S08", "Topic 07: Systems of Particles", [
    ("mass_centre(masses, positions)", "masses, (x, y) positions", "r̄ (array)"),
    ("system_momentum(masses, velocities, positions=None)", "masses, velocities, optional positions", "L, v_G, m_total, H_O"),
    ("stream_force(m_dot, v_in, v_out)", "mass flow, entry and exit velocity vectors", "force on fluid / on device"),
    ("rocket_velocity(u, m0, m_dot, t)", "exhaust speed, initial mass, burn rate, time", "v, m, thrust, a"),
], todo, tests, ref, ["mass_centre", "system_momentum", "stream_force", "rocket_velocity"], use,
    "Your library holds Sessions 1–6; these are added below them, ready for rigid bodies next session.")
nb.md(r"""
---
**Next session (Mon 1 Feb): Topic 08 — Kinematics of Rigid Bodies.** Assignment 4 is due at 13:30. Project teams on Options 4–5: velocities and accelerations of your linkage start next session.
""")
nb.save("Topic07_SystemsOfParticles.ipynb")
