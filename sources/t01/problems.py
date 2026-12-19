import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import sympy as sp
import mec310dyn as m

g = 9.81
B = Book("01")
d = lambda x, n=2: f"{float(x):.{n}f}"
t, x = sp.symbols("t x", real=True)

def motion(xe, t0, t1):
    v = sp.diff(xe, t); a = sp.diff(v, t)
    rev = sorted(float(r) for r in sp.solve(sp.Eq(v, 0), t) if r.is_real and t0 < float(r) < t1)
    pts = [t0] + rev + [t1]; xs = [float(xe.subs(t, p)) for p in pts]
    return v, a, rev, pts, xs, sum(abs(b - a_) for a_, b in zip(xs[:-1], xs[1:]))

# ===================== Set 1: units, weight, Newton's second law =====================
A = dict(title="Container Lifted by a Quay Crane",
    text=["A loaded 20 ft shipping container has a mass of 24 000 kg. Determine:", "(a) its weight in kN and in lb;", "(b) the cable tension when the crane lifts it with an upward acceleration of 0.50 m/s²."],
    fig=("fig1_3.png", 3.9, 2.17, "Figure 1–3", "Free-body diagram = kinetic diagram for the container"),
    steps=[("Step 1 — (a) Weight (Eq. 1–3):", [E["e11a"], E["e11b"]]),
           ("Step 2 — Model: particle; draw the free-body and kinetic diagrams (Figure 1–3). Take up as positive.", []),
           ("Step 3 — (b) Newton's second law (Eq. 1–1):", [E["e11c"], r"T = m\,(g + a) = (24\,000)(9.81 + 0.50)", r"T = 247\,440\ \mathrm{N} = 247\ \mathrm{kN}"]),
           ("Step 4 — Reflect:", [E["e11e"]]),
           ("note", "T > W, as it must be for an upward acceleration ✓. The cable carries 5% more than the static weight while the load accelerates. This is why crane ratings include a dynamic factor.")],
    answer="(a) W = 235 kN = 52 900 lb; (b) T = 247 kN (1.05 W)", check="mec310dyn.weight(24000) · mec310dyn.cable_tension(24000, 0.5)")
Wc = 1500*g; T2 = m.cable_tension(2000, 1.2); T0 = m.cable_tension(2000, 0)
Bp = dict(title="Car Weight and a Load Being Lowered",
    text=["(a) A car has a mass of 1500 kg. Find its weight in kN and in lb.", "(b) A crane lowers a 2000 kg load at constant speed. Find the cable tension.",
          "(c) Near the ground the load slows down at 1.2 m/s² while still moving down. Find the cable tension. (Hint: which way does a point?)"],
    steps=[("Step 1 — (a) Eq. (1–3) and 1 lb = 4.448 N:", [rf"W = 1500(9.81) = {d(Wc,0)}\ \mathrm N = {d(Wc/1000,1)}\ \mathrm{{kN}} \qquad W = \frac{{{d(Wc,0)}}}{{4.448}} = {d(Wc/4.448,0)}\ \mathrm{{lb}}"]),
           ("Step 2 — (b) Constant speed, a = 0:", [rf"T = mg = {d(T0/1000,2)}\ \mathrm{{kN}}"]),
           ("Step 3 — (c) Moving down but slowing: a points up. + up:", [rf"T - mg = m(+1.2) \;\Rightarrow\; T = 2000(9.81 + 1.2) = {d(T2/1000,2)}\ \mathrm{{kN}}"]),
           ("note", "The direction of a, not of v, decides whether T is above or below the weight.")],
    answer=f"(a) {d(Wc/1000,1)} kN = {d(Wc/4.448,0)} lb; (b) {d(T0/1000,2)} kN; (c) {d(T2/1000,2)} kN", check="mec310dyn.weight(1500) · mec310dyn.cable_tension(2000, 1.2)", lines=8)
B.pair("1.1", 1, A, Bp)
B.uses("1.1", ["1–3", "1–1", "conv"])

