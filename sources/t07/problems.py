import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import numpy as np
import mec310dyn as m

g = 9.81
B = Book("07")
d = lambda x, n=2: f"{float(x):.{n}f}"
def vec(v, n=2): return f"({d(v[0],n)},\\ {d(v[1],n)})"
def vtx(v, n=2): return f"({d(v[0],n)}, {d(v[1],n)})"

# ===================== Set 1: motion of the mass centre =====================
# 7.1A bursting shell
M, vx, h = 30.0, 200.0, 400.0
vB = (M*np.array([vx, 0]) - 10*np.array([0, 100]))/20; sB = np.hypot(*vB); aB = math.degrees(math.atan2(-vB[1], vB[0]))
tf = math.sqrt(2*h/g); xG = vx*tf
A = dict(title="Shell Bursting at the Top of Its Flight",
    text=["A 30 kg shell is moving horizontally at 200 m/s at the top of its trajectory, 400 m above level ground, when it bursts into two fragments. Just after the burst, fragment A (10 kg) moves vertically upwards at 100 m/s. Find:",
          "(a) the velocity of fragment B (20 kg) just after the burst;", "(b) where the mass centre of the two fragments reaches the ground level, measured horizontally from the burst point."],
    steps=[("Step 1 — The burst forces are internal, so the momentum just before equals the momentum just after (Eq. 7–4):", [r"30(200\,\mathbf i) = 10(100\,\mathbf j) + 20\,\mathbf v_B"]),
           ("Step 2 — (a) Solve:", [rf"\mathbf v_B = {d(vB[0],0)}\,\mathbf i {d(vB[1],0)}\,\mathbf j\ \mathrm{{m/s}}", rf"v_B = {d(sB,1)}\ \mathrm{{m/s}}\ \text{{at }} {d(aB,1)}^\circ\ \text{{below the horizontal}}"]),
           ("Step 3 — (b) Only gravity acts on the system, so G moves as an unbroken shell would (Eq. 7–5):", [rf"t = \sqrt{{2(400)/9.81}} = {d(tf,2)}\ \mathrm s \qquad \bar x = 200({d(tf,2)}) = {d(xG,0)}\ \mathrm m"]),
           ("note", "The burst changes where each fragment lands, but not where the mass centre goes — while both fragments are still in the air ✓.")],
    answer=f"(a) v_B = {d(vB[0],0)}i − {d(-vB[1],0)}j m/s ({d(sB,1)} m/s, {d(aB,1)}° below the horizontal); (b) x̄ = {d(xG,0)} m",
    check="mec310dyn.system_momentum([10, 20], [(0, 100), (300, -50)])  → v_G = (200, 0) ✓")
m2, v2, h2 = 12.0, 80.0, 150.0; tf2 = math.sqrt(2*h2/g); x1, x2 = 0.0, 2*v2*tf2; xG2 = v2*tf2
Bp = dict(title="Firework Shell Splitting in Two",
    text=["A 12 kg firework shell moves horizontally at 80 m/s at the top of its flight, 150 m above flat ground, when it splits into two equal pieces. One piece is momentarily at rest just after the split. Find:",
          "(a) the velocity of the other piece;", "(b) where each piece lands, measured from the point below the split;", "(c) where the mass centre of the pieces lands, and show that it agrees with (b)."],
    steps=[("Step 1 — (a) Momentum:", [rf"12(80) = 6(0) + 6\,v \;\Rightarrow\; v = {d(2*v2,0)}\ \mathrm{{m/s}}\ \text{{horizontal}}"]),
           ("Step 2 — (b) Both fall 150 m from rest vertically:", [rf"t = \sqrt{{2(150)/9.81}} = {d(tf2,3)}\ \mathrm s", rf"x_1 = 0 \qquad x_2 = 160({d(tf2,3)}) = {d(x2,1)}\ \mathrm m"]),
           ("Step 3 — (c) Mass centre:", [rf"\bar x = 80({d(tf2,3)}) = {d(xG2,1)}\ \mathrm m = \frac{{6(0) + 6({d(x2,1)})}}{{12}}\ \checkmark"])],
    answer=f"(a) {d(2*v2,0)} m/s horizontal; (b) 0 and {d(x2,1)} m; (c) x̄ = {d(xG2,1)} m, the average of the two ✓",
    check=f"mec310dyn.mass_centre([6, 6], [(0, 0), ({d(x2,1)}, 0)])", lines=8)
