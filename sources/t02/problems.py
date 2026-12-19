import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics")
from plib import Book
import mec310dyn as m

g = 9.81
B = Book("02")
s3 = lambda x: f"{x:.3g}"          # 3 significant figures
d = lambda x, n=2: f"{x:.{n}f}"

# ===================== Section 1: a = f(t), f(v), f(x) =====================
# Pair 2.1 — a = f(t)
tm = 0.9/0.06; vmax = 0.9*tm - 0.03*tm**2; xm = 0.45*tm**2 - 0.01*tm**3
v10, x10 = 0.9*10 - 0.03*100, 0.45*100 - 0.01*1000
A = dict(title="Pilot Boat Leaving the Berth — a = f(t)",
    text=["A pilot boat leaves its berth from rest at x = 0. As it speeds up, the propeller thrust falls off and its acceleration is a = 0.9 − 0.06t (a in m/s², t in s). Determine:",
          "(a) v(t) and x(t);", "(b) the velocity and position at t = 10 s;", "(c) the maximum speed, when it occurs, and the distance travelled by then."],
    steps=[("Step 1 — Velocity: integrate dv = a dt from rest (Eq. 2–1a):", [r"\int_0^v dv = \int_0^t (0.9 - 0.06t)\,dt \;\Rightarrow\; v = 0.9t - 0.03t^2"]),
           ("Step 2 — Position: integrate dx = v dt (Eq. 2–1b):", [r"\int_0^x dx = \int_0^t (0.9t - 0.03t^2)\,dt \;\Rightarrow\; x = 0.45t^2 - 0.01t^3"]),
           ("Step 3 — (b) At t = 10 s:", [rf"v = 0.9(10) - 0.03(10)^2 = {d(v10)}\ \mathrm{{m/s}},\qquad x = 0.45(10)^2 - 0.01(10)^3 = {d(x10,1)}\ \mathrm m"]),
           ("Step 4 — (c) Maximum speed where a = dv/dt = 0:", [rf"0.9 - 0.06t = 0 \;\Rightarrow\; t = {d(tm,1)}\ \mathrm s,\qquad v_{{max}} = {d(vmax)}\ \mathrm{{m/s}},\qquad x = {d(xm,1)}\ \mathrm m"]),
           ("note", "Check: differentiating x(t) gives v(t), and differentiating v(t) gives the given a(t) ✓. After t = 15 s the acceleration is negative: the boat would slow down, so the model only holds while the thrust is positive.")],
    answer=f"v(10) = {d(v10)} m/s, x(10) = {d(x10,1)} m; v_max = {d(vmax)} m/s at t = {d(tm,1)} s, after {d(xm,1)} m",
    check="mec310dyn.motion_from_a(0.9 - 0.06*t, t) · app: T02 → Solve → Integrate a = f(t)")
tmin = math.sqrt(2/3); vmin = tmin**3 - 2*tmin + 4
Bp = dict(title="Acceleration Given in Time",
    text=["A particle moves with a = 3t² − 2 (m/s², t in s). At t = 0, x = 0 and v = 4 m/s. Determine:",
          "(a) v(t) and x(t);", "(b) v and x at t = 2 s;", "(c) the smallest velocity for t > 0 and when it occurs."],
    steps=[("Step 1 — Velocity (Eq. 2–1a), limits v = 4 at t = 0:", [r"\int_4^v dv = \int_0^t (3t^2 - 2)\,dt \;\Rightarrow\; v = t^3 - 2t + 4"]),
           ("Step 2 — Position (Eq. 2–1b):", [r"x = \int_0^t (t^3 - 2t + 4)\,dt = \tfrac14 t^4 - t^2 + 4t"]),
           ("Step 3 — (b) At t = 2 s:", [r"v = 8 - 4 + 4 = 8.00\ \mathrm{m/s},\qquad x = 4 - 4 + 8 = 8.00\ \mathrm m"]),
           ("Step 4 — (c) Smallest velocity where a = 0:", [rf"3t^2 - 2 = 0 \;\Rightarrow\; t = \sqrt{{2/3}} = {d(tmin,3)}\ \mathrm s,\qquad v_{{min}} = {d(vmin,3)}\ \mathrm{{m/s}}"]),
           ("note", "The velocity never reaches zero, so the particle never reverses.")],
    answer=f"v(2) = 8.00 m/s, x(2) = 8.00 m; v_min = {d(vmin)} m/s at t = {d(tmin,3)} s",
    check="mec310dyn.motion_from_a(3*t**2 - 2, t, v0=4)", lines=10)