kn = 0.514444; vt = 25*kn; vtr = 60*5280/3600
A = dict(title="Units on the Quayside",
    text=["(a) A tug sails at 25 knots and a truck drives at 60 mi/h. Express the tug's speed in m/s and km/h, and the truck's speed in ft/s and m/s.",
          "(b) A mooring damper produces a force F = cv. Give the units of c in SI and US customary units.", "(c) Show that v² = v₀² + 2a(x − x₀) is dimensionally homogeneous."],
    steps=[("Step 1 — (a) 1 knot = 1 nautical mile per hour = 1852 m/h:", [rf"25\ \mathrm{{knots}} = \frac{{25(1852)}}{{3600}} = {d(vt)}\ \mathrm{{m/s}} = {d(vt*3.6,1)}\ \mathrm{{km/h}}"]),
           ("Step 2 — 1 mi = 5280 ft:", [rf"60\ \mathrm{{mi/h}} = \frac{{60(5280)}}{{3600}} = {d(vtr,1)}\ \mathrm{{ft/s}} = {d(vtr*0.3048,2)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (b) c = F/v:", [r"[c] = \frac{\mathrm N}{\mathrm{m/s}} = \mathrm{N\cdot s/m} = \mathrm{kg/s} \qquad \frac{\mathrm{lb}}{\mathrm{ft/s}} = \mathrm{lb\cdot s/ft} = \mathrm{slug/s}"]),
           ("Step 4 — (c) Each term:", [r"[v^2] = \mathrm{m^2/s^2} \qquad [2a(x - x_0)] = \frac{\mathrm m}{\mathrm{s^2}}\,\mathrm m = \mathrm{m^2/s^2}\ \checkmark"])],
    answer=f"(a) {d(vt)} m/s = {d(vt*3.6,1)} km/h; {d(vtr,1)} ft/s = {d(vtr*0.3048,2)} m/s; (b) N·s/m = kg/s, lb·s/ft = slug/s; (c) every term is m²/s² ✓",
    check="app: T01 → Solve (unit converter)")
v120 = 120/3.6
Bp = dict(title="Conversions and Dimensional Checks",
    text=["(a) Convert a highway speed of 120 km/h to m/s and to ft/s.", "(b) A linear spring obeys F = kx. Give the units of k in SI and US customary units.",
          "(c) Is x = v₀t + at³ dimensionally homogeneous?", "(d) Check that the pendulum period T = 2π√(L/g) has units of time."],
    steps=[("Step 1 — (a):", [rf"\frac{{120}}{{3.6}} = {d(v120)}\ \mathrm{{m/s}} = \frac{{{d(v120)}}}{{0.3048}} = {d(v120/0.3048,1)}\ \mathrm{{ft/s}}"]),
           ("Step 2 — (b) k = F/x:", [r"\mathrm{N/m} \qquad \mathrm{lb/ft}"]),
           ("Step 3 — (c) The second term:", [r"[a t^3] = \frac{\mathrm m}{\mathrm{s^2}}\,\mathrm{s^3} = \mathrm{m\cdot s} \ne \mathrm m \;\Rightarrow\; \text{not homogeneous (so it is wrong)}"]),
           ("Step 4 — (d):", [r"\sqrt{\frac{\mathrm m}{\mathrm{m/s^2}}} = \sqrt{\mathrm{s^2}} = \mathrm s\ \checkmark"])],
    answer=f"(a) {d(v120)} m/s = {d(v120/0.3048,1)} ft/s; (b) N/m, lb/ft; (c) no — the at³ term has units m·s; (d) s ✓", check="app: T01 → Solve (unit converter)", lines=8)
B.pair("1.2", 1, A, Bp)
B.uses("1.2", ["conv", "knot", "dim"])

R = 6370.0
gI = g*(R/(R + 400))**2; WI = 80*gI
A = dict(title="Gravity at the Space Station",
    text=["The International Space Station orbits about 400 km above the Earth's surface. Take R = 6370 km and g = 9.81 m/s² at the surface.",
          "(a) Find g at the station's altitude, as a percentage of the surface value.", "(b) Find the weight of an 80 kg astronaut there.", "(c) Why do astronauts float, if their weight is still large?"],
    steps=[("Step 1 — (a) Eq. (1–2) with r = R + h (Section 2 derivation):", [rf"g_h = 9.81\left(\frac{{6370}}{{6770}}\right)^2 = {d(gI,3)}\ \mathrm{{m/s^2}} = {d(100*gI/g,1)}\%\ \text{{of }} g"]),
           ("Step 2 — (b) Weight:", [rf"W = 80({d(gI,3)}) = {d(WI,0)}\ \mathrm N \qquad (\text{{on the ground: }} 785\ \mathrm N)"]),
           ("note", "(c) Gravity still acts, but the station and the astronaut fall around the Earth together with the same acceleration g_h, so there is no contact force between them: the scale reads zero.")],
    answer=f"(a) g = {d(gI,2)} m/s² ({d(100*gI/g,1)}%); (b) W = {d(WI,0)} N; (c) both are in free fall together", check="mec310dyn.weight(80, g=8.685)")
gS = g*(R/(R + 800))**2; WS = 500*gS; hh = R*(math.sqrt(2) - 1)
Bp = dict(title="Weight of a Satellite",
    text=["A 500 kg satellite orbits 800 km above the Earth (R = 6370 km). Find:", "(a) g at that altitude and the satellite's weight;", "(b) the altitude at which g is half its surface value."],
    steps=[("Step 1 — (a):", [rf"g_h = 9.81\left(\frac{{6370}}{{7170}}\right)^2 = {d(gS,3)}\ \mathrm{{m/s^2}} \qquad W = 500({d(gS,3)}) = {d(WS,0)}\ \mathrm N"]),
           ("Step 2 — (b) Set (R/(R + h))² = ½:", [rf"\frac{{R}}{{R + h}} = \frac{{1}}{{\sqrt 2}} \;\Rightarrow\; h = R(\sqrt 2 - 1) = {d(hh,0)}\ \mathrm{{km}}"])],
    answer=f"(a) g = {d(gS,2)} m/s², W = {d(WS/1000,2)} kN; (b) h = {d(hh,0)} km", check=f"mec310dyn.weight(500, g={d(gS,3)})", lines=7)
B.pair("1.3", 1, A, Bp)
B.uses("1.3", ["1–3", "gh"])

# ===================== Set 2: motion from x(t) =====================
A = dict(title="Motion Defined by x(t)",
    text=["The position of a particle moving along a straight line is x = 2t³ − 15t² + 24t + 4, where x is in metres and t in seconds. Determine:",
          "(a) the times at which the velocity is zero;", "(b) the position and acceleration at those times;", "(c) the displacement and the total distance travelled from t = 0 to t = 5 s;", "(d) the intervals in which the particle is speeding up."],
    fig=("fig1_4.png", 3.5, 3.5, "Figure 1–4", "x–t, v–t and a–t curves; reversals at t = 1 s and 4 s"),
    steps=[("Step 1 — Differentiate (Eqs. 1–4 and 1–5):", [E["e21v"], E["e21a"]]),
           ("Step 2 — (a) Zero velocity: (t − 1)(t − 4) = 0, so t = 1 s and t = 4 s.", []),
           ("Step 3 — (b) Positions and accelerations:", [r"t = 1:\ x = 15\ \mathrm m,\ a = -18\ \mathrm{m/s^2} \qquad t = 4:\ x = -12\ \mathrm m,\ a = +18\ \mathrm{m/s^2}"]),
           ("Step 4 — (c) Displacement and total distance (x = 4, 15, −12, −1 m at t = 0, 1, 4, 5 s):", [E["e21d"], r"d = |15 - 4| + |-12 - 15| + |-1 - (-12)|", r"d = 11 + 27 + 11 = 49\ \mathrm{m}"]),
           ("Step 5 — (d) Speeding up where v and a have the same sign (a = 0 at t = 2.5 s):", [r"1 < t < 2.5\ \mathrm s\ (v < 0,\ a < 0) \qquad t > 4\ \mathrm s\ (v > 0,\ a > 0)"]),
           ("note", "The slope of x–t is zero exactly where v = 0, and the slope of v–t is zero where a = 0 ✓. The distance (49 m) is nearly ten times the displacement (5 m) because the particle reverses twice.")],
    answer="(a) t = 1 s, 4 s; (b) x = 15 m, a = −18 m/s²; x = −12 m, a = +18 m/s²; (c) Δx = −5 m, distance 49 m; (d) 1–2.5 s and t > 4 s",
    check="mec310dyn.kinematics_from_x(2*t**3 - 15*t**2 + 24*t + 4) · mec310dyn.total_distance(2*t**3 - 15*t**2 + 24*t + 4, 0, 5)")
xb = t**3 - 9*t**2 + 24*t; vb, ab, rb, pb, xsb, distb = motion(xb, 0, 6)
Bp = dict(title="Reversal Points and Total Distance",
    text=["A particle moves along a straight line with x = t³ − 9t² + 24t (m, s). Find:", "(a) the times at which v = 0, and the acceleration at those times;",
          "(b) the displacement and the total distance travelled from t = 0 to t = 6 s;", "(c) a sketch of the x–t, v–t and a–t curves with the reversal points marked."],
    steps=[("Step 1 — Differentiate:", [r"v = 3t^2 - 18t + 24 = 3(t - 2)(t - 4) \qquad a = 6t - 18"]),
           ("Step 2 — (a):", [r"t = 2\ \mathrm s:\ a = -6\ \mathrm{m/s^2} \qquad t = 4\ \mathrm s:\ a = +6\ \mathrm{m/s^2}"]),
           ("Step 3 — (b) Positions at t = 0, 2, 4, 6 s:", [rf"x = {', '.join(d(v_,0) for v_ in xsb)}\ \mathrm m", rf"\Delta x = {d(xsb[-1]-xsb[0],0)}\ \mathrm m \qquad d = 20 + 4 + 20 = {d(distb,0)}\ \mathrm m"]),
           ("note", "(c) x–t rises to a maximum (20 m) at 2 s, falls to a minimum (16 m) at 4 s, then rises; v–t is a parabola crossing zero at 2 s and 4 s; a–t is a straight line through zero at 3 s.")],
    answer=f"(a) t = 2 s (a = −6 m/s²), t = 4 s (a = +6 m/s²); (b) Δx = {d(xsb[-1],0)} m, distance {d(distb,0)} m",
    check="mec310dyn.kinematics_from_x(t**3 - 9*t**2 + 24*t) · mec310dyn.total_distance(t**3 - 9*t**2 + 24*t, 0, 6)", lines=10)
B.pair("1.4", 2, A, Bp)
B.uses("1.4", ["1–4", "1–5", "dist"])

xo = 3*sp.sin(sp.pi*t/2); vo, ao, ro, po, xso, disto = motion(xo, 0, 4)
A = dict(title="Oscillating Particle",
    text=["A particle on a vibrating test rig moves with x = 3 sin(πt/2) (x in m, t in s). Find:", "(a) the maximum speed and where it occurs;", "(b) the maximum magnitude of the acceleration and where it occurs;", "(c) the total distance travelled in the first 4 s."],
    steps=[("Step 1 — Differentiate:", [r"v = \frac{3\pi}{2}\cos\frac{\pi t}{2} \qquad a = -\frac{3\pi^2}{4}\sin\frac{\pi t}{2} = -\frac{\pi^2}{4}\,x"]),
           ("Step 2 — (a) |v| is largest where cos = ±1, i.e. sin = 0, x = 0:", [rf"v_{{max}} = \frac{{3\pi}}{{2}} = {d(3*math.pi/2,2)}\ \mathrm{{m/s}}\ (t = 0, 2, 4\ \mathrm s)"]),
           ("Step 3 — (b) |a| is largest where sin = ±1, x = ±3 m:", [rf"|a|_{{max}} = \frac{{3\pi^2}}{{4}} = {d(3*math.pi**2/4,2)}\ \mathrm{{m/s^2}}\ (t = 1, 3\ \mathrm s)"]),
           ("Step 4 — (c) Reversals at t = 1 s and 3 s (x = 3 and −3 m):", [rf"d = 3 + 6 + 3 = {d(disto,0)}\ \mathrm m"]),
           ("note", "The speed is largest where the acceleration is zero (the middle of the stroke), and the acceleration is largest where the particle stops and reverses.")],
    answer=f"(a) {d(3*math.pi/2)} m/s at x = 0; (b) {d(3*math.pi**2/4)} m/s² at x = ±3 m; (c) {d(disto,0)} m", check="mec310dyn.total_distance(3*sp.sin(sp.pi*t/2), 0, 4)")
xc = 6*t**2 - t**3; vc, ac, rc, pc, xsc, distc = motion(xc, 0, 6)
Bp = dict(title="Reversal and Maximum Velocity",
    text=["A particle moves with x = 6t² − t³ (x in m, t in s). Find:", "(a) v(t) and a(t);", "(b) the time and position of reversal for t > 0;", "(c) the maximum velocity;", "(d) the displacement and total distance from t = 0 to t = 6 s."],
    steps=[("Step 1 — (a):", [r"v = 12t - 3t^2 \qquad a = 12 - 6t"]),
           ("Step 2 — (b) v = 0 for t > 0:", [r"t = 4\ \mathrm s \qquad x = 6(16) - 64 = 32\ \mathrm m"]),
           ("Step 3 — (c) a = 0 at t = 2 s:", [r"v_{max} = 12(2) - 3(4) = 12\ \mathrm{m/s}"]),
           ("Step 4 — (d) x(6) = 216 − 216 = 0:", [rf"\Delta x = 0 \qquad d = 32 + 32 = {d(distc,0)}\ \mathrm m"])],
    answer=f"(b) t = 4 s, x = 32 m; (c) v_max = 12 m/s at t = 2 s; (d) Δx = 0, distance {d(distc,0)} m", check="mec310dyn.reversal_times(6*t**2 - t**3, 0, 6) · mec310dyn.total_distance(6*t**2 - t**3, 0, 6)", lines=9)
B.pair("1.5", 2, A, Bp)
B.uses("1.5", ["1–4", "1–5", "dist"])

# ===================== Set 3: integrating the acceleration =====================
A = dict(title="Acceleration Given as a Function of Time",
    text=["A particle starts from x = 0 with v = 2 m/s at t = 0. Its acceleration is a = 6t m/s². Determine its velocity and position at t = 3 s."],
    steps=[("Step 1 — Velocity: dv = a dt, with the initial conditions as limits:", [r"\int_2^v dv = \int_0^t 6t\,dt \;\Rightarrow\; v = 2 + 3t^2"]),
           ("Step 2 — Position: dx = v dt:", [r"\int_0^x dx = \int_0^t (2 + 3t^2)\,dt \;\Rightarrow\; x = 2t + t^3"]),
           ("Step 3 — At t = 3 s:", [E["e31r"]]), ("Step 4 — Check by differentiating back:", [E["e31chk"]]),
           ("note", "v never changes sign, so the total distance travelled in 3 s also equals 33 m.")],
    answer="v(3) = 29 m/s; x(3) = 33 m", check="sympy: sp.integrate(6*t, (t, 0, t)) + 2")
Bp = dict(title="Speeding Up, Then Slowing Down",
    text=["A particle starts from rest at x = 0, and its acceleration is a = 4 − 2t m/s². Find:", "(a) its maximum velocity;", "(b) the time at which it next comes to rest;", "(c) its position at that instant."],
    steps=[("Step 1 — Integrate twice from rest at x = 0:", [r"v = 4t - t^2 \qquad x = 2t^2 - \frac{t^3}{3}"]),
           ("Step 2 — (a) a = 0 at t = 2 s:", [r"v_{max} = 8 - 4 = 4\ \mathrm{m/s}"]),
           ("Step 3 — (b), (c) v = 0 again:", [rf"t = 4\ \mathrm s \qquad x = 32 - \frac{{64}}{{3}} = {d(32-64/3,2)}\ \mathrm m"])],
    answer=f"(a) v_max = 4 m/s at t = 2 s; (b) t = 4 s; (c) x = {d(32-64/3,1)} m", check="sympy: sp.integrate(4*t - t**2, (t, 0, 4))", lines=8)
B.pair("1.6", 3, A, Bp)
B.uses("1.6", ["int_v", "int_x"], ["int_v", "int_x", "1–5"])

xa = -8*t + 3*t**2 - t**3/3; va, aa_, ra, pa, xsa, dista = motion(xa, 0, 6)
A = dict(title="Integrating a(t) with Two Reversals",
    text=["A particle has a = 6 − 2t m/s². At t = 0, x = 0 and v = −8 m/s. Find:", "(a) v(t) and x(t);", "(b) the times at which the particle reverses;", "(c) the displacement and the total distance travelled in the first 6 s."],
    steps=[("Step 1 — (a) Integrate with the initial conditions:", [r"v = -8 + 6t - t^2 = -(t - 2)(t - 4)", r"x = -8t + 3t^2 - \frac{t^3}{3}"]),
           ("Step 2 — (b) v = 0:", [r"t = 2\ \mathrm s \qquad t = 4\ \mathrm s"]),
           ("Step 3 — (c) Positions at t = 0, 2, 4, 6 s:", [rf"x = 0,\ {d(xsa[1],3)},\ {d(xsa[2],3)},\ {d(xsa[3],2)}\ \mathrm m", rf"\Delta x = {d(xsa[-1],1)}\ \mathrm m \qquad d = 6.667 + 1.333 + 6.667 = {d(dista,2)}\ \mathrm m"])],
    answer=f"(b) t = 2 s and 4 s; (c) Δx = −{d(-xsa[-1],1)} m, distance {d(dista,1)} m", check="mec310dyn.total_distance(-8*t + 3*t**2 - t**3/3, 0, 6)")
xd = -9*t + 6*t**2 - t**3; vd, ad, rd, pd, xsd, distd = motion(xd, 0, 4)
Bp = dict(title="Reversals from a(t)",
    text=["A particle has a = 12 − 6t m/s². At t = 0, x = 0 and v = −9 m/s. Find:", "(a) v(t) and x(t);", "(b) the times and positions at which it reverses;", "(c) the displacement and total distance from t = 0 to t = 4 s."],
    steps=[("Step 1 — (a):", [r"v = -9 + 12t - 3t^2 = -3(t - 1)(t - 3) \qquad x = -9t + 6t^2 - t^3"]),
           ("Step 2 — (b):", [r"t = 1\ \mathrm s:\ x = -4\ \mathrm m \qquad t = 3\ \mathrm s:\ x = 0"]),
           ("Step 3 — (c) x(4) = −36 + 96 − 64 = −4 m:", [rf"\Delta x = -4\ \mathrm m \qquad d = 4 + 4 + 4 = {d(distd,0)}\ \mathrm m"])],
    answer=f"(b) t = 1 s (x = −4 m), t = 3 s (x = 0); (c) Δx = −4 m, distance {d(distd,0)} m", check="mec310dyn.total_distance(-9*t + 6*t**2 - t**3, 0, 4)", lines=9)
B.pair("1.7", 3, A, Bp)
B.uses("1.7", ["int_v", "int_x", "dist"])

A = dict(title="Spring-Like Acceleration (Preview of Session 2)",
    text=["A particle has a = −9x m/s² and passes x = 0 with v = 6 m/s. Using a = v dv/dx (Eq. 1–6), find v as a function of x and the maximum distance from the origin."],
    steps=[("Step 1 — Separate v dv = a dx and integrate from (x = 0, v = 6):", [r"\int_6^v v\,dv = \int_0^x -9x\,dx \;\Rightarrow\; \tfrac12 v^2 - 18 = -\tfrac92 x^2"]),
           ("Step 2 — Result:", [r"v^2 = 36 - 9x^2"]), ("Step 3 — Maximum distance where v = 0:", [r"x_{max} = 2.00\ \mathrm m"]),
           ("note", "Time never appears: when a depends on x, use a = v dv/dx. Session 2 treats this case in full.")],
    answer="v² = 36 − 9x²; x_max = 2.00 m", check="sympy: sp.integrate(-9*x, (x, 0, x))")
Bp = dict(title="Released from Rest on a Spring",
    text=["A particle has a = −4x m/s² and is released from rest at x = 0.5 m. Using a = v dv/dx, find its speed as it passes x = 0.3 m and x = 0."],
    steps=[("Step 1 — Integrate from (x = 0.5, v = 0):", [r"\tfrac12 v^2 = -2(x^2 - 0.25) \;\Rightarrow\; v^2 = 4(0.25 - x^2)"]),
           ("Step 2 — Speeds:", [r"x = 0.3:\ v = 2\sqrt{0.16} = 0.800\ \mathrm{m/s} \qquad x = 0:\ v = 1.00\ \mathrm{m/s}"])],
    answer="0.800 m/s at x = 0.3 m; 1.00 m/s at x = 0", check="sympy: sp.integrate(-4*x, (x, 0.5, 0))", lines=7)
B.pair("1.8", 3, A, Bp)
B.uses("1.8", ["1–6"])

# ===================== cards =====================
B.card("1–1", "Newton's second law", r"\sum F = m\,a")
B.card("1–3", "weight", r"W = m g")
B.card("conv", "conversions; 1 ft = 0.3048 m", r"1\ \mathrm{lb} = 4.448\ \mathrm N")
B.card("knot", "speeds", r"1\ \mathrm{knot} = 1852\ \mathrm{m/h}")
B.card("dim", "homogeneity: every term", r"[\text{term}] = [\text{left side}]")
B.card("gh", "gravity at altitude h", r"g_h = g\left(\frac{R}{R + h}\right)^2")
B.card("1–4", "velocity", r"v = \frac{dx}{dt}")
B.card("1–5", "acceleration", r"a = \frac{dv}{dt}")
B.card("1–6", "a in terms of x", r"a = v\frac{dv}{dx}")
B.card("dist", "total distance, between reversals", r"d = \sum|\Delta x|")
B.card("int_v", "integrate a(t)", r"v = v_0 + \int_0^t a\,dt")
B.card("int_x", "integrate v(t)", r"x = x_0 + \int_0^t v\,dt")

# ===================== more practice =====================
B.extra("M1.1", "Forklift load", "A forklift lifts a 1200 kg pallet. Find the weight of the pallet in N and in lb, and its mass in slugs.", "W = 11.8 kN = 2650 lb; m = 82.2 slug")
B.extra("M1.2", "Elevator scale", "A 75 kg person stands on a bathroom scale in an elevator. Find the scale reading (N) when the elevator (a) accelerates upward at 1.5 m/s², and (b) moves upward while slowing down at 1.5 m/s².", "(a) 848 N; (b) 623 N")
B.extra("M1.3", "Reading a v–t graph", "A car accelerates uniformly from rest to 20 m/s in 10 s, travels at 20 m/s for 30 s, then brakes uniformly to rest in 8 s. Sketch the a–t, v–t and x–t curves; find each acceleration, the total distance and the average speed.", "a = 2.0, 0, −2.5 m/s²; distance 780 m; average speed 16.3 m/s")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
