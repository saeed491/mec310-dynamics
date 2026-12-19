import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import mec310dyn as m

g = 9.81
B = Book("04")
d = lambda x, n=2: f"{x:.{n}f}"
rad, deg = math.radians, math.degrees
Q = lambda s: s.replace(r" \;\Rightarrow\; ", r" \qquad ")   # break long chains onto board lines

# ===================== Set 1: rectangular components, friction, connected bodies =====================
A = dict(title="Crate on a Ro-Ro Stern Ramp",
    text=["A 120 kg crate sits on a ship's stern ramp inclined at 20°. The coefficients of friction are μ_s = 0.30 and μ_k = 0.25.",
          "(a) The crate is released from rest: does it slide, and if so with what acceleration?", "(b) Find the push P, parallel to the ramp, that moves the crate up the ramp with an acceleration of 0.5 m/s².",
          "(c) Find the smallest push P that holds the crate at rest."],
    fig=("fig4_2.png", 5.4, 2.43, "Figure 4–2", "Crate on a ramp inclined at 20°; P acts parallel to the ramp"),
    steps=[("Step 1 — Normal force (no acceleration normal to the ramp):", [E["e11a"]]),
           ("Step 2 — Check for sliding (static friction):", [r"\text{friction needed to hold: } F = mg\sin 20^\circ = 402.6\ \mathrm N", r"\mu_s N = 0.30(1106) = 331.9\ \mathrm N < 402.6\ \mathrm N \;\Rightarrow\; \text{it slides}"]),
           ("Step 3 — (a) Sliding down; kinetic friction acts up the ramp (x down the ramp):", [r"402.6 - 0.25(1106) = 120\,a", r"a = 1.05\ \mathrm{m/s^2}\ \text{down the ramp}"]),
           ("Step 4 — (b) Moving up; kinetic friction now acts down the ramp:", [r"P - 402.6 - 0.25(1106) = 120(0.5)", r"P = 739\ \mathrm N"]),
           ("Step 5 — (c) On the point of sliding down; full static friction acts up the ramp:", [r"P + 0.30(1106) - 402.6 = 0", r"P_{min} = 70.8\ \mathrm N"]),
           ("note", "Friction always opposes the motion, or the tendency to move, so its direction changes between parts (a)–(c). Pushing the crate up needs ten times the force that holds it ✓.")],
    answer="(a) slides, a = 1.05 m/s² down the ramp; (b) P = 739 N; (c) P_min = 70.8 N",
    check="mec310dyn.incline_block(120, 20, 0.30, 0.25) · app: T04 → Solve")
r = m.incline_block(40, 30, 0.40, 0.30, P=350); v2 = math.sqrt(2*r["a"]*2)
Bp = dict(title="Drum Pulled up a Ramp",
    text=["A 40 kg drum rests on a 30° ramp (μ_s = 0.40, μ_k = 0.30). A rope parallel to the ramp pulls it up the slope with P = 350 N. Find:",
          "(a) whether the drum moves;", "(b) its acceleration;", "(c) its speed after it has moved 2 m."],
    steps=[("Step 1 — Normal force and weight component:", [rf"N = 40(9.81)\cos 30^\circ = {d(r['N'],1)}\ \mathrm N \qquad mg\sin 30^\circ = 196.2\ \mathrm N"]),
           ("Step 2 — (a) Friction needed for equilibrium, against μ_s N:", [rf"F = 350 - 196.2 = 153.8\ \mathrm N > \mu_s N = 0.40({d(r['N'],1)}) = {d(0.4*r['N'],1)}\ \mathrm N", r"\Rightarrow\ \text{the drum moves up the ramp}"]),
           ("Step 3 — (b) Kinetic friction acts down the ramp:", [rf"350 - 196.2 - 0.30({d(r['N'],1)}) = 40\,a \qquad a = {d(r['a'])}\ \mathrm{{m/s^2}}"]),
           ("Step 4 — (c) Constant a (Eq. 2–7):", [rf"v^2 = 0 + 2({d(r['a'],3)})(2) \;\Rightarrow\; v = {d(v2)}\ \mathrm{{m/s}}"])],
    answer=f"(a) it moves up (153.8 N > {d(0.4*r['N'],1)} N); (b) a = {d(r['a'])} m/s²; (c) v = {d(v2)} m/s",
    check="mec310dyn.incline_block(40, 30, 0.40, 0.30, P=350)", lines=10)