B.pair("7.1", 1, A, Bp)
B.uses("7.1", ["7–4", "7–5", "3–7"])

mp, mb, w = 80.0, 400.0, 6.0; db = mp*w/(mp + mb)
A = dict(title="Walking along a Barge",
    text=["A crew member (80 kg) walks 6 m forward along a 400 kg barge that is at rest in still water. Neglect the water resistance. Find how far, and in which direction, the barge moves, and how far the crew member moves relative to the water."],
    fig=("fig7_3.png", 5.0, 1.96, "Figure 7–3", "The person moves forward, the barge back; G does not move"),
    steps=[("Step 1 — No horizontal external force and the system starts at rest, so the mass centre does not move (Eq. 7–5):", [r"\sum m_i\,\Delta x_i = 0"]),
           ("Step 2 — Let the barge move Δx_b (+ forward); the person moves 6 + Δx_b relative to the water:", [r"80(6 + \Delta x_b) + 400\,\Delta x_b = 0"]),
           ("Step 3 — Solve:", [rf"\Delta x_b = -\frac{{80(6)}}{{480}} = -{d(db,2)}\ \mathrm m \qquad \Delta x_p = 6 - {d(db,2)} = {d(w-db,2)}\ \mathrm m"]),
           ("note", "The barge moves back 1.00 m. A light dinghy would move back much further: this is why stepping off a small boat is tricky.")],
    answer=f"barge moves {d(db)} m backwards; the person moves {d(w-db)} m forward relative to the water", check="mec310dyn.mass_centre([80, 400], [(0, 0), (3, 0)]) before and after · app: T07 → Simulate")
mA_, mB_, mL, Lb = 70.0, 90.0, 300.0, 8.0
# A starts at x=0, B at x=8 on the launch; they swap. Launch shift s: 70(8 + s) + 90(-8 + s) + 300 s = 0
s = -(70*8 - 90*8)/(mA_ + mB_ + mL)
Bp = dict(title="Two Crew Members Swapping Places",
    text=["Two crew members, A (70 kg) at the stern and B (90 kg) at the bow, stand 8 m apart on a 300 kg launch at rest. They walk past each other and swap places. Neglecting water resistance, how far does the launch move, and in which direction?"],
    steps=[("Step 1 — x forward (stern → bow). G does not move. A moves +8 m relative to the launch and B moves −8 m; the launch moves s:", [r"70(8 + s) + 90(-8 + s) + 300\,s = 0"]),
           ("Step 2 — Solve:", [rf"460\,s = 160 \;\Rightarrow\; s = +{d(s,3)}\ \mathrm m\ \text{{(forward, towards the bow)}}"]),
           ("note", "The heavier person moved towards the stern, so the launch moves the other way to keep G fixed.")],
    answer=f"the launch moves {d(s,3)} m forward (towards the bow)", check="app: T07 → Simulate (walking on a barge)", lines=7)
B.pair("7.2", 1, A, Bp)
B.uses("7.2", ["7–3", "7–5"])

