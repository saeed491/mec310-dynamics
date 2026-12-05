"""mec310dyn — MEC 310 Dynamics course library (reference copy).

Built in class, one session at a time, during the last 30 minutes of each lecture.
Students keep their own copy in Google Drive (MyDrive/MEC310/mec310dyn.py);
this package is the instructor's reference version and the engine of the course web app.

Install in Colab:  !pip install -q git+https://github.com/saeed491/mec310-dynamics
"""
import numpy as np
import sympy as sp

__version__ = "0.2.0"          # bump the minor version after every session (0.2.0 after Session 2, ...)
SESSIONS_INCLUDED = ["S01 Topic 01 — Introduction to Dynamics",
                     "S02 Topic 02 — Rectilinear Motion & Several Particles"]

t = sp.symbols("t", real=True)

# ===== Session 1 — Topic 01: Introduction to Dynamics =====

def weight(m, g=9.81):
    """Weight W = m g (Eq. 1-3). m in kg, g in m/s² → W in N."""
    return m * g


def kinematics_from_x(x_expr, t=t):
    """Given x(t) as a SymPy expression, return (v, a) by differentiation (Eqs. 1-4, 1-5)."""
    v = sp.diff(x_expr, t)
    a = sp.diff(v, t)
    return v, a


def total_distance(x_expr, t0, t1, t=t):
    """Total distance travelled between t0 and t1.
    Find the reversal times (v = 0) inside (t0, t1), then add |Δx| over each sub-interval."""
    v = sp.diff(x_expr, t)
    roots = sorted(float(r) for r in sp.solve(sp.Eq(v, 0), t) if r.is_real and t0 < float(r) < t1)
    pts = [t0] + roots + [t1]
    x = sp.lambdify(t, x_expr, "math")
    return sum(abs(x(b) - x(a)) for a, b in zip(pts[:-1], pts[1:]))


def reversal_times(x_expr, t0, t1, t=t):
    """Times in (t0, t1) at which the particle reverses (v = 0 with a sign change)."""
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


# ===== Session 3 — Topic 03: Curvilinear Motion =====  (added in class on Mon 11 Jan)