B.pair("4.1", 1, A, Bp)
B.uses("4.1", ["4–3", "4–4", "4–3b"], ["4–3", "4–4", "2–7"])

A = dict(title="Deck Block Pulled by a Hanging Load",
    text=["Block A (50 kg) lies on a deck with μ_k = 0.20. Its cable passes over a fixed pulley and under a movable pulley that carries block B (40 kg); the cable's end is fixed overhead. The pulleys are light and frictionless. The system is released and A slides. Find the accelerations of A and B and the cable tension."],
    fig=("fig4_3.png", 4.6, 2.71, "Figure 4–3", "One cable: A on the deck, B on a movable pulley (Topic 02 constraint)"),
    steps=[("Step 1 — Cable constraint (Topic 02):", [r"(x_P - x_A) + 2y_B = \text{const} \;\Rightarrow\; a_A = 2a_B"]),
           ("Step 2 — Block A, horizontal (N_A = m_A g):", [r"T - 0.20(50)(9.81) = 50(2a_B)"]),
           ("Step 3 — Block B, vertical; two cable segments hold the pulley:", [r"40(9.81) - 2T = 40\,a_B"]),
           ("Step 4 — Solve together:", [r"392.4 - 2(98.1 + 100a_B) = 40a_B", r"a_B = 0.818\ \mathrm{m/s^2} \qquad a_A = 1.64\ \mathrm{m/s^2} \qquad T = 180\ \mathrm N"]),
           ("note", "T = 180 N is less than half of B's weight (196 N), as it must be for B to accelerate downwards ✓.")],
    answer="a_A = 1.64 m/s², a_B = 0.818 m/s² down; T = 180 N", check="mec310dyn.dependent_motion({'xA': 1, 'yB': -2}, {'yB': 0.818}) · Colab Topic 04, Section 2")
mA, mB, th, mk = 20.0, 30.0, 30.0, 0.20
a42 = (mB*g - mA*g*math.sin(rad(th)) - mk*mA*g*math.cos(rad(th)))/(mA + mB); T42 = mB*(g - a42); v42 = math.sqrt(2*a42*1.5)
Bp = dict(title="Block on an Incline Pulled by a Hanging Load",
    text=["Block A (20 kg) is on a 30° incline with μ_k = 0.20. A cable from A runs up the slope, over a light frictionless pulley at the top, to a hanging block B (30 kg). The system is released and B falls. Find:",
          "(a) the acceleration of the blocks and the cable tension;", "(b) the speed of B after it has fallen 1.5 m."],
    steps=[("Step 1 — Same cable, same acceleration a (A up the slope, B down).", []),
           ("Step 2 — Block A along the slope (N_A = m_A g cos 30°):", [rf"T - 20(9.81)\sin 30^\circ - 0.20(20)(9.81)\cos 30^\circ = 20\,a"]),
           ("Step 3 — Block B vertical:", [r"30(9.81) - T = 30\,a"]),
           ("Step 4 — Add the two equations:", [rf"294.3 - 98.1 - {d(mk*mA*g*math.cos(rad(th)))} = 50\,a \qquad a = {d(a42,3)}\ \mathrm{{m/s^2}}", rf"T = 30(9.81 - {d(a42,3)}) = {d(T42,1)}\ \mathrm N"]),
           ("Step 5 — (b) Eq. (2–7):", [rf"v = \sqrt{{2({d(a42,3)})(1.5)}} = {d(v42)}\ \mathrm{{m/s}}"])],
    answer=f"(a) a = {d(a42)} m/s², T = {d(T42,1)} N; (b) v = {d(v42)} m/s", check="Colab Topic 04, Section 2 (connected bodies with SymPy)", lines=10)
B.pair("4.2", 1, A, Bp)
B.uses("4.2", ["4–3", "4–4", "cable"], ["4–3", "4–4", "2–7"])

