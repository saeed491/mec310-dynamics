import sys, inspect
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from nb_lib import NB, header, setup, build_section
import mec310dyn

nb = NB()
header(nb, "08", "Kinematics of Rigid Bodies", "Week 5, Session 9 (Mon 1 Feb 2027)",
       "§15.1 (translation, rotation about a fixed axis), §15.2 (relative velocity), §15.3 (instantaneous centre), §15.4 (relative acceleration)", [
    ("1", "Winch drum with constant α (Illustrative Problem 8.1)", "radius, final rpm, time"),
    ("2", "Slider-crank over one revolution: ω_AB, v_B, a_B (Pairs 8.3, 8.6)", "crank, rod, rpm, θ"),
    ("3", "Four-bar linkage and its instantaneous centre (Illustrative Problem 8.5)", "link lengths, crank angle"),
    ("4", "Rolling wheel: velocity field and cycloid (Pairs 8.4, 8.7)", "radius, speed"),
    ("5", "Planetary gear: planet speed and contact acceleration (Pair 8.8)", "gear radii, arm speed"),
    ("6", "Practice: check Your Turn 8.2, 8.5 and 8.7", "—"),
    ("7", "**Build it together (last 30 min)** — rotation_point(), rel_velocity(), rel_acceleration(), slider_crank()", "—"),
])
setup(nb)

