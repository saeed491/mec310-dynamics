import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import numpy as np
import mec310dyn as m

g = 9.81
B = Book("09")
d = lambda x, n=2: f"{float(x):.{n}f}"
c0 = lambda x: f"{float(x):,.0f}".replace(",", "\\,")      # 12345 -> 12\,345 in LaTeX
t0 = lambda x: f"{float(x):,.0f}".replace(",", " ")        # for text answers

# ===================== Set 1: mass moment of inertia =====================
mb, Lb, mh = 4000.0, 20.0, 1000.0
Ig = m.inertia("rod", mb, L=Lb); Io_b = m.parallel_axis(Ig, mb, Lb/2); Io = Io_b + mh*Lb**2; kO = math.sqrt(Io/(mb + mh))
A = dict(title="Crane Boom and Hook Block",
    text=["A crane boom is modelled as a uniform slender bar 20 m long with a mass of 4000 kg, pivoted at its foot O. A 1000 kg hook block hangs at the tip and can be treated as a particle moving with the tip. Find:",
          "(a) the centroidal moment of inertia of the boom;", "(b) its moment of inertia about O;", "(c) the moment of inertia of boom plus hook block about O, and the radius of gyration about O."],
    steps=[("Step 1 — (a) Slender rod (Eq. 9–1):", [rf"\bar I = \tfrac{{1}}{{12}}(4000)(20)^2 = {c0(Ig)}\ \mathrm{{kg\,m^2}}"]),
           ("Step 2 — (b) Parallel axes, d = 10 m (Eq. 9–2):", [rf"I_O = {c0(Ig)} + 4000(10)^2 = {c0(Io_b)}\ \mathrm{{kg\,m^2}}"]),
           ("Step 3 — (c) Add the particle at 20 m, then k_O:", [rf"I_O = {c0(Io_b)} + 1000(20)^2 = {c0(Io)}\ \mathrm{{kg\,m^2}}", rf"k_O = \sqrt{{\frac{{{c0(Io)}}}{{5000}}}} = {d(kO,2)}\ \mathrm m"]),
           ("note", "Check (b) with the end-axis formula mL²/3 = 4000(400)/3 = 533 333 ✓. The hook block is only 20% of the mass but adds 43% of I_O, because it sits at the largest radius.")],
    answer=f"(a) {t0(Ig)} kg·m²; (b) {t0(Io_b)} kg·m²; (c) {t0(Io)} kg·m², k_O = {d(kO,2)} m",
    check="mec310dyn.parallel_axis(mec310dyn.inertia('rod', 4000, L=20), 4000, 10)")
mr_, md_, R_ = 120.0, 30.0, 0.4
Id = m.inertia("ring", mr_, r=R_) + 2*m.inertia("disk", md_, r=R_); kd = math.sqrt(Id/(mr_ + 2*md_))
Bp = dict(title="Winch Drum",
    text=["A winch drum is made of a thin-walled steel cylinder (mass 120 kg, radius 0.4 m) closed by two solid end plates (each 30 kg, radius 0.4 m). Neglect the shaft. Find the moment of inertia of the drum about its axis and its radius of gyration. Compare with a solid drum of the same mass and radius."],
    steps=[("Step 1 — Shell (ring) and two discs:", [rf"\bar I = 120(0.4)^2 + 2\cdot\tfrac12(30)(0.4)^2 = {d(m.inertia('ring', mr_, r=R_),1)} + {d(2*m.inertia('disk', md_, r=R_),1)} = {d(Id,1)}\ \mathrm{{kg\,m^2}}"]),
           ("Step 2 — Radius of gyration:", [rf"k = \sqrt{{\frac{{{d(Id,1)}}}{{180}}}} = {d(kd,3)}\ \mathrm m"]),
           ("Step 3 — Solid drum, same m and r:", [rf"\bar I = \tfrac12(180)(0.4)^2 = {d(0.5*180*0.16,1)}\ \mathrm{{kg\,m^2}}"])],
    answer=f"Ī = {d(Id,1)} kg·m², k = {d(kd,3)} m; a solid drum would have {d(0.5*180*0.16,1)} kg·m² (the hollow drum stores more energy per kg)",
    check="mec310dyn.inertia('ring', 120, r=0.4) + 2*mec310dyn.inertia('disk', 30, r=0.4)", lines=7)
B.pair("9.1", 1, A, Bp)
B.uses("9.1", ["9–1", "9–2"])