V0, ms, mkc, gap_ = 20.0, 0.40, 0.30, 0.5
amax = ms*g; dstop = V0**2/(2*amax); ac = mkc*g; arel = 5.0 - ac; thit = math.sqrt(2*gap_/arel); vrel = arel*thit
A = dict(title="Unsecured Container on a Braking Truck",
    text=["A terminal truck carries a 10 t container whose twistlocks have not been engaged. Between the container and the trailer μ_s = 0.40 and μ_k = 0.30. The truck travels at 72 km/h.",
          "(a) Find the largest deceleration of the truck for which the container does not slide, and the shortest stopping distance at that deceleration.",
          "(b) The driver instead brakes at 5.0 m/s². The container's front is 0.5 m from the trailer's headboard. Find when, and at what speed relative to the truck, it hits the headboard."],
    steps=[("Step 1 — FBD of the container: weight, N, friction. The friction is the only horizontal force, so it decelerates the container:", [r"N = mg \qquad F = m\,a"]),
           ("Step 2 — (a) No sliding while F ≤ μ_s N:", [rf"m\,a \le \mu_s m g \;\Rightarrow\; a_{{max}} = 0.40(9.81) = {d(amax,3)}\ \mathrm{{m/s^2}}", rf"d = \frac{{v_0^2}}{{2a_{{max}}}} = \frac{{20^2}}{{2({d(amax,3)})}} = {d(dstop,1)}\ \mathrm m"]),
           ("Step 3 — (b) 5.0 m/s² > a_max, so the container slides; kinetic friction gives it", [rf"a_c = \mu_k g = 0.30(9.81) = {d(ac,3)}\ \mathrm{{m/s^2}}"]),
           ("Step 4 — Relative to the truck it moves forward with (Eq. 2–10):", [rf"a_{{c/T}} = 5.0 - {d(ac,3)} = {d(arel,3)}\ \mathrm{{m/s^2}}"]),
           ("Step 5 — It covers the 0.5 m gap from rest relative to the truck:", [rf"0.5 = \tfrac12({d(arel,3)})\,t^2 \;\Rightarrow\; t = {d(thit,3)}\ \mathrm s", rf"v_{{c/T}} = {d(arel,3)}({d(thit,3)}) = {d(vrel)}\ \mathrm{{m/s}}"]),
           ("note", "Friction alone cannot hold a container in hard braking. This is why containers are locked to the chassis by twistlocks, and why the container's mass does not appear in the answer.")],
    answer=f"(a) a_max = {d(amax,2)} m/s², d = {d(dstop,1)} m; (b) hits after {d(thit,2)} s at {d(vrel,2)} m/s relative to the truck",
    check="Colab Topic 04, Section 1 (incline explorer at 0°)")
P_, al, M_, mk_ = 300.0, 30.0, 60.0, 0.30
r3 = m.incline_block(M_, 0, 0.40, mk_, P=P_, P_angle_deg=al); v3 = r3["a"]*3
Bp = dict(title="Crate Dragged by a Rope at an Angle",
    text=["A 60 kg crate is dragged across a quay floor (μ_s = 0.40, μ_k = 0.30) by a rope that pulls with 300 N at 30° above the horizontal. Find:",
          "(a) the normal force;", "(b) the acceleration;", "(c) its speed 3 s after starting from rest."],
    steps=[("Step 1 — (a) Vertical, a_y = 0:", [rf"N + 300\sin 30^\circ - 60(9.81) = 0 \;\Rightarrow\; N = {d(r3['N'],1)}\ \mathrm N"]),
           ("Step 2 — Does it move? Horizontal pull against μ_s N:", [rf"300\cos 30^\circ = 259.8\ \mathrm N > 0.40({d(r3['N'],1)}) = {d(0.4*r3['N'],1)}\ \mathrm N"]),
           ("Step 3 — (b) Horizontal, kinetic friction:", [rf"259.8 - 0.30({d(r3['N'],1)}) = 60\,a \qquad a = {d(r3['a'],3)}\ \mathrm{{m/s^2}}"]),
           ("Step 4 — (c) Eq. (2–5):", [rf"v = {d(r3['a'],3)}(3) = {d(v3)}\ \mathrm{{m/s}}"]),
           ("note", "The upward part of the rope force reduces N and therefore the friction. That is why N ≠ mg here.")],
    answer=f"(a) N = {d(r3['N'],1)} N; (b) a = {d(r3['a'])} m/s²; (c) v = {d(v3)} m/s",
    check="mec310dyn.incline_block(60, 0, 0.40, 0.30, P=300, P_angle_deg=30)", lines=9)
