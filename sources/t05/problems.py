import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import mec310dyn as m

g = 9.81
B = Book("05")
d = lambda x, n=2: f"{x:.{n}f}"
rad = math.radians

# ===================== Set 1: work and energy =====================
A = dict(title="Parcel on a Warehouse Chute",
    text=["A 50 kg parcel enters a 6 m chute inclined at 30° at 1 m/s (point A). The coefficient of kinetic friction is 0.20 on the chute and 0.25 on the horizontal floor. Find:",
          "(a) the speed of the parcel at the bottom of the chute, B;", "(b) how far it slides along the floor before stopping at C."],
    fig=("fig5_2.png", 5.6, 2.26, "Figure 5–2", "Parcel on the chute AB and the floor BC"),
    steps=[("Step 1 — Work of the weight and of friction from A to B (N = mg cos 30°):", [r"U_W = 50(9.81)(6\sin 30^\circ) = 1471.5\ \mathrm J", r"U_F = -0.20(50)(9.81)\cos 30^\circ(6) = -509.7\ \mathrm J"]),
           ("Step 2 — (a) Work and energy, A to B:", [r"\tfrac12(50)(1)^2 + 1471.5 - 509.7 = \tfrac12(50)v_B^2", r"v_B = 6.28\ \mathrm{m/s}"]),
           ("Step 3 — (b) B to C on the floor (N = mg, T_C = 0):", [r"\tfrac12(50)(6.283)^2 - 0.25(50)(9.81)\,d = 0", r"d = \frac{v_B^2}{2\mu_k g} = 8.05\ \mathrm m"]),
           ("note", "With Newton's second law we would need the acceleration on each part and two kinematic equations. Work–energy gives the speed in one line ✓.")],
    answer="(a) v_B = 6.28 m/s; (b) d = 8.05 m", check="mec310dyn.speed_after(50, 1, [1471.5, -509.7]) · app: T05 → Solve")
v0, th, mk = 8.0, 20.0, 0.25
s_, c_ = math.sin(rad(th)), math.cos(rad(th)); dup = v0**2/(2*g*(s_ + mk*c_)); vback = math.sqrt(2*g*dup*(s_ - mk*c_))
Bp = dict(title="Crate Launched up a Ramp",
    text=["A crate is launched at 8 m/s up a 20° ramp (μ_s = 0.30, μ_k = 0.25). Find:", "(a) how far up the ramp it travels;", "(b) whether it slides back down, and if so its speed when it returns to the start."],
    steps=[("Step 1 — Forces that do work going up: weight and friction (N = mg cos 20°).", []),
           ("Step 2 — (a) Work and energy, start to the highest point (T₂ = 0):", [rf"\tfrac12 m(8)^2 - mg\,d\sin 20^\circ - \mu_k mg\cos 20^\circ\,d = 0", rf"d = \frac{{v_0^2}}{{2g(\sin 20^\circ + \mu_k\cos 20^\circ)}} = {d(dup,3)}\ \mathrm m"]),
           ("Step 3 — (b) Slides back if tan 20° > μ_s:", [r"\tan 20^\circ = 0.364 > 0.30 \;\Rightarrow\; \text{it slides back}"]),
           ("Step 4 — Down the same distance; friction now acts up the ramp:", [rf"0 + mg\,d\sin 20^\circ - \mu_k mg\cos 20^\circ\,d = \tfrac12 m v^2", rf"v = {d(vback,3)}\ \mathrm{{m/s}}"])],
    answer=f"(a) d = {d(dup)} m; (b) it slides back, returning at {d(vback)} m/s", check="app: T05 → Solve · Colab Topic 05, Section 2", lines=10)
B.pair("5.1", 1, A, Bp)
B.uses("5.1", ["5–7", "5–3", "fric"], ["5–7", "5–3", "fric"])

