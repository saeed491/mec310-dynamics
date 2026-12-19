import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import mec310dyn as m

g = 9.81
B = Book("06")
d = lambda x, n=2: f"{x:.{n}f}"
rad, deg = math.radians, math.degrees

# ===================== Set 1: impulse and momentum =====================
A = dict(title="Tug Stopping a Ship",
    text=["A 40 000 t ship drifts towards a berth at 2.0 m/s. A tug pushes against it with a constant 400 kN. Neglecting water resistance, find:", "(a) the time to stop the ship;", "(b) the distance it travels, and check (b) with work and energy."],
    steps=[("Step 1 — (a) Impulse and momentum along the motion:", [r"m v_1 - F t = m v_2:\quad 4\times10^7(2) - 4\times10^5\,t = 0", r"t = 200\ \mathrm s"]),
           ("Step 2 — (b) Constant deceleration, so the average speed is 1 m/s:", [r"d = \tfrac12(2 + 0)(200) = 200\ \mathrm m", r"\text{check: } F d = 8.0\times10^7\ \mathrm J = \tfrac12 m v_1^2\ \checkmark"]),
           ("note", "Momentum gives the time; energy gives the distance. Both agree because they come from the same law ✓.")],
    answer="(a) t = 200 s; (b) d = 200 m", check="mec310dyn.impulse_of_force(-4e5, 0, 200) · app: T06 → Solve")
Ik = 0.45*25; Fk = Ik/0.01; Fc = 1200*(100/3.6)/8
Bp = dict(title="Kick and Launch",
    text=["(a) A 0.45 kg ball at rest is kicked to 25 m/s; the contact lasts 0.01 s. Find the impulse and the average force.", "(b) A 1200 kg car accelerates from rest to 100 km/h in 8 s. Find the average net force."],
    steps=[("Step 1 — (a) Impulse = change of momentum:", [rf"\mathrm{{Imp}} = 0.45(25) - 0 = {d(Ik)}\ \mathrm{{N\cdot s}} \qquad F_{{avg}} = \frac{{{d(Ik)}}}{{0.01}} = {d(Fk/1000,3)}\ \mathrm{{kN}}"]),
           ("Step 2 — (b) Same principle, longer time:", [rf"F_{{avg}} = \frac{{1200(100/3.6)}}{{8}} = {d(Fc/1000,2)}\ \mathrm{{kN}}"])],
    answer=f"(a) {d(Ik,2)} N·s, {d(Fk/1000,3)} kN; (b) {d(Fc/1000,2)} kN", check="app: T06 → Solve", lines=6)
B.pair("6.1", 1, A, Bp)
B.uses("6.1", ["6–2", "5–7"], ["6–2", "favg"])

A = dict(title="Crate Pushed by a Growing Force",
    text=["A 20 kg crate rests on a floor (μ_s = 0.40, μ_k = 0.30). A horizontal force P = 25t (N, t in s) is applied from t = 0. Find the speed of the crate at t = 6 s."],
    fig=("fig6_2.png", 6.0, 2.27, "Figure 6–2", "The crate does not move until P exceeds μ_s mg"),
    steps=[("Step 1 — It cannot move until P overcomes static friction:", [r"25t = \mu_s mg = 0.4(20)(9.81) = 78.48\ \mathrm N \;\Rightarrow\; t_1 = 3.14\ \mathrm s"]),
           ("Step 2 — Impulse and momentum from 3.14 s to 6 s (kinetic friction):", [r"0 + \int_{3.14}^{6}\left(25t - 0.3(20)(9.81)\right)dt = 20\,v_2", r"326.8 - 168.4 = 20v_2 \;\Rightarrow\; v_2 = 7.92\ \mathrm{m/s}"]),
           ("note", "Integrating from t = 0 would wrongly count the impulse before the crate moves ✓.")],
    answer="v = 7.92 m/s at t = 6 s (it starts moving at 3.14 s)", check="mec310dyn.impulse_of_force(25*t - 58.86, 3.1392, 6) · Colab Topic 06, Section 2")