nb.md(r"""
---
## Section 1 — Winch Drum with Constant Angular Acceleration
Illustrative Problem 8.1. The drum speeds up uniformly from rest. The rope takes the **tangential** acceleration rα; a rim point also has the normal part rω², which grows as ω².
""")
nb.code(r"""
# ── Section 1: winch drum ─────────────────────────────────────────
GOLD = '#B8860B'
w1_r = widgets.FloatSlider(value=0.4, min=0.1, max=1.5, step=0.05, description='drum radius (m)', style=SL, layout=LAY)
w1_n = widgets.FloatSlider(value=60, min=5, max=300, step=5, description='final speed (rpm)', style=SL, layout=LAY)
w1_t = widgets.FloatSlider(value=3, min=0.5, max=20, step=0.5, description='time to speed (s)', style=SL, layout=LAY)
out1 = widgets.Output()
def plot_drum(r, n, T):
    wf = n*2*np.pi/60; al = wf/T; t = np.linspace(0, T, 200); w = al*t; th = 0.5*al*t**2
    with out1:
        out1.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3))
        a1.plot(t, w, color=NAVY, lw=2); a1b = a1.twinx(); a1b.plot(t, th/(2*np.pi), color=GOLD, lw=2, ls='--')
        a1.set(xlabel='t (s)', ylabel='ω (rad/s)'); a1b.set_ylabel('revolutions', color=GOLD); a1.grid(alpha=0.3)
        a2.plot(t, r*al*np.ones_like(t), color=BLUE, lw=2, label='a_t = rα (rope)'); a2.plot(t, r*w**2, color=RED, lw=2, label='a_n = rω²')
        a2.plot(t, np.hypot(r*al, r*w**2), color='k', lw=1, ls=':', label='|a| rim point'); a2.set(xlabel='t (s)', ylabel='m/s²'); a2.legend(fontsize=8); a2.grid(alpha=0.3)
        plt.tight_layout(); plt.show()
        print(f'α = {al:.3f} rad/s²;  {th[-1]/(2*np.pi):.2f} rev;  rope: v = {r*wf:.3f} m/s, a = {r*al:.3f} m/s²;  rim |a| at the end = {np.hypot(r*al, r*wf**2):.2f} m/s²')
widgets.interactive_output(plot_drum, {'r': w1_r, 'n': w1_n, 'T': w1_t}); display(sliders(w1_r, w1_n, w1_t), out1)
""")
nb.md(r"""
---
## Section 2 — Slider-Crank over One Revolution
Pairs 8.3 and 8.6. The left plot draws the mechanism at the chosen θ; the right plots show ω_AB, v_B and a_B over a full turn. The piston position is x_B = r cos θ + √(l² − r² sin² θ); we differentiate it numerically here (you will write the vector solution in Section 7).
""")
nb.code(r"""
# ── Section 2: slider-crank ───────────────────────────────────────
w2_r = widgets.FloatSlider(value=75, min=20, max=200, step=5, description='crank r (mm)', style=SL, layout=LAY)
w2_l = widgets.FloatSlider(value=250, min=100, max=800, step=10, description='rod l (mm)', style=SL, layout=LAY)
w2_n = widgets.FloatSlider(value=1500, min=100, max=4000, step=100, description='speed (rpm)', style=SL, layout=LAY)
w2_th = widgets.FloatSlider(value=60, min=0, max=360, step=5, description='θ (deg)', style=SL, layout=LAY)
out2 = widgets.Output()
def plot_crank(r_mm, l_mm, n, th_deg):
    r, l, w = r_mm/1000, l_mm/1000, n*2*np.pi/60
    with out2:
        out2.clear_output(wait=True)
        if l <= r:
            print('The rod must be longer than the crank.'); return
        th = np.radians(np.linspace(0, 360, 721)); x = r*np.cos(th) + np.sqrt(l**2 - (r*np.sin(th))**2)
        vB = np.gradient(x, th)*w; aB = np.gradient(np.gradient(x, th), th)*w**2
        phi = np.arcsin(r*np.sin(th)/l); wAB = -w*r*np.cos(th)/(l*np.cos(phi))
        t0 = np.radians(th_deg); A = np.array([r*np.cos(t0), r*np.sin(t0)]); xb = r*np.cos(t0) + np.sqrt(l**2 - (r*np.sin(t0))**2)
        i = int(round(th_deg*2)) % 720
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.2), gridspec_kw={'width_ratios': [1, 1.3]})
        a1.add_patch(plt.Circle((0, 0), r, fill=False, ls=':', ec=GRAY)); a1.plot([0, A[0]], [0, A[1]], color=NAVY, lw=4); a1.plot([A[0], xb], [A[1], 0], color=BLUE, lw=3)
        a1.add_patch(plt.Rectangle((xb - 0.15*l, -0.08*l), 0.3*l, 0.16*l, fc='#999', ec='k')); a1.set_aspect('equal'); a1.set_xlim(-1.2*r, r + l*1.2); a1.axis('off')
        a1.set_title(f'θ = {th_deg:.0f}°')
        a2.plot(np.degrees(th), vB, color=NAVY, lw=2, label='v_B (m/s)'); a2.plot(np.degrees(th), aB/100, color=RED, lw=2, label='a_B / 100 (m/s²)')
        a2.plot(np.degrees(th), wAB/10, color=GREEN, lw=1.5, ls='--', label='ω_AB / 10 (rad/s)'); a2.axvline(th_deg, color=GRAY, ls=':')
        a2.set(xlabel='θ (deg)', xlim=(0, 360)); a2.legend(fontsize=8, loc='upper right'); a2.grid(alpha=0.3); plt.tight_layout(); plt.show()
        print(f'At θ = {th_deg:.0f}°: ω_AB = {wAB[i]:.2f} rad/s, v_B = {vB[i]:.3f} m/s, a_B = {aB[i]:.1f} m/s²   (largest |a_B| = {abs(aB).max():.0f} m/s² ≈ {abs(aB).max()/9.81:.0f} g)')
widgets.interactive_output(plot_crank, {'r_mm': w2_r, 'l_mm': w2_l, 'n': w2_n, 'th_deg': w2_th}); display(sliders(w2_r, w2_l, w2_n, w2_th), out2)
""")
nb.md(r"""
---
## Section 3 — Four-Bar Linkage and Its Instantaneous Centre
Illustrative Problem 8.5. The IC of the coupler BC (gold) is where lines AB and DC meet. Rotate the crank and watch I move: when AB and DC become parallel, I goes to infinity and the coupler translates for an instant.
""")
nb.code(r"""
# ── Section 3: four-bar and its IC ────────────────────────────────
w3_AB = widgets.FloatSlider(value=100, min=40, max=200, step=5, description='crank AB (mm)', style=SL, layout=LAY)
w3_BC = widgets.FloatSlider(value=250, min=100, max=500, step=10, description='coupler BC (mm)', style=SL, layout=LAY)
w3_CD = widgets.FloatSlider(value=200, min=80, max=400, step=10, description='rocker CD (mm)', style=SL, layout=LAY)
w3_th = widgets.FloatSlider(value=60, min=0, max=360, step=5, description='crank angle (deg)', style=SL, layout=LAY)
out3 = widgets.Output()
def plot_fourbar(AB, BC, CD, thd, AD=250.0, w=4.0):
    A = np.zeros(2); D = np.array([AD, 0.0]); th = np.radians(thd); B = AB*np.array([np.cos(th), np.sin(th)])
    d = np.linalg.norm(D - B)
    with out3:
        out3.clear_output(wait=True)
        if d > BC + CD or d < abs(BC - CD):
            print('The linkage cannot be assembled at this crank angle: change the lengths or the angle.'); return
        a = (BC**2 - CD**2 + d**2)/(2*d); h = np.sqrt(max(BC**2 - a**2, 0)); P = B + a*(D - B)/d
        n = np.array([-(D - B)[1], (D - B)[0]])/d; C = max([P + h*n, P - h*n], key=lambda c: c[1])
        k = lambda wv, r: wv*np.array([-r[1], r[0]])
        vB = k(w, B - A)/1000; M_ = np.column_stack([k(1, C - B), -k(1, C - D)])/1000; wBC, wCD = np.linalg.solve(M_, -vB)
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot([A[0], B[0], C[0], D[0]], [A[1], B[1], C[1], D[1]], '-o', color=NAVY, lw=3); ax.plot([A[0], D[0]], [0, 0], color=GRAY, lw=6, alpha=0.3)
        u1, u2 = B - A, C - D; det = np.linalg.det(np.column_stack([u1, -u2]))
        if abs(det) > 1e-6:
            s = np.linalg.solve(np.column_stack([u1, -u2]), D - A); I = A + s[0]*u1
            for p0 in (A, D): ax.plot([p0[0], I[0]], [p0[1], I[1]], ':', color='#B8860B')
            ax.plot(*I, 'o', color='#B8860B', ms=10, mec='k'); txt = f'I = ({I[0]:.0f}, {I[1]:.0f}) mm'
        else:
            txt = 'I at infinity (AB ∥ DC): ω_BC = 0'
        sc = 80; ax.annotate('', xy=B + sc*vB/0.4, xytext=B, arrowprops=dict(arrowstyle='-|>', color=RED))
        vC = k(wCD, C - D)/1000; ax.annotate('', xy=C + sc*vC/0.4, xytext=C, arrowprops=dict(arrowstyle='-|>', color=RED))
        for p0, nm in zip((A, B, C, D), 'ABCD'): ax.text(p0[0] + 8, p0[1] - 22, nm, fontsize=11, fontweight='bold')
        ax.set_aspect('equal'); ax.set_xlim(-250, 650); ax.set_ylim(-250, 700); ax.grid(alpha=0.2); ax.set_title(txt, fontsize=10); plt.tight_layout(); plt.show()
        print(f'ω_BC = {wBC:+.4f} rad/s,  ω_CD = {wCD:+.4f} rad/s  (+ = anticlockwise);  v_C = {np.linalg.norm(vC):.4f} m/s')
widgets.interactive_output(plot_fourbar, {'AB': w3_AB, 'BC': w3_BC, 'CD': w3_CD, 'thd': w3_th}); display(sliders(w3_AB, w3_BC, w3_CD, w3_th), out3)
""")
nb.md(r"""
---
## Section 4 — Rolling Wheel: Velocity Field and Cycloid
Pairs 8.4 and 8.7. Every point moves perpendicular to its line from the contact point C, at ω times the distance. A point on the rim traces a **cycloid**, with a cusp each time it touches the ground.
""")
nb.code(r"""
# ── Section 4: rolling wheel ──────────────────────────────────────
w4_R = widgets.FloatSlider(value=0.6, min=0.2, max=1.5, step=0.05, description='radius (m)', style=SL, layout=LAY)
w4_v = widgets.FloatSlider(value=1.2, min=0.1, max=5, step=0.1, description='v_G (m/s)', style=SL, layout=LAY)
w4_f = widgets.FloatSlider(value=1.0, min=0, max=1.4, step=0.05, description='point at r/R', style=SL, layout=LAY)
out4 = widgets.Output()
def plot_roll(R, vG, f):
    w = vG/R; t = np.linspace(0, 2*2*np.pi/w, 400); xg = vG*t
    xp = xg - f*R*np.sin(w*t); yp = R - f*R*np.cos(w*t)          # point starts at the bottom (f = 1: on the rim)
    with out4:
        out4.clear_output(wait=True)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.2), gridspec_kw={'width_ratios': [1, 1.6]})
        a1.add_patch(plt.Circle((0, R), R, fc='#DDE6F0', ec='k')); a1.axhline(0, color='k')
        for ang in np.radians(np.arange(0, 360, 30)):
            for rr in (0.5*R, R):
                P = np.array([rr*np.cos(ang), R + rr*np.sin(ang)]); v = w*np.array([P[1], -P[0]])
                a1.annotate('', xy=P + 0.25*v/w, xytext=P, arrowprops=dict(arrowstyle='-|>', color=RED, lw=1))
        a1.plot(0, 0, 'o', color='#B8860B', ms=8, mec='k'); a1.set_aspect('equal'); a1.set_xlim(-1.8*R, 1.8*R); a1.set_ylim(-0.2*R, 2.6*R); a1.axis('off'); a1.set_title('velocities (∝ distance from C)')
        a2.plot(xp, yp, color=NAVY, lw=2); a2.axhline(0, color='k'); a2.set_aspect('equal'); a2.set(xlabel='x (m)', ylabel='y (m)'); a2.set_title(f'path of a point at {f:.2f} R from the centre')
        plt.tight_layout(); plt.show()
        print(f'ω = {w:.3f} rad/s;  top speed 2v_G = {2*vG:.2f} m/s;  contact point: v = 0 but a = Rω² = {R*w**2:.3f} m/s² (up, constant v_G)')
widgets.interactive_output(plot_roll, {'R': w4_R, 'vG': w4_v, 'f': w4_f}); display(sliders(w4_R, w4_v, w4_f), out4)
""")
nb.md(r"""
---
## Section 5 — Planetary Gear
Pair 8.8. The arm carries the planet round a fixed sun gear. The contact tooth is the planet's instantaneous centre, so ω_p = ω_arm (R + r)/r, but its acceleration is r ω_p² R/(R + r), directed towards the planet centre.
""")
nb.code(r"""
# ── Section 5: planetary gear ─────────────────────────────────────
w5_R = widgets.FloatSlider(value=300, min=50, max=2000, step=10, description='sun R (mm)', style=SL, layout=LAY)
w5_r = widgets.FloatSlider(value=100, min=20, max=500, step=5, description='planet r (mm)', style=SL, layout=LAY)
w5_w = widgets.FloatSlider(value=10, min=0.1, max=30, step=0.1, description='arm ω (rad/s)', style=SL, layout=LAY)
out5 = widgets.Output()
def plot_planet(R_mm, r_mm, wa):
    R, r = R_mm/1000, r_mm/1000; wp = wa*(R + r)/r; aA = (R + r)*wa**2; aP = r*wp**2 - aA
    with out5:
        out5.clear_output(wait=True)
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.add_patch(plt.Circle((0, 0), R, fc='#CCCCCC', ec='k')); ax.add_patch(plt.Circle((R + r, 0), r, fc='#DDE6F0', ec='k'))
        ax.plot([0, R + r], [0, 0], color=NAVY, lw=3); ax.plot(R, 0, 'o', color='#B8860B', ms=8, mec='k')
        ax.annotate('', xy=(R + 2*r, 0.6*(R + 2*r)*wa/max(wa, 1e-9)*0.3), xytext=(R + 2*r, 0), arrowprops=dict(arrowstyle='-|>', color=RED))
        ax.set_aspect('equal'); ax.set_xlim(-1.1*R, R + 2.5*r); ax.set_ylim(-1.1*max(R, r), 1.1*max(R, r)); ax.axis('off'); plt.show()
        print(f'planet ω_p = {wp:.2f} rad/s;  centre v_A = {(R + r)*wa:.3f} m/s, a_A = {aA:.2f} m/s² (towards O)')
        print(f'far point speed = {2*r*wp:.3f} m/s;  contact tooth: v = 0, a = {aP:.2f} m/s² towards the planet centre')
widgets.interactive_output(plot_planet, {'R_mm': w5_R, 'r_mm': w5_r, 'wa': w5_w}); display(sliders(w5_R, w5_r, w5_w), out5)
""")
nb.md(r"""
---
## Section 6 — Practice (Your Turn checks)
| Cell | Problem |
|---|---|
| 6a | Your Turn 8.2 — belt drive to a conveyor |
| 6b | Your Turn 8.5 — slider-crank at θ = 45° by the instantaneous centre |
| 6c | Your Turn 8.7 — braking wheel: accelerations of two points |
""")
nb.code(r"""
# ── 6a ────────────────────────────────────────────────────────────
wA = 1450*2*np.pi/60; vb = 0.075*wA; wB = vb/0.3
print(f'belt {vb:.3f} m/s;  ω_B = {wB:.3f} rad/s;  conveyor {0.25*wB:.3f} m/s;  a_n(A rim) = {0.075*wA**2:.0f} m/s²;  α_B = {20*0.075/0.3:.2f} rad/s²')
""")
nb.code(r"""
# ── 6b ────────────────────────────────────────────────────────────
r, l, w, th = 0.1, 0.4, 900*2*np.pi/60, np.radians(45)
A = np.array([r*np.cos(th), r*np.sin(th)]); xB = A[0] + np.sqrt(l**2 - A[1]**2); I = np.array([xB, xB*np.tan(th)])
wAB = r*w/np.linalg.norm(I - A); print(f'x_B = {xB:.4f} m;  I = ({I[0]:.4f}, {I[1]:.4f});  ω_AB = {wAB:.2f} rad/s;  v_B = {wAB*I[1]:.3f} m/s')
""")
nb.code(r"""
# ── 6c ────────────────────────────────────────────────────────────
kx = lambda s, rr: s*np.array([-rr[1], rr[0]])
aG, w, al = np.array([-3.0, 0]), -16.0, 6.0
for name, rr in [('top', np.array([0, 0.5])), ('front', np.array([0.5, 0]))]:
    print(name, aG + kx(al, rr) - w**2*rr)
""")