B.pair("4.3", 1, A, Bp)
B.uses("4.3", ["4–3", "4–4", "2–10"], ["4–3", "4–4", "2–5"])

# ===================== Set 2: drag =====================
A = dict(title="ROV Descending to a Subsea Pipeline",
    text=["A 200 kg remotely operated vehicle (ROV) is released from rest under water. Its weight minus buoyancy is 500 N, and the water drag is F_D = 20v² (N, with v in m/s). Find:",
          "(a) its terminal velocity;", "(b) its speed as a function of time, and the time to reach 95% of the terminal velocity;", "(c) the depth it has descended by then."],
    steps=[("Step 1 — Equation of motion (x downwards):", [r"200\frac{dv}{dt} = 500 - 20v^2 \;\Rightarrow\; \frac{dv}{dt} = 0.1\,(25 - v^2)"]),
           ("Step 2 — (a) Terminal velocity, where the acceleration is zero:", [r"v_t = \sqrt{W_{net}/c} = \sqrt{500/20} = 5.00\ \mathrm{m/s}"]),
           ("Step 3 — (b) Separate and integrate (a = f(v), Topic 02):", [r"\int_0^v \frac{dv}{25 - v^2} = \int_0^t 0.1\,dt \;\Rightarrow\; v = 5\tanh(0.5t)", r"v = 0.95v_t:\ t = \frac{\tanh^{-1}0.95}{0.5} = 3.66\ \mathrm s"]),
           ("Step 4 — (c) Depth, using a = v dv/dx:", [r"x = 5\ln\frac{25}{25 - v^2} = 5\ln\frac{25}{25 - 4.75^2} = 11.6\ \mathrm m"]),
           ("note", "The Colab notebook gets the same curves numerically with simulate_force(), which also works when no exact solution exists ✓.")],
    fig=("fig4_4.png", 6.2, 2.44, "Figure 4–4", "The ROV approaches 5 m/s; after that the depth grows almost linearly"),
    answer="v_t = 5.00 m/s; v = 5 tanh(0.5t), 3.66 s to 95%; 11.6 m", check="mec310dyn.simulate_force(200, lambda t, x, v: 500 - 20*v**2, t_end=3.66) · app: T04 → Simulate")