Ip = m.impulse_of_force(60*m.sp.sin(m.sp.pi*m.t/0.05), 0, 0.05); vp = (0.2*3 - Ip)/0.2
Bp = dict(title="Puck Hit by a Half-Sine Pulse",
    text=["A 0.2 kg puck moving at 3 m/s is hit head-on by a force F = 60 sin(πt/0.05) N that acts for 0.05 s against its motion. Find the impulse and the puck's velocity afterwards."],
    steps=[("Step 1 — Impulse = area under F–t:", [rf"\int_0^{{0.05}} 60\sin\frac{{\pi t}}{{0.05}}\,dt = \frac{{60(2)(0.05)}}{{\pi}} = {d(Ip,3)}\ \mathrm{{N\cdot s}}"]),
           ("Step 2 — Impulse and momentum, + in the original direction:", [rf"0.2(3) - {d(Ip,3)} = 0.2\,v_2 \;\Rightarrow\; v_2 = {d(vp)}\ \mathrm{{m/s}}"]),
           ("note", "The negative sign means the puck now moves the other way.")],
    answer=f"Imp = {d(Ip)} N·s; v = −{d(-vp)} m/s (reversed)", check="mec310dyn.impulse_of_force(60*sp.sin(sp.pi*t/0.05), 0, 0.05)", lines=7)
B.pair("6.2", 1, A, Bp)
B.uses("6.2", ["6–1", "6–2", "ff"], ["6–1", "6–2"])

A = dict(title="Average Force in a Collision",
    text=["A 1500 kg car hits a rigid barrier at 50 km/h and rebounds at 5 km/h. The contact lasts 0.12 s. Find the average force on the car."],
    steps=[("Step 1 — Impulse and momentum (+ towards the barrier):", [r"1500(13.89) - F_{avg}(0.12) = 1500(-1.389)"]),
           ("Step 2 — Solve:", [r"F_{avg} = \frac{1500(13.89 + 1.389)}{0.12} = 191\ \mathrm{kN} \approx 13\,W"]),
           ("note", "A force of 13 times the car's weight acts for 0.12 s. Impulsive forces dwarf the weight, which is why we neglect non-impulsive forces during impacts ✓.")],
    answer="F_avg = 191 kN (about 13 times the weight)", check="app: T06 → Solve")
ms, vs = 5.0e6, 0.30; Is = ms*vs
Bp = dict(title="Ship Berthing on a Fender",
    text=["A 5000 t ship approaches a berth at 0.30 m/s and is brought to rest by a rubber fender.", "(a) Find the average fender force if the stop takes 4.0 s.", "(b) Repeat if a stiffer fender stops the ship in 1.2 s. Which fender would you choose for the quay?"],
    steps=[("Step 1 — The impulse is the same for both fenders:", [rf"\mathrm{{Imp}} = m v_1 = 5\times10^6(0.30) = {d(Is/1e6,2)}\times10^6\ \mathrm{{N\cdot s}}"]),
           ("Step 2 — (a) and (b):", [rf"F_{{avg}} = \frac{{1.5\times10^6}}{{4.0}} = {d(Is/4/1000,0)}\ \mathrm{{kN}} \qquad F_{{avg}} = \frac{{1.5\times10^6}}{{1.2}} = {d(Is/1.2/1e6,2)}\ \mathrm{{MN}}"]),
           ("note", "The softer fender spreads the same impulse over a longer time, so the quay and the hull see a third of the force (the Port Machinery project uses this idea).")],
    answer=f"(a) {d(Is/4/1000,0)} kN; (b) {d(Is/1.2/1e6,2)} MN — the softer fender", check="app: T06 → Solve", lines=6)
B.pair("6.3", 1, A, Bp)
B.uses("6.3", ["6–2", "favg"])

# ===================== Set 2: conservation of momentum =====================
A = dict(title="Pallet Dropped onto a Moving Wagon",
    text=["A 2 t pallet is lowered quickly onto a 6 t flatbed wagon rolling at 1.5 m/s. The pallet has no horizontal velocity before it lands and does not slide once the wagon has carried it along. Find the final speed and the energy lost."],
    fig=("fig6_3.png", 4.6, 1.95, "Figure 6–3", "The pallet has no horizontal momentum before it lands"),
    steps=[("Step 1 — Horizontal momentum is conserved (the vertical impulse comes from the rails):", [r"6000(1.5) + 2000(0) = 8000\,v \;\Rightarrow\; v = 1.125\ \mathrm{m/s}"]),
           ("Step 2 — Energy lost to friction between the pallet and the deck:", [r"\Delta T = \tfrac12(6000)(1.5)^2 - \tfrac12(8000)(1.125)^2", r"\Delta T = 6750 - 5063 = 1688\ \mathrm J\ \text{lost}"])],
    answer="v = 1.125 m/s; 1.69 kJ lost (25%)", check="mec310dyn.direct_impact(6000, 1.5, 2000, 0, 0)")
