import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import numpy as np
import mec310dyn as m

g = 9.81
B = Book("10")
d = lambda x, n=2: f"{float(x):.{n}f}"
c0 = lambda x: f"{float(x):,.0f}".replace(",", "\\,")
t0 = lambda x: f"{float(x):,.0f}".replace(",", " ")

# ===================== Set 1: work and energy =====================
ml, vl, Id, rd, s = 200.0, 2.0, 24.0, 0.4, 1.5
K = m.rigid_KE(ml, 0, vl, 0)["T"] + m.rigid_KE(0, Id, 0, vl/rd)["T"]; Ug = ml*g*s; thb = s/rd; Mb = (K + Ug)/thb
A = dict(title="Braking a Load Being Lowered",
    text=["The winch drum of Problem 9.3 (Ī = 24 kg·m², radius 0.4 m) is lowering a 200 kg load at 2 m/s when the brake is applied. Find the constant brake torque that stops the load in 1.5 m."],
    steps=[("Step 1 — Kinetic energy of the system at the start (Eq. 10–1); ω = 2/0.4 = 5 rad/s:", [rf"T_1 = \tfrac12(200)(2)^2 + \tfrac12(24)(5)^2 = 400 + 300 = {d(K,0)}\ \mathrm J \qquad T_2 = 0"]),
           ("Step 2 — Work done while the load drops 1.5 m; the drum turns θ = 1.5/0.4 = 3.75 rad (Eq. 10–3):", [rf"U_{{1\to2}} = 200(9.81)(1.5) - M_b(3.75) = {d(Ug,0)} - 3.75\,M_b"]),
           ("Step 3 — Work–energy (Eq. 10–4):", [rf"{d(K,0)} + {d(Ug,0)} - 3.75\,M_b = 0 \;\Rightarrow\; M_b = {d(Mb,1)}\ \mathrm{{N\,m}}"]),
           ("note", "The cable tension is internal to the drum + load system, so it does no net work and never appears. Compare with Your Turn 9.3, where Newton's law needed the tension first.")],
    answer=f"M_b = {d(Mb,1)} N·m", check="mec310dyn.rigid_KE(0, 24, 0, 5)  → T_rot = 300 J")
mh, bh, th0 = 900.0, 3.0, 60.0
IOh = m.parallel_axis(m.inertia("rod", mh, L=bh), mh, bh/2); dh = (bh/2)*math.sin(math.radians(th0)); wh = math.sqrt(2*mh*g*dh/IOh)
Bp = dict(title="Hatch Cover Falling onto Its Stop",
    text=["The hatch cover of Problem 9.5 (900 kg, 3 m from hinge to edge, I_O = 2700 kg·m²) is released from rest at 60° above the horizontal and falls back to the horizontal, where it hits its stop. Find its angular velocity and the speed of its free edge just before it hits."],
    steps=[("Step 1 — G drops from 1.5 sin 60° to 0:", [rf"\Delta h = 1.5\sin 60^\circ = {d(dh,4)}\ \mathrm m"]),
           ("Step 2 — Conservation of energy, fixed axis (Eqs. 10–2, 10–4):", [rf"mg\,\Delta h = \tfrac12 I_O\,\omega^2 \;\Rightarrow\; \omega = \sqrt{{\frac{{2(900)(9.81)({d(dh,4)})}}{{2700}}}} = {d(wh,3)}\ \mathrm{{rad/s}}"]),
           ("Step 3 — Free edge at 3 m:", [rf"v = 3\omega = {d(3*wh,3)}\ \mathrm{{m/s}}"])],
    answer=f"ω = {d(wh,3)} rad/s; edge speed {d(3*wh,3)} m/s", check="mec310dyn.rigid_KE(0, 2700, 0, 2.915)", lines=7)
B.pair("10.1", 1, A, Bp)
B.uses("10.1", ["10–1", "10–3", "10–4"])