B.pair("2.1", 1, A, Bp)

# Pair 2.2 — a = f(v)
A = dict(title="Survey Probe Slowed by Water Resistance — a = f(v)",
    text=["A torpedo-shaped survey probe is launched horizontally into still water at 10 m/s. Water resistance gives it an acceleration a = −0.5v (a in m/s², v in m/s). Determine:",
          "(a) v(t) and x(t);", "(b) v as a function of x;", "(c) the time and distance needed to slow to 1 m/s, and the maximum distance the probe can travel."],
    steps=[("Step 1 — Velocity–time (Eq. 2–3, time form):", [r"\frac{dv}{dt} = -0.5\,v \;\Rightarrow\; \int_{10}^{v} \frac{dv}{v} = -0.5\int_0^t dt \;\Rightarrow\; v = 10\,e^{-0.5t}"]),
           ("Step 2 — Position–time (Eq. 2–1b):", [r"x = \int_0^t 10\,e^{-0.5t}\,dt = 20\left(1 - e^{-0.5t}\right)"]),
           ("Step 3 — Velocity–position (Eq. 2–3, distance form), v dv/dx = a:", [r"v\,\frac{dv}{dx} = -0.5\,v \;\Rightarrow\; dv = -0.5\,dx \;\Rightarrow\; v = 10 - 0.5\,x"]),
           ("Step 4 — (c) Slowing to 1 m/s, and the limit:", [rf"t = 2\ln 10 = {d(2*math.log(10))}\ \mathrm s,\qquad x = 2(10 - 1) = 18.0\ \mathrm m,\qquad x_{{max}} = 20.0\ \mathrm m\ (v = 0)"]),
           ("note", "The probe never stops in finite time (v = 10e^{−0.5t} > 0), but it never passes x = 20 m. Check: dx/dt = 10e^{−0.5t} = v ✓.")],
    fig=("fig2_2.png", 6.0, 1.9, "Figure 2–2", "v(t) and x(t) of the probe"),
    answer="v = 10e^{−0.5t}, x = 20(1 − e^{−0.5t}), v = 10 − 0.5x; 4.61 s and 18.0 m to reach 1 m/s; x_max = 20.0 m",
    check="mec310dyn.motion_from_a(-0.5*v, v, v0=10) · app: T02 → Solve → Integrate a = f(v)")
t3 = math.log(4)/0.8
Bp = dict(title="Linear Damping",
    text=["A particle moving through oil has a = −0.8v (m/s²) and an initial velocity of 12 m/s. Determine:",
          "(a) the time needed to slow to 3 m/s;", "(b) the distance travelled while slowing to 3 m/s;", "(c) the maximum distance the particle can travel."],
    steps=[("Step 1 — (a) Time form of Eq. (2–3):", [rf"\int_{{12}}^{{v}} \frac{{dv}}{{v}} = -0.8\,t \;\Rightarrow\; v = 12e^{{-0.8t}};\qquad v = 3:\ t = \frac{{\ln 4}}{{0.8}} = {d(t3,3)}\ \mathrm s"]),
           ("Step 2 — (b) Distance form, v dv/dx = −0.8v:", [r"dv = -0.8\,dx \;\Rightarrow\; v = 12 - 0.8x;\qquad v = 3:\ x = \frac{12 - 3}{0.8} = 11.25\ \mathrm m"]),
           ("Step 3 — (c) Set v = 0:", [r"x_{max} = \frac{12}{0.8} = 15.0\ \mathrm m"])],
    answer=f"t = {d(t3)} s; 11.25 m; x_max = 15.0 m", check="mec310dyn.motion_from_a(-0.8*v, v, v0=12)", lines=9)