Bp = dict(title="Clay Ball Sticking to a Block",
    text=["A 0.5 kg clay ball at 10 m/s hits and sticks to a 2 kg block at rest on a smooth floor. Find the common velocity and the percentage of kinetic energy lost."],
    steps=[("Step 1 — Momentum:", [r"0.5(10) + 0 = 2.5\,v \;\Rightarrow\; v = 2.00\ \mathrm{m/s}"]),
           ("Step 2 — Energy before and after:", [r"T_1 = \tfrac12(0.5)(10)^2 = 25.0\ \mathrm J \qquad T_2 = \tfrac12(2.5)(2)^2 = 5.00\ \mathrm J", r"\text{lost: } 20.0\ \mathrm J = 80\%"])],
    answer="v = 2.00 m/s; 80% of the kinetic energy is lost", check="mec310dyn.direct_impact(0.5, 10, 2, 0, 0)", lines=6)
B.pair("6.4", 2, A, Bp)
B.uses("6.4", ["6–4", "dT"])

# ===================== Set 3: direct central impact =====================
A = dict(title="Head-on Impact of Two Balls",
    text=["A 2.0 kg ball A moving at 6 m/s hits a 3.0 kg ball B moving at 2 m/s in the opposite direction. The coefficient of restitution is 0.60.", "(a) Find the velocities after the impact and the energy lost.", "(b) A drop test on the same steel gives a rebound from 2.0 m to 1.2 m. What is e?"],
    fig=("fig6_4.png", 4.8, 2.49, "Figure 6–4", "Both balls reverse direction"),
    steps=[("Step 1 — Momentum (+ to the right):", [r"2(6) + 3(-2) = 2v_A' + 3v_B' \;\Rightarrow\; 2v_A' + 3v_B' = 6"]),
           ("Step 2 — Restitution:", [r"v_B' - v_A' = 0.6\,[6 - (-2)] = 4.8"]),
           ("Step 3 — Solve, and compare kinetic energies:", [r"v_A' = -1.68\ \mathrm{m/s} \qquad v_B' = +3.12\ \mathrm{m/s}", r"T_1 = 42.0\ \mathrm J,\ T_2 = 17.4\ \mathrm J,\ \text{loss} = 24.6\ \mathrm J"]),
           ("Step 4 — (b) Drop test:", [r"e = \sqrt{1.2/2.0} = 0.775"]),
           ("note", "With e = 1 the loss would be zero (v_A′ = −3.6, v_B′ = 4.4 m/s); with e = 0 both move at 1.2 m/s and 38.4 J is lost ✓.")],
    answer="(a) v_A′ = −1.68 m/s, v_B′ = 3.12 m/s, 24.6 J lost; (b) e = 0.775", check="mec310dyn.direct_impact(2, 6, 3, -2, 0.6)")
r5 = m.direct_impact(3, 5, 2, 0, 0.5); e2 = math.sqrt(1.92/3); h3 = e2**2*1.92
Bp = dict(title="Impact on a Ball at Rest; Drop Test",
    text=["(a) A 3 kg ball at 5 m/s strikes a 2 kg ball at rest; e = 0.5. Find both velocities after the impact and the energy lost.", "(b) A ball dropped from 3 m rebounds to 1.92 m. Find e and the height of the second rebound."],
    steps=[("Step 1 — (a) Momentum and restitution:", [r"3(5) = 3v_A' + 2v_B' \qquad v_B' - v_A' = 0.5(5 - 0) = 2.5"]),
           ("Step 2 — Solve:", [rf"v_A' = {d(r5['vA2'])}\ \mathrm{{m/s}} \qquad v_B' = {d(r5['vB2'])}\ \mathrm{{m/s}}", rf"\text{{lost: }} \tfrac12(3)(5)^2 - \tfrac12(3)({d(r5['vA2'])})^2 - \tfrac12(2)({d(r5['vB2'])})^2 = {d(r5['T_loss'])}\ \mathrm J"]),
           ("Step 3 — (b) Drop test, Eq. (6–7); each rebound height is e² times the previous one:", [rf"e = \sqrt{{1.92/3}} = {d(e2,3)} \qquad h_3 = e^2(1.92) = {d(h3,2)}\ \mathrm m"])],
    answer=f"(a) v_A′ = {d(r5['vA2'])} m/s, v_B′ = {d(r5['vB2'])} m/s, {d(r5['T_loss'],2)} J lost; (b) e = {d(e2,3)}, second rebound {d(h3)} m", check="mec310dyn.direct_impact(3, 5, 2, 0, 0.5)", lines=8)