L2, th2 = 20.0, 10.0; h2 = L2*math.sin(math.radians(th2))
vs = math.sqrt(4/3*g*h2); vp = math.sqrt(g*h2); vb = math.sqrt(2*g*h2)
A = dict(title="Steel Coil Rolling 20 m down a Ramp",
    text=["The steel coil of Problem 9.6 (solid cylinder, 2000 kg, radius 0.8 m) rolls without slipping from rest through 20 m along a 10° ramp. Using energy, find its speed at the bottom. Compare with a thin-walled pipe and with a block sliding without friction."],
    fig=("fig10_1.png", 5.0, 1.9, "Figure 10–1", "Kinetic energy of a rolling body: ½mv̄² for G plus ½Īω² for the spin"),
    steps=[("Step 1 — Drop in height, and T for rolling (ω = v/r, Ī = ½mr²):", [rf"h = 20\sin 10^\circ = {d(h2,4)}\ \mathrm m", r"T = \tfrac12 m v^2 + \tfrac12\left(\tfrac12 m r^2\right)\frac{v^2}{r^2} = \tfrac34 m v^2"]),
           ("Step 2 — Friction does no work (the contact point does not slip), so energy is conserved:", [rf"\tfrac34 m v^2 = m g h \;\Rightarrow\; v = \sqrt{{\tfrac43 g h}} = {d(vs,3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — Pipe (T = mv²) and frictionless block (T = ½mv²):", [rf"v_{{pipe}} = \sqrt{{gh}} = {d(vp,3)} \qquad v_{{block}} = \sqrt{{2gh}} = {d(vb,3)}\ \mathrm{{m/s}}"]),
           ("note", "Check with Problem 9.6: v² = 2(1.1357)(20) = 45.43, v = 6.740 m/s ✓. Energy gives the speed in one line; Newton's law also gave the friction force.")],
    answer=f"coil {d(vs,3)} m/s; pipe {d(vp,3)} m/s; block {d(vb,3)} m/s", check="mec310dyn.rigid_KE(2000, 640, 6.740, 6.740/0.8)  → T = mgh")
Mr, rr, mw, sw = 200.0, 0.5, 50.0, 1.0
coef = 0.5*mw*4 + 0.5*Mr + 0.5*(0.5*Mr*rr**2)/rr**2; vG = math.sqrt(mw*g*sw/coef)
Bp = dict(title="Reel and Falling Weight by Energy",
    text=["For the reel and weight of Your Turn 9.8 (reel: solid cylinder 200 kg, radius 0.5 m, rolling without slipping; rope from the top of the reel over a light pulley to a 50 kg weight), find the speeds of the reel's centre and of the weight after the weight has dropped 1 m from rest."],
    steps=[("Step 1 — Kinematics: the rope leaves the top of the reel, so v_w = 2v_G; ω = v_G/0.5:", [r"T = \tfrac12(50)(2v_G)^2 + \tfrac12(200)v_G^2 + \tfrac12(25)\frac{v_G^2}{0.25}"]),
           ("Step 2 — Collect terms:", [rf"T = (100 + 100 + 50)\,v_G^2 = 250\,v_G^2"]),
           ("Step 3 — Energy: the weight drops 1 m (friction at the rolling contact does no work):", [rf"250\,v_G^2 = 50(9.81)(1) \;\Rightarrow\; v_G = {d(vG,4)}\ \mathrm{{m/s}} \qquad v_w = {d(2*vG,4)}\ \mathrm{{m/s}}"])],
    answer=f"v_G = {d(vG,4)} m/s; v_w = {d(2*vG,4)} m/s (check: v_w² = 2(3.924)(1) ✓)", check="app: T10 → Solve → Energy of a system", lines=7)
B.pair("10.2", 1, A, Bp)
B.uses("10.2", ["10–1", "10–4"])

# ===================== Set 2: systems, IC and energy =====================
Lr, ta, tb = 5.0, 60.0, 40.0
wr = math.sqrt(3*g*(math.sin(math.radians(ta)) - math.sin(math.radians(tb)))/Lr); vA = wr*Lr*math.sin(math.radians(tb)); vB = wr*Lr*math.cos(math.radians(tb))
tleave = math.degrees(math.asin(2/3*math.sin(math.radians(ta))))
A = dict(title="Loading Ramp Sliding Down (Energy and IC)",
    text=["A uniform 5 m loading ramp is released from rest at 60° to the floor, with its upper end B against a smooth wall and its lower end A on a smooth floor. Find the angular velocity of the ramp and the velocities of A and B when it makes 40° with the floor."],
    steps=[("Step 1 — The IC is the corner of the perpendiculars at A and B (Topic 08). G is always L/2 from I:", [r"I_C = \bar I + m\Big(\frac{L}{2}\Big)^2 = \tfrac{1}{12}mL^2 + \tfrac14 mL^2 = \tfrac13 mL^2", r"T = \tfrac12 I_C\,\omega^2 = \tfrac16 mL^2\omega^2"]),
           ("Step 2 — Energy: G drops (L/2)(sin 60° − sin 40°); the smooth wall and floor do no work:", [rf"\tfrac16 mL^2\omega^2 = mg\,\tfrac{{L}}{{2}}(\sin 60^\circ - \sin 40^\circ)", rf"\omega = \sqrt{{\frac{{3g(0.8660 - 0.6428)}}{{5}}}} = {d(wr,4)}\ \mathrm{{rad/s}}"]),
           ("Step 3 — Velocities about I:", [rf"v_A = \omega L\sin 40^\circ = {d(vA,3)}\ \mathrm{{m/s}} \qquad v_B = \omega L\cos 40^\circ = {d(vB,3)}\ \mathrm{{m/s}}"]),
           ("note", f"Mass cancels. Below about {d(tleave,1)}° the wall reaction would become negative: end B leaves the wall, and this energy equation (with B on the wall) no longer applies.")],
    answer=f"ω = {d(wr,4)} rad/s; v_A = {d(vA,3)} m/s (away from the wall); v_B = {d(vB,3)} m/s (down)", check="app: T10 → Learn → Energy (IC)")
mbm, Lbm, mhk = 4000.0, 20.0, 1000.0; IOb = 4000*400/3 + 1000*400
drop = 9.81*(mbm*10 + mhk*20)*(math.sin(math.radians(60)) - math.sin(math.radians(30))); wb = math.sqrt(2*drop/IOb)
Bp = dict(title="Boom with Hook Block Falling",
    text=["The crane boom of Problem 9.1 (uniform, 20 m, 4000 kg, pinned at its foot O, carrying a 1000 kg hook block at the tip; I_O = 933 333 kg·m²) is at rest at 60° above the horizontal when the luffing rope breaks. Find its angular velocity and the speed of the hook block when it passes 30°."],
    steps=[("Step 1 — Fall in height of G of the boom (10 m from O) and of the hook block (20 m):", [r"\Delta h_G = 10(\sin 60^\circ - \sin 30^\circ) = 3.660 \qquad \Delta h_{hook} = 7.321\ \mathrm m"]),
           ("Step 2 — Loss of potential energy:", [rf"\Delta V = 9.81\,[4000(3.660) + 1000(7.321)] = {c0(drop)}\ \mathrm J"]),
           ("Step 3 — Energy, fixed axis:", [rf"\tfrac12(933\,333)\,\omega^2 = {c0(drop)} \;\Rightarrow\; \omega = {d(wb,4)}\ \mathrm{{rad/s}} \qquad v_{{hook}} = 20\omega = {d(20*wb,2)}\ \mathrm{{m/s}}"])],
    answer=f"ω = {d(wb,4)} rad/s; hook block {d(20*wb,2)} m/s", check="mec310dyn.rigid_KE(0, 933333, 0, 0.6795)", lines=7)
B.pair("10.3", 2, A, Bp)
B.uses("10.3", ["10–2", "10–4"])

# ===================== Set 3: power and springs =====================
mw4, v4, r4, Mf = 250.0, 1.5, 0.3, 40.0
M4 = mw4*g*r4 + Mf; w4 = v4/r4; P4 = M4*w4; vmax = 6000*r4/M4
A = dict(title="Winch Motor Power",
    text=["A winch lifts a 250 kg load at a constant 1.5 m/s on a drum of radius 0.3 m. Bearing friction adds a constant resisting torque of 40 N·m. Find:",
          "(a) the drum's angular velocity and the torque the motor must supply;", "(b) the power required;", "(c) the steady lifting speed if the motor can deliver at most 6 kW."],
    steps=[("Step 1 — (a) Constant speed: α = 0 and T = mg, so the motor torque balances the load and friction:", [rf"\omega = \frac{{1.5}}{{0.3}} = {d(w4,1)}\ \mathrm{{rad/s}} \qquad M = 250(9.81)(0.3) + 40 = {d(M4,2)}\ \mathrm{{N\,m}}"]),
           ("Step 2 — (b) Power of a couple (Eq. 10–5):", [rf"P = M\omega = {d(M4,2)}({d(w4,1)}) = {d(P4,1)}\ \mathrm W"]),
           ("Step 3 — (c) Same torque, P = Mω = 6000 W:", [rf"\omega = \frac{{6000}}{{{d(M4,2)}}} = {d(6000/M4,3)}\ \mathrm{{rad/s}} \qquad v = 0.3\omega = {d(vmax,3)}\ \mathrm{{m/s}}"]),
           ("note", "Of the 3.88 kW, mgv = 3.68 kW raises the load and Mω = 200 W heats the bearings.")],
    answer=f"(a) ω = {d(w4,1)} rad/s, M = {d(M4,2)} N·m; (b) P = {d(P4,1)} W; (c) v = {d(vmax,3)} m/s", check="app: T10 → Solve → Power")
mA_, LA_ = 25.0, 5.0; IOa = mA_*LA_**2/3; Th = mA_*g*LA_/2; wbar = math.sqrt(2*Th/IOa)
thb = math.radians(10); kt = 2*(Th + mA_*g*(LA_/2)*math.sin(thb))/thb**2
Bp = dict(title="Port Gate Barrier Arm",
    text=["The barrier arm at a port gate is a uniform 5 m bar (25 kg) pivoted at one end. When its lifting mechanism fails in the vertical position, it falls freely. At the horizontal it meets a torsion-spring buffer (unloaded at that point). Find:",
          "(a) the angular velocity when it reaches the horizontal;", "(b) the buffer stiffness k_t (N·m/rad) that stops it 10° below the horizontal."],
    steps=[("Step 1 — (a) G falls 2.5 m; I_O = mL²/3:", [rf"I_O = \tfrac13(25)(5)^2 = {d(IOa,2)} \qquad \tfrac12 I_O\omega^2 = 25(9.81)(2.5)", rf"\omega = {d(wbar,3)}\ \mathrm{{rad/s}} \qquad T = {d(Th,1)}\ \mathrm J"]),
           ("Step 2 — (b) From the horizontal to 10° below, G falls a further 2.5 sin 10°; spring energy ½k_tθ²:", [rf"\tfrac12 k_t(0.17453)^2 = {d(Th,1)} + 25(9.81)(2.5\sin 10^\circ)"]),
           ("Step 3 — Solve:", [rf"k_t = {t0(kt)}\ \mathrm{{N\,m/rad}}"])],
    answer=f"(a) ω = {d(wbar,3)} rad/s; (b) k_t = {t0(kt)} N·m/rad", check="mec310dyn.rigid_KE(0, 208.33, 0, 2.426)", lines=8)
B.pair("10.4", 3, A, Bp)
B.uses("10.4", ["10–5", "10–4"])

# ===================== Set 4: angular impulse and momentum =====================
Ih, rh, mh5, Mh, vt = 30.0, 0.3, 250.0, 900.0, 1.5
t5 = (Ih + mh5*rh**2)*(vt/rh)/(Mh - mh5*g*rh)
A = dict(title="Time for a Hoist to Reach Speed",
    text=["The quay hoist of Assignment 5 (drum Ī = 30 kg·m², radius 0.3 m, load 250 kg, motor torque 900 N·m) starts from rest. Using impulse and momentum, find the time for the load to reach 1.5 m/s."],
    steps=[("Step 1 — System drum + load, moments about the drum axis O. Angular momentum of the load about O is r(mv):", [r"H_O = \bar I\omega + r\,(m v) = (\bar I + m r^2)\,\omega"]),
           ("Step 2 — External moments about O: the motor and the load's weight (Eq. 10–7):", [r"0 + (900 - 250(9.81)(0.3))\,t = (30 + 250(0.3)^2)\,\frac{1.5}{0.3}"]),
           ("Step 3 — Solve:", [rf"164.25\,t = 52.5(5) \;\Rightarrow\; t = {d(t5,3)}\ \mathrm s"]),
           ("note", "Check with Assignment 5: a = 0.9386 m/s², t = 1.5/0.9386 = 1.598 s ✓. The bearing reaction and the cable tension never appear.")],
    answer=f"t = {d(t5,3)} s", check="app: T10 → Solve → Angular impulse")
Ip, Mm, Mr_, n = 800.0, 3000.0, 1000.0, 120.0
wpp = n*2*math.pi/60; tu = Ip*wpp/(Mm - Mr_); td = Ip*wpp/Mr_
Bp = dict(title="Propeller Shaft Spin-Up and Coast-Down",
    text=["A propeller and shaft (I = 800 kg·m² including the water carried round) are driven from rest by a motor torque of 3 kN·m against a water-resistance torque that may be taken as a constant 1 kN·m. Find:",
          "(a) the time to reach 120 rpm;", "(b) the time to coast to rest from 120 rpm after the motor is switched off;", "(c) the angular impulse delivered by the motor in (a)."],
    steps=[("Step 1 — (a) Eq. (10–7):", [rf"(3000 - 1000)\,t = 800({d(wpp,4)}) \;\Rightarrow\; t = {d(tu,3)}\ \mathrm s"]),
           ("Step 2 — (b) Only the resistance:", [rf"800({d(wpp,4)}) - 1000\,t = 0 \;\Rightarrow\; t = {d(td,2)}\ \mathrm s"]),
           ("Step 3 — (c):", [rf"\int M\,dt = 3000({d(tu,3)}) = {c0(3000*tu)}\ \mathrm{{N\,m\,s}}"])],
    answer=f"(a) {d(tu,3)} s; (b) {d(td,2)} s; (c) {t0(3000*tu)} N·m·s", check="app: T10 → Solve → Angular impulse", lines=7)
B.pair("10.5", 4, A, Bp)
B.uses("10.5", ["10–7"])

# ===================== Set 5: conservation of angular momentum =====================
Is, ml6, r1, r2, w1 = 2.0e6, 20000.0, 30.0, 15.0, 0.2
S = m.spin_change(Is + ml6*r1**2, w1, Is + ml6*r2**2)
A = dict(title="Slewing Crane Pulling in Its Load",
    text=["A crane superstructure (I = 2.0 × 10⁶ kg·m² about the slewing axis) slews freely at 0.2 rad/s with a 20 t load at 30 m radius. The trolley then winches the load in to 15 m. Neglect friction in the slewing ring and treat the load as a particle. Find the new slewing speed and the change in kinetic energy."],
    fig=("fig10_2.png", 4.8, 2.2, "Figure 10–2", "No external moment about the slewing axis: H stays the same"),
    steps=[("Step 1 — No external moment about the vertical axis: H is conserved (Eq. 10–8):", [r"(I + m r_1^2)\,\omega_1 = (I + m r_2^2)\,\omega_2"]),
           ("Step 2 — Moments of inertia:", [rf"I_1 = 2\times10^6 + 20\,000(30)^2 = 20\times10^6 \qquad I_2 = {d(S['omega2']*0+ (Is+ml6*r2**2)/1e6,1)}\times10^6\ \mathrm{{kg\,m^2}}"]),
           ("Step 3 — New speed and energies:", [rf"\omega_2 = \frac{{20(0.2)}}{{6.5}} = {d(S['omega2'],4)}\ \mathrm{{rad/s}}", rf"T_1 = {d(S['T1']/1000,0)}\ \mathrm{{kJ}} \qquad T_2 = {d(S['T2']/1000,0)}\ \mathrm{{kJ}}"]),
           ("note", f"The kinetic energy rises by {d(S['dT']/1000,0)} kJ. It comes from the trolley drive, which must pull the load inwards against its centripetal tendency. This is why trolley drives on slewing cranes are interlocked with the slew brake.")],
    answer=f"ω₂ = {d(S['omega2'],4)} rad/s (×3.08); T rises from {d(S['T1']/1000,0)} kJ to {d(S['T2']/1000,0)} kJ (+{d(S['dT']/1000,0)} kJ)",
    check="mec310dyn.spin_change(20e6, 0.2, 6.5e6)")
Sc = m.spin_change(4.0, 1500*2*math.pi/60, 16.0)
Bp = dict(title="Clutch Engaging a Winch Drum",
    text=["An engine flywheel (I = 4 kg·m²) turning at 1500 rpm is suddenly clutched to a winch drum (I = 12 kg·m²) at rest. The engine torque during the short engagement can be neglected. Find the common speed in rpm and the fraction of the kinetic energy lost in the clutch."],
    steps=[("Step 1 — No external torque on the pair during engagement:", [rf"4\,\omega_1 = (4 + 12)\,\omega_2 \;\Rightarrow\; \omega_2 = \frac{{\omega_1}}{{4}} = {d(Sc['omega2'],3)}\ \mathrm{{rad/s}} = 375\ \mathrm{{rpm}}"]),
           ("Step 2 — Energies:", [rf"T_1 = \tfrac12(4)(157.08)^2 = {d(Sc['T1'],0)}\ \mathrm J \qquad T_2 = {d(Sc['T2'],0)}\ \mathrm J"]),
           ("Step 3 — Fraction lost (as heat in the clutch plates):", [rf"\frac{{T_1 - T_2}}{{T_1}} = {d(-Sc['dT']/Sc['T1'],2)} = 75\%"])],
    answer=f"375 rpm; {d(-Sc['dT'],0)} J lost, 75% of the initial energy", check="mec310dyn.spin_change(4, 157.08, 16)", lines=7)
B.pair("10.6", 5, A, Bp)
B.uses("10.6", ["10–8"])

# ===================== Set 6: eccentric impact =====================
Lb, mb, mk, e7 = 1.2, 10.0, 5.0, 0.5
IOp = mb*Lb**2/3; w1p = math.sqrt(mb*g*(Lb/2)*2/IOp); R7 = m.pinned_impact(IOp, mk, Lb, w1p, 0.0, e7)
A = dict(title="Pendulum Impact Tester for Fender Blocks",
    text=["A fender-testing pendulum is a uniform bar (10 kg, 1.2 m) pivoted at its upper end O. It is released from the horizontal and, when vertical, its lower end strikes a 5 kg test block resting on a smooth surface. The coefficient of restitution is 0.5. Find:",
          "(a) the angular velocity of the bar just before impact;", "(b) the velocity of the block and the angular velocity of the bar just after impact;", "(c) the energy lost in the impact."],
    fig=("fig10_3.png", 4.8, 2.4, "Figure 10–3", "Eccentric impact: angular momentum about the pin is conserved"),
    steps=[("Step 1 — (a) Energy, I_O = mL²/3 = 4.8 kg·m², G drops 0.6 m:", [rf"\tfrac12(4.8)\omega_1^2 = 10(9.81)(0.6) \;\Rightarrow\; \omega_1 = {d(w1p,3)}\ \mathrm{{rad/s}}"]),
           ("Step 2 — (b) During the impact the pin impulse has no moment about O, so H_O of bar + block is conserved:", [r"4.8\,\omega_1 = 4.8\,\omega_2 + 5(1.2)\,v_2"]),
           ("Step 3 — Restitution at the contact point (Eq. 10–9):", [r"v_2 - 1.2\,\omega_2 = 0.5\,(1.2\,\omega_1 - 0)"]),
           ("Step 4 — Solve the two equations:", [rf"\omega_2 = {d(R7['omega2'],4)}\ \mathrm{{rad/s}} \qquad v_2 = {d(R7['v2'],3)}\ \mathrm{{m/s}}"]),
           ("Step 5 — (c) Energy before minus after:", [rf"T_1 = \tfrac12(4.8)({d(w1p,3)})^2 = {d(0.5*IOp*w1p**2,2)}\ \mathrm J", rf"T_2 = \tfrac12(4.8)({d(R7['omega2'],3)})^2 + \tfrac12(5)({d(R7['v2'],3)})^2 \qquad \Delta T = {d(R7['T_loss'],2)}\ \mathrm J"]),
           ("note", "Linear momentum of bar + block is not conserved: the pin pushes on the bar during the impact. Only H_O is.")],
    answer=f"(a) ω₁ = {d(w1p,3)} rad/s; (b) v₂ = {d(R7['v2'],3)} m/s, ω₂ = {d(R7['omega2'],4)} rad/s; (c) {d(R7['T_loss'],2)} J lost",
    check="mec310dyn.pinned_impact(4.8, 5, 1.2, 4.952, 0, 0.5)")
mp_, Mp, Lp, v0 = 2.0, 40.0, 4.0, 5.0; Ipl = Mp*Lp**2/12
Amat = np.array([[mp_, Mp, 0], [mp_*Lp/2, 0, Ipl], [1, -1, -Lp/2]]); bvec = np.array([mp_*v0, mp_*v0*Lp/2, 0.0])
vp, vbar, wpl = np.linalg.solve(Amat, bvec); Tl = 0.5*mp_*v0**2 - 0.5*mp_*vp**2 - 0.5*Mp*vbar**2 - 0.5*Ipl*wpl**2
Bp = dict(title="Block Striking a Plank on Smooth Ice",
    text=["A 4 m plank (40 kg) lies at rest on smooth ice. A 2 kg block sliding at 5 m/s, perpendicular to the plank, strikes it at one end. The impact is plastic at the contact point (e = 0). Find the velocity of the block, the velocity of the plank's mass centre and the plank's angular velocity just after impact, and the energy lost."],
    steps=[("Step 1 — Nothing outside acts during the impact: linear momentum is conserved, and so is angular momentum about G:", [r"2(5) = 2v' + 40\bar v \qquad 2(5)(2) = 2v'(2) + \tfrac{1}{12}(40)(4)^2\,\omega"]),
           ("Step 2 — e = 0: the struck end moves with the block:", [r"\bar v + 2\omega = v'"]),
           ("Step 3 — Solve the three equations:", [rf"v' = {d(vp,4)}\ \mathrm{{m/s}} \qquad \bar v = {d(vbar,4)}\ \mathrm{{m/s}} \qquad \omega = {d(wpl,4)}\ \mathrm{{rad/s}}"]),
           ("Step 4 — Energy lost:", [rf"\Delta T = 25 - {d(25 - Tl,3)} = {d(Tl,3)}\ \mathrm J"])],
    answer=f"v′ = {d(vp,4)} m/s; v̄ = {d(vbar,4)} m/s; ω = {d(wpl,4)} rad/s; {d(Tl,3)} J lost", check="app: T10 → Solve → Impact (free body)", lines=9)
B.pair("10.7", 6, A, Bp)
B.uses("10.7", ["10–8", "10–9", "10–6"])

mrl, rrl, hk = 100.0, 0.5, 0.1
Kr = m.kerb_climb(mrl, rrl, m.inertia("disk", mrl, r=rrl), hk, 1.0)
A = dict(title="Cable Reel Rolling into a Kerb",
    text=["A cable reel, modelled as a solid cylinder of radius 0.5 m, rolls without slipping on the quay and hits a kerb 0.1 m high. Assume the reel does not rebound or slip at the corner P of the kerb. Find the smallest rolling speed for which it rolls up onto the kerb."],
    fig=("fig10_4.png", 4.6, 2.2, "Figure 10–4", "The impulse at the kerb corner P has no moment about P"),
    steps=[("Step 1 — During the impact the only large force acts at P, so H_P is conserved. Before (Eq. 10–6 about P):", [r"H_P = m v_1(r - h) + \bar I\frac{v_1}{r} = m v_1(0.4) + \tfrac12 m(0.5)v_1 = 0.65\,m v_1"]),
           ("Step 2 — After, it pivots about P:", [r"I_P = \bar I + m r^2 = 1.5\,m(0.5)^2 = 0.375\,m", rf"\omega_2 = \frac{{0.65\,v_1}}{{0.375}} = {d(Kr['omega2'],4)}\,v_1"]),
           ("Step 3 — To climb, its kinetic energy must lift G by h = 0.1 m:", [r"\tfrac12(0.375\,m)\,\omega_2^2 \ge m(9.81)(0.1)", rf"\omega_2 \ge 2.2873\ \mathrm{{rad/s}} \;\Rightarrow\; v_1 \ge {d(Kr['v_min'],3)}\ \mathrm{{m/s}}"]),
           ("note", "Energy is not conserved through the impact (some is lost at P), so you must use angular momentum first and energy only after the impact.")],
    answer=f"v₁ ≥ {d(Kr['v_min'],3)} m/s", check="mec310dyn.kerb_climb(100, 0.5, 12.5, 0.1, 1.32)")
mpp, rpp, hp = 50.0, 0.4, 0.05
Kp = m.kerb_climb(mpp, rpp, m.inertia("ring", mpp, r=rpp), hp, 1.0)
Bp = dict(title="Pipe Rolling into a Step",
    text=["A thin-walled pipe (radius 0.4 m) rolls without slipping towards a 50 mm step and hits it without rebounding or slipping. (a) Find the smallest rolling speed for which it climbs the step. (b) What fraction of its kinetic energy is lost in the impact?"],
    steps=[("Step 1 — H_P before and I_P after (Ī = mr²):", [r"H_P = m v_1(0.35) + m(0.4)^2\frac{v_1}{0.4} = 0.75\,m v_1 \qquad I_P = 2m(0.4)^2 = 0.32\,m"]),
           ("Step 2 — (a) ω₂ = 2.3438 v₁; climbing needs ½(0.32m)ω₂² ≥ m(9.81)(0.05):", [rf"\omega_2 \ge 1.7509\ \mathrm{{rad/s}} \;\Rightarrow\; v_1 \ge {d(Kp['v_min'],3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — (b) T₁ = m v₁² (pipe); T₂ = ½(0.32m)(2.3438v₁)²:", [rf"\frac{{T_2}}{{T_1}} = 0.16(2.3438)^2 = {d(0.16*2.34375**2,4)} \;\Rightarrow\; {d(100*(1 - 0.16*2.34375**2),1)}\%\ \text{{lost}}"])],
    answer=f"(a) v₁ ≥ {d(Kp['v_min'],3)} m/s; (b) {d(100*(1-0.16*2.34375**2),1)}% of T is lost", check="mec310dyn.kerb_climb(50, 0.4, 8, 0.05, 0.75)", lines=7)
B.pair("10.8", 6, A, Bp)
B.uses("10.8", ["10–6", "10–4"])

# ===================== cards =====================
B.card("10–1", "kinetic energy", r"T = \tfrac12 m\bar v^2 + \tfrac12\bar I\omega^2")
B.card("10–2", "fixed axis / rolling", r"T = \tfrac12 I_O\omega^2")
B.card("10–3", "work of a couple", r"U = M\,\Delta\theta")
B.card("10–4", "work–energy", r"T_1 + U_{1\to2} = T_2")
B.card("10–5", "power", r"P = M\omega")
B.card("10–6", "momentum of a body", r"m\bar{\mathbf v},\ \ H_G = \bar I\omega")
B.card("10–7", "angular impulse (O)", r"I_O\omega_1 + \int M_O dt = I_O\omega_2")
B.card("10–8", "conservation of H", r"(H_O)_1 = (H_O)_2")
B.card("10–9", "restitution", r"v_2' - v_1' = -e\,(v_2 - v_1)")

# ===================== more practice =====================
B.extra("M10.1", "Flywheel energy", "A 2 t flywheel with radius of gyration 0.8 m turns at 600 rpm. How much energy does it give up when it slows to 540 rpm?", "ΔT = ½(1280)(62.83² − 56.55²) = 480 kJ")
B.extra("M10.2", "Rod falling from vertical", "A uniform rod of length L, pinned at its lower end, falls from vertical. Find ω when it is horizontal.", "ω = √(3g/L)")
B.extra("M10.3", "Sphere up a ramp", "A solid sphere rolls at 3 m/s onto a 15° ramp. How far up the ramp does it roll?", "7/10 v² = g s sin θ → s = 2.48 m")
B.extra("M10.4", "Spinning skater rule", "A turntable (I = 500 kg·m²) turns at 1 rad/s with a 100 kg operator at 2 m. The operator walks to the axis. Find the new ω.", "ω = 900/500 = 1.8 rad/s")
B.extra("M10.5", "Bar struck at the centre of percussion", "A uniform bar of length L pinned at its top end is struck horizontally at distance d below the pin. Find d for which the pin feels no horizontal impulse.", "d = I_O/(m L/2) = 2L/3")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