# ===================== Set 2: momentum and kinetic energy of a system =====================
ms = [2.0, 3.0, 5.0]; rs = [(1, 0), (0, 2), (2, 1)]; vs = [(3, 0), (0, -2), (1, 1)]
G_ = m.mass_centre(ms, rs); S_ = m.system_momentum(ms, vs, rs)
T = sum(0.5*mi*(vi[0]**2 + vi[1]**2) for mi, vi in zip(ms, vs)); TG = 0.5*S_["m_total"]*float(np.dot(S_["v_G"], S_["v_G"])); Tp = T - TG
A = dict(title="Momentum and Energy of Three Particles",
    text=["Three particles move in a plane: m₁ = 2 kg at (1, 0) m with v₁ = (3, 0) m/s; m₂ = 3 kg at (0, 2) m with v₂ = (0, −2) m/s; m₃ = 5 kg at (2, 1) m with v₃ = (1, 1) m/s. Find:",
          "(a) the position and velocity of the mass centre;", "(b) the linear momentum, and the angular momentum about O;", "(c) the kinetic energy, split into the motion of G and the motion relative to G."],
    steps=[("Step 1 — (a) Eq. (7–3), total mass 10 kg:", [r"\bar{\mathbf r} = \frac{2(1,0) + 3(0,2) + 5(2,1)}{10}", rf"\bar{{\mathbf r}} = {vec(G_)}\ \mathrm m", r"\bar{\mathbf v} = \frac{2(3,0) + 3(0,-2) + 5(1,1)}{10}", rf"\bar{{\mathbf v}} = {vec(S_['v_G'])}\ \mathrm{{m/s}}"]),
           ("Step 2 — (b) L = m v̄; H_O = Σ (x m v_y − y m v_x):", [rf"\mathbf L = {vec(S_['L'],1)}\ \mathrm{{kg\cdot m/s}}", r"H_O = [1(0) - 0(6)] + [0(-6) - 2(0)] + [2(5) - 1(5)]", rf"H_O = {d(S_['H_O'],1)}\ \mathrm{{kg\cdot m^2/s}}"]),
           ("Step 3 — (c) Total kinetic energy, then split (Eq. 7–9):", [rf"T = \tfrac12(2)(9) + \tfrac12(3)(4) + \tfrac12(5)(2) = {d(T,1)}\ \mathrm J", rf"\tfrac12 m\bar v^2 = \tfrac12(10)({d(np.dot(S_['v_G'], S_['v_G']),2)}) = {d(TG,2)}\ \mathrm J \qquad T' = {d(Tp,2)}\ \mathrm J"]),
           ("note", f"Most of the energy ({d(100*Tp/T,0)}%) is in the motion relative to G. That part can be lost in a collision without breaking conservation of momentum (Pair 7.4).")],
    answer=f"r̄ = {vtx(G_)} m, v̄ = {vtx(S_['v_G'])} m/s; L = {vtx(S_['L'],1)} kg·m/s, H_O = {d(S_['H_O'],1)} kg·m²/s; T = {d(T,1)} J = {d(TG,2)} + {d(Tp,2)} J",
    check="mec310dyn.system_momentum([2, 3, 5], [(3, 0), (0, -2), (1, 1)], [(1, 0), (0, 2), (2, 1)])")
ms2 = [4.0, 6.0]; rs2 = [(0, 3), (2, 0)]; vs2 = [(2, 1), (-1, 3)]
G2 = m.mass_centre(ms2, rs2); S2 = m.system_momentum(ms2, vs2, rs2)
T2 = sum(0.5*mi*(vi[0]**2 + vi[1]**2) for mi, vi in zip(ms2, vs2)); TG2 = 0.5*10*float(np.dot(S2["v_G"], S2["v_G"]))
Bp = dict(title="Two-Particle System",
    text=["Particle A (4 kg) is at (0, 3) m with v_A = (2, 1) m/s; particle B (6 kg) is at (2, 0) m with v_B = (−1, 3) m/s. Find r̄, v̄, the linear momentum, H_O, and the kinetic energy split into ½mv̄² and T′."],
    steps=[("Step 1 — Mass centre:", [rf"\bar{{\mathbf r}} = {vec(G2)}\ \mathrm m \qquad \bar{{\mathbf v}} = {vec(S2['v_G'])}\ \mathrm{{m/s}}"]),
           ("Step 2 — Momentum:", [rf"\mathbf L = {vec(S2['L'],1)} \qquad H_O = [0(4) - 3(8)] + [2(18) - 0] = {d(S2['H_O'],1)}"]),
           ("Step 3 — Energy:", [rf"T = {d(T2,1)}\ \mathrm J \qquad \tfrac12 m\bar v^2 = {d(TG2,2)}\ \mathrm J \qquad T' = {d(T2-TG2,2)}\ \mathrm J"])],
    answer=f"r̄ = {vtx(G2)} m; v̄ = {vtx(S2['v_G'])} m/s; L = {vtx(S2['L'],1)}; H_O = {d(S2['H_O'],1)} kg·m²/s; T = {d(T2,1)} J = {d(TG2,2)} + {d(T2-TG2,2)} J",
    check="mec310dyn.system_momentum([4, 6], [(2, 1), (-1, 3)], [(0, 3), (2, 0)])", lines=8)
B.pair("7.3", 2, A, Bp)
B.uses("7.3", ["7–3", "7–4", "7–6", "7–9"])