B.pair("2.2", 1, A, Bp)

# Pair 2.3 — a = f(x)
R = 6.37e6; v0 = 8000; rmax = 2*g*R**2/(2*g*R - v0**2)
A = dict(title="How High Does a Vertically Launched Probe Go? — a = f(x)",
    text=["A probe is launched vertically from the Earth's surface at v_{0} = 8.0 km/s. Ignore air resistance. Gravity decreases with distance r from the Earth's centre as a = −gR²/r², where R = 6370 km and g = 9.81 m/s². Find (a) the maximum distance r_{max} reached, and (b) the escape velocity: the launch speed for which the probe never returns."],
    steps=[("Step 1 — a depends on position, so use a = v dv/dr (Eq. 2–2):", [r"v\,\frac{dv}{dr} = -\frac{g R^2}{r^2}"]),
           ("Step 2 — Integrate from the surface (r = R, v = v_{0}):", [r"\int_{v_0}^{v} v\,dv = -gR^2 \int_R^r \frac{dr}{r^2} \;\Rightarrow\; v^2 = v_0^2 - 2gR + \frac{2gR^2}{r}"]),
           ("Step 3 — (a) Maximum distance, v = 0:", [rf"r_{{max}} = \frac{{2gR^2}}{{2gR - v_0^2}} = \frac{{2(9.81)(6.37\times10^6)^2}}{{2(9.81)(6.37\times10^6) - 8000^2}} = {rmax/1e6:.2f}\times10^6\ \mathrm m"]),
           ("note", f"Altitude = {(rmax-R)/1e3:.0f} km. A constant-g calculation (v_{{0}}²/2g = {v0**2/(2*g)/1e3:.0f} km) would be wrong by a factor of two."),
           ("Step 4 — (b) Escape: r → ∞ with v → 0:", [rf"v_{{esc}} = \sqrt{{2gR}} = \sqrt{{2(9.81)(6.37\times10^6)}} = {math.sqrt(2*g*R)/1000:.2f}\ \mathrm{{km/s}}"])],
    answer=f"r_max = {rmax/1e6:.2f} × 10⁶ m (altitude {(rmax-R)/1e3:.0f} km); v_esc = {math.sqrt(2*g*R)/1000:.2f} km/s",
    check="mec310dyn.motion_from_a(-9.81*6.37e6**2/x**2, x, v0=8000, x0=6.37e6)")
Bp = dict(title="Particle on a Spring",
    text=["A particle attached to a spring has a = −16x (m/s², x in m). It is released from rest at x = 0.25 m. Determine:",
          "(a) v as a function of x;", "(b) its speed as it passes x = 0 and x = 0.10 m;", "(c) the extreme positions of its motion."],
    steps=[("Step 1 — (a) a = f(x), so v dv = a dx (Eq. 2–2), from rest at x = 0.25 m:", [r"\int_0^v v\,dv = \int_{0.25}^{x} -16x\,dx \;\Rightarrow\; v^2 = 16\,(0.0625 - x^2)"]),
           ("Step 2 — (b) Speeds:", [rf"x = 0:\ v = \sqrt{{16(0.0625)}} = 1.00\ \mathrm{{m/s}};\qquad x = 0.10:\ v = \sqrt{{16(0.0525)}} = {math.sqrt(16*0.0525):.3f}\ \mathrm{{m/s}}"]),
           ("Step 3 — (c) v = 0:", [r"x^2 = 0.0625 \;\Rightarrow\; x = \pm 0.25\ \mathrm m"]),
           ("note", "The particle oscillates between −0.25 m and +0.25 m, fastest at x = 0, where the spring force is zero.")],
    answer=f"v² = 16(0.0625 − x²); 1.00 m/s at x = 0, {math.sqrt(16*0.0525):.3f} m/s at x = 0.10 m; it moves between ±0.25 m",
    check="mec310dyn.motion_from_a(-16*x, x, v0=0, x0=0.25)", lines=9)
B.pair("2.3", 1, A, Bp)

