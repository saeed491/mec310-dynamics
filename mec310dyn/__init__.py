"""mec310dyn — MEC 310 Dynamics course library (reference copy).

Built in class, one session at a time, during the last 30 minutes of each lecture.
Students keep their own copy in Google Drive (MyDrive/MEC310/mec310dyn.py);
this package is the instructor's reference version and the engine of the course web app.

Install in Colab:  !pip install -q git+https://github.com/saeed491/mec310-dynamics
"""
import numpy as np
import sympy as sp

__version__ = "1.0.0"          # bump the minor version after every session (0.2.0 after Session 2, ...)
SESSIONS_INCLUDED = ["S01 Topic 01 — Introduction to Dynamics",
                     "S02 Topic 02 — Rectilinear Motion & Several Particles",
                     "S03 Topic 03 — Curvilinear Motion of Particles",
                     "S04 Topic 04 — Newton's Second Law",
                     "S05 Topic 05 — Work and Energy",
                     "S06 Topic 06 — Impulse, Momentum and Impact",
                     "S08 Topic 07 — Systems of Particles",
                     "S09 Topic 08 — Kinematics of Rigid Bodies",
                     "S10 Topic 09 — Rigid Bodies: Forces and Accelerations",
                     "S11 Topic 10 — Rigid Bodies: Energy and Momentum"]

t = sp.symbols("t", real=True)
x = sp.symbols("x", real=True)

# ===== Session 1 — Topic 01: Introduction to Dynamics =====

def weight(m, g=9.81):
    """Weight W = m g (Eq. 1-3). m in kg, g in m/s² → W in N."""
    return m * g


def kinematics_from_x(x_expr, t=t):
    """Given x(t) as a SymPy expression, return (v, a) by differentiation (Eqs. 1-4, 1-5)."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    v = sp.diff(x_expr, t)
    a = sp.diff(v, t)
    return v, a


def total_distance(x_expr, t0, t1, t=t):
    """Total distance travelled between t0 and t1.
    Find the reversal times (v = 0) inside (t0, t1), then add |Δx| over each sub-interval."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    v = sp.diff(x_expr, t)
    roots = sorted(float(r) for r in sp.solve(sp.Eq(v, 0), t) if r.is_real and t0 < float(r) < t1)
    pts = [t0] + roots + [t1]
    x = sp.lambdify(t, x_expr, "math")
    return sum(abs(x(b) - x(a)) for a, b in zip(pts[:-1], pts[1:]))


