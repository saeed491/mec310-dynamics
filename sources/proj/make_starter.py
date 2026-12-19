import nbformat as nbf
C = []
md = lambda s: C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: C.append(nbf.v4.new_code_cell(s.strip("\n")))
md(r"""
# MEC 310 — Course Project: Port Machinery Dynamics
### Starter notebook

1. **File → Save a copy in Drive** (one copy per team; share it with your team members).
2. Run **Setup**, then go to the section for **your option** and fill in the `TODO` parts.
3. Each section ends with a **check cell**: it compares your base case with the check values in the project brief. Do not move on to the parameter study until it shows ✅.

The brief (course app → Project) has the full tasks, timeline and rubric.
""")
md("## Setup")
code(r"""
!pip -q install git+https://github.com/saeed491/mec310-dynamics.git
import numpy as np, matplotlib.pyplot as plt, math
from scipy.integrate import solve_ivp
import mec310dyn
g = 9.81

def check(name, value, target, tol=0.02):
    # ✅ if value is within tol (2%) of the brief's check value
    try:
        ok = abs(value - target) <= tol*abs(target)
        print(("✅ " if ok else "❌ ") + f"{name}: yours = {value:.4g}, check value = {target:.4g}")
    except Exception as e:
        print(f"⏳ {name}: not ready yet ({type(e).__name__})")

def todo():
    raise NotImplementedError("fill in this TODO")
""")
# ---------------- Option 1
md(r"""
## Option 1 — Ship-to-shore crane: stopping the load from swinging
Model: the container is a pendulum of length L hanging from a trolley with acceleration $a_T(t)$. In the trolley's frame,

$$\ddot\theta = -\frac{g\sin\theta + a_T(t)\cos\theta}{L}$$

(derive this yourself from ΣF = ma with the FBD of the container: it is part (a) of your hand analysis).
""")
code(r"""
def trolley_accel(t, a, vmax=3.5, d=30.0):
    # accelerate at a, cruise at vmax, decelerate at a, stop after travelling d
    t1 = vmax/a; dc = d - vmax*t1
    if dc < 0: t1 = math.sqrt(d/a); vmax = a*t1; dc = 0
    t2 = t1 + dc/vmax; t3 = t2 + t1
    return (a if t < t1 else 0 if t < t2 else -a if t < t3 else 0), t3

def crane_move(L, a):
    # TODO: write the right-hand side f(t, y) with y = [θ, θ̇] using the equation above,
    #       integrate with solve_ivp from 0 to the stop time t3 (max_step=0.01),
    #       and return the residual sway amplitude in degrees:  sqrt(θ² + (θ̇/ω)²) with ω = sqrt(g/L)
    todo()

try: check("Residual sway, L = 20 m, a = 0.3 m/s² (deg)", crane_move(20, 0.3), 0.87, tol=0.05)
except NotImplementedError as e: print("⏳", e)
""")
# ---------------- Option 2
md(r"""
## Option 2 — Ship berthing: choosing the fender
The fender's reaction is given as a fraction of R = 2.0 MN against the deflection as a fraction of H = 1.6 m. The energy it absorbs is the **area under the curve** (Topic 05).
""")
code(r"""
s_pct = np.array([0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,72])/100
f_R   = np.array([0,.31,.55,.74,.87,.95,.99,1.00,.99,.97,.95,.95,.97,1.00,1.06,1.10])
H, R = 1.6, 2.0e6
fender_reaction = lambda x: np.interp(x/H, s_pct, f_R)*R          # N, x in m

def fender_energy(x):
    # TODO: energy absorbed when the fender is deflected by x (J): integrate fender_reaction from 0 to x
    #       (np.trapezoid on 500 points is enough)
    todo()

def berthing(v, Ce=0.5, M=60000e3, Cm=1.6):
    # TODO: berthing energy E = ½ M Cm Ce v²; find the deflection x where fender_energy(x) = E
    #       (scipy.optimize.brentq on [1e-6, 0.72*H]); return E, x, fender_reaction(x)
    todo()

try:
    E, x, Rx = berthing(0.15)
    check("Berthing energy (kJ)", E/1000, 540); check("Deflection (m)", x, 0.436); check("Reaction (MN)", Rx/1e6, 1.94)
except NotImplementedError as e: print("⏳", e)
""")
# ---------------- Option 3
md("## Option 3 — Free-fall lifeboat launch")
code(r"""
def lifeboat(theta_deg=35, h=20, mu=0.05, L_ramp=6.0):
    # TODO: (1) speed at the ramp exit by work and energy;
    #       (2) projectile from height h: flight time, horizontal distance;
    #       (3) entry speed and angle below the horizontal (deg)
    # return dict(v_exit=..., t_flight=..., x=..., v_entry=..., angle=...)
    todo()

try:
    r = lifeboat()
    check("Ramp exit speed (m/s)", r["v_exit"], 7.92); check("Flight time (s)", r["t_flight"], 1.61)
    check("Entry speed (m/s)", r["v_entry"], 21.33); check("Entry angle (deg)", r["angle"], 72.3)
except NotImplementedError as e: print("⏳", e)
""")
# ---------------- Option 4
md("## Option 4 — Harbour generator engine: piston dynamics\nStart with the geometry (position) now; velocity and acceleration after Session 9.")
code(r"""
r_c, l_c, m_p = 0.2, 0.8, 50.0

def piston_x(theta):
    # TODO: piston position from the crank centre for crank angle θ (rad); geometry of the triangle
    todo()

def piston_acc(theta, rpm):
    # TODO (after Session 9): exact acceleration. Hint for a first version: x(θ) twice differentiated
    #       numerically with a central difference, times ω² (constant ω)
    todo()

try:
    check("Piston at θ = 0 (m)", piston_x(0.0), 1.0)
    check("Acceleration at TDC, 600 rpm (m/s²)", piston_acc(0.0, 600), -987)
except NotImplementedError as e: print("⏳", e)
""")
# ---------------- Option 5
md("## Option 5 — Level-luffing crane: keeping the hook level\nCrossed four-bar: A at (0, 0), D at (20, 0) m; AB = DC = 25 m, BC = 10 m; hook at the midpoint of BC.")
code(r"""
A, D = np.array([0.0, 0.0]), np.array([20.0, 0.0])
AB, DC, BC = 25.0, 25.0, 10.0

def hook(phi_deg):
    # TODO: B = A + AB(cos φ, sin φ). C is where the circle about B (radius BC) meets the circle about D (radius DC);
    #       of the two intersections take the one that gives the CROSSED linkage (C to the left of B).
    #       Return the hook position, the midpoint of BC, as a numpy array.
    todo()

try:
    ys = [hook(p)[1] for p in np.linspace(40, 80, 81)]
    check("Lowest hook height (m)", min(ys), 20.00, tol=0.005); check("Highest hook height (m)", max(ys), 20.05, tol=0.005)
except NotImplementedError as e: print("⏳", e)
""")
md(r"""
## Parameter study and operating window (all options)
When your check cell shows ✅, sweep the two parameters given in the brief and map the result. The template below draws a contour map with the limit line; change the names to your option.
""")
code(r"""
def study(fun, p1, p2, limit, labels):
    Z = np.array([[fun(a, b) for a in p1] for b in p2])
    cs = plt.contourf(p1, p2, Z, 20, cmap="viridis"); plt.colorbar(cs, label=labels[2])
    plt.contour(p1, p2, Z, [limit], colors="r", linewidths=2)
    plt.xlabel(labels[0]); plt.ylabel(labels[1]); plt.title("Operating window: the red line is the limit"); plt.show()
    return Z

# Example (Option 1, once crane_move works):
# Z = study(lambda a, L: crane_move(L, a), np.linspace(0.2, 1.0, 17), np.linspace(10, 35, 11), 1.0,
#           ("trolley acceleration a (m/s²)", "rope length L (m)", "residual sway (deg)"))
""")
md(r"""
## Software check
Model the base case in your simulation package and fill in the table (it goes in the report).

| Quantity | Hand analysis | Python | Software | Difference (%) |
|---|---|---|---|---|
| | | | | |
""")
nb = nbf.v4.new_notebook(); nb.cells = C
nb.metadata = {"colab": {"provenance": []}, "kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}}
nbf.write(nb, "Project_Starter.ipynb"); print("starter:", len(C), "cells")