B.pair("6.5", 3, A, Bp)
B.uses("6.5", ["6–5", "6–6", "6–7"])

# ===================== Set 4: oblique impact =====================
A = dict(title="Two Equal Spheres",
    text=["A 0.2 kg sphere A moving at 4 m/s at 30° to the line of centres strikes an identical sphere B at rest. The spheres are smooth and e = 0.8. Find the velocities of both after the impact."],
    fig=("fig6_5.png", 4.8, 2.49, "Figure 6–5", "B moves off along n; A keeps its tangential velocity"),
    steps=[("Step 1 — Components:", [r"(v_A)_n = 4\cos 30^\circ = 3.464 \qquad (v_A)_t = 4\sin 30^\circ = 2.000"]),
           ("Step 2 — Along n, momentum and restitution; t-components unchanged:", [r"0.2(3.464) = 0.2(v_A')_n + 0.2(v_B')_n", r"(v_B')_n - (v_A')_n = 0.8(3.464)"]),
           ("Step 3 — Solve and combine:", [r"(v_A')_n = 0.346 \qquad (v_B')_n = 3.118", r"v_A' = \sqrt{0.346^2 + 2.000^2} = 2.03\ \mathrm{m/s}\ \text{at } 80.2^\circ \text{ to } n", r"v_B' = 3.12\ \mathrm{m/s}\ \text{along } n"]),
           ("note", "B can only move along n, because the only impulse on it is along n ✓.")],
    answer="v_A′ = 2.03 m/s at 80.2° to n; v_B′ = 3.12 m/s along n", check="mec310dyn.oblique_impact(0.2, 4, 30, 0.2, 0, 0, 0.8)")
r6 = m.oblique_impact(0.3, 5, 45, 0.5, 0, 0, 0.9)
An, At = 5*math.cos(rad(45)), 5*math.sin(rad(45)); rr = m.direct_impact(0.3, An, 0.5, 0, 0.9)
Bp = dict(title="Unequal Spheres at 45°",
    text=["A 0.3 kg sphere A moving at 5 m/s at 45° to the line of centres strikes a 0.5 kg sphere B at rest. The spheres are smooth and e = 0.9. Find the speed and direction of each sphere after the impact, and the energy lost."],
    steps=[("Step 1 — Components:", [rf"(v_A)_n = (v_A)_t = 5\cos 45^\circ = {d(An,3)}\ \mathrm{{m/s}}"]),
           ("Step 2 — Along n:", [rf"0.3({d(An,3)}) = 0.3(v_A')_n + 0.5(v_B')_n \qquad (v_B')_n - (v_A')_n = 0.9({d(An,3)})"]),
           ("Step 3 — Solve:", [rf"(v_A')_n = {d(rr['vA2'],3)} \qquad (v_B')_n = {d(rr['vB2'],3)}"]),
           ("Step 4 — Combine with the unchanged t-components:", [rf"v_A' = \sqrt{{({d(rr['vA2'],3)})^2 + {d(At,3)}^2}} = {d(r6['vA2'],2)}\ \mathrm{{m/s}}\ \text{{at }} {d(r6['angA2_deg'],1)}^\circ \text{{ to }} n", rf"v_B' = {d(r6['vB2'],2)}\ \mathrm{{m/s}}\ \text{{along }} n \qquad \text{{lost: }} {d(r6['T_loss'],3)}\ \mathrm J"]),
           ("note", "An angle over 90° means A's normal velocity has reversed: it bounces back slightly while keeping its sideways velocity.")],
    answer=f"v_A′ = {d(r6['vA2'])} m/s at {d(r6['angA2_deg'],1)}° to n; v_B′ = {d(r6['vB2'])} m/s along n; {d(r6['T_loss'],3)} J lost", check="mec310dyn.oblique_impact(0.3, 5, 45, 0.5, 0, 0, 0.9)", lines=9)