mb, cb = 0.5, 0.05; vt = math.sqrt(mb*g/cb); t90 = vt/g*math.atanh(0.9); x90 = vt**2/g*math.log(math.cosh(g*t90/vt))
Bp = dict(title="Falling Ball with Drag",
    text=["A 0.5 kg ball falls from rest in air with drag F_D = 0.05v² (N). Find:", "(a) its terminal velocity;", "(b) the time to reach 90% of it;", "(c) the distance fallen by then."],
    steps=[("Step 1 — Equation of motion (x down):", [r"0.5\frac{dv}{dt} = 0.5(9.81) - 0.05v^2"]),
           ("Step 2 — (a) Set dv/dt = 0:", [rf"v_t = \sqrt{{\frac{{0.5(9.81)}}{{0.05}}}} = {d(vt,3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (b) Same integral as the ROV:", [rf"v = v_t\tanh\left(\frac{{g t}}{{v_t}}\right) \;\Rightarrow\; t_{{90}} = \frac{{v_t}}{{g}}\tanh^{{-1}}0.9 = {d(t90,3)}\ \mathrm s"]),
           ("Step 4 — (c) Distance form:", [rf"x = \frac{{v_t^2}}{{g}}\ln\cosh\frac{{g t}}{{v_t}} = {d(x90)}\ \mathrm m"])],
    answer=f"(a) v_t = {d(vt)} m/s; (b) t = {d(t90)} s; (c) x = {d(x90)} m", check=f"mec310dyn.simulate_force(0.5, lambda t, x, v: 4.905 - 0.05*v**2, t_end={d(t90,3)})", lines=10)
B.pair("4.4", 2, A, Bp)
B.uses("4.4", ["4–1", "vt", "2–3a"])

# ===================== Set 3: tangential–normal =====================
A = dict(title="Container Swinging on a Crane Cable",
    text=["A 20 t container hangs from a crane on a 12 m cable and swings in a vertical plane.", "(a) When the cable is at 20° to the vertical, the container's speed is 1.2 m/s. Find the cable tension and the tangential acceleration.",
          "(b) It passes the lowest point at 3.95 m/s. Find the cable tension there and compare it with the static weight."],
    fig=("fig4_5.png", 3.8, 2.77, "Figure 4–5", "FBD of the swinging container with e_t and e_n"),
    steps=[("Step 1 — (a) Normal direction, along the cable towards the hook:", [r"T - mg\cos\theta = m\frac{v^2}{L}", r"T = 20\,000\left(9.81\cos 20^\circ + \frac{1.2^2}{12}\right) = 187\ \mathrm{kN}"]),
           ("Step 2 — (a) Tangential direction:", [r"-mg\sin\theta = m a_t \;\Rightarrow\; a_t = -9.81\sin 20^\circ = -3.36\ \mathrm{m/s^2}"]),
           ("Step 3 — (b) Lowest point:", [r"T = 20\,000\left(9.81 + \frac{3.95^2}{12}\right) = 222\ \mathrm{kN} = 1.13\,mg"]),
           ("note", "A swinging load raises the cable tension 13% above the static weight. This is why crane ratings include dynamic factors and why slew and trolley motions are kept smooth ✓.")],
    answer="(a) T = 187 kN, a_t = −3.36 m/s²; (b) T = 222 kN = 1.13 mg", check="Colab Topic 04, Section 4 (cable tension through the swing)")
mbb, L, vb = 0.2, 0.8, 4.0
Tb = mbb*(g + vb**2/L); vtop = math.sqrt(g*L); Tt = mbb*(9/L - g)
Bp = dict(title="Ball on a String in a Vertical Circle",
    text=["A 0.2 kg ball whirls in a vertical circle on a 0.8 m string. Find:", "(a) the string tension at the bottom when the speed there is 4 m/s;",
          "(b) the smallest speed at the top for the string to stay taut;", "(c) the tension at the top when the speed there is 3 m/s."],
    steps=[("Step 1 — (a) Bottom: e_n points up, to the centre:", [rf"T - mg = m\frac{{v^2}}{{L}} \;\Rightarrow\; T = 0.2\left(9.81 + \frac{{16}}{{0.8}}\right) = {d(Tb,3)}\ \mathrm N"]),
           ("Step 2 — (b) Top: e_n points down; T and mg both act towards the centre:", [r"T + mg = m\frac{v^2}{L}", rf"T = 0:\ v_{{min}} = \sqrt{{gL}} = {d(vtop,3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (c) v = 3 m/s at the top:", [rf"T = 0.2\left(\frac{{9}}{{0.8}} - 9.81\right) = {d(Tt,3)}\ \mathrm N"])],
    answer=f"(a) T = {d(Tb)} N; (b) v_min = {d(vtop)} m/s; (c) T = {d(Tt,3)} N", check="app: T04 → Learn → tangential–normal", lines=9)
B.pair("4.5", 3, A, Bp)
B.uses("4.5", ["4–5a", "4–5b"], ["4–5b"])

A = dict(title="Banked Port Access Road",
    text=["A port access road curves with radius 80 m and is banked at 15°.", "(a) Find the speed at which a vehicle needs no friction.",
          "(b) With μ_s = 0.25 between the tyres and the road, find the highest and lowest speeds at which a vehicle can take the curve without sliding."],
    fig=("fig4_6.png", 4.6, 2.47, "Figure 4–6", "Above the design speed, friction acts down the slope"),
    steps=[("Step 1 — (a) Design speed: W and N only (Section 4 derivation):", [r"v = \sqrt{gR\tan\theta} = \sqrt{9.81(80)\tan 15^\circ} = 14.5\ \mathrm{m/s}"]),
           ("Step 2 — (b) Highest speed; friction μ_s N acts down the slope:", [r"v_{max}^2 = gR\,\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}", r"v_{max} = 20.9\ \mathrm{m/s}\ (75.1\ \mathrm{km/h})"]),
           ("Step 3 — (b) Lowest speed; friction acts up the slope:", [r"v_{min}^2 = gR\,\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}", r"v_{min} = 3.63\ \mathrm{m/s}\ (13.1\ \mathrm{km/h})"]),
           ("note", "Between 13 and 75 km/h friction is enough. At exactly 52 km/h the tyres feel no sideways friction at all ✓.")],
    answer="(a) 14.5 m/s (52.2 km/h); (b) v_max = 20.9 m/s, v_min = 3.63 m/s", check="mec310dyn.banked_curve(80, 15, mu_s=0.25)")
mc, Rh, vh = 1200.0, 40.0, 15.0
Nh = mc*(g - vh**2/Rh); vlift = math.sqrt(g*Rh)
Bp = dict(title="Car over a Hump",
    text=["A 1200 kg car drives over a hump whose top is a circular arc of radius 40 m. Find:", "(a) the normal force on the car at the top when its speed is 15 m/s;", "(b) the speed at which the wheels would just leave the road."],
    steps=[("Step 1 — (a) At the top e_n points down, to the centre:", [rf"mg - N = m\frac{{v^2}}{{R}} \;\Rightarrow\; N = 1200\left(9.81 - \frac{{15^2}}{{40}}\right) = {d(Nh/1000,2)}\ \mathrm{{kN}}"]),
           ("Step 2 — (b) Wheels leave the road when N = 0:", [rf"v = \sqrt{{gR}} = \sqrt{{9.81(40)}} = {d(vlift,1)}\ \mathrm{{m/s}}"])],
    answer=f"(a) N = {d(Nh/1000)} kN (less than mg = 11.77 kN); (b) v = {d(vlift,1)} m/s ({d(vlift*3.6,0)} km/h)", check="app: T04 → Learn → tangential–normal", lines=7)
B.pair("4.6", 3, A, Bp)
B.uses("4.6", ["4–5b", "bank", "4–4"], ["4–5b"])

# ===================== Set 4: radial–transverse and angular momentum =====================
A = dict(title="Collar on a Rotating Rod",
    text=["A 0.5 kg collar slides without friction on a rod that rotates in a horizontal plane at a constant 4 rad/s. It is released at r = 0.2 m with no radial velocity. When r = 0.6 m, find:",
          "(a) its radial velocity;", "(b) the transverse force the rod exerts on it;", "(c) the time taken."],
    fig=("fig4_7.png", 6.2, 2.82, "Figure 4–7", "(a) Collar on a rotating smooth rod. (b) Puck whirled on a string pulled through a hole"),
    steps=[("Step 1 — Radial equation (Eq. 4–6a); a smooth rod exerts no radial force:", [r"\ddot r - r\dot\theta^2 = 0 \;\Rightarrow\; \ddot r = 16\,r"]),
           ("Step 2 — (a) Integrate with r̈ = ṙ dṙ/dr:", [r"\int_0^{\dot r}\dot r\,d\dot r = \int_{0.2}^{r} 16r\,dr", r"\dot r = 4\sqrt{r^2 - 0.04} = 2.26\ \mathrm{m/s}"]),
           ("Step 3 — (b) Transverse equation (θ̈ = 0):", [r"F_\theta = m(r\ddot\theta + 2\dot r\dot\theta) = 0.5(0 + 2 \times 2.263 \times 4) = 9.05\ \mathrm N"]),
           ("Step 4 — (c) Solve r̈ = 16r with r(0) = 0.2 m, ṙ(0) = 0:", [r"r = 0.2\cosh 4t \qquad r = 0.6\ \text{at}\ t = \frac{\cosh^{-1}3}{4} = 0.441\ \mathrm s"]),
           ("note", "The rod pushes the collar sideways only because of the Coriolis term 2ṙθ̇. Without that push the collar could not keep up with the rotating rod ✓.")],
    answer="(a) ṙ = 2.26 m/s; (b) F_θ = 9.05 N; (c) t = 0.441 s", check="mec310dyn.polar_components(0.2*sp.cosh(4*t), 4*t, at=0.441) · app: T04 → Simulate")
mcol, w, r0, rd0 = 0.4, 3.0, 0.5, 1.2
rdd = r0*w**2; Ft = mcol*2*rd0*w; rd1 = math.sqrt(rd0**2 + w**2*(1.0**2 - r0**2))
Bp = dict(title="Collar Moving out along a Rotating Rod",
    text=["A 0.4 kg collar slides on a smooth rod rotating in a horizontal plane at a constant 3 rad/s. At r = 0.5 m, ṙ = 1.2 m/s outwards. Find:",
          "(a) r̈ at that instant;", "(b) the transverse force from the rod;", "(c) the radial velocity when the collar reaches r = 1.0 m."],
    steps=[("Step 1 — (a) Smooth rod, ΣF_r = 0:", [rf"\ddot r = r\dot\theta^2 = 0.5(3)^2 = {d(rdd)}\ \mathrm{{m/s^2}}"]),
           ("Step 2 — (b) Transverse (θ̈ = 0):", [rf"F_\theta = m\,2\dot r\dot\theta = 0.4(2)(1.2)(3) = {d(Ft)}\ \mathrm N"]),
           ("Step 3 — (c) r̈ = 9r with ṙ dṙ/dr:", [rf"\dot r^2 = 1.2^2 + 9(1.0^2 - 0.5^2) \;\Rightarrow\; \dot r = {d(rd1,3)}\ \mathrm{{m/s}}"])],
    answer=f"(a) r̈ = {d(rdd)} m/s²; (b) F_θ = {d(Ft)} N; (c) ṙ = {d(rd1)} m/s", check="Colab Topic 04, Section 5 (collar on a rotating rod)", lines=8)
B.pair("4.7", 4, A, Bp)
B.uses("4.7", ["4–6a", "4–6b", "rdd"])

A = dict(title="Conservation of Angular Momentum",
    text=["(a) A 0.3 kg puck on a smooth table moves in a circle of radius 0.8 m at 2 m/s, held by a string through a hole at the centre. The string is pulled slowly until the radius is 0.4 m. Find the new speed and the string tension before and after.",
          "(b) A satellite passes perigee at an altitude of 600 km with a speed of 8.00 km/s. Its apogee is 8855 km from the Earth's centre. Find its speed at apogee."],
    steps=[("Step 1 — (a) The string force passes through the hole, so r v_θ is constant (Eq. 4–9):", [r"v_2 = \frac{0.8(2)}{0.4} = 4.00\ \mathrm{m/s}", r"T_1 = \frac{0.3(2)^2}{0.8} = 1.50\ \mathrm N \qquad T_2 = \frac{0.3(4)^2}{0.4} = 12.0\ \mathrm N"]),
           ("Step 2 — (b) Gravity is central; at perigee and apogee v is perpendicular to r:", [r"r_P = 6370 + 600 = 6970\ \mathrm{km}", r"v_A = \frac{r_P v_P}{r_A} = \frac{6970(8.00)}{8855} = 6.30\ \mathrm{km/s}"]),
           ("note", "Halving the radius doubles the speed and multiplies the tension by eight (T ∝ v²/r). A satellite is fastest at perigee and slowest at apogee ✓.")],
    answer="(a) v = 4.00 m/s; T = 1.50 N → 12.0 N; (b) v_A = 6.30 km/s", check="Colab Topic 04, Section 5 (puck on a string)")
GM, ms_, rP, rA, vP = 3.986e14, 500.0, 7.0e6, 12.0e6, 8.48e3
vA = rP*vP/rA; FA = GM*ms_/rA**2
Bp = dict(title="Satellite in an Elliptical Orbit",
    text=["A 500 kg satellite has perigee and apogee radii of 7000 km and 12 000 km, and a perigee speed of 8.48 km/s. Find:", "(a) its speed at apogee;", "(b) the gravitational force on it at apogee (GM = 3.986 × 10^{14} m³/s²)."],
    steps=[("Step 1 — (a) Central force, Eq. (4–9):", [rf"v_A = \frac{{r_P v_P}}{{r_A}} = \frac{{7000(8.48)}}{{12\,000}} = {d(vA/1000,3)}\ \mathrm{{km/s}}"]),
           ("Step 2 — (b) Eq. (4–10):", [rf"F = \frac{{GMm}}{{r_A^2}} = \frac{{3.986\times10^{{14}}(500)}}{{(12\times10^6)^2}} = {d(FA,0)}\ \mathrm N"])],
    answer=f"(a) v_A = {d(vA/1000)} km/s; (b) F = {d(FA/1000)} kN", check="Colab Topic 04, Section 5", lines=7)
B.pair("4.8", 4, A, Bp)
B.uses("4.8", ["4–9", "4–5b"], ["4–9", "4–10"])

# ===================== cards =====================
B.card("4–1", "Newton's second law", r"\sum\mathbf F = m\,\mathbf a")
B.card("4–3", "rectangular; same for y", r"\sum F_x = m\,a_x")
B.card("4–4", "friction", r"F \le \mu_s N;\quad F = \mu_k N")
B.card("4–3b", "block sliding down", r"a = g(\sin\theta - \mu_k\cos\theta)")
B.card("cable", "cable constraint (Topic 02)", r"\sum c_i\,a_i = 0")
B.card("2–5", "constant a", r"v = v_0 + a t")
B.card("2–7", "constant a", r"v^2 = v_0^2 + 2a\,\Delta x")
B.card("2–10", "relative acceleration", r"a_{B/A} = a_B - a_A")
B.card("vt", "terminal velocity", r"\sum F = 0:\ v_t = \sqrt{W/c}")
B.card("2–3a", "a = f(v)", r"t = \int \frac{dv}{a(v)}")
B.card("4–5a", "tangential", r"\sum F_t = m\frac{dv}{dt}")
B.card("4–5b", "normal, to the centre", r"\sum F_n = m\frac{v^2}{\rho}")
B.card("bank", "design speed", r"v = \sqrt{gR\tan\theta}")
B.card("4–6a", "radial", r"\sum F_r = m(\ddot r - r\dot\theta^2)")
B.card("4–6b", "transverse", r"\sum F_\theta = m(r\ddot\theta + 2\dot r\dot\theta)")
B.card("rdd", "integrate r̈ = f(r)", r"\ddot r = \dot r\,\frac{d\dot r}{dr}")
B.card("4–9", "central force", r"r_1 v_{\theta 1} = r_2 v_{\theta 2}")
B.card("4–10", "gravitation", r"F = \frac{GMm}{r^2}")

# ===================== more practice =====================
B.extra("M4.1", "Atwood machine", "Masses of 30 kg and 20 kg hang from the two ends of a light cable over a frictionless pulley. Find their acceleration and the cable tension.", "a = 1.96 m/s²; T = 235 N")
B.extra("M4.2", "Braking car", "A 1500 kg car braking uniformly stops from 90 km/h in 50 m. Find the deceleration and the braking force.", "a = 6.25 m/s²; F = 9.38 kN")
B.extra("M4.3", "Lift cage", "An 800 kg lift cage accelerates upwards at 1.5 m/s². Find the cable tension, and the reading of a scale under a 70 kg passenger.", "T = 9.05 kN; scale reads 792 N")
B.extra("M4.4", "Up and back down", "A block is launched up a 25° incline at 6 m/s (μ_k = 0.20, μ_s = 0.30). Find its deceleration going up, how far it goes, and its acceleration if it slides back.", "Up: 5.92 m/s², 3.04 m; it slides back (tan 25° > 0.30) at 2.37 m/s²")
B.extra("M4.5", "Blocks in contact", "A horizontal force of 100 N pushes a 10 kg block, which pushes a 15 kg block, on a smooth floor. Find the acceleration and the contact force between them.", "a = 4.00 m/s²; contact force 60.0 N")
B.extra("M4.6", "Linear drag", "A 5 kg body starts from rest under a net force F = 20 − 2v (N). Find its terminal velocity, v(t), and the time to reach 8 m/s.", "v_t = 10 m/s; v = 10(1 − e^{−0.4t}); t = 4.02 s")
B.extra("M4.7", "Flat curve", "Find the highest speed at which a car can take a flat curve of radius 50 m if μ_s = 0.6.", "v_max = 17.2 m/s (61.8 km/h)")
B.extra("M4.8", "Hanging strap in a bus", "A bus rounds a flat curve of radius 60 m at 15 m/s. At what angle to the vertical does a hanging strap settle?", "tan φ = v²/(gR): φ = 20.9°")
B.extra("M4.9", "Satellite in a circular orbit", "A satellite moves in a circular orbit 500 km above the Earth (R = 6370 km, GM = gR²). Find its orbital speed and its period in minutes.", "v = 7.61 km/s; period 94.5 min")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