todo = r'''
def _kx(w, r):
    """Helper (given): w times k × r for a plane vector r = (x, y), i.e. w·(−y, x)."""
    r = np.asarray(r, dtype=float)
    return w * np.array([-r[1], r[0]])


def rotation_point(r, omega, alpha=0.0):
    """Point at r = (x, y) from a fixed axis (Eqs. 8-1, 8-2): v = ω k×r,  a = α k×r − ω² r.
    Returns dict: v, a (numpy arrays), speed, a_t, a_n.   Hint: k × (x, y) = (−y, x)."""
    # TODO
    raise NotImplementedError


def rel_velocity(vA, omega, rBA):
    """Eq. 8-5: v_B = v_A + ω k × r_B/A. Returns v_B (numpy array)."""
    # TODO
    raise NotImplementedError


def rel_acceleration(aA, omega, alpha, rBA):
    """Eq. 8-6: a_B = a_A + α k × r_B/A − ω² r_B/A. Returns a_B (numpy array)."""
    # TODO
    raise NotImplementedError


def slider_crank(r, l, theta_deg, omega, alpha=0.0):
    """In-line slider-crank (Pairs 8.3, 8.6). Returns dict: x_B, phi_deg, omega_AB, alpha_AB, v_B, a_B.
    Raise ValueError if r·sinθ > l."""
    # TODO 1: geometry — φ from sin φ = r sinθ / l, x_B, r_A and r_B/A
    # TODO 2: velocity — v_A from rotation_point; v_B must be horizontal → solve the j equation for ω_AB
    # TODO 3: acceleration — a_A; a_B must be horizontal → solve the j equation for α_AB
    raise NotImplementedError
'''
tests = r'''    def _raises(f):                       # passes only if f raises ValueError
        try:
            f()
        except ValueError:
            return True
        return False
    tests = {
        'rotation_point (crane hook 8.2)':    lambda: np.allclose(rotation_point((20, 15), 0.2, 0.05)['a'], [-1.55, 0.40]) and abs(rotation_point((20, 15), 0.2)['speed'] - 5) < 1e-9,
        'rel_velocity (ramp 8.3)':            lambda: np.allclose(rel_velocity((0.8, 0), 0.32, (-5*np.cos(np.pi/6), 2.5)), [0, -1.385641], atol=1e-5),
        'rel_acceleration (wheel top 8.7)':   lambda: np.allclose(rel_acceleration((0.5, 0), -2, -0.5/0.6, (0, 0.6)), [1.0, -2.4]),
        'slider_crank velocity (8.3)':        lambda: abs(slider_crank(0.075, 0.25, 60, 1500*2*np.pi/60)['v_B'] + 11.7874) < 1e-3,
        'slider_crank acceleration (8.6)':    lambda: abs(slider_crank(0.075, 0.25, 60, 1500*2*np.pi/60)['a_B'] + 648.226) < 1e-2,
        'slider_crank top dead centre':       lambda: abs(slider_crank(0.2, 0.8, 0, 10)['a_B'] + 0.2*100*1.25) < 1e-9,
        'slider_crank rod too short':         lambda: _raises(lambda: slider_crank(0.3, 0.2, 90, 10)),
    }'''