# ===================== Section 2: constant acceleration =====================
tq = (15 + math.sqrt(15**2 + 4*4.905*10))/(2*4.905); vq = 15 - g*tq
A = dict(title="Stone Thrown from a Quay Wall",
    text=["A stone is thrown vertically upward at 15 m/s from the top of a quay wall 10 m above the water. Determine (a) the maximum height above the water, (b) the time at which the stone hits the water, and (c) its speed at impact."],
    steps=[("Step 1 — Model: particle, y up from the water surface, a = −9.81 m/s² (Eqs. 2–5, 2–6):", [r"y = 10 + 15t - 4.905t^2,\qquad v = 15 - 9.81t"]),
           ("Step 2 — (a) Maximum height where v = 0:", [rf"t = \frac{{15}}{{9.81}} = {d(15/g,3)}\ \mathrm s,\qquad y_{{max}} = 10 + \frac{{15^2}}{{2(9.81)}} = {d(10+225/(2*g),1)}\ \mathrm m"]),
           ("Step 3 — (b) Water (y = 0), positive root:", [rf"4.905t^2 - 15t - 10 = 0 \;\Rightarrow\; t = {d(tq,2)}\ \mathrm s"]),
           ("Step 4 — (c) Impact speed, with an independent check by Eq. (2–7):", [rf"v = 15 - 9.81({d(tq,3)}) = {d(vq,1)}\ \mathrm{{m/s}};\qquad v^2 = 15^2 + 2(9.81)(10) \Rightarrow |v| = {d(math.sqrt(225+2*g*10),1)}\ \mathrm{{m/s}}\ \checkmark"])],
    answer=f"y_max = {d(10+225/(2*g),1)} m; t = {d(tq)} s; {d(-vq,1)} m/s downward",
    check="mec310dyn.uniform_accel(10, 15, -9.81, x=0) · app: T02 → Simulate → Stone from a quay wall")
tf = math.sqrt(90/g); ts = 45/340; tfb = 2.5 - ts; v0b = (45 - 4.905*tfb**2)/tfb
Bp = dict(title="Stone Dropped Down a Mine Shaft",
    text=["A stone is released from rest at the top of a 45 m vertical shaft. Sound travels at 340 m/s.",
          "(a) How long after release is the impact heard?", "(b) With what downward speed must the stone be thrown for the impact to be heard exactly 2.5 s after release?"],
    steps=[("Step 1 — (a) Fall time (y down, a = +9.81 m/s²) plus sound time (uniform motion):", [rf"45 = \tfrac12(9.81)t_f^2 \Rightarrow t_f = {d(tf,3)}\ \mathrm s;\qquad t_s = \frac{{45}}{{340}} = {d(ts,4)}\ \mathrm s;\qquad t = {d(tf+ts,2)}\ \mathrm s"]),
           ("Step 2 — (b) The sound still takes 0.1324 s, so the fall must take:", [rf"t_f = 2.5 - {d(ts,4)} = {d(tfb,4)}\ \mathrm s"]),
           ("Step 3 — Solve Eq. (2–6) for v_{0}:", [rf"45 = v_0({d(tfb,4)}) + 4.905({d(tfb,4)})^2 \;\Rightarrow\; v_0 = {d(v0b,2)}\ \mathrm{{m/s}}\ \text{{downward}}"])],
    answer=f"(a) {d(tf+ts,2)} s; (b) v₀ = {d(v0b,2)} m/s downward",
    check="mec310dyn.uniform_accel(0, 0, 9.81, x=45)", lines=9)
B.pair("2.4", 2, A, Bp)

