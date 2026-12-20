import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import numpy as np
import mec310dyn as m
from fourbar import fourbar

B = Book("08")
d = lambda x, n=2: f"{float(x):.{n}f}"
rpm = lambda n: n*2*math.pi/60

# ===================== Set 1: rotation about a fixed axis =====================
# 8.1A hoist drum, uniform acceleration from rest
r1, n1, t1 = 0.4, 60.0, 3.0
w1 = rpm(n1); a1 = w1/t1; th1 = 0.5*a1*t1**2; rev1 = th1/(2*math.pi); vL = r1*w1; aL = r1*a1
P1 = m.rotation_point((r1, 0), w1, a1)
A = dict(title="Winch Drum Starting Up",
    text=["The drum of a mooring winch has a radius of 0.4 m. It starts from rest and accelerates uniformly to 60 rpm in 3 s, winding in a rope. Find:",
          "(a) the angular acceleration and the number of revolutions made in the 3 s;", "(b) the speed and acceleration of the rope at t = 3 s;", "(c) the magnitude of the acceleration of a point on the rim of the drum just before t = 3 s."],
    steps=[("Step 1 — Units first: 60 rpm in rad/s:", [rf"\omega = 60\cdot\frac{{2\pi}}{{60}} = {d(w1,3)}\ \mathrm{{rad/s}}"]),
           ("Step 2 — (a) Constant α (Eq. 8–4):", [rf"\alpha = \frac{{\omega - \omega_0}}{{t}} = \frac{{{d(w1,3)}}}{{3}} = {d(a1,3)}\ \mathrm{{rad/s^2}}", rf"\theta = \tfrac12\alpha t^2 = {d(th1,3)}\ \mathrm{{rad}} = {d(rev1,2)}\ \mathrm{{rev}}"]),
           ("Step 3 — (b) The rope moves with the rim's tangential motion (Eq. 8–2):", [rf"v = r\omega = 0.4({d(w1,3)}) = {d(vL,3)}\ \mathrm{{m/s}} \qquad a = r\alpha = {d(aL,3)}\ \mathrm{{m/s^2}}"]),
           ("Step 4 — (c) A rim point also has a normal (centripetal) component:", [rf"a_t = r\alpha = {d(P1['a_t'],3)} \qquad a_n = r\omega^2 = 0.4({d(w1,3)})^2 = {d(P1['a_n'],3)}\ \mathrm{{m/s^2}}", rf"a = \sqrt{{a_t^2 + a_n^2}} = {d(np.hypot(P1['a_t'],P1['a_n']),3)}\ \mathrm{{m/s^2}}"]),
           ("note", "The rope only 'feels' the tangential acceleration rα. The rim point feels both, and at full speed rω² is about 19 times larger.")],
    answer=f"(a) α = {d(a1,3)} rad/s², {d(rev1,2)} rev; (b) v = {d(vL,3)} m/s, a = {d(aL,3)} m/s²; (c) {d(np.hypot(P1['a_t'],P1['a_n']),2)} m/s²",
    check=f"mec310dyn.rotation_point((0.4, 0), {d(w1,4)}, {d(a1,4)})")
rp, n0, nf, revs = 1.2, 90.0, 150.0, 20.0
w0, wf = rpm(n0), rpm(nf); al = (wf**2 - w0**2)/(2*revs*2*math.pi); tt = (wf - w0)/al; at_, an_ = rp*al, rp*wf**2
Bp = dict(title="Ship Propeller Speeding Up",
    text=["A ship's propeller of diameter 2.4 m speeds up uniformly from 90 rpm to 150 rpm while turning through 20 revolutions. Find:",
          "(a) its angular acceleration;", "(b) the time taken;", "(c) the speed and the magnitude of the acceleration of a blade tip at the end, when it reaches 150 rpm (still accelerating)."],
    steps=[("Step 1 — Convert:", [rf"\omega_0 = {d(w0,3)}\ \mathrm{{rad/s}} \qquad \omega = {d(wf,3)}\ \mathrm{{rad/s}} \qquad \Delta\theta = 20(2\pi) = {d(revs*2*math.pi,2)}\ \mathrm{{rad}}"]),
           ("Step 2 — (a) and (b):", [rf"\alpha = \frac{{\omega^2 - \omega_0^2}}{{2\Delta\theta}} = {d(al,4)}\ \mathrm{{rad/s^2}}", rf"t = \frac{{\omega - \omega_0}}{{\alpha}} = {d(tt,2)}\ \mathrm s"]),
           ("Step 3 — (c) Tip at r = 1.2 m:", [rf"v = 1.2({d(wf,3)}) = {d(rp*wf,2)}\ \mathrm{{m/s}}", rf"a_t = {d(at_,4)} \qquad a_n = {d(an_,1)} \qquad a = {d(np.hypot(at_,an_),1)}\ \mathrm{{m/s^2}}"])],
    answer=f"(a) α = {d(al,4)} rad/s²; (b) t = {d(tt,2)} s; (c) v = {d(rp*wf,2)} m/s, a = {d(np.hypot(at_,an_),1)} m/s²",
    check=f"mec310dyn.rotation_point((1.2, 0), {d(wf,4)}, {d(al,4)})", lines=8)