ref = "\n\n".join(inspect.getsource(f) for f in (mec310dyn._kx, mec310dyn.rotation_point, mec310dyn.rel_velocity, mec310dyn.rel_acceleration, mec310dyn.slider_crank))
use = r'''
print('Illustrative 8.2 (hook):', mec310dyn.rotation_point((20, 15), 0.2, 0.05))
print('Illustrative 8.3 / 8.6 (compressor):', mec310dyn.slider_crank(0.075, 0.25, 60, 1500*2*np.pi/60))
print('Your Turn 8.6 (ramp end B):', mec310dyn.rel_acceleration((0, 0), 0.32, 0.17736, (-5*np.cos(np.pi/6), 2.5)))
'''
build_section(nb, 7, "S09", "Topic 08: Kinematics of Rigid Bodies", [
    ("rotation_point(r, omega, alpha=0)", "position from the axis, ω, α", "v, a, speed, a_t, a_n"),
    ("rel_velocity(vA, omega, rBA)", "velocity of A, ω, r_B/A", "v_B (array)"),
    ("rel_acceleration(aA, omega, alpha, rBA)", "acceleration of A, ω, α, r_B/A", "a_B (array)"),
    ("slider_crank(r, l, theta_deg, omega, alpha=0)", "crank, rod, crank angle and speed", "x_B, φ, ω_AB, α_AB, v_B, a_B"),
], todo, tests, ref, ["_kx", "rotation_point", "rel_velocity", "rel_acceleration", "slider_crank"], use,
    "Your library holds Sessions 1–8; these are added below them. Project Option 4 teams: slider_crank() gives the piston acceleration for your force analysis next session.")
nb.md(r"""
---
**Next session (Wed 3 Feb): Quiz 2 (Topic 08, first 30 minutes), then Topic 09 — Forces and Accelerations of Rigid Bodies.** Assignment 5 (Topics 08–09) is due on Mon 8 Feb at 13:30.
""")
nb.save("Topic08_RigidBodyKinematics.ipynb")