# ===================== Set 2: translation =====================
mc, bc, hc, mus = 800.0, 1.2, 2.0, 0.5
a_sl = mus*g; a_tip = g*bc/hc
A = dict(title="Crate on an Accelerating Trailer",
    text=["A uniform crate (800 kg, 1.2 m long in the direction of travel, 2.0 m high) stands on a flatbed trailer. The coefficient of static friction is 0.5. The trailer accelerates forwards from rest. Find:",
          "(a) the largest acceleration before the crate slides;", "(b) the largest acceleration before it tips, if a stop at its rear edge prevents sliding;", "(c) which happens first without the stop."],
    fig=("fig9_2.png", 4.8, 2.2, "Figure 9–2", "Crate on a trailer: friction F forward, N at the rear edge when about to tip"),
    steps=[("Step 1 — The crate translates (α = 0). Friction drives it forwards (Eq. 9–3):", [r"F = m\bar a, \qquad N = mg"]),
           ("Step 2 — (a) Sliding starts when F = μ_s N:", [rf"\bar a = \mu_s g = 0.5(9.81) = {d(a_sl,3)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (b) On the point of tipping, N acts at the rear edge. ΣM_G = 0 (Eq. 9–4):", [r"N\frac{b}{2} - F\frac{h}{2} = 0 \;\Rightarrow\; \frac{F}{N} = \frac{b}{h}", rf"\bar a = g\frac{{b}}{{h}} = 9.81\frac{{1.2}}{{2.0}} = {d(a_tip,3)}\ \mathrm{{m/s^2}}"]),
           ("note", "(c) 4.905 < 5.886, so without the stop the crate slides first. A stop that prevents sliding raises the limit only to 5.886 m/s², and then the crate tips.")],
    answer=f"(a) {d(a_sl,3)} m/s²; (b) {d(a_tip,3)} m/s²; (c) it slides first",
    check="app: T09 → Learn → Translation (sliding or tipping)")
mt, hG, df, dr_, at = 12000.0, 1.5, 2.0, 3.0, 5.0
Nf = (m.g if hasattr(m, 'g') else g)
Nf = (mt*g*dr_ + mt*at*hG)/(df + dr_); Nr = mt*g - Nf
Nf0 = mt*g*dr_/(df + dr_)
Bp = dict(title="Terminal Truck Braking",
    text=["A 12 t terminal truck has its mass centre 1.5 m above the road, 2 m behind the front axle and 3 m in front of the rear axle. It brakes on all wheels at 5 m/s². Find the normal reactions on the front and rear axles, and compare them with the values at rest."],
    steps=[("Step 1 — The truck translates: ΣM_G = 0. Total friction F = m(5) = 60 kN acts backwards at road level:", [r"\sum F_y = 0:\ \ N_f + N_r = mg = 117.72\ \mathrm{kN}"]),
           ("Step 2 — Moments about G (anticlockwise +, truck moving right):", [r"2N_f - 3N_r - 1.5(60) = 0\ \ (\mathrm{kN,\ m})"]),
           ("Step 3 — Solve:", [rf"N_f = {d(Nf/1000,2)}\ \mathrm{{kN}} \qquad N_r = {d(Nr/1000,2)}\ \mathrm{{kN}}"]),
           ("Step 4 — At rest (moments of the weight only):", [rf"N_f = \frac{{3}}{{5}}(117.72) = {d(Nf0/1000,2)}\ \mathrm{{kN}} \qquad N_r = {d((mt*g - Nf0)/1000,2)}\ \mathrm{{kN}}"])],
    answer=f"braking: N_f = {d(Nf/1000,2)} kN, N_r = {d(Nr/1000,2)} kN; at rest: {d(Nf0/1000,2)} kN and {d((mt*g-Nf0)/1000,2)} kN — braking moves {d((Nf-Nf0)/1000,1)} kN to the front axle",
    check="app: T09 → Solve → Translation", lines=8)
B.pair("9.2", 2, A, Bp)
B.uses("9.2", ["9–3", "9–4"])

# ===================== Set 3: centroidal rotation and general plane motion =====================
Idr, rd, ml, Mm = 24.0, 0.4, 200.0, 1000.0
al3 = (Mm - ml*g*rd)/(Idr + ml*rd**2); a3 = rd*al3; T3 = ml*(g + a3)
A = dict(title="Hoist Drum Lifting a Load",
    text=["The winch drum of Your Turn 9.1 (Ī = 24.0 kg·m², radius 0.4 m) lifts a 200 kg load on a cable wound round it. The motor applies a torque of 1000 N·m to the drum. Find the angular acceleration of the drum, the acceleration of the load and the cable tension."],
    steps=[("Step 1 — Drum: rotation about its fixed centroidal axis (Eq. 9–4):", [r"M - T r = \bar I\alpha \quad\Rightarrow\quad 1000 - 0.4\,T = 24\,\alpha"]),
           ("Step 2 — Load (Eq. 9–3), and the cable does not slip on the drum:", [r"T - 200(9.81) = 200\,a \qquad a = r\alpha = 0.4\,\alpha"]),
           ("Step 3 — Eliminate T:", [rf"1000 - 0.4(1962 + 80\alpha) = 24\alpha \;\Rightarrow\; \alpha = \frac{{215.2}}{{56}} = {d(al3,3)}\ \mathrm{{rad/s^2}}", rf"a = {d(a3,3)}\ \mathrm{{m/s^2}} \qquad T = 200(9.81 + {d(a3,3)}) = {d(T3,0)}\ \mathrm N"]),
           ("note", "The tension is more than the load's weight (1962 N): the extra 307 N accelerates the load. The denominator 24 + 200(0.4)² is the 'effective inertia' seen by the motor.")],
    answer=f"α = {d(al3,3)} rad/s²; a = {d(a3,3)} m/s² up; T = {d(T3,0)} N",
    check="app: T09 → Solve → Drum and hanging load")
Ib, rb, mlb = 40.0, 0.5, 500.0
alf = mlb*g*rb/(Ib + mlb*rb**2); af = rb*alf; Tf = mlb*(g - af)
v0, s0 = 3.0, 2.0; ad = v0**2/(2*s0); Td = mlb*(g + ad); Mb = Td*rb + Ib*ad/rb
Bp = dict(title="Lowering a Load and Braking",
    text=["A 500 kg load hangs from a cable wound on a drum (Ī = 40 kg·m², radius 0.5 m). Find:",
          "(a) the acceleration of the load and the cable tension if the drum turns freely (no brake);", "(b) the brake torque needed to stop the load in 2 m when it is moving down at 3 m/s."],
    steps=[("Step 1 — (a) Down positive. Load and drum, with a = rα:", [r"500(9.81) - T = 500\,a \qquad T(0.5) = 40\,\frac{a}{0.5}"]),
           ("Step 2 — Solve:", [rf"a = \frac{{500(9.81)(0.5)^2}}{{40 + 500(0.5)^2}} = {d(af,3)}\ \mathrm{{m/s^2}} \qquad T = {d(Tf,0)}\ \mathrm N"]),
           ("Step 3 — (b) Deceleration needed (constant):", [rf"a = -\frac{{3^2}}{{2(2)}} = -{d(ad,3)}\ \mathrm{{m/s^2}} \qquad \alpha = -{d(ad/rb,2)}\ \mathrm{{rad/s^2}}"]),
           ("Step 4 — Load, then drum with the brake torque M_b opposing the lowering:", [rf"T = 500(9.81 + {d(ad,2)}) = {d(Td,0)}\ \mathrm N", rf"T(0.5) - M_b = 40(-{d(ad/rb,2)}) \;\Rightarrow\; M_b = {d(Mb,0)}\ \mathrm{{N\,m}}"])],
    answer=f"(a) a = {d(af,3)} m/s², T = {d(Tf,0)} N; (b) M_b = {d(Mb,0)} N·m",
    check="app: T09 → Solve → Drum and hanging load", lines=8)
B.pair("9.3", 3, A, Bp)
B.uses("9.3", ["9–4", "9–3"])

mp_, Lp = 300.0, 6.0
alp = 3*g/(2*Lp); ap = 0.75*g; Tp = mp_*g/4
A = dict(title="Pipe Section when One Sling Breaks",
    text=["A uniform pipe section (300 kg, 6 m long) hangs horizontally from two vertical slings, one at each end. Sling B breaks. Just after the break, find the angular acceleration of the pipe, the acceleration of its mass centre and the tension in sling A."],
    steps=[("Step 1 — Just after the break ω = 0. Sling A is vertical and inextensible, so end A has no vertical acceleration; no horizontal force acts, so ā is vertical. With α clockwise (B end drops):", [r"\bar a = \frac{L}{2}\alpha = 3\alpha\ \ (\text{down})"]),
           ("Step 2 — Forces and moments about G (Eqs. 9–3, 9–4):", [r"300(9.81) - T = 300\,\bar a \qquad T\frac{L}{2} = \bar I\alpha = \tfrac{1}{12}(300)(6)^2\alpha"]),
           ("Step 3 — 3T = 900α → T = 300α; substitute:", [rf"2943 - 300\alpha = 900\alpha \;\Rightarrow\; \alpha = {d(alp,4)}\ \mathrm{{rad/s^2}}", rf"\bar a = {d(ap,3)}\ \mathrm{{m/s^2}} = \tfrac34 g \qquad T = {d(Tp,1)}\ \mathrm N = \tfrac14 mg"]),
           ("note", "The tension in A drops from mg/2 to mg/4 at the instant of the break. A rigger standing under end A feels the load go light — then the pipe swings.")],
    answer=f"α = {d(alp,4)} rad/s²; ā = {d(ap,3)} m/s² down (¾g); T_A = {d(Tp,1)} N (¼mg)",
    check="mec310dyn.pin_reaction(300, mec310dyn.inertia('rod', 300, L=6), 3, 0)  → same α and R")
mpl, Lpl, P = 120.0, 4.0, 300.0
abar = P/mpl; Ipl = m.inertia("rod", mpl, L=Lpl); alpl = P*Lpl/2/Ipl; aend = abar - alpl*Lpl/2; dzero = abar/alpl
Bp = dict(title="Gangway Plank Pushed at One End",
    text=["A 4 m uniform gangway plank (120 kg) lies on a smooth deck. A crew member pushes one end, A, with a horizontal force of 300 N perpendicular to the plank. Starting from rest, find:",
          "(a) the acceleration of the mass centre and the angular acceleration;", "(b) the acceleration of the other end, B;", "(c) the point of the plank that has no acceleration at this instant."],
    steps=[("Step 1 — (a) Eqs. 9–3 and 9–4 (the plank moves in the horizontal plane):", [rf"\bar a = \frac{{300}}{{120}} = {d(abar,2)}\ \mathrm{{m/s^2}}", rf"\bar I = \tfrac{{1}}{{12}}(120)(4)^2 = {d(Ipl,0)} \qquad \alpha = \frac{{300(2)}}{{{d(Ipl,0)}}} = {d(alpl,2)}\ \mathrm{{rad/s^2}}"]),
           ("Step 2 — (b) ω = 0, so a_B = ā + α × r_B/G, with B 2 m from G on the far side:", [rf"a_B = {d(abar,2)} - {d(alpl,2)}(2) = {d(aend,2)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (c) Zero acceleration at distance x from G on B's side:", [rf"{d(abar,2)} - {d(alpl,2)}\,x = 0 \;\Rightarrow\; x = {d(dzero,3)}\ \mathrm m"])],
    answer=f"(a) ā = {d(abar,2)} m/s², α = {d(alpl,2)} rad/s²; (b) a_B = {d(-aend,2)} m/s² opposite to the push; (c) {d(dzero,3)} m from G towards B",
    check="mec310dyn.inertia('rod', 120, L=4)", lines=8)
B.pair("9.4", 3, A, Bp)
B.uses("9.4", ["9–3", "9–4"])

# ===================== Set 4: rotation about a fixed (non-centroidal) axis =====================
mhc, bh = 900.0, 3.0
Ih = m.inertia("rod", mhc, L=bh); R0 = m.pin_reaction(mhc, Ih, bh/2, 0); w90 = math.sqrt(3*g/bh); R90 = m.pin_reaction(mhc, Ih, bh/2, -90, w90)
A = dict(title="Hatch Cover Falling Open",
    text=["A uniform hatch cover (900 kg, 3 m wide from its hinge O to its free edge) is held horizontal and then released. Treat it as a slender bar in the plane of motion. Find:",
          "(a) the angular acceleration and the hinge reaction just after release;", "(b) the angular velocity and the hinge reaction when it hangs vertically."],
    fig=("fig9_3.png", 4.8, 2.2, "Figure 9–3", "A hinged cover rotates about a fixed, non-centroidal axis"),
    steps=[("Step 1 — Fixed axis at O (Eq. 9–7):", [rf"I_O = \tfrac13 m b^2 = \tfrac13(900)(3)^2 = {c0(R0['I_O'])}\ \mathrm{{kg\,m^2}}"]),
           ("Step 2 — (a) ω = 0, so a_n = 0. Moments about O, then vertical forces:", [rf"\alpha = \frac{{mg(1.5)}}{{I_O}} = \frac{{3g}}{{2b}} = {d(-R0['alpha'],3)}\ \mathrm{{rad/s^2}}", rf"\bar a_t = 1.5\alpha = {d(-R0['a_G'][1],3)} \qquad R = m(g - \bar a_t) = {d(R0['R'][1],0)}\ \mathrm N\ \uparrow"]),
           ("Step 3 — (b) α depends on the angle θ below the horizontal: α = (3g/2b) cos θ. Use ω dω = α dθ (Topic 08):", [r"\omega^2 = 2\int_0^\theta \alpha\,d\theta = \frac{3g}{b}\sin\theta", rf"\omega_{{90^\circ}} = \sqrt{{3(9.81)/3}} = {d(w90,3)}\ \mathrm{{rad/s}}"]),
           ("Step 4 — Vertical: α = 0, ā = r̄ω² upwards towards O:", [r"R - mg = m(1.5)\omega^2", rf"R = 900(9.81 + 14.715) = {c0(R90['R'][1])}\ \mathrm N\ \uparrow"]),
           ("note", "R grows from mg/4 at release to 2.5mg at the bottom: the hinge and its stops must be designed for 2.5 times the weight, not the weight.")],
    answer=f"(a) α = {d(-R0['alpha'],3)} rad/s², R = {d(R0['R'][1],0)} N up; (b) ω = {d(w90,3)} rad/s, R = {t0(R90['R'][1])} N up",
    check="mec310dyn.pin_reaction(900, 675, 1.5, 0) · mec310dyn.pin_reaction(900, 675, 1.5, -90, 3.132)")
mbm, Lbm, thb = 1500.0, 12.0, 60.0
Rb = m.pin_reaction(mbm, m.inertia("rod", mbm, L=Lbm), Lbm/2, thb)
Rmag = np.linalg.norm(Rb["R"]); at_b = -Rb["alpha"]*Lbm/2
Re = mbm*g*math.sin(math.radians(thb)); Rt = mbm*g*math.cos(math.radians(thb)) - mbm*at_b
Bp = dict(title="Boom Falls when the Luffing Rope Breaks",
    text=["A uniform crane boom (12 m, 1500 kg) is pinned at its foot O and held at 60° above the horizontal by a luffing rope. The rope breaks. Just after the break, find the angular acceleration of the boom and the magnitude of the pin reaction at O."],
    steps=[("Step 1 — I_O and the moment of the weight about O:", [rf"I_O = \tfrac13(1500)(12)^2 = {c0(Rb['I_O'])}\ \mathrm{{kg\,m^2}}", rf"\sum M_O = 1500(9.81)(6\cos 60^\circ) = {c0(mbm*g*6*0.5)}\ \mathrm{{N\,m}}"]),
           ("Step 2 — Eq. (9–7); ω = 0 so only a_t:", [rf"\alpha = {d(-Rb['alpha'],4)}\ \mathrm{{rad/s^2}}\ \text{{(clockwise)}} \qquad \bar a_t = 6\alpha = {d(at_b,3)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — Pin force along the boom (no a_n) and across it:", [rf"R_{{\parallel}} = mg\sin 60^\circ = {c0(Re)}\ \mathrm N", rf"R_{{\perp}} = mg\cos 60^\circ - m\bar a_t = {c0(Rt)}\ \mathrm N \qquad R = {c0(Rmag)}\ \mathrm N"])],
    answer=f"α = {d(-Rb['alpha'],4)} rad/s² clockwise; R = {t0(Rmag)} N",
    check="mec310dyn.pin_reaction(1500, 18000, 6, 60)", lines=8)
B.pair("9.5", 4, A, Bp)
B.uses("9.5", ["9–7", "9–2"])

# ===================== Set 5: rolling =====================
mco, rco, th6 = 2000.0, 0.8, 10.0
Rsol = m.rolling_incline(mco, rco, m.inertia("disk", mco, r=rco), th6, 1.0); Rpipe = m.rolling_incline(mco, rco, m.inertia("ring", mco, r=rco), th6, 1.0)
A = dict(title="Steel Coil Rolling down a Ramp",
    text=["A steel coil, modelled as a solid cylinder (2000 kg, radius 0.8 m), is released from rest on a 10° ramp and rolls without slipping. Find:",
          "(a) the acceleration of its centre and the friction force;", "(b) the smallest coefficient of static friction for rolling;", "(c) the acceleration of a thin-walled pipe of the same mass and radius on the same ramp."],
    fig=("fig9_4.png", 4.8, 2.3, "Figure 9–4", "A round body on a slope: friction supplies the moment that spins it up"),
    steps=[("Step 1 — Along the slope and moments about G (Eqs. 9–3, 9–4, 9–8):", [r"mg\sin\theta - F = m\bar a \qquad F r = \tfrac12 m r^2\,\frac{\bar a}{r}"]),
           ("Step 2 — (a) F = ½mā, so mg sin θ = 1.5 mā:", [rf"\bar a = \tfrac23 g\sin 10^\circ = {d(Rsol['a_G'],4)}\ \mathrm{{m/s^2}} \qquad F = \tfrac12(2000)({d(Rsol['a_G'],4)}) = {d(Rsol['F'],0)}\ \mathrm N"]),
           ("Step 3 — (b) F ≤ μ_s N:", [rf"\mu_s \ge \frac{{F}}{{mg\cos 10^\circ}} = \tfrac13\tan 10^\circ = {d(Rsol['mu_needed'],4)}"]),
           ("Step 4 — (c) Pipe, Ī = mr²: F = mā, so mg sin θ = 2mā:", [rf"\bar a = \tfrac12 g\sin 10^\circ = {d(Rpipe['a_G'],4)}\ \mathrm{{m/s^2}}"]),
           ("note", "The mass and radius cancel: only the shape (Ī/mr²) decides the acceleration. The pipe is slower because more of its mass is far from the axis.")],
    answer=f"(a) ā = {d(Rsol['a_G'],4)} m/s², F = {d(Rsol['F'],0)} N; (b) μ_s ≥ {d(Rsol['mu_needed'],4)}; (c) {d(Rpipe['a_G'],4)} m/s²",
    check="mec310dyn.rolling_incline(2000, 0.8, 640, 10, 1.0)")
mrl, ro, kr, ri, Pp = 300.0, 0.6, 0.45, 0.3, 400.0
Ir = mrl*kr**2; IC = Ir + mrl*ro**2; alr = Pp*(ro - ri)/IC; ar = ro*alr; Fr = mrl*ar - Pp
Bp = dict(title="Pulling a Cable Reel",
    text=["A cable reel (300 kg, radius of gyration 0.45 m) rolls on its 0.6 m flanges without slipping. A cable wound round its 0.3 m hub leaves from the bottom of the hub and is pulled horizontally to the right with a force of 400 N. Starting from rest, find:",
          "(a) the acceleration of the reel's centre and which way it rolls;", "(b) the friction force and the smallest μ_s needed."],
    steps=[("Step 1 — Moments about the contact point C (Eq. 9–9 form): P acts 0.6 − 0.3 = 0.3 m above C:", [rf"I_C = \bar I + mr^2 = 300(0.45)^2 + 300(0.6)^2 = {d(IC,2)}\ \mathrm{{kg\,m^2}}", rf"400(0.3) = {d(IC,2)}\,\alpha \;\Rightarrow\; \alpha = {d(alr,4)}\ \mathrm{{rad/s^2}}\ \text{{clockwise}}"]),
           ("Step 2 — (a) Rolling: the reel rolls to the right, towards the pull:", [rf"\bar a = 0.6\alpha = {d(ar,4)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (b) Horizontal forces, F positive to the right:", [rf"400 + F = 300({d(ar,4)}) \;\Rightarrow\; F = {d(Fr,1)}\ \mathrm N", rf"\mu_s \ge \frac{{{d(-Fr,1)}}}{{300(9.81)}} = {d(-Fr/(mrl*g),4)}"])],
    answer=f"(a) ā = {d(ar,4)} m/s² to the right (towards the pull); (b) F = {d(-Fr,1)} N to the left, μ_s ≥ {d(-Fr/(mrl*g),4)}",
    check="mec310dyn.parallel_axis(300*0.45**2, 300, 0.6)", lines=8)
B.pair("9.6", 5, A, Bp)
B.uses("9.6", ["9–8", "9–9", "9–2"])

mcy, rcy, th7, ms7, mk7 = 500.0, 0.4, 30.0, 0.15, 0.12
R7 = m.rolling_incline(mcy, rcy, m.inertia("disk", mcy, r=rcy), th7, ms7, mk7)
A = dict(title="Cylinder that Rolls and Slips",
    text=["A solid cylindrical fender (500 kg, radius 0.4 m) is released from rest on a 30° concrete ramp with μ_s = 0.15 and μ_k = 0.12. Determine whether it rolls without slipping, then find the acceleration of its centre and its angular acceleration."],
    steps=[("Step 1 — Assume rolling. From Problem 9.6, a solid cylinder needs:", [rf"\mu_{{needed}} = \tfrac13\tan 30^\circ = {d(R7['mu_needed'],4)} > 0.15\ \ \Rightarrow\ \text{{it slips}}"]),
           ("Step 2 — Slipping: F = μ_k N, and ā and α are independent (Eq. 9–10):", [rf"N = 500(9.81)\cos 30^\circ = {d(R7['N'],0)}\ \mathrm N \qquad F = 0.12N = {d(R7['F'],1)}\ \mathrm N"]),
           ("Step 3 — Along the slope, then moments about G:", [rf"\bar a = 9.81(\sin 30^\circ - 0.12\cos 30^\circ) = {d(R7['a_G'],3)}\ \mathrm{{m/s^2}}", rf"\alpha = \frac{{F r}}{{\bar I}} = \frac{{{d(R7['F'],1)}(0.4)}}{{40}} = {d(R7['alpha'],3)}\ \mathrm{{rad/s^2}}"]),
           ("note", f"Check: rα = {d(rcy*R7['alpha'],3)} m/s² < ā = {d(R7['a_G'],3)} m/s², so the contact point slides down the slope, and friction (up the slope) has the right sense ✓.")],
    answer=f"it slips; ā = {d(R7['a_G'],3)} m/s², α = {d(R7['alpha'],3)} rad/s²",
    check="mec310dyn.rolling_incline(500, 0.4, 40, 30, 0.15, 0.12)")
m8, r8 = 1500.0, 0.7; I8 = m.inertia("disk", m8, r=r8)
Ra = m.rolling_incline(m8, r8, I8, 8, 0.10, 0.08); Rb2 = m.rolling_incline(m8, r8, I8, 20, 0.10, 0.08)
Bp = dict(title="Coil on Two Ramps",
    text=["A steel coil (solid cylinder, 1500 kg, radius 0.7 m) is released on a ramp with μ_s = 0.10 and μ_k = 0.08. Find ā, α and the friction force when the ramp is at (a) 8° and (b) 20°."],
    steps=[("Step 1 — Rolling needs μ_s ≥ ⅓ tan θ:", [rf"8^\circ:\ {d(Ra['mu_needed'],4)} < 0.10\ \text{{(rolls)}} \qquad 20^\circ:\ {d(Rb2['mu_needed'],4)} > 0.10\ \text{{(slips)}}"]),
           ("Step 2 — (a) Rolling:", [rf"\bar a = \tfrac23(9.81)\sin 8^\circ = {d(Ra['a_G'],4)} \qquad \alpha = {d(Ra['alpha'],4)} \qquad F = {d(Ra['F'],1)}\ \mathrm N"]),
           ("Step 3 — (b) Slipping, F = 0.08N:", [rf"F = {d(Rb2['F'],1)}\ \mathrm N \qquad \bar a = {d(Rb2['a_G'],4)}\ \mathrm{{m/s^2}} \qquad \alpha = {d(Rb2['alpha'],4)}\ \mathrm{{rad/s^2}}"])],
    answer=f"(a) rolls: ā = {d(Ra['a_G'],4)} m/s², α = {d(Ra['alpha'],4)} rad/s², F = {d(Ra['F'],1)} N; (b) slips: ā = {d(Rb2['a_G'],4)} m/s², α = {d(Rb2['alpha'],4)} rad/s², F = {d(Rb2['F'],1)} N",
    check="mec310dyn.rolling_incline(1500, 0.7, 367.5, 20, 0.10, 0.08)", lines=8)
B.pair("9.7", 5, A, Bp)
B.uses("9.7", ["9–8", "9–10"])

# ===================== Set 6: connected bodies =====================
Ie, re_, mcg, mcw, Me = 50.0, 0.5, 600.0, 400.0, 1500.0
ae = (Me - re_*(mcg - mcw)*g)/(Ie/re_ + re_*(mcg + mcw)); T1 = mcg*(g + ae); T2 = mcw*(g - ae)
A = dict(title="Lift Cage with Counterweight",
    text=["A goods lift on a quay: the 600 kg cage and a 400 kg counterweight hang from the two ends of a rope that passes over a drive drum (Ī = 50 kg·m², radius 0.5 m) without slipping. The motor applies 1500 N·m to the drum, raising the cage. Find the acceleration of the cage and the tensions on both sides."],
    steps=[("Step 1 — Cage up (+), counterweight down (+), drum: a = rα:", [r"T_1 - 600g = 600a \qquad 400g - T_2 = 400a", r"1500 + 0.5\,T_2 - 0.5\,T_1 = 50\,\frac{a}{0.5}"]),
           ("Step 2 — Substitute the tensions into the drum equation:", [r"1500 - 0.5(200)(9.81) = (100 + 0.5(1000))\,a"]),
           ("Step 3 — Solve:", [rf"a = \frac{{519}}{{600}} = {d(ae,4)}\ \mathrm{{m/s^2}}", rf"T_1 = {d(T1,0)}\ \mathrm N \qquad T_2 = {d(T2,0)}\ \mathrm N"]),
           ("note", "Without the counterweight the motor would need 600(9.81)(0.5) = 2943 N·m just to hold the cage. The counterweight cuts that to 981 N·m.")],
    answer=f"a = {d(ae,4)} m/s² (cage up); T₁ = {d(T1,0)} N, T₂ = {d(T2,0)} N",
    check="app: T09 → Solve → Drum and hanging load")
mcyl, rcyl, mw = 200.0, 0.5, 50.0
ab = mw*g/(150/2*0 + 300/2 + 2*mw)  # derived below
ab = mw*g*2/(3*mcyl/2 + 4*mw) * 1.0
# exact: T + F = M a, T - F = (1/2) M a -> T = 3/4 M a ; m g - T = m (2a) -> a = m g /(3/4 M + 2 m)
ab = mw*g/(0.75*mcyl + 2*mw); Tw = 0.75*mcyl*ab; Fw = Tw - 0.5*mcyl*ab
Bp = dict(title="Reel Pulled by a Falling Weight",
    text=["A cable reel, treated as a solid cylinder (200 kg, radius 0.5 m), rests on a level quay. A rope wound round it leaves the top horizontally, passes over a light pulley and carries a 50 kg weight. The reel rolls without slipping. Find the acceleration of the reel's centre, of the weight, the rope tension and the friction force."],
    steps=[("Step 1 — The rope leaves the top of the reel, which moves at twice the speed of G (Topic 08):", [r"a_w = 2\bar a"]),
           ("Step 2 — Reel (F forward +), moments about G, and the weight:", [r"T + F = 200\bar a \qquad (T - F)(0.5) = \tfrac12(200)(0.5)^2\frac{\bar a}{0.5}", r"50(9.81) - T = 50(2\bar a)"]),
           ("Step 3 — Add the reel equations: 2T = 300ā, T = 150ā. Then the weight:", [rf"490.5 = 250\,\bar a \;\Rightarrow\; \bar a = {d(ab,3)}\ \mathrm{{m/s^2}} \qquad a_w = {d(2*ab,3)}\ \mathrm{{m/s^2}}", rf"T = {d(Tw,1)}\ \mathrm N \qquad F = T - 100\bar a = {d(Fw,1)}\ \mathrm N\ \text{{(forward)}}"])],
    answer=f"ā = {d(ab,3)} m/s²; a_w = {d(2*ab,3)} m/s²; T = {d(Tw,1)} N; F = {d(Fw,1)} N forwards",
    check="app: T09 → Simulate (reel and weight)", lines=8)
B.pair("9.8", 6, A, Bp)
B.uses("9.8", ["9–3", "9–4", "9–8"])

# ===================== cards =====================
B.card("9–1", "rod; disk", r"\tfrac{1}{12}mL^2;\ \ \tfrac12 mr^2")
B.card("9–2", "parallel axes", r"I = \bar I + m d^2")
B.card("9–3", "translation of G", r"\sum\mathbf F = m\bar{\mathbf a}")
B.card("9–4", "rotation about G", r"\sum M_G = \bar I\alpha")
B.card("9–7", "fixed axis O", r"\sum M_O = I_O\,\alpha")
B.card("9–8", "rolling, no slip", r"\bar a = r\alpha,\ F \le \mu_s N")
B.card("9–9", "moments about C", r"\sum M_C = I_C\,\alpha")
B.card("9–10", "slipping", r"F = \mu_k N")

# ===================== more practice =====================
B.extra("M9.1", "Composite flywheel", "A flywheel is a 40 kg ring (radius 0.5 m) joined to its hub by six spokes, each a 2 kg slender rod 0.5 m long from the axis. Find Ī.", "10.0 + 6(2)(0.5)²/3 = 11.0 kg·m²")
B.extra("M9.2", "Forklift braking", "A loaded forklift (3000 kg, G 1.2 m above the ground, 0.6 m behind the front axle and 1.0 m ahead of the rear axle) brakes at 2 m/s². Find the front-axle reaction.", "N_f = 3000(9.81·1.0 + 2·1.2)/1.6 = 22.9 kN")
B.extra("M9.3", "Propeller shaft run-down", "A propeller and shaft (I = 800 kg·m²) turning at 120 rpm coast down under a constant water-resistance torque of 2 kN·m. How long until they stop?", "α = 2.5 rad/s²; t = 12.57/2.5 = 5.03 s")
B.extra("M9.4", "Rod released from vertical", "A uniform 2 m rod pinned at its lower end is released from a nearly vertical position. Find ω and α when it is horizontal.", "ω = √(3g/L) = 3.84 rad/s; α = 3g/(2L) = 7.36 rad/s²")
B.extra("M9.5", "Sphere versus cylinder", "A solid sphere and a solid cylinder roll without slipping from rest down the same 15° ramp. Find each acceleration.", "sphere 5/7 g sin θ = 1.814 m/s²; cylinder 2/3 g sin θ = 1.693 m/s²")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
