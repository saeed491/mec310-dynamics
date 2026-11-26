"""mec310dyn — MEC 310 Dynamics course library (reference copy).

Built in class, one session at a time, during the last 30 minutes of each lecture.
Students keep their own copy in Google Drive (MyDrive/MEC310/mec310dyn.py);
this package is the instructor's reference version and the engine of the course web app.

Install in Colab:  !pip install -q git+https://github.com/saeed491/mec310-dynamics
"""
import numpy as np
import sympy as sp

__version__ = "0.1.0"          # bump the minor version after every session (0.2.0 after Session 2, ...)
SESSIONS_INCLUDED = ["S01 Topic 01 — Introduction to Dynamics"]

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


# ===== Session 2 — Topic 02: Rectilinear motion =====  (added in class on Wed 6 Jan)
# def motion_from_a(...): ...
# def uniform_accel(...): ...
# def dependent_motion(...): ...