B.pair("8.1", 1, A, Bp)
B.uses("8.1", ["8–4", "8–4b", "8–2"])

# 8.2A slewing jib: vectors
rh = (20.0, 15.0); ws, als = 0.2, 0.05
Ph = m.rotation_point(rh, ws, als)
A = dict(title="Slewing Crane Hook",
    text=["A port crane slews (rotates about its vertical axis O) anticlockwise when seen from above. At the instant shown in plan, the hook is at r = (20 i + 15 j) m from the axis, the angular velocity is 0.2 rad/s and the crane is speeding up at 0.05 rad/s². Treat the hook as a point fixed to the jib. Find the velocity and acceleration vectors of the hook and their magnitudes."],
    steps=[("Step 1 — Velocity (Eq. 8–1): k × (x i + y j) = −y i + x j:", [rf"\mathbf v = 0.2\,\mathbf k\times(20\,\mathbf i + 15\,\mathbf j) = {d(Ph['v'][0],1)}\,\mathbf i + {d(Ph['v'][1],1)}\,\mathbf j\ \mathrm{{m/s}}", rf"v = 0.2(25) = {d(Ph['speed'],1)}\ \mathrm{{m/s}}"]),
           ("Step 2 — Acceleration (Eq. 8–2):", [r"\mathbf a = 0.05\,\mathbf k\times\mathbf r - 0.2^2\,\mathbf r", rf"\mathbf a = ({d(-0.05*15,2)}\,\mathbf i + {d(0.05*20,2)}\,\mathbf j) - ({d(0.04*20,2)}\,\mathbf i + {d(0.04*15,2)}\,\mathbf j)", rf"\mathbf a = {d(Ph['a'][0],2)}\,\mathbf i + {d(Ph['a'][1],2)}\,\mathbf j\ \mathrm{{m/s^2}} \qquad a = {d(np.linalg.norm(Ph['a']),3)}\ \mathrm{{m/s^2}}"]),
           ("note", "Check with the components: a_t = rα = 25(0.05) = 1.25 and a_n = rω² = 25(0.04) = 1.00, so a = √(1.25² + 1.00²) = 1.601 m/s² ✓.")],
    answer=f"v = ({d(Ph['v'][0],1)}, {d(Ph['v'][1],1)}) m/s, 5.0 m/s; a = ({d(Ph['a'][0],2)}, {d(Ph['a'][1],2)}) m/s², {d(np.linalg.norm(Ph['a']),3)} m/s²",
    check="mec310dyn.rotation_point((20, 15), 0.2, 0.05)")