A = dict(title="Gantry Trolley Hitting a Buffer",
    text=["A 2000 kg rail-mounted trolley hits a spring buffer (k = 50 kN/m) at 1.5 m/s.", "(a) Find the maximum compression, the peak buffer force and the peak deceleration, neglecting friction.",
          "(b) Find the compression again with a constant rolling resistance of 500 N."],
    fig=("fig5_3.png", 4.8, 1.71, "Figure 5–3", "Trolley approaching the end-stop buffer"),
    steps=[("Step 1 — (a) The trolley stops at maximum compression; its kinetic energy goes into the spring:", [r"\tfrac12 m v_0^2 = \tfrac12 k x_{max}^2", r"x_{max} = v_0\sqrt{m/k} = 1.5\sqrt{2000/50\,000} = 0.300\ \mathrm m"]),
           ("Step 2 — (a) Peak force and deceleration:", [r"F_{peak} = k x_{max} = 50\,000(0.300) = 15.0\ \mathrm{kN} \qquad a_{peak} = F/m = 7.50\ \mathrm{m/s^2}"]),
           ("Step 3 — (b) Part of the energy goes into the rolling resistance:", [r"\tfrac12(2000)(1.5)^2 = \tfrac12(50\,000)x^2 + 500x", r"25\,000x^2 + 500x - 2250 = 0 \;\Rightarrow\; x = 0.290\ \mathrm m"]),
           ("note", "A 2 t trolley at walking pace produces a 15 kN buffer force. This is why end-stop buffers are sized from kinetic energy ✓.")],
    answer="(a) x = 0.300 m, F = 15.0 kN, a = 7.50 m/s²; (b) x = 0.290 m", check="mec310dyn.spring_stop(2000, 1.5, 50000, F_resist=500)")
s1 = m.spring_stop(5, 3, 2000); s2 = m.spring_stop(5, 3, 2000, F_resist=0.2*5*g)
Bp = dict(title="Block Hitting a Spring",
    text=["A 5 kg block slides at 3 m/s into a spring of stiffness 2000 N/m. Find the maximum compression and the peak spring force:", "(a) on a smooth floor;", "(b) when μ_k = 0.20."],
    steps=[("Step 1 — (a) All the kinetic energy goes into the spring:", [rf"\tfrac12(5)(3)^2 = \tfrac12(2000)x^2 \;\Rightarrow\; x = {d(s1['x_max'],3)}\ \mathrm m \qquad F = {d(s1['F_peak'],0)}\ \mathrm N"]),
           ("Step 2 — (b) Friction also works over the compression (F_r = 0.20 × 5 × 9.81 = 9.81 N):", [r"22.5 = 1000x^2 + 9.81x", rf"x = {d(s2['x_max'],3)}\ \mathrm m \qquad F = {d(s2['F_peak'],0)}\ \mathrm N"])],
    answer=f"(a) x = {d(s1['x_max'],3)} m, F = {d(s1['F_peak'],0)} N; (b) x = {d(s2['x_max'],3)} m, F = {d(s2['F_peak'],0)} N", check="mec310dyn.spring_stop(5, 3, 2000, F_resist=9.81)", lines=8)
B.pair("5.2", 1, A, Bp)
B.uses("5.2", ["5–6", "5–4", "5–7"])