def reversal_times(x_expr, t0, t1, t=t):
    """Times in (t0, t1) at which the particle reverses (v = 0 with a sign change)."""
    t = next((s for s in sp.sympify(x_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    v = sp.diff(x_expr, t)
    return sorted(float(r) for r in sp.solve(sp.Eq(v, 0), t) if r.is_real and t0 < float(r) < t1)


def cable_tension(m, a_up, g=9.81):
    """Tension in a cable lifting mass m with upward acceleration a_up (negative = downward). Eq. 1-1."""
    return m * (g + a_up)


# ===== Session 2 — Topic 02: Rectilinear Motion & Several Particles =====

def motion_from_a(a_expr, var, v0=0, x0=0):
    """Integrate a known acceleration (§11.1B, Eqs. 2-1 to 2-3).

    The symbol `var` says which case it is (name it t, x or v):
      a = f(t): returns (v(t), x(t))      from dv = a dt,      dx = v dt
      a = f(x): returns v²(x)             from v dv = a dx      (take the root with the right sign)
      a = f(v): returns (t(v), x(v))      from dt = dv / a,     dx = v dv / a
    v0 and x0 are the values at t = 0.
    """
    u = sp.Dummy("u", real=True)
    case = str(var)
    if case == "t":
        v = v0 + sp.integrate(a_expr.subs(var, u), (u, 0, var))
        x = x0 + sp.integrate(v.subs(var, u), (u, 0, var))
        return sp.simplify(v), sp.simplify(x)
    if case == "x":
        return sp.simplify(sp.Integer(v0) ** 2 + 2 * sp.integrate(a_expr.subs(var, u), (u, x0, var)))
    if case == "v":
        V0 = sp.Symbol("V0", positive=True)           # integrate with a symbolic v0, substitute at the end
        tt = sp.integrate(1 / a_expr.subs(var, u), (u, V0, var))
        xx = sp.integrate(u / a_expr.subs(var, u), (u, V0, var))
        tidy = lambda e: sp.expand(sp.expand_log(sp.simplify(e), force=True)).subs(V0, v0)
        return tidy(tt), x0 + tidy(xx)
    raise ValueError("name the variable symbol t, x or v")


def uniform_accel(x0, v0, a, t=None, x=None):
    """Uniformly accelerated motion (Eqs. 2-5 to 2-7).

    Give t  → returns (x, v) at that time.
    Give x  → returns a list of (t, v) for every time t ≥ 0 at which the particle is at x.
    """
    if t is not None:
        return x0 + v0 * t + 0.5 * a * t ** 2, v0 + a * t
    if x is None:
        raise ValueError("give t or x")
    if a == 0:
        if v0 == 0:
            return []
        ts = [(x - x0) / v0]
    else:
        disc = v0 ** 2 + 2 * a * (x - x0)
        if disc < 0:
            return []
        r = np.sqrt(disc)
        ts = sorted({(-v0 + r) / a, (-v0 - r) / a})
    return [(float(tt), float(v0 + a * tt)) for tt in ts if tt >= -1e-12]


def dependent_motion(constraints, known):
    """Dependent motion of particles linked by cables (§11.2C, Eq. 2-11).

    constraints: one dict {name: coefficient} per cable, meaning Σ c·x = constant.
                 The same coefficients hold for velocities and accelerations.
    known:       dict of the known velocities (or accelerations).
    Returns a dict with the unknown values.
    Example: x_A + 2 y_B = const and v_A = −0.8 → dependent_motion({'A': 1, 'B': 2}, {'A': -0.8}) gives {'B': 0.4}.
    """
    if isinstance(constraints, dict):
        constraints = [constraints]
    names = sorted({n for c in constraints for n in c})
    unknown = [n for n in names if n not in known]
    syms = {n: sp.Symbol(n) for n in unknown}
    eqs = [sum(c * (known[n] if n in known else syms[n]) for n, c in con.items()) for con in constraints]
    sol = sp.solve(eqs, list(syms.values()), dict=True)
    if not sol:
        raise ValueError("no solution: check the constraints and known values")
    return {n: float(sol[0][syms[n]]) for n in unknown if syms[n] in sol[0]}


# ===== Session 3 — Topic 03: Curvilinear Motion =====

def projectile(v0, angle_deg, h0=0.0, g=9.81, y_land=0.0):
    """Projectile launched at speed v0 and angle (degrees above horizontal) from height h0 (Eqs. 3-6 to 3-9).

    Returns a dict: t_apex, h_max, t_flight and range (to the level y_land), and the impact speed and angle.
    Air resistance is neglected.
    """
    th = np.radians(angle_deg)
    vx, vy = v0 * np.cos(th), v0 * np.sin(th)
    t_apex = max(vy / g, 0.0)
    h_max = h0 + vy * t_apex - 0.5 * g * t_apex ** 2
    disc = vy ** 2 + 2 * g * (h0 - y_land)
    if disc < 0:
        raise ValueError("the projectile never reaches y_land")
    t_f = (vy + np.sqrt(disc)) / g
    vyf = vy - g * t_f
    return {"t_apex": float(t_apex), "h_max": float(h_max), "t_flight": float(t_f), "range": float(vx * t_f),
            "v_impact": float(np.hypot(vx, vyf)), "angle_impact_deg": float(np.degrees(np.arctan2(vyf, vx)))}


def nt_components(v, dvdt, rho):
    """Tangential and normal acceleration (Eq. 3-12): a_t = dv/dt, a_n = v²/ρ.
    Returns a dict with a_t, a_n, the magnitude a and the angle between a and the tangent (degrees)."""
    a_n = v ** 2 / rho
    return {"a_t": dvdt, "a_n": a_n, "a": float(np.hypot(dvdt, a_n)), "angle_deg": float(np.degrees(np.arctan2(a_n, dvdt)))}


def polar_components(r_expr, th_expr, at=None, t=t):
    """Radial and transverse components (Eqs. 3-14, 3-15) from r(t) and θ(t) given as SymPy expressions.

    v_r = ṙ,  v_θ = r θ̇,  a_r = r̈ − r θ̇²,  a_θ = r θ̈ + 2 ṙ θ̇.
    Returns a dict of expressions, or of numbers (plus |v| and |a|) if a time `at` is given.
    """
    t = next((s for s in (sp.sympify(r_expr).free_symbols | sp.sympify(th_expr).free_symbols) if s.name == t.name), t)  # accept sp.symbols("t") too
    rd, rdd = sp.diff(r_expr, t), sp.diff(r_expr, t, 2)
    thd, thdd = sp.diff(th_expr, t), sp.diff(th_expr, t, 2)
    res = {"v_r": rd, "v_theta": r_expr * thd, "a_r": rdd - r_expr * thd ** 2, "a_theta": r_expr * thdd + 2 * rd * thd}
    if at is None:
        return {k: sp.simplify(e) for k, e in res.items()}
    num = {k: float(e.subs(t, at)) for k, e in res.items()}
    num["v"] = float(np.hypot(num["v_r"], num["v_theta"]))
    num["a"] = float(np.hypot(num["a_r"], num["a_theta"]))
    return num


# ===== Session 4 — Topic 04: Newton's Second Law =====  (added in class on Wed 13 Jan)

def incline_block(m, theta_deg, mu_s, mu_k, P=0.0, P_angle_deg=0.0, g=9.81):
    """Block starting from rest on an incline, with a push P directed up the slope at P_angle_deg above it.
    x is up the slope. Checks static friction first (F ≤ μs N), then uses kinetic friction (F = μk N).
    Returns dict: N, F_needed (friction needed for equilibrium), friction, slides, a (m/s², + up the slope)."""
    th, al = np.radians(theta_deg), np.radians(P_angle_deg)
    N = m * g * np.cos(th) - P * np.sin(al)                 # ΣF_y = 0
    if N < 0:
        raise ValueError("the push lifts the block off the incline (N < 0)")
    Fx = P * np.cos(al) - m * g * np.sin(th)                # all forces along x except friction
    if abs(Fx) <= mu_s * N:                                 # friction can hold it
        return {"N": float(N), "F_needed": float(-Fx), "friction": float(-Fx), "slides": False, "a": 0.0}
    friction = -np.sign(Fx) * mu_k * N                      # kinetic friction opposes the sliding
    return {"N": float(N), "F_needed": float(-Fx), "friction": float(friction), "slides": True, "a": float((Fx + friction) / m)}


def banked_curve(R, theta_deg, mu_s=0.0, g=9.81):
    """Speeds on a curve of radius R banked at theta_deg. Returns dict: v_design (no friction needed),
    v_min (about to slide down; 0 if it never does), v_max (about to slide out; inf if it never does)."""
    th = np.radians(theta_deg); s, c = np.sin(th), np.cos(th)
    v_design = np.sqrt(g * R * np.tan(th))
    num_min, den_min = s - mu_s * c, c + mu_s * s
    den_max = c - mu_s * s
    v_min = np.sqrt(g * R * num_min / den_min) if num_min > 0 else 0.0
    v_max = np.sqrt(g * R * (s + mu_s * c) / den_max) if den_max > 0 else np.inf
    return {"v_design": float(v_design), "v_min": float(v_min), "v_max": float(v_max)}


def simulate_force(m, F, x0=0.0, v0=0.0, t_end=10.0, n=401):
    """Integrate m dv/dt = F(t, x, v), dx/dt = v numerically (scipy solve_ivp, RK45).
    F is a Python function of (t, x, v). Returns numpy arrays (t, x, v)."""
    from scipy.integrate import solve_ivp
    ts = np.linspace(0.0, t_end, n)
    sol = solve_ivp(lambda tt, y: [y[1], F(tt, y[0], y[1]) / m], (0.0, t_end), [x0, v0], t_eval=ts, rtol=1e-9, atol=1e-12)
    return sol.t, sol.y[0], sol.y[1]


# ===== Session 5 — Topic 05: Work and Energy =====  (added in class on Mon 18 Jan)

def work_of_force(F_expr, x1, x2, x=sp.symbols("x", real=True)):
    """Work of a force F(x) acting along the line of motion as the particle moves from x1 to x2:
    U = ∫ F dx (Eq. 5-2). F_expr may be a number or a SymPy expression in x. Returns a float."""
    x = next((s for s in sp.sympify(F_expr).free_symbols if s.name == x.name), x)  # accept sp.symbols("x") too
    return float(sp.integrate(sp.sympify(F_expr), (x, x1, x2)))


def speed_after(m, v1, U):
    """Principle of work and energy, T1 + U(1→2) = T2 (Eq. 5-7). U is one work or a list of works (J).
    Returns the speed v2 (m/s). Raises ValueError if the particle stops before position 2."""
    total = float(np.sum(U))
    T2 = 0.5 * m * v1**2 + total
    if T2 < -1e-12:
        raise ValueError("the particle stops before it reaches position 2 (T2 < 0)")
    return float(np.sqrt(max(T2, 0.0) * 2 / m))


def spring_stop(m, v0, k, F_resist=0.0):
    """Body of mass m hits a spring buffer (stiffness k) at v0 while a constant resistance F_resist acts.
    ½mv0² = ½kx² + F_resist·x. Returns dict: x_max, F_peak, a_peak (deceleration), E_spring, E_resist."""
    xm = (-F_resist + np.sqrt(F_resist**2 + k * m * v0**2)) / k
    return {"x_max": float(xm), "F_peak": float(k * xm), "a_peak": float((k * xm + F_resist) / m),
            "E_spring": float(0.5 * k * xm**2), "E_resist": float(F_resist * xm)}


# ===== Session 6 — Topic 06: Impulse, Momentum and Impact =====  (added in class on Wed 20 Jan)

def impulse_of_force(F_expr, t1, t2, t=sp.symbols("t", real=True)):
    """Impulse of a force F(t) from t1 to t2: Imp = ∫ F dt (Eq. 6-1), in N·s.
    F_expr may be a number or a SymPy expression in t. Returns a float."""
    t = next((s for s in sp.sympify(F_expr).free_symbols if s.name == t.name), t)  # accept sp.symbols("t") too
    return float(sp.integrate(sp.sympify(F_expr), (t, t1, t2)))


def direct_impact(mA, vA, mB, vB, e):
    """Direct central impact of A and B along one line (velocities signed, same positive direction).
    Momentum: mA vA + mB vB = mA vA' + mB vB';  restitution: vB' − vA' = e (vA − vB)  (Eqs. 6-5, 6-6).
    Returns dict: vA2, vB2, T_loss (J), impulse_on_B (N·s)."""
    vA2 = (mA * vA + mB * vB - mB * e * (vA - vB)) / (mA + mB)
    vB2 = vA2 + e * (vA - vB)
    T1 = 0.5 * mA * vA**2 + 0.5 * mB * vB**2
    T2 = 0.5 * mA * vA2**2 + 0.5 * mB * vB2**2
    return {"vA2": float(vA2), "vB2": float(vB2), "T_loss": float(T1 - T2), "impulse_on_B": float(mB * (vB2 - vB))}


def oblique_impact(mA, vA, angA_deg, mB, vB, angB_deg, e):
    """Oblique central impact of two smooth spheres. Each speed is given with its angle (deg) measured from
    the line of impact n (the line of centres, pointing from A to B). Tangential components do not change;
    normal components follow direct_impact. Returns dict: vA2, angA2_deg, vB2, angB2_deg, T_loss."""
    aA, aB = np.radians(angA_deg), np.radians(angB_deg)
    An, At = vA * np.cos(aA), vA * np.sin(aA)
    Bn, Bt = vB * np.cos(aB), vB * np.sin(aB)
    r = direct_impact(mA, An, mB, Bn, e)
    return {"vA2": float(np.hypot(r["vA2"], At)), "angA2_deg": float(np.degrees(np.arctan2(At, r["vA2"]))),
            "vB2": float(np.hypot(r["vB2"], Bt)), "angB2_deg": float(np.degrees(np.arctan2(Bt, r["vB2"]))), "T_loss": r["T_loss"]}


# ===== Session 8 — Topic 07: Systems of Particles =====  (added in class on Wed 27 Jan)

def mass_centre(masses, positions):
    """Mass centre of a system of particles (Eq. 7-3): r̄ = Σ m_i r_i / Σ m_i.
    positions: list of (x, y) or (x, y, z) tuples, one per mass. Returns a numpy array."""
    m = np.asarray(masses, dtype=float); r = np.asarray(positions, dtype=float)
    return (m[:, None] * r).sum(axis=0) / m.sum()


def system_momentum(masses, velocities, positions=None):
    """Linear momentum L = Σ m v = m v̄ (Eqs. 7-4, 7-5) and, if positions are given, the angular momentum about the
    origin H_O = Σ r × m v (z-component in 2D). Returns dict: L (array), v_G (array), m_total, and H_O when positions are given."""
    m = np.asarray(masses, dtype=float); v = np.asarray(velocities, dtype=float)
    Lv = (m[:, None] * v).sum(axis=0); out = {"L": Lv, "v_G": Lv / m.sum(), "m_total": float(m.sum())}
    if positions is not None:
        r = np.asarray(positions, dtype=float)
        if r.shape[1] == 2:
            out["H_O"] = float(np.sum(m * (r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0])))
        else:
            out["H_O"] = np.cross(r, m[:, None] * v).sum(axis=0)
    return out


def stream_force(m_dot, v_in, v_out):
    """Steady stream (Eq. 7-9): the force the device exerts ON the fluid is ΣF = ṁ (v_out − v_in).
    v_in, v_out: velocity vectors (tuples) of the stream entering and leaving. Returns dict:
    F_on_fluid, F_on_device (= −F_on_fluid), magnitude."""
    F = m_dot * (np.asarray(v_out, dtype=float) - np.asarray(v_in, dtype=float))
    return {"F_on_fluid": F, "F_on_device": -F, "magnitude": float(np.linalg.norm(F))}


def rocket_velocity(u, m0, m_dot, t, g=9.81, v0=0.0):
    """Vertical flight of a body ejecting mass at rate m_dot with relative speed u (Eq. 7-11):
    v = v0 + u ln(m0 / (m0 − m_dot t)) − g t. Returns dict: v, m, thrust (= m_dot u), a (at time t)."""
    m = m0 - m_dot * t
    if m <= 0:
        raise ValueError("all the mass has been ejected before time t")
    return {"v": float(v0 + u * np.log(m0 / m) - g * t), "m": float(m), "thrust": float(m_dot * u),
            "a": float(m_dot * u / m - g)}


# ===== Session 9 — Topic 08: Kinematics of Rigid Bodies =====

def _kx(w, r):
    """k̂ × r for a plane vector r, times the scalar w (anticlockwise positive)."""
    r = np.asarray(r, dtype=float)
    return w * np.array([-r[1], r[0]])


def rotation_point(r, omega, alpha=0.0):
    """Point at position r (x, y) from a fixed axis, on a body with angular velocity omega and angular acceleration alpha
    (rad/s, rad/s²; anticlockwise positive). Eqs. 8-1, 8-2:  v = ω k̂×r,  a = α k̂×r − ω² r.
    Returns dict: v, a (arrays), speed, a_t, a_n (magnitudes r|α| and rω²)."""
    r = np.asarray(r, dtype=float); R = float(np.linalg.norm(r))
    v = _kx(omega, r); a = _kx(alpha, r) - omega**2 * r
    return {"v": v, "a": a, "speed": float(np.linalg.norm(v)), "a_t": R * abs(alpha), "a_n": R * omega**2}


def rel_velocity(vA, omega, rBA):
    """General plane motion (Eq. 8-5): v_B = v_A + ω k̂ × r_B/A. vA, rBA: (x, y). Returns v_B (array)."""
    return np.asarray(vA, dtype=float) + _kx(omega, rBA)


def rel_acceleration(aA, omega, alpha, rBA):
    """General plane motion (Eq. 8-6): a_B = a_A + α k̂ × r_B/A − ω² r_B/A. Returns a_B (array)."""
    rBA = np.asarray(rBA, dtype=float)
    return np.asarray(aA, dtype=float) + _kx(alpha, rBA) - omega**2 * rBA


def slider_crank(r, l, theta_deg, omega, alpha=0.0):
    """In-line slider-crank: crank OA (length r) at angle θ from the line of stroke, rod AB (length l), piston B on the x-axis.
    Crank angular velocity omega and acceleration alpha (anticlockwise positive). Returns dict:
    x_B (piston position from O), phi_deg (rod angle, + below the axis when θ < 180°), omega_AB, alpha_AB, v_B, a_B."""
    th = np.radians(theta_deg)
    s = r * np.sin(th) / l
    if abs(s) > 1:
        raise ValueError("the rod is too short for this crank")
    phi = np.arcsin(s)                                   # rod angle below the axis
    xB = r * np.cos(th) + l * np.cos(phi)
    rA = np.array([r * np.cos(th), r * np.sin(th)]); rBA = np.array([xB, 0.0]) - rA
    vA = _kx(omega, rA); aA = _kx(alpha, rA) - omega**2 * rA
    # v_B = v_A + w_AB k×r_BA must be horizontal:  vA_y + w_AB * rBA_x = 0
    wAB = -vA[1] / rBA[0]; vB = vA + _kx(wAB, rBA)
    # a_B horizontal:  aA_y + aAB * rBA_x - wAB² * rBA_y = 0
    aAB = -(aA[1] - wAB**2 * rBA[1]) / rBA[0]; aB = aA + _kx(aAB, rBA) - wAB**2 * rBA
    return {"x_B": float(xB), "phi_deg": float(np.degrees(phi)), "omega_AB": float(wAB), "alpha_AB": float(aAB),
            "v_B": float(vB[0]), "a_B": float(aB[0])}


# ===== Session 10 — Topic 09: Plane Motion of Rigid Bodies — Forces and Accelerations =====

def inertia(shape, m, **dims):
    """Centroidal mass moment of inertia Ī (kg·m²) about the axis normal to the plane of motion (Eq. 9-1).
    shape: 'rod' (L), 'disk' (r, solid cylinder too), 'ring' (r, thin-walled pipe too),
           'plate' (a, b — rectangle, axis normal to the plate), 'sphere' (r)."""
    s = shape.lower()
    if s == "rod":
        return m * dims["L"]**2 / 12
    if s in ("disk", "cylinder"):
        return 0.5 * m * dims["r"]**2
    if s in ("ring", "pipe", "hoop"):
        return m * dims["r"]**2
    if s == "plate":
        return m * (dims["a"]**2 + dims["b"]**2) / 12
    if s == "sphere":
        return 0.4 * m * dims["r"]**2
    raise ValueError(f"unknown shape '{shape}'")


def parallel_axis(I_G, m, d):
    """Parallel-axis theorem (Eq. 9-2): I = Ī + m d²."""
    return I_G + m * d**2


def pin_reaction(m, I_G, rbar, theta_deg, omega=0.0, g=9.81):
    """Body pivoted at a fixed pin O, turning in a vertical plane under its weight alone (Eq. 9-7).
    G is at distance rbar from O, with line OG at theta_deg above the horizontal (+x to the right).
    Returns dict: I_O, alpha (rad/s², anticlockwise +), a_G (array), R (pin force on the body, array)."""
    th = np.radians(theta_deg); e = np.array([np.cos(th), np.sin(th)])
    I_O = I_G + m * rbar**2
    alpha = -m * g * rbar * np.cos(th) / I_O
    aG = alpha * rbar * np.array([-e[1], e[0]]) - omega**2 * rbar * e
    R = m * aG - np.array([0.0, -m * g])
    return {"I_O": I_O, "alpha": float(alpha), "a_G": aG, "R": R}


def rolling_incline(m, r, I_G, theta_deg, mu_s, mu_k=None, g=9.81):
    """Round body released on an incline (Eqs. 9-8, 9-9). Assumes rolling without slipping, then checks friction.
    Returns dict: rolls (bool), a_G (down the slope), alpha, F (friction, up the slope), N, mu_needed."""
    th = np.radians(theta_deg); N = m * g * np.cos(th)
    a = m * g * np.sin(th) / (m + I_G / r**2)
    F = m * g * np.sin(th) - m * a
    mu_needed = F / N if N > 0 else np.inf
    if mu_needed <= mu_s:
        return {"rolls": True, "a_G": float(a), "alpha": float(a / r), "F": float(F), "N": float(N), "mu_needed": float(mu_needed)}
    mk = mu_s if mu_k is None else mu_k
    F = mk * N
    return {"rolls": False, "a_G": float(g * np.sin(th) - F / m), "alpha": float(F * r / I_G), "F": float(F), "N": float(N), "mu_needed": float(mu_needed)}


# ===== Session 11 — Topic 10: Plane Motion of Rigid Bodies — Energy and Momentum =====

def rigid_KE(m, I_G, v_G, omega):
    """Kinetic energy of a rigid body in plane motion (Eq. 10-1): T = ½ m v̄² + ½ Ī ω².
    v_G may be a speed or a vector (x, y). Returns dict: T, T_trans, T_rot."""
    v2 = float(np.dot(v_G, v_G)) if np.ndim(v_G) else float(v_G)**2
    Tt, Tr = 0.5 * m * v2, 0.5 * I_G * omega**2
    return {"T": Tt + Tr, "T_trans": Tt, "T_rot": Tr}


def spin_change(I1, omega1, I2):
    """Conservation of angular momentum about a fixed axis (Eq. 10-8): I1 ω1 = I2 ω2.
    Returns dict: omega2, H, T1, T2, dT (= T2 − T1; positive means work was done on the system)."""
    if I2 <= 0:
        raise ValueError("I2 must be positive")
    w2 = I1 * omega1 / I2
    T1, T2 = 0.5 * I1 * omega1**2, 0.5 * I2 * w2**2
    return {"omega2": w2, "H": I1 * omega1, "T1": T1, "T2": T2, "dT": T2 - T1}


def pinned_impact(I_O, m, d, omega1, v1, e):
    """Eccentric impact (Eq. 10-9): a body pinned at O (I_O, angular velocity omega1) and a particle m (velocity v1)
    collide at a point at distance d from O. Velocities are measured along the line of impact, which is perpendicular to the
    line from O to the contact point, positive in the sense in which ω·d is positive.
    Angular momentum about O:  I_O ω1 + m v1 d = I_O ω2 + m v2 d.   Restitution:  v2 − d ω2 = −e (v1 − d ω1).
    Returns dict: omega2, v2, T_loss."""
    A = np.array([[I_O, m * d], [-d, 1.0]])
    b = np.array([I_O * omega1 + m * v1 * d, -e * (v1 - d * omega1)])
    w2, v2 = np.linalg.solve(A, b)
    T_loss = 0.5 * I_O * omega1**2 + 0.5 * m * v1**2 - 0.5 * I_O * w2**2 - 0.5 * m * v2**2
    return {"omega2": float(w2), "v2": float(v2), "T_loss": float(T_loss)}


def kerb_climb(m, r, I_G, h, v1, g=9.81):
    """Round body rolling without slipping at v1 hits a kerb of height h < r (no rebound, no slip at the corner P).
    Angular momentum about P is conserved:  m v1 (r − h) + Ī v1/r = (Ī + m r²) ω2.
    Then it climbs if ½ I_P ω2² ≥ m g h.  Returns dict: omega2, climbs, v_min (smallest v1 that climbs), T_loss."""
    if not 0 <= h < r:
        raise ValueError("kerb height must satisfy 0 ≤ h < r")
    IP = I_G + m * r**2
    k = (m * (r - h) + I_G / r) / IP            # ω2 = k v1
    w2 = k * v1
    v_min = np.sqrt(2 * m * g * h / IP) / k
    T_loss = 0.5 * m * v1**2 + 0.5 * I_G * (v1 / r)**2 - 0.5 * IP * w2**2
    return {"omega2": float(w2), "climbs": bool(0.5 * IP * w2**2 >= m * g * h), "v_min": float(v_min), "T_loss": float(T_loss)}