rA_, rB_, nA, rD = 0.075, 0.300, 1450.0, 0.25; aA_ = 20.0
wA = rpm(nA); vbelt = rA_*wA; wB = vbelt/rB_; vcon = rD*wB; aB_ = aA_*rA_/rB_; anA = rA_*wA**2
Bp = dict(title="Belt Drive to a Conveyor",
    text=["An electric motor turns pulley A (radius 75 mm) at 1450 rpm. A belt, which does not slip, drives pulley B (radius 300 mm). Pulley B is on the same shaft as the conveyor drum (radius 250 mm). Find:",
          "(a) the belt speed and the angular velocity of B;", "(b) the speed of the conveyor belt;", "(c) the normal acceleration of a point on the rim of pulley A;", "(d) the angular acceleration of B when the motor accelerates at 20 rad/s²."],
    steps=[("Step 1 — (a) The belt has the rim speed of both pulleys:", [rf"v_{{belt}} = r_A\omega_A = 0.075({d(wA,2)}) = {d(vbelt,3)}\ \mathrm{{m/s}}", rf"\omega_B = \frac{{v_{{belt}}}}{{r_B}} = {d(wB,3)}\ \mathrm{{rad/s}}"]),
           ("Step 2 — (b) and (c):", [rf"v_{{con}} = 0.25({d(wB,3)}) = {d(vcon,3)}\ \mathrm{{m/s}}", rf"a_n = r_A\omega_A^2 = {d(anA,0)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (d) The tangential accelerations of the rims are equal:", [rf"r_A\alpha_A = r_B\alpha_B \;\Rightarrow\; \alpha_B = {d(aB_,2)}\ \mathrm{{rad/s^2}}"])],
    answer=f"(a) {d(vbelt,3)} m/s, ω_B = {d(wB,3)} rad/s; (b) {d(vcon,3)} m/s; (c) {d(anA,0)} m/s²; (d) α_B = {d(aB_,2)} rad/s²",
    check=f"mec310dyn.rotation_point((0.075, 0), {d(wA,3)})", lines=8)
B.pair("8.2", 1, A, Bp)
B.uses("8.2", ["8–1", "8–2"])

# ===================== Set 2: relative velocity =====================
rc, lc, nc, thc = 0.075, 0.25, 1500.0, 60.0
wc = rpm(nc); S = m.slider_crank(rc, lc, thc, wc); phc = math.radians(S["phi_deg"]); thr = math.radians(thc)
vAc = rc*wc
A = dict(title="Compressor Slider-Crank: Velocity",
    text=["In the air compressor of a tug (Figure 8–2), crank OA (75 mm) turns anticlockwise at a constant 1500 rpm. The connecting rod AB is 250 mm long and piston B moves along the horizontal line through O. For θ = 60° (the angle of OA from OB), find the angular velocity of the rod AB and the velocity of the piston."],
    steps=[("Step 1 — Geometry. The rod angle φ below the line OB:", [rf"\sin\varphi = \frac{{0.075\sin 60^\circ}}{{0.25}} \;\Rightarrow\; \varphi = {d(S['phi_deg'],2)}^\circ", rf"\mathbf r_{{B/A}} = 0.25(\cos\varphi\,\mathbf i - \sin\varphi\,\mathbf j) = {d(lc*math.cos(phc),4)}\,\mathbf i - {d(lc*math.sin(phc),4)}\,\mathbf j"]),
           ("Step 2 — Velocity of A (crank, Eq. 8–1):", [rf"\omega = {d(wc,2)}\ \mathrm{{rad/s}} \qquad v_A = r\omega = {d(vAc,3)}\ \mathrm{{m/s}}", rf"\mathbf v_A = {d(-vAc*math.sin(thr),3)}\,\mathbf i + {d(vAc*math.cos(thr),3)}\,\mathbf j"]),
           ("Step 3 — Eq. (8–5) with v_B = v_B i (along the guide):", [rf"v_B\,\mathbf i = \mathbf v_A + \omega_{{AB}}\,\mathbf k\times\mathbf r_{{B/A}}", rf"\mathbf k\times\mathbf r_{{B/A}} = {d(lc*math.sin(phc),4)}\,\mathbf i + {d(lc*math.cos(phc),4)}\,\mathbf j"]),
           ("Step 4 — j components, then i components:", [rf"0 = {d(vAc*math.cos(thr),3)} + {d(lc*math.cos(phc),4)}\,\omega_{{AB}} \;\Rightarrow\; \omega_{{AB}} = {d(S['omega_AB'],2)}\ \mathrm{{rad/s}}", rf"v_B = {d(-vAc*math.sin(thr),3)} + {d(lc*math.sin(phc),4)}({d(S['omega_AB'],2)}) = {d(S['v_B'],2)}\ \mathrm{{m/s}}"]),
           ("note", "ω_AB is negative, so the rod turns clockwise at this instant. v_B is negative: the piston moves towards O.")],
    answer=f"ω_AB = {d(-S['omega_AB'],2)} rad/s clockwise; v_B = {d(-S['v_B'],2)} m/s towards O",
    check="mec310dyn.slider_crank(0.075, 0.25, 60, 157.08)")
Lr, vr, thr2 = 5.0, 0.8, math.radians(30)
wr = vr/(Lr*math.sin(thr2)); vBr = -vr/math.tan(thr2)
vchk = m.rel_velocity((vr, 0), wr, (-Lr*math.cos(thr2), Lr*math.sin(thr2)))
Bp = dict(title="Loading Ramp Sliding Down a Wall",
    text=["A 5 m loading ramp rests with its upper end B against a vertical wall and its lower end A on the floor. End A is pulled away from the wall at a constant 0.8 m/s. When the ramp makes 30° with the floor, find the angular velocity of the ramp and the velocity of end B."],
    steps=[("Step 1 — Axes: x away from the wall, y up. B is up and back from A:", [rf"\mathbf r_{{B/A}} = -5\cos 30^\circ\,\mathbf i + 5\sin 30^\circ\,\mathbf j = -{d(Lr*math.cos(thr2),3)}\,\mathbf i + {d(Lr*math.sin(thr2),1)}\,\mathbf j"]),
           ("Step 2 — Eq. (8–5) with v_A = 0.8 i, v_B = v_B j:", [rf"v_B\,\mathbf j = 0.8\,\mathbf i + \omega(-{d(Lr*math.sin(thr2),1)}\,\mathbf i - {d(Lr*math.cos(thr2),3)}\,\mathbf j)"]),
           ("Step 3 — i, then j:", [rf"0 = 0.8 - 2.5\,\omega \;\Rightarrow\; \omega = {d(wr,2)}\ \mathrm{{rad/s}}\ \text{{(anticlockwise)}}", rf"v_B = -{d(Lr*math.cos(thr2),3)}({d(wr,2)}) = {d(vBr,3)}\ \mathrm{{m/s}}\ \text{{(down)}}"])],
    answer=f"ω = {d(wr,2)} rad/s anticlockwise; v_B = {d(-vBr,3)} m/s downwards",
    check="mec310dyn.rel_velocity((0.8, 0), 0.32, (-4.330, 2.5))", lines=8)
B.pair("8.3", 2, A, Bp)
B.uses("8.3", ["8–1", "8–5"])

# ===================== Set 3: instantaneous centre =====================
Rw, vG = 0.6, 1.2; ww = vG/Rw
vtop = ww*2*Rw; vfront = ww*Rw*math.sqrt(2); vlow = ww*(Rw - 0.3)
A = dict(title="Gantry Crane Wheel",
    text=["A wheel of a rubber-tyred gantry crane has a radius of 0.6 m and rolls without slipping to the right with its centre moving at 1.2 m/s. Using the instantaneous centre, find:",
          "(a) the angular velocity of the wheel;", "(b) the velocity of the highest point D;", "(c) the velocity of point B at the front, level with the axle;", "(d) the velocity of a valve E, 0.3 m directly below the centre."],
    fig=("fig8_4.png", 4.8, 2.3, "Figure 8–4", "A wheel rolling without slipping turns about its contact point C"),
    steps=[("Step 1 — The contact point C has zero velocity (no slip), so C is the instantaneous centre (Eq. 8–7):", [rf"\omega = \frac{{v_G}}{{CG}} = \frac{{1.2}}{{0.6}} = {d(ww,1)}\ \mathrm{{rad/s}}\ \text{{clockwise}}"]),
           ("Step 2 — Each point moves perpendicular to its line from C, at ω times the distance:", [rf"v_D = 2(1.2) = {d(vtop,1)}\ \mathrm{{m/s}} \to", rf"v_B = 2(0.6\sqrt{{2}}) = {d(vfront,3)}\ \mathrm{{m/s}}\ \searrow 45^\circ", rf"v_E = 2(0.6 - 0.3) = {d(vlow,1)}\ \mathrm{{m/s}} \to"]),
           ("note", "B is up and in front of C, so v_B (⊥ CB) points forwards and down at 45°. Check with Eq. 8–5: v_B = 1.2 i + (−2 k) × 0.6 i = 1.2 i − 1.2 j ✓.")],
    answer=f"(a) {d(ww,1)} rad/s clockwise; (b) {d(vtop,1)} m/s forwards; (c) {d(vfront,3)} m/s at 45° below the horizontal; (d) {d(vlow,1)} m/s forwards",
    check="mec310dyn.rel_velocity((1.2, 0), -2, (0.6, 0)) → (1.2, −1.2) ✓")
Ro, Ri, vc = 0.6, 0.3, 0.5
wsp = vc/(Ro + Ri); vGs = Ro*wsp; pay = vc - vGs
Bp = dict(title="Cable Reel on the Quay",
    text=["A cable reel has flanges of radius 0.6 m that roll without slipping on the quay, and a hub of radius 0.3 m. The cable comes off the top of the hub horizontally and is pulled forwards at a constant 0.5 m/s. Find:",
          "(a) the angular velocity of the reel;", "(b) the velocity of the centre of the reel;", "(c) whether cable is wound on or paid out, and at what rate."],
    steps=[("Step 1 — The contact point C with the quay is the instantaneous centre. The cable point on top of the hub is 0.6 + 0.3 = 0.9 m above C:", [rf"\omega = \frac{{0.5}}{{0.9}} = {d(wsp,4)}\ \mathrm{{rad/s}}\ \text{{clockwise}}"]),
           ("Step 2 — (b) Centre, 0.6 m above C:", [rf"v_G = 0.6({d(wsp,4)}) = {d(vGs,3)}\ \mathrm{{m/s}}\ \text{{forwards}}"]),
           ("Step 3 — (c) The hand moves at 0.5 m/s, the reel's centre at 0.333 m/s, so the gap grows:", [rf"0.5 - {d(vGs,3)} = {d(pay,3)}\ \mathrm{{m/s}} = r_{{hub}}\,\omega = 0.3({d(wsp,4)})\ \checkmark"])],
    answer=f"(a) ω = {d(wsp,3)} rad/s clockwise; (b) v_G = {d(vGs,3)} m/s forwards; (c) cable is paid out at {d(pay,3)} m/s",
    check="app: T08 → Learn → Instantaneous centre", lines=8)
B.pair("8.4", 3, A, Bp)
B.uses("8.4", ["8–7", "8–8"])

F = fourbar(0.1, 0.25, 0.2, (0.25, 0), 60, 4.0)
Bm, Cm, Im = F["B"]*1000, F["C"]*1000, F["I"]*1000
A = dict(title="Four-Bar Linkage of a Hatch Cover",
    text=[f"The hatch-cover mechanism is a four-bar linkage ABCD with ground pivots A (0, 0) and D (250, 0) mm. Crank AB = 100 mm turns anticlockwise at 4 rad/s; coupler BC = 250 mm and rocker CD = 200 mm. At the instant shown, B is at ({d(Bm[0],1)}, {d(Bm[1],1)}) mm and C at ({d(Cm[0],1)}, {d(Cm[1],1)}) mm. Using the instantaneous centre of BC, find the angular velocities of BC and CD."],
    steps=[("Step 1 — v_B ⊥ AB and v_C ⊥ DC, so the IC of BC is where lines AB and DC (both extended) meet:", [rf"I = ({d(Im[0],1)},\ {d(Im[1],1)})\ \mathrm{{mm}}", rf"IB = {d(F['IB']*1000,1)}\ \mathrm{{mm}} \qquad IC = {d(F['IC_']*1000,1)}\ \mathrm{{mm}}"]),
           ("Step 2 — Crank: v_B = AB·ω_AB:", [r"v_B = 0.1(4) = 0.400\ \mathrm{m/s}"]),
           ("Step 3 — Coupler about I, then the rocker:", [rf"\omega_{{BC}} = \frac{{0.400}}{{{d(F['IB'],4)}}} = {d(-F['wBC'],4)}\ \mathrm{{rad/s}}", rf"v_C = {d(-F['wBC'],4)}({d(F['IC_'],4)}) = {d(np.linalg.norm(F['vC']),4)}\ \mathrm{{m/s}}", rf"\omega_{{CD}} = \frac{{{d(np.linalg.norm(F['vC']),4)}}}{{0.2}} = {d(F['wCD'],3)}\ \mathrm{{rad/s}}"]),
           ("note", "Directions: B moves up-left (⊥ AB). For B to move that way about I, which is up and right of B, BC turns clockwise. C then moves up-left about I, so CD turns anticlockwise about D.")],
    answer=f"ω_BC = {d(-F['wBC'],3)} rad/s clockwise; ω_CD = {d(F['wCD'],3)} rad/s anticlockwise",
    check="mec310dyn.rel_velocity((-0.3464, 0.2), -0.7563, (0.2235, 0.1120))  → v_C ⊥ DC ✓")
rs, ls, ns = 0.1, 0.4, 900.0; wsd = rpm(ns)
S90 = m.slider_crank(rs, ls, 90, wsd); S45 = m.slider_crank(rs, ls, 45, wsd)
# IC at 45°: intersection of line OA extended and vertical through B
th45 = math.radians(45); xB45 = S45["x_B"]; I45 = np.array([xB45, xB45*math.tan(th45)])
A45 = np.array([rs*math.cos(th45), rs*math.sin(th45)]); IA = np.linalg.norm(I45 - A45); IB45 = I45[1]
Bp = dict(title="Slider-Crank by Instantaneous Centres",
    text=["A pump crank OA (100 mm) turns anticlockwise at a constant 900 rpm; connecting rod AB is 400 mm and piston B slides on the horizontal line through O. Using the instantaneous centre of AB, find ω_AB and v_B when:",
          "(a) θ = 90° (crank vertical);", "(b) θ = 45°."],
    steps=[("Step 1 — Crank: ω = 94.25 rad/s, v_A = 0.1(94.25) = 9.425 m/s ⊥ OA.", []),
           ("Step 2 — (a) θ = 90°: v_A and v_B are both horizontal, so the perpendiculars are parallel and I is at infinity:", [rf"\omega_{{AB}} = 0 \qquad v_B = v_A = {d(abs(S90['v_B']),3)}\ \mathrm{{m/s}}\ \text{{towards O}}"]),
           ("Step 3 — (b) θ = 45°. Geometry: φ = 10.18°, x_B = 0.0707 + 0.4 cos φ:", [rf"x_B = {d(xB45,4)}\ \mathrm m"]),
           ("Step 4 — I lies on line OA extended and on the vertical through B:", [rf"I = ({d(xB45,4)},\ {d(I45[1],4)}) \qquad IA = {d(IA,4)} \qquad IB = {d(IB45,4)}\ \mathrm m"]),
           ("Step 5 — Rotate about I:", [rf"\omega_{{AB}} = \frac{{9.425}}{{{d(IA,4)}}} = {d(abs(S45['omega_AB']),2)}\ \mathrm{{rad/s}} \qquad v_B = {d(abs(S45['omega_AB']),2)}({d(IB45,4)}) = {d(abs(S45['v_B']),3)}\ \mathrm{{m/s}}"])],
    answer=f"(a) ω_AB = 0, v_B = {d(abs(S90['v_B']),3)} m/s towards O; (b) ω_AB = {d(abs(S45['omega_AB']),2)} rad/s clockwise, v_B = {d(abs(S45['v_B']),3)} m/s towards O",
    check="mec310dyn.slider_crank(0.1, 0.4, 45, 94.248)", lines=9)
B.pair("8.5", 3, A, Bp)
B.uses("8.5", ["8–7", "8–1"])

# ===================== Set 4: relative acceleration =====================
c1 = wc**2*rc*math.sin(thr); c2 = S["omega_AB"]**2*lc*math.sin(phc)
A = dict(title="Compressor Slider-Crank: Acceleration",
    text=["For the compressor of Illustrative Problem 8.3 (OA = 75 mm, AB = 250 mm, 1500 rpm constant, θ = 60°), find the angular acceleration of the rod and the acceleration of the piston. Use ω = 157.08 rad/s, ω_AB = −24.40 rad/s and φ = 15.06° from Problem 8.3."],
    steps=[("Step 1 — Crank at constant ω (α = 0), Eq. (8–2):", [rf"\mathbf a_A = -\omega^2\mathbf r_A = -{d(wc**2*rc*math.cos(thr),1)}\,\mathbf i - {d(c1,1)}\,\mathbf j\ \mathrm{{m/s^2}}"]),
           ("Step 2 — Eq. (8–6) with a_B = a_B i:", [r"a_B\,\mathbf i = \mathbf a_A + \alpha_{AB}\,\mathbf k\times\mathbf r_{B/A} - \omega_{AB}^2\mathbf r_{B/A}", rf"\omega_{{AB}}^2\mathbf r_{{B/A}} = {d(S['omega_AB']**2,1)}({d(lc*math.cos(phc),4)}\,\mathbf i - {d(lc*math.sin(phc),4)}\,\mathbf j)"]),
           ("Step 3 — j components give α_AB:", [rf"0 = -{d(c1,1)} + {d(lc*math.cos(phc),4)}\,\alpha_{{AB}} + {d(c2,2)}", rf"\alpha_{{AB}} = {d(S['alpha_AB'],0)}\ \mathrm{{rad/s^2}}"]),
           ("Step 4 — i components give a_B:", [rf"a_B = -{d(wc**2*rc*math.cos(thr),1)} + {d(lc*math.sin(phc),4)}({d(S['alpha_AB'],0)}) - {d(S['omega_AB']**2*lc*math.cos(phc),1)}", rf"a_B = {d(S['a_B'],1)}\ \mathrm{{m/s^2}}"]),
           ("note", "The piston accelerates at about 66 g. This is why the project's slider-crank option asks for the forces on the piston pin.")],
    answer=f"α_AB = {d(S['alpha_AB'],0)} rad/s² anticlockwise; a_B = {d(-S['a_B'],1)} m/s² towards O",
    check="mec310dyn.slider_crank(0.075, 0.25, 60, 157.08)")
ar = wr**2/math.tan(thr2); aBr = -ar*Lr*math.cos(thr2) - wr**2*Lr*math.sin(thr2)
achk = m.rel_acceleration((0, 0), wr, ar, (-Lr*math.cos(thr2), Lr*math.sin(thr2)))
Bp = dict(title="Loading Ramp: Acceleration",
    text=["For the ramp of Your Turn 8.3 (L = 5 m, A pulled at a constant 0.8 m/s, θ = 30°, ω = 0.32 rad/s anticlockwise), find the angular acceleration of the ramp and the acceleration of end B."],
    steps=[("Step 1 — Eq. (8–6) with a_A = 0 and a_B = a_B j; r_B/A = (−4.330, 2.5) m:", [r"a_B\,\mathbf j = \alpha\,\mathbf k\times\mathbf r_{B/A} - \omega^2\mathbf r_{B/A}", r"\mathbf k\times\mathbf r_{B/A} = -2.5\,\mathbf i - 4.330\,\mathbf j"]),
           ("Step 2 — i components:", [rf"0 = -2.5\,\alpha + {d(wr**2,4)}(4.330) \;\Rightarrow\; \alpha = {d(ar,4)}\ \mathrm{{rad/s^2}}"]),
           ("Step 3 — j components:", [rf"a_B = -4.330({d(ar,4)}) - {d(wr**2,4)}(2.5) = {d(aBr,3)}\ \mathrm{{m/s^2}}"]),
           ("note", "Even though A moves at constant speed, B accelerates downwards, and faster and faster as the ramp flattens.")],
    answer=f"α = {d(ar,4)} rad/s² anticlockwise; a_B = {d(-aBr,3)} m/s² downwards",
    check="mec310dyn.rel_acceleration((0, 0), 0.32, 0.1774, (-4.330, 2.5))", lines=8)
B.pair("8.6", 4, A, Bp)
B.uses("8.6", ["8–6", "8–2"])

# ===================== Set 5: rolling and gears =====================
aG = 0.5; alw = -aG/Rw
atop = m.rel_acceleration((aG, 0), -ww, alw, (0, Rw)); acon = m.rel_acceleration((aG, 0), -ww, alw, (0, -Rw))
A = dict(title="Gantry Crane Wheel Accelerating",
    text=["The gantry crane wheel of Illustrative Problem 8.4 (radius 0.6 m, rolling to the right without slipping) has v_G = 1.2 m/s and is speeding up at 0.5 m/s². Find:",
          "(a) the angular acceleration of the wheel;", "(b) the acceleration of the contact point C;", "(c) the acceleration of the highest point D."],
    steps=[("Step 1 — (a) Rolling: a_G = rα (Eq. 8–8), clockwise like ω:", [rf"\alpha = \frac{{0.5}}{{0.6}} = {d(-alw,3)}\ \mathrm{{rad/s^2}} \qquad \omega = 2\ \mathrm{{rad/s}}"]),
           ("Step 2 — (b) Eq. (8–6) from G to C, r_C/G = −0.6 j (clockwise ω, α are negative):", [rf"\mathbf a_C = 0.5\,\mathbf i + (-{d(-alw,3)}\,\mathbf k)\times(-0.6\,\mathbf j) - 2^2(-0.6\,\mathbf j)", rf"\mathbf a_C = {d(acon[0],2)}\,\mathbf i + {d(acon[1],2)}\,\mathbf j\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (c) r_D/G = 0.6 j:", [rf"\mathbf a_D = 0.5\,\mathbf i + 0.5\,\mathbf i - 4(0.6)\,\mathbf j = {d(atop[0],2)}\,\mathbf i {d(atop[1],2)}\,\mathbf j", rf"a_D = {d(np.linalg.norm(atop),2)}\ \mathrm{{m/s^2}}"]),
           ("note", "C has zero velocity but not zero acceleration: rω² = 2.4 m/s² straight up towards G. The instantaneous centre is only for velocities.")],
    answer=f"(a) α = {d(-alw,3)} rad/s² clockwise; (b) a_C = {d(acon[1],2)} m/s² upwards; (c) a_D = ({d(atop[0],2)}, {d(atop[1],2)}) m/s², {d(np.linalg.norm(atop),2)} m/s²",
    check="mec310dyn.rel_acceleration((0.5, 0), -2, -0.8333, (0, 0.6))")
Rt, vt, at = 0.5, 8.0, -3.0; wt = -vt/Rt; alt = -at/Rt
afr = m.rel_acceleration((at, 0), wt, alt, (Rt, 0)); atp = m.rel_acceleration((at, 0), wt, alt, (0, Rt))
Bp = dict(title="Terminal Tractor Braking",
    text=["A terminal tractor travels to the right at 8 m/s and brakes at 3 m/s². Its wheels (radius 0.5 m) roll without slipping. For one wheel, find:",
          "(a) ω and α;", "(b) the acceleration of the highest point;", "(c) the acceleration of the point at the front, level with the axle."],
    steps=[("Step 1 — (a) k out of the page; rolling right means clockwise (negative) ω:", [rf"\omega = -\frac{{8}}{{0.5}} = {d(wt,0)}\ \mathrm{{rad/s}} \qquad \alpha = -\frac{{a_G}}{{r}} = -\frac{{-3}}{{0.5}} = +{d(alt,0)}\ \mathrm{{rad/s^2}}"]),
           ("Step 2 — (b) r = 0.5 j; k × j = −i:", [rf"\mathbf a_{{top}} = -3\,\mathbf i + 6(-0.5\,\mathbf i) - 16^2(0.5\,\mathbf j) = {d(atp[0],0)}\,\mathbf i {d(atp[1],0)}\,\mathbf j\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (c) r = 0.5 i; k × i = j:", [rf"\mathbf a_{{front}} = -3\,\mathbf i + 6(0.5\,\mathbf j) - 256(0.5\,\mathbf i) = {d(afr[0],0)}\,\mathbf i + {d(afr[1],0)}\,\mathbf j\ \mathrm{{m/s^2}}"])],
    answer=f"(a) ω = 16 rad/s clockwise, α = 6 rad/s² anticlockwise; (b) ({d(atp[0],0)}, {d(atp[1],0)}) m/s²; (c) ({d(afr[0],0)}, {d(afr[1],0)}) m/s²",
    check="mec310dyn.rel_acceleration((-3, 0), -16, 6, (0, 0.5))", lines=8)
B.pair("8.7", 5, A, Bp)
B.uses("8.7", ["8–8", "8–6"])

Rg, rg, warm = 0.3, 0.1, 10.0
wp = warm*(Rg + rg)/rg; aAp = (Rg + rg)*warm**2; aP = aAp - wp**2*rg   # along OA: + towards O for aAp
vfar = warm*(Rg + rg)*2
A = dict(title="Planetary Gear in a Winch Gearbox",
    text=["In a winch gearbox, arm OA turns anticlockwise at a constant 10 rad/s about O and carries a planet gear (radius 100 mm, centre A). The planet meshes with a fixed sun gear (radius 300 mm, centre O). Find:",
          "(a) the angular velocity of the planet gear;", "(b) the velocity of the point on the planet farthest from O;", "(c) the acceleration of the planet's tooth in contact with the sun gear."],
    steps=[("Step 1 — Centre A moves on a circle of radius 0.4 m about O:", [rf"v_A = 0.4(10) = {d(warm*(Rg+rg),1)}\ \mathrm{{m/s}} \qquad a_A = 0.4(10)^2 = {d(aAp,0)}\ \mathrm{{m/s^2}}\ \text{{towards O}}"]),
           ("Step 2 — (a) The contact point P on the fixed sun gear is the planet's instantaneous centre:", [rf"\omega_p = \frac{{v_A}}{{PA}} = \frac{{4.0}}{{0.1}} = {d(wp,0)}\ \mathrm{{rad/s}}\ \text{{anticlockwise}}"]),
           ("Step 3 — (b) The far point is 0.2 m from P:", [rf"v = 40(0.2) = {d(vfar,1)}\ \mathrm{{m/s}}"]),
           ("Step 4 — (c) Eq. (8–6) from A to P (r_P/A = 0.1 m towards O, α_p = 0):", [rf"a_P = {d(aAp,0)} - 40^2(0.1) = {d(aP,0)}\ \mathrm{{m/s^2}}\ \text{{towards O}}"]),
           ("note", "a_P is 120 m/s² directed away from O, towards A. The tooth in contact is momentarily at rest but strongly accelerating, which loads gear teeth in impact.")],
    answer=f"(a) ω_p = {d(wp,0)} rad/s anticlockwise; (b) {d(vfar,1)} m/s; (c) a_P = {d(-aP,0)} m/s² directed from O towards A",
    check="mec310dyn.rel_acceleration((-40, 0), 40, 0, (-0.1, 0))  → (120, 0) ✓")
Rs, rsp, nsl = 1.5, 0.12, 1.5
wsl = rpm(nsl); wpin = wsl*(Rs + rsp)/rsp; wrel = wsl*Rs/rsp; vcen = wsl*(Rs + rsp); acon2 = rsp*wpin**2*Rs/(Rs + rsp)
acen = (Rs + rsp)*wsl**2
Bp = dict(title="Crane Slewing Drive",
    text=["The superstructure of a port crane slews at a constant 1.5 rpm. It carries a drive pinion (radius 0.12 m) that rolls around the outside of a fixed ring gear of radius 1.5 m, centred on the slewing axis. Find:",
          "(a) the speed of the pinion centre;", "(b) the absolute angular velocity of the pinion;", "(c) the pinion's angular velocity relative to the superstructure, in rpm (the gearbox output speed);", "(d) the acceleration of the pinion tooth in contact with the ring."],
    steps=[("Step 1 — (a) Pinion centre at 1.62 m from the axis:", [rf"\omega_s = {d(wsl,5)}\ \mathrm{{rad/s}} \qquad v_A = 1.62\,\omega_s = {d(vcen,4)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (b) The contact point is the pinion's IC:", [rf"\omega_p = \frac{{v_A}}{{0.12}} = {d(wpin,4)}\ \mathrm{{rad/s}}"]),
           ("Step 3 — (c) Relative to the superstructure:", [rf"\omega_p - \omega_s = {d(wrel,4)}\ \mathrm{{rad/s}} = {d(wrel*60/(2*math.pi),2)}\ \mathrm{{rpm}}"]),
           ("Step 4 — (d) As in Problem 8.8: a_A = 1.62 ω_s² towards the axis, then subtract ω_p² r_p:", [rf"a_P = {d(rsp*wpin**2,4)} - {d(acen,4)} = {d(acon2,4)}\ \mathrm{{m/s^2}}\ \text{{towards A}}"])],
    answer=f"(a) {d(vcen,4)} m/s; (b) {d(wpin,4)} rad/s; (c) {d(wrel*60/(2*math.pi),2)} rpm; (d) {d(acon2,3)} m/s² towards the pinion centre",
    check="app: T08 → Simulate (planetary gear)", lines=9)
B.pair("8.8", 5, A, Bp)
B.uses("8.8", ["8–7", "8–6"])

# ===================== cards =====================
B.card("8–1", "fixed axis: velocity", r"\mathbf v = \omega\,\mathbf k\times\mathbf r")
B.card("8–2", "fixed axis: accel.", r"a_t = r\alpha,\ a_n = r\omega^2")
B.card("8–4", "constant α", r"\omega = \omega_0 + \alpha t")
B.card("8–4b", "constant α (θ)", r"\omega^2 = \omega_0^2 + 2\alpha\Delta\theta")
B.card("8–5", "relative velocity", r"\mathbf v_B = \mathbf v_A + \omega\mathbf k\times\mathbf r_{B/A}")
B.card("8–6", "relative accel.", r"\mathbf a_B = \mathbf a_A + \alpha\mathbf k\times\mathbf r - \omega^2\mathbf r")
B.card("8–7", "instantaneous centre", r"v_P = \omega\,r_{P/I}")
B.card("8–8", "rolling, no slip", r"v_G = r\omega,\ a_G = r\alpha")

# ===================== more practice =====================
B.extra("M8.1", "Flywheel coasting down", "A flywheel turning at 1200 rpm coasts to rest with constant deceleration in 2 min. Find α and the number of revolutions.", "α = −1.047 rad/s²; 1200 rev")
B.extra("M8.2", "Gears in mesh", "Gear A (radius 60 mm) drives gear B (radius 240 mm). If A turns at 1800 rpm clockwise, find the speed and sense of B and the pitch-line speed.", "450 rpm anticlockwise; 11.31 m/s")
B.extra("M8.3", "Hoist sheave", "A load hangs from a moving sheave of radius 0.25 m. One rope from the sheave is fixed to the ceiling; the other is wound in at 0.6 m/s. Find the velocity of the load and the angular velocity of the sheave.", "v = 0.30 m/s up; ω = 1.2 rad/s")
B.extra("M8.4", "Rod sliding in two guides", "Rod AB (1.2 m) has A moving down a vertical guide at 2 m/s and B moving along a horizontal guide. When AB makes 60° with the horizontal, find ω_AB and v_B.", "ω = 3.33 rad/s; v_B = 3.46 m/s")
B.extra("M8.5", "Rotating frame (§15.5)", "A collar slides outwards at 0.5 m/s along a rod that turns at a constant 3 rad/s in the horizontal plane. When the collar is 0.4 m from the pivot, find the magnitude of its acceleration (include the Coriolis term 2Ωv).", "a = √((0.4·9)² + (2·3·0.5)²) = 4.69 m/s²")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
    print("checks", vchk, achk)