B.pair("6.6", 4, A, Bp)
B.uses("6.6", ["6–8t", "6–5", "6–6"])

A = dict(title="Ball Bouncing off a Smooth Deck",
    text=["A ball hits a smooth deck at 10 m/s, 40° to the deck. With e = 0.6, find its speed and direction after the bounce."],
    fig=("fig6_6.png", 6.0, 2.27, "Figure 6–6", "(a) The bounce flattens the path. (b) Each rebound height is e² times the previous one"),
    steps=[("Step 1 — Tangential component unchanged; normal component reversed and scaled by e:", [r"v_t' = 10\cos 40^\circ = 7.660 \qquad v_n' = 0.6(10\sin 40^\circ) = 3.857", r"v' = 8.58\ \mathrm{m/s}\ \text{at } 26.7^\circ \text{ to the deck}"])],
    answer="v′ = 8.58 m/s at 26.7° to the deck", check="mec310dyn.oblique_impact(1, 10, 50, 1e9, 0, 0, 0.6) · angles are measured from the normal n")
vt7, vn7 = 8*math.cos(rad(30)), 0.7*8*math.sin(rad(30)); v7 = math.hypot(vt7, vn7); a7 = deg(math.atan2(vn7, vt7))
Bp = dict(title="Bounce off the Floor",
    text=["A ball strikes a smooth floor at 8 m/s, 30° below the horizontal; e = 0.7. Find the rebound speed and angle."],
    steps=[("Step 1 — Components:", [rf"v_t = 8\cos 30^\circ = {d(vt7,3)} \qquad v_n = 8\sin 30^\circ = 4.000"]),
           ("Step 2 — After the bounce:", [rf"v_t' = {d(vt7,3)} \qquad v_n' = 0.7(4.000) = 2.800", rf"v' = {d(v7,2)}\ \mathrm{{m/s}}\ \text{{at }} {d(a7,1)}^\circ\ \text{{above the floor}}"])],
    answer=f"v′ = {d(v7)} m/s at {d(a7,1)}° above the floor", check="mec310dyn.oblique_impact(1, 8, 60, 1e9, 0, 0, 0.7)", lines=6)
B.pair("6.7", 4, A, Bp)
B.uses("6.7", ["6–8t", "6–8n"])

# ===================== Set 5: several principles =====================
A = dict(title="Pile Driver for a Quay Wall",
    text=["A 500 kg hammer falls 2 m onto a 100 kg pile and does not rebound (e = 0). The ground resists with an average force of 150 kN. Find how far one blow drives the pile."],
    fig=("fig6_7.png", 6.0, 2.45, "Figure 6–7", "Three stages, three principles"),
    steps=[("Step 1 — Fall (energy):", [r"v_H = \sqrt{2g(2)} = 6.26\ \mathrm{m/s}"]),
           ("Step 2 — Impact (momentum, e = 0):", [r"500(6.264) = 600\,v \;\Rightarrow\; v = 5.22\ \mathrm{m/s}", r"\text{lost: } 1.64\ \mathrm{kJ}"]),
           ("Step 3 — Penetration (work and energy), hammer and pile together:", [r"\tfrac12(600)(5.220)^2 + 600(9.81)d - 150\,000\,d = 0", r"d = 0.0567\ \mathrm m"]),
           ("note", "Using energy straight through the impact would ignore the 1.64 kJ lost in it and overestimate the set by 20% ✓.")],
    answer="d = 56.7 mm per blow", check="Colab Topic 06, Section 7 (pile driver in three stages)")