# Pair 2.5 — reaction time
v = 20; react = 0.75*v; brake = v**2/(2*6)
A = dict(title="Stopping Distance with Reaction Time",
    text=["A port shuttle bus travels at 72 km/h when the driver sees an obstacle. Her reaction time is 0.75 s, after which the bus decelerates uniformly at 6 m/s². Determine the reaction distance, the braking distance, the total stopping distance and the total stopping time."],
    steps=[("Step 1 — Units: 72 km/h = 72/3.6 = 20 m/s.", []),
           ("Step 2 — Reaction phase: uniform motion (Eq. 2–4):", [rf"x_1 = v\,t_r = 20(0.75) = {d(react,1)}\ \mathrm m"]),
           ("Step 3 — Braking phase: constant deceleration (Eq. 2–7, v = 0 at the end):", [rf"0 = 20^2 - 2(6)\,x_2 \;\Rightarrow\; x_2 = \frac{{400}}{{12}} = {d(brake,1)}\ \mathrm m"]),
           ("Step 4 — Totals:", [rf"x = {d(react,1)} + {d(brake,1)} = {d(react+brake,1)}\ \mathrm m,\qquad t = 0.75 + \frac{{20}}{{6}} = {d(0.75+20/6,2)}\ \mathrm s"]),
           ("note", "Doubling the speed doubles the reaction distance but quadruples the braking distance.")],
    answer=f"reaction {d(react,1)} m + braking {d(brake,1)} m = {d(react+brake,1)} m; {d(0.75+20/6,2)} s",
    check="mec310dyn.uniform_accel(0, 20, -6, t=20/6) · app: T02 → Solve → Constant acceleration")