mA, mB, vA0, k = 20000.0, 10000.0, 1.2, 1.5e6
vc = mA*vA0/(mA + mB); Es = 0.5*mA*vA0**2 - 0.5*(mA + mB)*vc**2; xm = math.sqrt(2*Es/k); r = m.direct_impact(mA, vA0, mB, 0, 1.0)
A = dict(title="Rail Wagons Meeting through a Spring Buffer",
    text=["Wagon A (20 t) rolls at 1.2 m/s into wagon B (10 t) at rest. The contact is through a spring buffer of stiffness 1.5 MN/m. Neglect friction. Find:",
          "(a) the maximum compression of the buffer;", "(b) the velocities of the wagons after they separate (the buffer is perfectly elastic)."],
    steps=[("Step 1 — At maximum compression both wagons move at the same speed (momentum):", [rf"20(1.2) = 30\,v \;\Rightarrow\; v = {d(vc,2)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (a) The kinetic energy that disappears is stored in the spring (energy of the system):", [rf"\tfrac12(20\,000)(1.2)^2 - \tfrac12(30\,000)({d(vc,2)})^2 = {d(Es,0)}\ \mathrm J", rf"{d(Es,0)} = \tfrac12(1.5\times10^6)x^2 \;\Rightarrow\; x_{{max}} = {d(xm*1000,1)}\ \mathrm{{mm}}"]),
           ("Step 3 — (b) The spring gives all its energy back: momentum and energy both conserved (as e = 1):", [rf"v_A' = {d(r['vA2'],2)}\ \mathrm{{m/s}} \qquad v_B' = {d(r['vB2'],2)}\ \mathrm{{m/s}}"]),
           ("note", "The energy stored at maximum compression is exactly T′, the kinetic energy relative to the mass centre. The motion of G (0.8 m/s) is untouched ✓.")],
    answer=f"(a) x_max = {d(xm*1000,1)} mm; (b) v_A′ = {d(r['vA2'])} m/s, v_B′ = {d(r['vB2'])} m/s", check="mec310dyn.direct_impact(20000, 1.2, 10000, 0, 1.0)")
ma, mb2, kk, xc = 0.4, 0.6, 2000.0, 0.05
Ee = 0.5*kk*xc**2; vb_ = math.sqrt(2*Ee/(mb2*(1 + mb2/ma))); va_ = mb2*vb_/ma
Bp = dict(title="Two Pucks Pushed Apart by a Spring",
    text=["Two pucks, A (0.4 kg) and B (0.6 kg), rest on smooth ice with a spring (k = 2000 N/m) compressed 50 mm between them and held by a thread. The thread is cut. Find the speed of each puck after the spring has extended, and the ratio of their kinetic energies."],
    steps=[("Step 1 — Momentum (starts at zero):", [r"0.4\,v_A = 0.6\,v_B\ \text{(opposite directions)}"]),
           ("Step 2 — Energy: the spring energy becomes kinetic energy:", [rf"\tfrac12(2000)(0.05)^2 = {d(Ee,2)}\ \mathrm J = \tfrac12(0.4)v_A^2 + \tfrac12(0.6)v_B^2"]),
           ("Step 3 — Solve:", [rf"v_A = {d(va_,3)}\ \mathrm{{m/s}} \qquad v_B = {d(vb_,3)}\ \mathrm{{m/s}} \qquad \frac{{T_A}}{{T_B}} = \frac{{m_B}}{{m_A}} = 1.5"])],
    answer=f"v_A = {d(va_)} m/s, v_B = {d(vb_)} m/s (opposite); kinetic energies in the ratio A : B = 1.5", check="app: T07 → Solve (system momentum)", lines=7)
B.pair("7.4", 2, A, Bp)
B.uses("7.4", ["6–4", "7–9", "5–9b"])

# ===================== Set 3: kinetic energy lost in a system =====================
mt, mg_, vt = 200e3, 800e3, 2.0
vb = mt*vt/(mt + mg_); T1 = 0.5*mt*vt**2; T2_ = 0.5*(mt + mg_)*vb**2
A = dict(title="Tug Line Snatching Taut on a Barge",
    text=["A tug (200 t) moving at 2.0 m/s takes up the slack in a towline attached to a barge (800 t) at rest. The line snatches taut and, after a short surge, the two move together. Neglect the water resistance during the snatch. Find:",
          "(a) their common velocity;", "(b) the kinetic energy lost, and show that it equals the kinetic energy relative to the mass centre before the snatch."],
    steps=[("Step 1 — (a) The line force is internal to the tug–barge system:", [rf"200(2.0) = 1000\,v \;\Rightarrow\; v = {d(vb,2)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (b) Energy before and after:", [rf"T_1 = \tfrac12(200\,000)(2)^2 = {d(T1/1000,0)}\ \mathrm{{kJ}} \qquad T_2 = \tfrac12(10^6)({d(vb,1)})^2 = {d(T2_/1000,0)}\ \mathrm{{kJ}}", rf"\text{{lost: }} {d((T1-T2_)/1000,0)}\ \mathrm{{kJ}}\ ({d(100*(T1-T2_)/T1,0)}\%)"]),
           ("Step 3 — Split T₁ with Eq. (7–9): v̄ = 0.4 m/s before the snatch too:", [rf"\tfrac12 m\bar v^2 = {d(T2_/1000,0)}\ \mathrm{{kJ}} \qquad T_1' = {d(T1/1000,0)} - {d(T2_/1000,0)} = {d((T1-T2_)/1000,0)}\ \mathrm{{kJ}}\ \checkmark"]),
           ("note", "When the bodies end up moving together, all of T′ is lost; the part ½mv̄² can never be lost by internal forces. The lost 320 kJ goes into stretching the line and the hulls — the reason towlines are made to stretch.")],
    answer=f"(a) v = {d(vb)} m/s; (b) {d((T1-T2_)/1000,0)} kJ lost ({d(100*(T1-T2_)/T1,0)}%) = T′ before the snatch",
    check="mec310dyn.direct_impact(200000, 2.0, 800000, 0, 0)")
wa, wb, ua, ub = 30000.0, 20000.0, 2.0, -1.0
vbar = (wa*ua + wb*ub)/(wa + wb); Tw = 0.5*wa*ua**2 + 0.5*wb*ub**2; Tg = 0.5*(wa + wb)*vbar**2
Bp = dict(title="Wagons Coupling Head-On",
    text=["Wagon A (30 t) moving at 2.0 m/s meets wagon B (20 t) moving at 1.0 m/s in the opposite direction, and they couple. Find v̄, the kinetic energy before the impact split into ½mv̄² and T′, and the energy lost in the coupling."],
    steps=[("Step 1 — Mass centre velocity (+ in A's direction):", [rf"\bar v = \frac{{30(2) + 20(-1)}}{{50}} = {d(vbar,2)}\ \mathrm{{m/s}}"]),
           ("Step 2 — Energy split:", [rf"T = \tfrac12(30\,000)(4) + \tfrac12(20\,000)(1) = {d(Tw/1000,0)}\ \mathrm{{kJ}}", rf"\tfrac12 m\bar v^2 = {d(Tg/1000,0)}\ \mathrm{{kJ}} \qquad T' = {d((Tw-Tg)/1000,0)}\ \mathrm{{kJ}}"]),
           ("Step 3 — They couple, so all of T′ is lost:", [rf"\Delta T = {d((Tw-Tg)/1000,0)}\ \mathrm{{kJ}}\ \text{{and they move on at }} {d(vbar,2)}\ \mathrm{{m/s}}"])],
    answer=f"v̄ = {d(vbar)} m/s; T = {d(Tw/1000,0)} kJ = {d(Tg/1000,0)} + {d((Tw-Tg)/1000,0)} kJ; {d((Tw-Tg)/1000,0)} kJ lost", check="mec310dyn.direct_impact(30000, 2.0, 20000, -1.0, 0)", lines=7)
B.pair("7.5", 3, A, Bp)
B.uses("7.5", ["6–4", "7–9"])

# ===================== Set 4: steady streams =====================
rho, Q, v = 1000.0, 0.5, 45.0
md = rho*Q; F0 = m.stream_force(md, (0, 0), (v, 0)); F30 = m.stream_force(md, (0, 0), (v*math.cos(math.radians(30)), v*math.sin(math.radians(30))))
A = dict(title="Recoil of a Fire-Fighting Tug's Monitor",
    text=["A fire-fighting tug's monitor discharges 0.5 m³/s of sea water (ρ = 1000 kg/m³) at 45 m/s. The water enters the pump from the sea with negligible velocity. Find the force the jet exerts on the tug:",
          "(a) when the jet is horizontal;", "(b) when it points 30° above the horizontal. What thrust must the propellers supply to hold the tug still in case (b)?"],
    fig=("fig7_2.png", 4.8, 2.31, "Figure 7–2", "Steady stream through a control volume"),
    steps=[("Step 1 — Mass flow rate:", [r"\dot m = \rho Q = 1000(0.5) = 500\ \mathrm{kg/s}"]),
           ("Step 2 — (a) Eq. (7–10), v_A ≈ 0, v_B = 45 m/s horizontal:", [rf"\sum F = 500(45 - 0) = {d(F0['magnitude']/1000,1)}\ \mathrm{{kN}}\ \text{{on the water, forward}}", rf"\text{{so the water pushes the tug back with }} {d(F0['magnitude']/1000,1)}\ \mathrm{{kN}}"]),
           ("Step 3 — (b) Components:", [rf"F_x = 500(45\cos 30^\circ) = {d(F30['F_on_fluid'][0]/1000,2)}\ \mathrm{{kN}} \qquad F_y = 500(45\sin 30^\circ) = {d(F30['F_on_fluid'][1]/1000,2)}\ \mathrm{{kN}}", rf"\text{{propeller thrust needed: }} {d(F30['F_on_fluid'][0]/1000,1)}\ \mathrm{{kN}}"]),
           ("note", "The tug also feels a downward push of 11.3 kN at the monitor, which tends to trim it. Fire-fighting tugs are designed for this ✓.")],
    answer=f"(a) {d(F0['magnitude']/1000,1)} kN backwards; (b) {d(F30['F_on_fluid'][0]/1000,1)} kN backwards and {d(F30['F_on_fluid'][1]/1000,2)} kN down; propellers {d(F30['F_on_fluid'][0]/1000,1)} kN",
    check="mec310dyn.stream_force(500, (0, 0), (45, 0))")
dj, vj = 0.05, 25.0; mdj = rho*math.pi*(dj/2)**2*vj; vo = (vj*math.cos(math.radians(120)), vj*math.sin(math.radians(120)))
Fv = m.stream_force(mdj, (vj, 0), vo)
Bp = dict(title="Water Jet Turned by a Fixed Vane",
    text=["A water jet of diameter 50 mm and speed 25 m/s strikes a fixed curved vane that turns it through 120° without changing its speed. Find the force the jet exerts on the vane (components and magnitude)."],
    steps=[("Step 1 — Mass flow:", [rf"\dot m = 1000\cdot\frac{{\pi(0.05)^2}}{{4}}\cdot 25 = {d(mdj,2)}\ \mathrm{{kg/s}}"]),
           ("Step 2 — Velocities in and out:", [rf"\mathbf v_A = (25,\ 0) \qquad \mathbf v_B = 25(\cos 120^\circ,\ \sin 120^\circ) = {vec(vo)}"]),
           ("Step 3 — Force on the fluid, then on the vane (opposite):", [rf"\sum\mathbf F = {d(mdj,2)}\,(\mathbf v_B - \mathbf v_A) = {vec(Fv['F_on_fluid'],0)}\ \mathrm N", rf"\mathbf F_{{vane}} = {vec(Fv['F_on_device'],0)}\ \mathrm N \qquad |\mathbf F| = {d(Fv['magnitude'],0)}\ \mathrm N"])],
    answer=f"F on the vane = {vtx(Fv['F_on_device'],0)} N, magnitude {d(Fv['magnitude'],0)} N", check=f"mec310dyn.stream_force({d(mdj,2)}, (25, 0), {vec(vo).replace(chr(92)+' ', '')})", lines=8)
B.pair("7.6", 4, A, Bp)
B.uses("7.6", ["7–10"])

mdg, vbelt = 200.0, 4.0
Fb = mdg*vbelt; Pb = Fb*vbelt; dK = 0.5*mdg*vbelt**2
A = dict(title="Shiploader Conveyor",
    text=["Grain falls vertically onto the horizontal belt of a shiploader at 200 kg/s. The belt runs at 4 m/s. Neglecting friction in the rollers, find:",
          "(a) the horizontal force the belt must exert on the grain;", "(b) the power needed;", "(c) the rate at which the grain gains kinetic energy. Where does the rest of the power go?"],
    steps=[("Step 1 — (a) Horizontal: grain arrives with v_x = 0 and leaves with v_x = 4 m/s (Eq. 7–10):", [rf"F = \dot m(v_B - v_A) = 200(4 - 0) = {d(Fb,0)}\ \mathrm N"]),
           ("Step 2 — (b) Power at the belt speed:", [rf"P = F v = {d(Fb,0)}(4) = {d(Pb/1000,1)}\ \mathrm{{kW}}"]),
           ("Step 3 — (c) Kinetic energy given to the grain per second:", [rf"\tfrac12\dot m v^2 = \tfrac12(200)(4)^2 = {d(dK/1000,1)}\ \mathrm{{kW}}"]),
           ("note", "Exactly half the power is lost: the grain slips on the belt until it reaches the belt speed, and friction dissipates the difference. This is a plastic 'collision' happening continuously ✓.")],
    answer=f"(a) {d(Fb,0)} N; (b) {d(Pb/1000,1)} kW; (c) {d(dK/1000,1)} kW — the other half is lost to slip friction", check="mec310dyn.stream_force(200, (0, 0), (4, 0))")
mds, vs_, Ff = 50.0, 2.5, 150.0
Fs = mds*vs_; Ps = (Fs + Ff)*vs_
Bp = dict(title="Sand onto a Conveyor",
    text=["Sand drops vertically onto a horizontal conveyor belt at 50 kg/s. The belt runs at 2.5 m/s, and the rollers and belt friction add a resistance of 150 N. Find the total force the drive must apply to the belt and the power required. How much of that power goes into slip losses?"],
    steps=[("Step 1 — Force to accelerate the sand:", [rf"F_s = 50(2.5) = {d(Fs,0)}\ \mathrm N"]),
           ("Step 2 — Total force and power:", [rf"F = {d(Fs,0)} + 150 = {d(Fs+Ff,0)}\ \mathrm N \qquad P = {d(Fs+Ff,0)}(2.5) = {d(Ps,1)}\ \mathrm W"]),
           ("Step 3 — Slip loss = half of the stream power:", [rf"\tfrac12(50)(2.5)^2 = {d(0.5*mds*vs_**2,1)}\ \mathrm W"])],
    answer=f"F = {d(Fs+Ff,0)} N; P = {d(Ps,1)} W, of which {d(0.5*mds*vs_**2,1)} W is lost to slip", check="mec310dyn.stream_force(50, (0, 0), (2.5, 0))", lines=7)
B.pair("7.7", 4, A, Bp)
B.uses("7.7", ["7–10", "5–8"])

# ===================== Set 5: variable mass =====================
R1 = m.rocket_velocity(2500, 10000, 60, 0); R2 = m.rocket_velocity(2500, 10000, 60, 100)
A = dict(title="Launch Vehicle",
    text=["A launch vehicle of initial mass 10 000 kg, of which 6000 kg is propellant, lifts off vertically. It burns propellant at 60 kg/s, ejected at 2500 m/s relative to the vehicle. Neglecting air resistance and the change of g with height, find:",
          "(a) the thrust and the initial acceleration;", "(b) the burn time and the velocity at burnout."],
    steps=[("Step 1 — (a) Thrust and Eq. (7–11) at t = 0:", [rf"P = \dot m u = 60(2500) = {d(R1['thrust']/1000,0)}\ \mathrm{{kN}}", rf"a_0 = \frac{{150\,000}}{{10\,000}} - 9.81 = {d(R1['a'],2)}\ \mathrm{{m/s^2}}"]),
           ("Step 2 — (b) Burn time and Eq. (7–12):", [r"t_b = \frac{6000}{60} = 100\ \mathrm s", rf"v_b = 2500\ln\frac{{10\,000}}{{4000}} - 9.81(100) = {d(R2['v'],0)}\ \mathrm{{m/s}}"]),
           ("note", "The acceleration grows during the burn because the same thrust pushes a lighter vehicle: at burnout it is 150 000/4000 − 9.81 = 27.7 m/s².")],
    answer=f"(a) thrust {d(R1['thrust']/1000,0)} kN, a₀ = {d(R1['a'])} m/s²; (b) t_b = 100 s, v_b = {d(R2['v'],0)} m/s", check="mec310dyn.rocket_velocity(2500, 10000, 60, 100)")
R3 = m.rocket_velocity(1800, 500, 5, 0); R4 = m.rocket_velocity(1800, 500, 5, 60); mdot_min = 500*g/1800
Bp = dict(title="Sounding Rocket",
    text=["A sounding rocket has an initial mass of 500 kg, including 300 kg of propellant burned at 5 kg/s with an exhaust speed of 1800 m/s relative to the rocket. Find:",
          "(a) the thrust and the initial acceleration;", "(b) the velocity at burnout;", "(c) the smallest burn rate that would lift the rocket off the pad."],
    steps=[("Step 1 — (a):", [rf"P = 5(1800) = {d(R3['thrust']/1000,1)}\ \mathrm{{kN}} \qquad a_0 = \frac{{9000}}{{500}} - 9.81 = {d(R3['a'],2)}\ \mathrm{{m/s^2}}"]),
           ("Step 2 — (b) Burn time 300/5 = 60 s:", [rf"v_b = 1800\ln\frac{{500}}{{200}} - 9.81(60) = {d(R4['v'],0)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (c) Lift-off needs thrust > weight:", [rf"\dot m\,(1800) > 500(9.81) \;\Rightarrow\; \dot m > {d(mdot_min,2)}\ \mathrm{{kg/s}}"])],
    answer=f"(a) {d(R3['thrust']/1000,1)} kN, a₀ = {d(R3['a'])} m/s²; (b) v_b = {d(R4['v'],0)} m/s; (c) ṁ > {d(mdot_min)} kg/s", check="mec310dyn.rocket_velocity(1800, 500, 5, 60)", lines=8)
B.pair("7.8", 5, A, Bp)
B.uses("7.8", ["7–11", "7–12"])

# ===================== cards =====================
B.card("7–3", "mass centre", r"m\,\bar x = \sum m_i x_i")
B.card("7–4", "linear momentum", r"\mathbf L = \sum m_i\mathbf v_i = m\bar{\mathbf v}")
B.card("7–5", "motion of G", r"\sum\mathbf F_{ext} = m\,\bar{\mathbf a}")
B.card("3–7", "free fall from height h", r"t = \sqrt{2h/g}")
B.card("7–6", "angular momentum (2D)", r"H_O = \sum m_i(x_i v_{iy} - y_i v_{ix})")
B.card("7–9", "kinetic energy", r"T = \tfrac12 m\bar v^2 + T'")
B.card("6–4", "no external impulse", r"\sum m_i\mathbf v_{i1} = \sum m_i\mathbf v_{i2}")
B.card("5–9b", "spring energy", r"V_e = \tfrac12 k x^2")
B.card("7–10", "steady stream", r"\sum\mathbf F = \dot m(\mathbf v_B - \mathbf v_A)")
B.card("5–8", "power", r"P = F v")
B.card("7–11", "thrust", r"m\frac{dv}{dt} = \dot m u - mg")
B.card("7–12", "vertical burn", r"v = u\ln\frac{m_0}{m} - g t")

# ===================== more practice =====================
B.extra("M7.1", "Energy released in a burst", "For the shell of Illustrative Problem 7.1, find the kinetic energy released by the burst.", "T₁ = 600 kJ, T₂ = 975 kJ; 375 kJ released")
B.extra("M7.2", "Gun recoil", "A 1200 kg deck gun fires a 15 kg shell horizontally at 600 m/s. Find the recoil velocity of the gun and the energy that the recoil mechanism must absorb.", "v = 7.50 m/s; 33.8 kJ")
B.extra("M7.3", "Jet engine thrust", "A jet engine takes in 50 kg/s of air at the aircraft speed of 200 m/s and ejects it, with 1 kg/s of fuel, at 600 m/s relative to the engine. Find the thrust.", "F = 51(600) − 50(200) = 20.6 kN")
B.extra("M7.4", "Hose on a fireboat", "A fireboat hose discharges 0.08 m³/s of water at 30 m/s horizontally. What horizontal force must the crew or the mount exert on the nozzle?", "2.40 kN (against the jet direction)")
B.extra("M7.5", "Three-body mass centre", "Masses of 2, 4 and 6 kg are at (0, 0), (3, 0) and (0, 4) m. Find the mass centre. If only the 4 kg mass moves, at 3 m/s in the +y direction, find v̄.", "r̄ = (1.00, 2.00) m; v̄ = (0, 1.00) m/s")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