vh = math.sqrt(2*g*1.5); vc = 800*vh/1000; dd = 0.5*1000*vc**2/(250000 - 1000*g)
Bp = dict(title="Heavier Pile Driver",
    text=["An 800 kg hammer falls 1.5 m onto a 200 kg pile (e = 0). The ground resists with 250 kN. How far does one blow drive the pile, and how much energy is lost in the impact?"],
    steps=[("Step 1 — Fall:", [rf"v_H = \sqrt{{2(9.81)(1.5)}} = {d(vh,3)}\ \mathrm{{m/s}}"]),
           ("Step 2 — Impact:", [rf"800({d(vh,3)}) = 1000\,v \;\Rightarrow\; v = {d(vc,3)}\ \mathrm{{m/s}}", rf"\text{{lost: }} \tfrac12(800)({d(vh,3)})^2 - \tfrac12(1000)({d(vc,3)})^2 = {d((0.5*800*vh**2 - 0.5*1000*vc**2)/1000,2)}\ \mathrm{{kJ}}"]),
           ("Step 3 — Penetration:", [rf"\tfrac12(1000)({d(vc,3)})^2 + 1000(9.81)d - 250\,000\,d = 0 \;\Rightarrow\; d = {d(dd*1000,1)}\ \mathrm{{mm}}"])],
    answer=f"d = {d(dd*1000,1)} mm; {d((0.5*800*vh**2 - 0.5*1000*vc**2)/1000,2)} kJ lost in the impact", check="mec310dyn.direct_impact(800, 5.425, 200, 0, 0)", lines=8)
B.pair("6.8", 5, A, Bp)
B.uses("6.8", ["fall", "6–4", "5–11"])

# ===================== cards =====================
B.card("6–1", "impulse", r"\mathrm{Imp} = \int F\,dt")
B.card("6–2", "impulse and momentum", r"m v_1 + \sum\mathrm{Imp} = m v_2")
B.card("favg", "average force", r"F_{avg} = \frac{\Delta(mv)}{\Delta t}")
B.card("5–7", "work and energy", r"T_1 + U_{1\to2} = T_2")
B.card("ff", "starts to move", r"P = \mu_s N")
B.card("6–4", "no external impulse", r"\sum m v_1 = \sum m v_2")
B.card("dT", "energy lost", r"\Delta T = T_1 - T_2")
B.card("6–5", "momentum (along n)", r"\sum m v = \sum m v'")
B.card("6–6", "restitution", r"e = \frac{v_B' - v_A'}{v_A - v_B}")
B.card("6–7", "drop test", r"e = \sqrt{h_2/h_1}")
B.card("6–8t", "smooth: t unchanged", r"(v')_t = v_t")
B.card("6–8n", "fixed surface", r"(v')_n = e\,v_n")
B.card("fall", "free fall", r"v = \sqrt{2gh}")
B.card("5–11", "with resistance", r"T_1 + V_1 + U^{nc} = T_2 + V_2")

# ===================== more practice and midterm review =====================
B.extra("M6.1", "Sailor jumping from a boat", "A 60 kg sailor jumps horizontally from a 200 kg boat at rest, leaving at 3.0 m/s. Neglecting water resistance during the jump, find the boat's recoil velocity.", "v_B = −0.90 m/s (opposite to the sailor)")
B.extra("M6.2", "Rail wagons coupling", "Wagon A (30 t) at 1.5 m/s catches up with wagon B (20 t) moving at 0.5 m/s in the same direction, and they couple. Find their common speed and the energy lost.", "v = 1.10 m/s; 6.00 kJ lost")
B.extra("R1", "Midterm review (T02) · Coasting boat", "A boat switches off its engine at 8 m/s and slows with a = −0.02v² (m/s²). How far and how long does it travel before its speed is 2 m/s?", "x = 69.3 m; t = 18.8 s")
B.extra("R2", "Midterm review (T03) · Ball off a cliff", "A ball is thrown horizontally at 25 m/s from a 20 m cliff. Find where it lands and its speed and angle of impact.", "50.5 m from the foot of the cliff; 31.9 m/s at 38.4° below the horizontal")
B.extra("R3", "Midterm review (T03) · Radar tracking", "A radar tracks a ship: r = 500 m, ṙ = 20 m/s, r̈ = 1 m/s², θ̇ = 0.04 rad/s, θ̈ = 0.002 rad/s². Find its speed and acceleration.", "v = 28.3 m/s; a_r = 0.200, a_θ = 2.60, a = 2.61 m/s²")
B.extra("R4", "Midterm review (T04) · Rope at an angle", "An 80 kg crate is pulled across a floor (μ_k = 0.25) by a 400 N force at 20° above the horizontal. Find the normal force and the acceleration.", "N = 648 N; a = 2.67 m/s²")
B.extra("R5", "Midterm review (T05) · Spring and friction", "A 0.5 kg block is pushed against a spring (k = 500 N/m), compressing it 0.2 m, and released on a floor with μ_k = 0.30. Find its speed as it leaves the spring and how far it slides in total.", "v = 6.23 m/s; total distance 6.80 m from release")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