vb = 15; rb = 1.0*vb; ab = vb**2/(2*(40-rb)); tb = 1.0 + vb/ab
Bp = dict(title="Braking Needed for a Container Truck",
    text=["A container truck drives at 54 km/h inside the terminal. The driver's reaction time is 1.0 s. The truck must stop within 40 m of the point where the driver first sees a hazard.",
          "(a) Find the minimum constant deceleration needed.", "(b) Find the total stopping time."],
    steps=[("Step 1 — 54 km/h = 15 m/s; reaction distance (uniform motion):", [rf"x_1 = 15(1.0) = {d(rb,1)}\ \mathrm m \;\Rightarrow\; x_2 = 40 - {d(rb,0)} = {d(40-rb,1)}\ \mathrm m\ \text{{left for braking}}"]),
           ("Step 2 — (a) Eq. (2–7) with v = 0:", [rf"0 = 15^2 - 2a(25) \;\Rightarrow\; a = \frac{{225}}{{50}} = {d(ab,2)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (b) Time:", [rf"t = 1.0 + \frac{{15}}{{{d(ab,1)}}} = {d(tb,2)}\ \mathrm s"])],
    answer=f"(a) {d(ab,2)} m/s²; (b) {d(tb,2)} s", check="app: T02 → Solve → Constant acceleration", lines=8)
B.pair("2.5", 2, A, Bp)

# ===================== Section 3: several particles =====================
ta = (8 + math.sqrt(64 + 4*0.6*60))/(1.2); xa = 0.6*ta**2; vA = 1.2*ta
A = dict(title="Container Truck Catching a Slower Truck",
    text=["At t = 0 a container truck A starts from rest at the port gate and accelerates at 1.2 m/s². At the same instant truck B is 60 m ahead, travelling in the same direction at a constant 8 m/s. Determine (a) when and where A overtakes B, (b) the velocity of A relative to B at that moment, and (c) the largest gap between the trucks before A overtakes."],
    steps=[("Step 1 — Common origin at the gate, + in the direction of travel:", [r"x_A = \tfrac12(1.2)t^2 = 0.6t^2,\qquad x_B = 60 + 8t"]),
           ("Step 2 — (a) Overtaking, x_{A} = x_{B} (reject the negative root):", [rf"0.6t^2 - 8t - 60 = 0 \;\Rightarrow\; t = {d(ta,1)}\ \mathrm s,\qquad x = {xa:.0f}\ \mathrm m"]),
           ("Step 3 — (b) Relative velocity (Eq. 2–9):", [rf"v_A = 1.2({d(ta,2)}) = {d(vA,1)}\ \mathrm{{m/s}},\qquad v_{{A/B}} = {d(vA,1)} - 8 = {d(vA-8,1)}\ \mathrm{{m/s}}"]),
           ("Step 4 — (c) The gap x_{B/A} is largest when v_{B/A} = 0:", [rf"v_{{B/A}} = 8 - 1.2t = 0 \Rightarrow t = {d(8/1.2,2)}\ \mathrm s,\qquad x_{{B/A}} = 60 + 8({d(8/1.2,2)}) - 0.6({d(8/1.2,2)})^2 = {d(60+8**2/(4*0.6),1)}\ \mathrm m"])],
    answer=f"t = {d(ta,1)} s at x = {xa:.0f} m; v_A/B = {d(vA-8,1)} m/s; largest gap {d(60+64/2.4,1)} m",
    check="app: T02 → Solve → Two particles: meeting and gap · T02 → Simulate → Truck overtaking")
tc = 10/0.75
Bp = dict(title="Two Cars on a Highway",
    text=["Car A travels at a constant 90 km/h. At t = 0 it passes car B, which is moving in the same direction at 54 km/h and at that instant starts to accelerate at 1.5 m/s².",
          "(a) When and where does B pass A?", "(b) What are the speed of B and the velocity of B relative to A at that moment?"],
    steps=[("Step 1 — Units and positions from the meeting point (90 km/h = 25 m/s, 54 km/h = 15 m/s):", [r"x_A = 25t,\qquad x_B = 15t + 0.75t^2"]),
           ("Step 2 — (a) x_{A} = x_{B} (t > 0):", [rf"0.75t^2 = 10t \;\Rightarrow\; t = {d(tc,2)}\ \mathrm s,\qquad x = 25({d(tc,2)}) = {d(25*tc,0)}\ \mathrm m"]),
           ("Step 3 — (b) Velocities:", [rf"v_B = 15 + 1.5({d(tc,2)}) = {d(15+1.5*tc,1)}\ \mathrm{{m/s}},\qquad v_{{B/A}} = {d(15+1.5*tc,1)} - 25 = {d(15+1.5*tc-25,1)}\ \mathrm{{m/s}}"])],
    answer=f"t = {d(tc,1)} s, x = {d(25*tc,0)} m; v_B = {d(15+1.5*tc,1)} m/s, v_B/A = {d(10,1)} m/s",
    check="app: T02 → Solve → Two particles: meeting and gap", lines=9)
B.pair("2.6", 3, A, Bp)

A = dict(title="Quay Crane Hoisting a Container with a Two-Part Line",
    text=["The hoist rope of a quay crane is anchored to the boom, passes under the hook block that carries container B, over a fixed sheave and onto the winch drum. The winch starts from rest and reels in rope with a constant acceleration of 0.6 m/s². Find the acceleration of the container, and its velocity and the height it has risen after 4 s."],
    fig=("fig2_4.png", 3.6, 2.47, "Figure 2–4", "y_{B} measured down from the boom; s is the rope wound onto the drum"),
    steps=[("Step 1 — Rope length: two segments support the hook block, plus the rope already on the drum:", [r"2y_B + s = \text{const} \;\Rightarrow\; 2v_B + \dot s = 0,\qquad 2a_B + \ddot s = 0"]),
           ("Step 2 — Acceleration (s̈ = +0.6 m/s²):", [r"a_B = -\tfrac12(0.6) = -0.30\ \mathrm{m/s^2}\ (\text{up})"]),
           ("Step 3 — After 4 s:", [r"\dot s = 0.6(4) = 2.4\ \mathrm{m/s} \;\Rightarrow\; v_B = -1.20\ \mathrm{m/s}\ (\text{up}),\qquad \Delta y_B = -\tfrac12(0.30)(4)^2 = -2.40\ \mathrm m"]),
           ("note", "The container rises at half the rope speed: the two-part line trades speed for force, since the winch rope carries only half the load.")],
    answer="a_B = 0.300 m/s² up; v_B = 1.20 m/s up; risen 2.40 m",
    check="mec310dyn.dependent_motion({'yB': 2, 's': 1}, {'s': 0.6}) · app: T02 → Solve → Cables and pulleys")
Bp = dict(title="Three-Part Line and a Tractor",
    text=["A load B hangs from a hook block supported by three parts of rope. The free end of the rope runs over a fixed pulley to a tractor A, which drives away horizontally at 1.5 m/s and is accelerating at 0.3 m/s².",
          "(a) Write the rope-length constraint.", "(b) Find the velocity and acceleration of the load."],
    steps=[("Step 1 — (a) y_{B} down from the fixed upper block, x_{A} from the fixed pulley to the tractor:", [r"3y_B + x_A = \text{const} \;\Rightarrow\; 3v_B + v_A = 0,\qquad 3a_B + a_A = 0"]),
           ("Step 2 — (b) Substitute v_{A} = 1.5 m/s, a_{A} = 0.3 m/s²:", [r"v_B = -\frac{1.5}{3} = -0.500\ \mathrm{m/s}\ (\text{up}),\qquad a_B = -\frac{0.3}{3} = -0.100\ \mathrm{m/s^2}\ (\text{up})"])],
    answer="v_B = 0.500 m/s up; a_B = 0.100 m/s² up",
    check="mec310dyn.dependent_motion({'yB': 3, 'xA': 1}, {'xA': 1.5})", lines=8)
B.pair("2.7", 3, A, Bp)

# ===================== Section 4: graphical =====================
A = dict(title="Lift in a Port Control Tower",
    text=["A lift starts from rest. Its acceleration is +1.2 m/s² for 2 s, zero for the next 6 s, and −0.8 m/s² for the final 3 s. Find the maximum speed, show that the lift stops at t = 11 s, and find the height it rises."],
    steps=[("Step 1 — Areas under a–t give the changes in v:", [r"v_{max} = (1.2)(2) = 2.4\ \mathrm{m/s},\qquad v(11) = 2.4 - (0.8)(3) = 0"]),
           ("Step 2 — Area under v–t gives the height:", [r"h = \tfrac12(2)(2.4) + (6)(2.4) + \tfrac12(3)(2.4) \qquad = 2.4 + 14.4 + 3.6 = 20.4\ \mathrm m"])],
    fig=("fig2_5.png", 3.8, 3.33, "Figure 2–5", "a–t, v–t and y–t of the lift"),
    answer="v_max = 2.40 m/s; stops at 11 s; h = 20.4 m", check="Colab Topic 02, Section 4 (graphical integration)")
Bp = dict(title="From a–t to x–t",
    text=["A particle starts from rest at x = 0. Its acceleration is 2 m/s² for 0 ≤ t < 5 s and −1 m/s² for 5 ≤ t ≤ 15 s.",
          "(a) Sketch the a–t, v–t and x–t curves.", "(b) Find v at t = 5 s and the time at which the particle comes to rest.", "(c) Find its position at t = 15 s."],
    steps=[("Step 1 — (b) Area under a–t:", [r"v(5) = 2(5) = 10\ \mathrm{m/s};\qquad v = 10 - 1(t - 5) = 0 \;\Rightarrow\; t = 15\ \mathrm s"]),
           ("Step 2 — (c) Area under v–t (two triangles):", [r"x(15) = \tfrac12(5)(10) + \tfrac12(10)(10) = 25 + 50 = 75\ \mathrm m"]),
           ("note", "(a) a–t: two rectangles. v–t: straight line up to 10 m/s at 5 s, then down to 0 at 15 s. x–t: parabola curving up to 25 m at 5 s, then curving over to a maximum of 75 m at 15 s, where v = 0.")],
    answer="v(5) = 10 m/s; at rest at t = 15 s; x(15) = 75 m (also the maximum x)",
    check="Colab Topic 02, Section 4", lines=9)
B.pair("2.8", 4, A, Bp)

# ===================== extra practice =====================
B.extra("M2.1", "Spring", "A particle has a = −25x m/s² and passes x = 0 with a speed of 5 m/s. Find v as a function of x and the maximum displacement.", "v² = 25 − 25x²; x_max = 1.00 m")
B.extra("M2.2", "Coasting car", "A car coasts in neutral from 30 m/s with a = −(0.4 + 0.0012v²) m/s². Find the distance and time to stop. Hint: ∫ v dv/(p + qv²) = (1/2q) ln(p + qv²); ∫ dv/(p + qv²) = (1/√(pq)) tan⁻¹(v√(q/p)).", "545 m; 46.7 s")
B.extra("M2.3", "Braking car", "A car travelling at 100 km/h stops in 45 m with constant deceleration. Find the deceleration and the stopping time.", "8.57 m/s²; 3.24 s")
B.extra("M2.4", "Two balls", "A ball is thrown vertically upward at 20 m/s. One second later a second ball is thrown upward from the same point at 20 m/s. When and at what height do they meet, and what is each ball's velocity then?", "2.54 s after the first throw, at 19.2 m; −4.91 m/s and +4.91 m/s")
B.extra("M2.5", "Coin in a lift", "A ship's lift rises at a constant 2 m/s. A passenger releases a coin from 1.5 m above the floor. How long does the coin take to reach the floor? Why does the lift's speed not matter?", "0.553 s; relative to the lift the coin starts from rest with acceleration g")
B.extra("M2.6", "Two degrees of freedom", "Blocks are connected so that 2y_{A} + 2y_{B} + y_{C} = constant (y down). A moves down at 0.3 m/s and C moves up at 0.2 m/s; find v_{B}. If A accelerates down at 0.1 m/s² and a_{C} = 0, find a_{B}.", "v_B = 0.200 m/s up; a_B = 0.100 m/s² up")
B.extra("M2.7", "Reading a v–t graph", "Velocity rises linearly from 0 to 12 m/s in 4 s, stays constant until t = 10 s, then falls linearly to −6 m/s at t = 16 s. Find the acceleration in each phase, when the particle reverses, and the displacement and total distance from 0 to 16 s.", "3, 0, −3 m/s²; reverses at 14 s; displacement 114 m; distance 126 m")

# ===================== Equation cards (side column "Equations needed") =====================
B.card("2–1a", "a = f(t)", r"v = v_0 + \int_0^t a\,dt")
B.card("2–1b", "position from v(t)", r"x = x_0 + \int_0^t v\,dt")
B.card("2–2", "a = f(x)", r"\tfrac12 v^2 - \tfrac12 v_0^2 = \int_{x_0}^{x} a\,dx")
B.card("2–3a", "a = f(v), time", r"t = \int_{v_0}^{v} \frac{dv}{a(v)}")
B.card("2–3b", "a = f(v), distance", r"x - x_0 = \int_{v_0}^{v} \frac{v\,dv}{a(v)}")
B.card("2–4", "a = 0", r"x = x_0 + v\,t")
B.card("2–5", "a constant", r"v = v_0 + a\,t")
B.card("2–6", "a constant", r"x = x_0 + v_0 t + \tfrac12 a t^2")
B.card("2–7", "a constant", r"v^2 = v_0^2 + 2a(x - x_0)")
B.card("2–8", "relative position", r"x_{B/A} = x_B - x_A")
B.card("2–9", "relative velocity", r"v_{B/A} = v_B - v_A")
B.card("2–11", "one cable; differentiate for v and a", r"\sum c_i x_i = \text{const}")
B.card("2–12a", "area under a–t", r"\Delta v = \text{area}\,(a\text{–}t)")
B.card("2–12b", "area under v–t", r"\Delta x = \text{area}\,(v\text{–}t)")
B.card("max", "max or min", r"\frac{dv}{dt} = 0 \ \text{or}\ \frac{dx}{dt} = 0")
B.uses("2.1", ["2–1a", "2–1b", "max"])
B.uses("2.2", ["2–3a", "2–3b", "2–1b"])
B.uses("2.3", ["2–2"])
B.uses("2.4", ["2–5", "2–6", "2–7"], ["2–6", "2–4"])
B.uses("2.5", ["2–4", "2–7", "2–5"])
B.uses("2.6", ["2–4", "2–6", "2–8", "2–9"])
B.uses("2.7", ["2–11", "2–5", "2–6"], ["2–11"])
B.uses("2.8", ["2–12a", "2–12b"])

if __name__ == "__main__":
    sys.path.insert(0, "."); from eqs import EQ as THEORY
    from eqlib import to_json
    eq = B.save(THEORY)
    to_json(eq, "eqs.json")