U3 = 135.0; v3 = math.sqrt(2*U3/4)
A = dict(title="Pneumatic Launcher with a Varying Force",
    text=["The force of a pneumatic launcher on a 4 kg test body varies along the stroke as F = 50x − 10x² (F in N, x in m). The body starts from rest at x = 0 on a smooth guide and leaves the launcher at x = 3 m. Find:",
          "(a) the work done by the launcher;", "(b) the launch speed;", "(c) the largest force during the stroke."],
    steps=[("Step 1 — (a) Work is the area under F–x (Eq. 5–2):", [r"U = \int_0^3 (50x - 10x^2)\,dx = \left[25x^2 - \frac{10}{3}x^3\right]_0^3", r"U = 225 - 90 = 135\ \mathrm J"]),
           ("Step 2 — (b) Work and energy from rest:", [rf"0 + 135 = \tfrac12(4)v^2 \;\Rightarrow\; v = {d(v3,2)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (c) dF/dx = 0:", [r"50 - 20x = 0 \;\Rightarrow\; x = 2.5\ \mathrm m \qquad F_{max} = 62.5\ \mathrm N"]),
           ("note", "No acceleration and no time were needed: the work integral does the integration of Newton's law for us.")],
    answer=f"(a) U = 135 J; (b) v = {d(v3)} m/s; (c) F_max = 62.5 N at x = 2.5 m", check="mec310dyn.work_of_force(50*x - 10*x**2, 0, 3)")
Uw = 200*5 + 20*25; vb1 = math.sqrt(2*Uw/50); Uf = -0.2*50*g*5; vb2 = math.sqrt(2*(Uw + Uf)/50)
Bp = dict(title="Winch with a Rising Pull",
    text=["A winch pulls a 50 kg crate from rest along level rails with a force that rises as the rope tightens: F = 200 + 40x (N, x in m). Find the crate's speed after 5 m:", "(a) on smooth rails;", "(b) with μ_k = 0.20."],
    steps=[("Step 1 — (a) Work of the winch:", [rf"U = \int_0^5 (200 + 40x)\,dx = 1000 + 500 = {Uw:.0f}\ \mathrm J"]),
           ("Step 2 — (a) Work and energy:", [rf"\tfrac12(50)v^2 = 1500 \;\Rightarrow\; v = {d(vb1)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (b) Friction work over 5 m:", [rf"U_f = -0.20(50)(9.81)(5) = {d(Uf,1)}\ \mathrm J", rf"\tfrac12(50)v^2 = 1500 - 490.5 \;\Rightarrow\; v = {d(vb2)}\ \mathrm{{m/s}}"])],
    answer=f"(a) v = {d(vb1)} m/s; (b) v = {d(vb2)} m/s", check="mec310dyn.work_of_force(200 + 40*x, 0, 5) · mec310dyn.speed_after(50, 0, [1500, -490.5])", lines=8)
B.pair("5.3", 1, A, Bp)
B.uses("5.3", ["Uvar", "5–7"], ["Uvar", "fric", "5–7"])

# ===================== Set 2: systems =====================
A = dict(title="Block on a Ramp Pulled by a Hanging Block",
    text=["Block A (20 kg) rests on a 30° ramp with μ_k = 0.20. A cable over a light pulley at the top connects it to block B (30 kg), which hangs freely. The system is released from rest. Find the speed of the blocks when B has fallen 2 m."],
    fig=("fig5_4.png", 4.4, 2.28, "Figure 5–4", "A moves up the ramp as B falls"),
    steps=[("Step 1 — Work of the external forces on the system (B falls 2 m; A rises 2 sin 30° = 1 m):", [r"U = m_Bg(2) - m_Ag\sin 30^\circ(2) - \mu_k m_Ag\cos 30^\circ(2)", r"U = 588.6 - 196.2 - 68.0 = 324.4\ \mathrm J"]),
           ("Step 2 — Work and energy for both blocks together:", [r"0 + 324.4 = \tfrac12(50)v^2 \;\Rightarrow\; v = 3.60\ \mathrm{m/s}"]),
           ("note", "v² = 2a(2) gives a = 3.24 m/s², the same as ΣF = ma gave in Topic 04 (Your Turn 4.2). The cable tension does no net work on the system ✓.")],
    answer="v = 3.60 m/s", check="mec310dyn.speed_after(50, 0, [588.6, -196.2, -68.0])")
Ua = 10*g*1.5; va = math.sqrt(2*Ua/50); aa = va**2/(2*1.5)
Bp = dict(title="Atwood Machine by Energy",
    text=["Masses of 30 kg and 20 kg hang over a light frictionless pulley and are released from rest. Find:", "(a) their speed when they have moved 1.5 m;", "(b) their acceleration, from v² = 2as. Compare with ΣF = ma."],
    steps=[("Step 1 — (a) Net work of the weights (30 kg falls, 20 kg rises):", [rf"U = (30 - 20)(9.81)(1.5) = {d(Ua,1)}\ \mathrm J"]),
           ("Step 2 — Both masses move at the same speed:", [rf"\tfrac12(30 + 20)v^2 = {d(Ua,1)} \;\Rightarrow\; v = {d(va,3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (b) Constant acceleration:", [rf"a = \frac{{v^2}}{{2s}} = {d(aa,3)}\ \mathrm{{m/s^2}} = \frac{{(30 - 20)g}}{{50}}\ \checkmark"])],
    answer=f"(a) v = {d(va)} m/s; (b) a = {d(aa)} m/s²", check="mec310dyn.speed_after(50, 0, [147.15])", lines=7)
B.pair("5.4", 2, A, Bp)
B.uses("5.4", ["5–3", "fric", "5–7"], ["5–3", "5–7", "2–7"])

# ===================== Set 3: power =====================
A = dict(title="Container Crane Hoist",
    text=["A ship-to-shore crane hoists a 30 t container at a steady 1.2 m/s. The hoist drive has an efficiency of 0.85.", "(a) Find the power delivered to the container and the electrical power drawn.",
          "(b) During start-up the container accelerates upwards at 0.3 m/s². Find the power at 0.6 m/s and at the end of the acceleration (1.2 m/s)."],
    steps=[("Step 1 — (a) Constant speed: tension = weight:", [r"P = Tv = mgv = 30\,000(9.81)(1.2) = 353\ \mathrm{kW}", r"P_{in} = \frac{353}{0.85} = 415\ \mathrm{kW}"]),
           ("Step 2 — (b) Accelerating: ΣF = ma gives the tension; P = Tv:", [r"T = m(g + a) = 30\,000(10.11) = 303.3\ \mathrm{kN}", r"P = 182\ \mathrm{kW}\ (v = 0.6) \qquad P = 364\ \mathrm{kW}\ (v = 1.2)"]),
           ("note", "The motor must be sized for the peak (364 kW at the hook, 428 kW electrical), not for the steady hoist ✓.")],
    fig=("fig5_5.png", 5.6, 2.33, "Figure 5–5", "Hoist power through a lift: the peak comes at the end of the acceleration"),
    answer="(a) 353 kW; 415 kW drawn; (b) 182 kW and 364 kW (428 kW electrical)", check="Colab Topic 05, Section 5 (hoist power over a lift cycle)")
mc, vc = 1500.0, 25.0; sa = 0.06/math.sqrt(1 + 0.06**2); Fc = mc*g*sa + 600; Pc = Fc*vc
Bp = dict(title="Car Climbing a Hill",
    text=["A 1500 kg car climbs a 6% grade (6 m rise per 100 m horizontal) at a steady 90 km/h against rolling and air resistance of 600 N. Find:", "(a) the power delivered to the wheels;", "(b) the engine power if the drivetrain efficiency is 0.85."],
    steps=[("Step 1 — Steady speed: the driving force balances weight component plus resistance:", [rf"\sin\alpha = \frac{{6}}{{\sqrt{{100^2 + 6^2}}}} = {d(sa,4)}", rf"F = 1500(9.81)({d(sa,4)}) + 600 = {d(Fc,0)}\ \mathrm N"]),
           ("Step 2 — (a) P = Fv with v = 90/3.6 = 25 m/s:", [rf"P = {d(Fc,0)}(25) = {d(Pc/1000,1)}\ \mathrm{{kW}}"]),
           ("Step 3 — (b) Efficiency:", [rf"P_{{engine}} = \frac{{{d(Pc/1000,1)}}}{{0.85}} = {d(Pc/850,1)}\ \mathrm{{kW}}"])],
    answer=f"(a) P = {d(Pc/1000,1)} kW; (b) {d(Pc/850,1)} kW", check="app: T05 → Solve", lines=7)
B.pair("5.5", 3, A, Bp)
B.uses("5.5", ["5–8", "4–1", "eta"])

# ===================== Set 4: conservation of energy =====================
A = dict(title="Collar on a Vertical Rod with a Spring",
    text=["A 2 kg collar slides on a smooth vertical rod. It is attached to a spring (k = 300 N/m, free length 0.4 m) anchored 0.4 m from the rod. The collar is released from rest at A, level with the anchor, and slides down 0.3 m to B. Find its speed at B."],
    fig=("fig5_6.png", 6.0, 2.64, "Figure 5–6", "The collar between A and B, and the energy accounts at A and B"),
    steps=[("Step 1 — Energy at A (datum through B); the spring is at its free length:", [r"T_A = 0 \qquad V_{g,A} = 2(9.81)(0.3) = 5.886\ \mathrm J \qquad V_{e,A} = 0"]),
           ("Step 2 — Energy at B:", [r"\text{spring length } \sqrt{0.4^2 + 0.3^2} = 0.5\ \mathrm m,\ x = 0.1\ \mathrm m", r"V_{e,B} = \tfrac12(300)(0.1)^2 = 1.50\ \mathrm J"]),
           ("Step 3 — Conservation of energy (smooth rod: the normal force does no work):", [r"0 + 5.886 + 0 = \tfrac12(2)v_B^2 + 0 + 1.50 \;\Rightarrow\; v_B = 2.09\ \mathrm{m/s}"])],
    answer="v_B = 2.09 m/s", check="Colab Topic 05, Section 6 (collar energy curves)")
L1 = math.hypot(0.5, 0.5); xs = L1 - 0.5; vh = math.sqrt(200*xs**2/3)
Bp = dict(title="Collar on a Horizontal Rod with a Spring",
    text=["A 3 kg collar slides on a smooth horizontal rod. A spring (k = 200 N/m, free length 0.5 m) connects it to an anchor 0.5 m from the rod. The collar is released from rest 0.5 m along the rod from the point nearest the anchor. Find its speed as it passes that nearest point."],
    steps=[("Step 1 — Position 1: spring length and deflection:", [rf"\sqrt{{0.5^2 + 0.5^2}} = {d(L1,4)}\ \mathrm m \qquad x_1 = {d(xs,4)}\ \mathrm m", rf"V_{{e,1}} = \tfrac12(200)({d(xs,4)})^2 = {d(100*xs**2,3)}\ \mathrm J"]),
           ("Step 2 — Position 2 (nearest point): spring at its free length, V_e,2 = 0. The rod is horizontal, so V_g does not change.", []),
           ("Step 3 — Conservation:", [rf"0 + {d(100*xs**2,3)} = \tfrac12(3)v^2 \;\Rightarrow\; v = {d(vh,3)}\ \mathrm{{m/s}}"])],
    answer=f"spring stretch {d(xs,3)} m; v = {d(vh)} m/s", check="Colab Topic 05, Section 6", lines=8)
B.pair("5.6", 4, A, Bp)
B.uses("5.6", ["5–9a", "5–9b", "5–10"], ["5–9b", "5–10"])

A = dict(title="Swinging Container Revisited",
    text=["In Illustrative Problem 4.5 the 20 t container on a 12 m cable was moving at 1.2 m/s with the cable at 20° to the vertical, and we were given its speed at the bottom.", "(a) Find that speed from energy.", "(b) Find the largest angle of the swing."],
    steps=[("Step 1 — (a) The tension is always perpendicular to the path, so it does no work; only gravity works:", [r"\tfrac12 mv_1^2 + mgL(1 - \cos 20^\circ) = \tfrac12 mv_2^2", r"v_2 = \sqrt{1.2^2 + 2(9.81)(12)(0.0603)} = 3.95\ \mathrm{m/s}"]),
           ("Step 2 — (b) At the end of the swing the speed is zero:", [r"\cos\theta_{max} = 1 - \frac{v_2^2}{2gL} = 1 - \frac{15.64}{235.4} \;\Rightarrow\; \theta_{max} = 21.0^\circ"]),
           ("note", "Energy gives the speed; ΣF_n = mv²/L then gives the tension (222 kN). Energy and Newton's law work together ✓.")],
    answer="(a) v = 3.95 m/s; (b) θ_max = 21.0°", check="app: T05 → Simulate")
R, mb = 0.4, 0.2; h = 2.5*R; N = 6*mb*g
Bp = dict(title="Ball in a Vertical Loop",
    text=["A 0.2 kg ball is released from rest on a smooth track and enters a vertical loop of radius 0.4 m. Find:", "(a) the smallest release height, above the bottom of the loop, for the ball to stay on the track at the top;", "(b) the normal force at the bottom of the loop for that height."],
    steps=[("Step 1 — Top of the loop: just in contact when N = 0 (ΣF_n = mv²/R):", [r"mg = m\frac{v_{top}^2}{R} \;\Rightarrow\; v_{top}^2 = gR"]),
           ("Step 2 — (a) Energy, release (height h) to the top (height 2R):", [r"mgh = mg(2R) + \tfrac12 m(gR) \;\Rightarrow\; h = 2.5R = 1.00\ \mathrm m"]),
           ("Step 3 — (b) Bottom: v² = 2gh = 5gR:", [rf"N - mg = m\frac{{5gR}}{{R}} \;\Rightarrow\; N = 6mg = {d(N)}\ \mathrm N"])],
    answer=f"(a) h = 2.5R = 1.00 m; (b) N = 6mg = {d(N)} N", check="Colab Topic 05, Section 6 (vertical loop)", lines=8)
B.pair("5.7", 4, A, Bp)
B.uses("5.7", ["5–9a", "5–10", "4–5b"])

A = dict(title="Satellite Speeds and Escape Velocity",
    text=["(a) Use energy to check the apogee speed of the satellite in Illustrative Problem 4.8(b): perigee 6970 km at 8.00 km/s, apogee 8855 km (GM = 398 600 km³/s²).", "(b) Find the escape velocity from the Earth's surface."],
    steps=[("Step 1 — (a) Conservation of energy with V_g = −GMm/r:", [r"\tfrac12 mv_P^2 - \frac{GMm}{r_P} = \tfrac12 mv_A^2 - \frac{GMm}{r_A}", r"v_A = \sqrt{8.00^2 + 2(398\,600)\left(\frac{1}{8855} - \frac{1}{6970}\right)} = 6.30\ \mathrm{km/s}"]),
           ("Step 2 — (b) Escape: the spacecraft just reaches r → ∞ with zero speed:", [r"v_{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2gR} = \sqrt{2(9.81)(6.37\times10^6)} = 11.2\ \mathrm{km/s}"]),
           ("note", "Energy and angular momentum give the same 6.30 km/s. Two independent principles agree ✓.")],
    answer="(a) v_A = 6.30 km/s; (b) v_esc = 11.2 km/s", check="Colab Topic 05, Section 7")
GM = 398600.0; vA = math.sqrt(8.48**2 + 2*GM*(1/12000 - 1/7000)); vesc = math.sqrt(2*GM/7000)
Bp = dict(title="Satellite by Energy",
    text=["A satellite has perigee and apogee radii of 7000 km and 12 000 km and a perigee speed of 8.48 km/s (GM = 398 600 km³/s²).", "(a) Find the apogee speed by energy and compare with Your Turn 4.8.", "(b) What is the escape speed at perigee?"],
    steps=[("Step 1 — (a) Conservation of energy:", [rf"v_A = \sqrt{{8.48^2 + 2(398\,600)\left(\frac{{1}}{{12\,000}} - \frac{{1}}{{7000}}\right)}} = {d(vA,3)}\ \mathrm{{km/s}}"]),
           ("Step 2 — (b) Escape from r_P:", [rf"v_{{esc}} = \sqrt{{\frac{{2(398\,600)}}{{7000}}}} = {d(vesc,2)}\ \mathrm{{km/s}}"])],
    answer=f"(a) v_A = {d(vA)} km/s (same as by angular momentum); (b) v_esc = {d(vesc,1)} km/s", check="Colab Topic 05, Section 7", lines=7)
B.pair("5.8", 4, A, Bp)
B.uses("5.8", ["5–9c", "5–10"])

# ===================== cards =====================
B.card("5–2", "constant force", r"U = F\cos\alpha\,\Delta s")
B.card("Uvar", "varying force", r"U = \int_{x_1}^{x_2} F\,dx")
B.card("5–3", "weight (y up)", r"U = -W\,\Delta y")
B.card("5–4", "spring", r"U = -\tfrac12 k(x_2^2 - x_1^2)")
B.card("fric", "kinetic friction", r"U = -\mu_k N\,s")
B.card("5–6", "kinetic energy", r"T = \tfrac12 m v^2")
B.card("5–7", "work and energy", r"T_1 + U_{1\to2} = T_2")
B.card("2–7", "constant a", r"v^2 = 2a\,s")
B.card("5–8", "power", r"P = F\,v")
B.card("4–1", "steady speed", r"\sum F = 0")
B.card("eta", "efficiency", r"\eta = P_{out}/P_{in}")
B.card("5–9a", "gravity", r"V_g = W y")
B.card("5–9b", "spring", r"V_e = \tfrac12 k x^2")
B.card("5–9c", "gravitation", r"V_g = -\frac{GMm}{r}")
B.card("5–10", "conservation", r"T_1 + V_1 = T_2 + V_2")
B.card("4–5b", "normal direction", r"\sum F_n = m\frac{v^2}{\rho}")

# ===================== more practice =====================
B.extra("M5.1", "Braking distance", "A car locks its wheels at 20 m/s on a road with μ_k = 0.70. Find the stopping distance (a) on level road and (b) going down a 5° slope.", "(a) 29.1 m; (b) 33.4 m")
B.extra("M5.2", "Hoisting a container", "Find the work done by a crane lifting a 2 t container 25 m at constant speed. What is the work of gravity?", "U_crane = 491 kJ; U_gravity = −491 kJ")
B.extra("M5.3", "Stretching a spring", "How much work is needed to stretch a spring (k = 800 N/m) from a deflection of 0.05 m to 0.20 m?", "15.0 J")
B.extra("M5.4", "Stone thrown down", "A stone is thrown vertically downwards at 5 m/s from a 20 m quay wall. Find its speed as it reaches the water.", "20.4 m/s")
B.extra("M5.5", "Pushed block", "A 10 kg block starts from rest and is pushed 5 m across a floor (μ_k = 0.30) by a constant 100 N horizontal force. Find the total work and the final speed.", "U = 353 J; v = 8.40 m/s")
B.extra("M5.6", "Lift with counterweight", "A 1200 kg lift cage with a 900 kg counterweight rises at a constant 2 m/s. Find the motor output power, and the input if the drive is 80% efficient.", "5.89 kW output; 7.36 kW input")
B.extra("M5.7", "Pendulum", "A 0.5 kg bob on a 1.5 m string is released from rest at 60° to the vertical. Find its speed and the string tension at the bottom.", "v = 3.84 m/s; T = 9.81 N (= 2mg)")
B.extra("M5.8", "Escape from orbit", "Find the escape velocity of a spacecraft at 500 km altitude (R = 6370 km, GM = gR²).", "v_esc = 10.8 km/s")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
