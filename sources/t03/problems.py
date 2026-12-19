import sys, math
sys.path.insert(0, "/home/claude/course"); sys.path.insert(0, "/home/claude/mec310-dynamics"); sys.path.insert(0, ".")
from plib import Book
from eqs import EQ as E
import numpy as np
import mec310dyn as m

g = 9.81
B = Book("03")
d = lambda x, n=2: f"{x:.{n}f}"
rad, deg = math.radians, math.degrees

# ===================== Section 1: rectangular components =====================
A = dict(title="Survey Drone over a Container Yard",
    text=["A drone's position is x = 4t and y = 0.5t² − 2t + 10, with x and y in metres and t in seconds. At t = 3 s, find:",
          "(a) its velocity and speed;", "(b) its acceleration;", "(c) the tangential and normal components of acceleration, and the radius of curvature of its path."],
    steps=[("Step 1 — Differentiate (Eqs. 3–3, 3–4):", [E["e11a"]]), ("Step 2 — (a) Velocity at t = 3 s:", [r"\mathbf{v} = 4\mathbf{i} + 1\mathbf{j}\ \mathrm{m/s}", r"v = \sqrt{4^2 + 1^2} = 4.12\ \mathrm{m/s} \qquad \tan^{-1}(1/4) = 14.0^\circ"]),
           ("Step 3 — (c) Split a along and across the path (Section 4 gives the full theory):", [E["e11c"]]),
           ("Step 4 — Radius of curvature:", [E["e11d"]]),
           ("note", "a is constant and vertical, yet the path still curves, because v is not parallel to a ✓.")],
    answer="v = 4i + 1j m/s, 4.12 m/s at 14.0°; a = 1j m/s²; a_t = 0.243 m/s², a_n = 0.970 m/s², ρ = 17.5 m",
    check="Colab Topic 03, Section 1 (path explorer) · app: T03 → Learn → 1 Vectors & rectangular")
vx, vy, ax, ay = 8.0, 9.0, 4.0, 12.0
v = math.hypot(vx, vy); a = math.hypot(ax, ay); at = (ax*vx + ay*vy)/v; an = math.sqrt(a*a - at*at); rho = v*v/an
Bp = dict(title="Particle on a Cubic Path",
    text=["A particle moves with x = 2t² and y = t³ − 3t (m, s). At t = 2 s, find:", "(a) its velocity and speed;", "(b) its acceleration and its magnitude;",
          "(c) a_t, a_n and the radius of curvature of the path."],
    steps=[("Step 1 — Differentiate:", [r"v_x = 4t,\quad v_y = 3t^2 - 3 \qquad a_x = 4,\quad a_y = 6t"]),
           ("Step 2 — (a), (b) At t = 2 s:", [rf"\mathbf v = 8\mathbf i + 9\mathbf j,\quad v = \sqrt{{145}} = {d(v)}\ \mathrm{{m/s}} \qquad \mathbf a = 4\mathbf i + 12\mathbf j,\quad a = {d(a)}\ \mathrm{{m/s^2}}"]),
           ("Step 3 — (c) Tangential part = projection of a on v:", [rf"a_t = \frac{{\mathbf a\cdot\mathbf v}}{{v}} = \frac{{4(8) + 12(9)}}{{{d(v)}}} = {d(at)}\ \mathrm{{m/s^2}} \qquad a_n = \sqrt{{a^2 - a_t^2}} = {d(an)}\ \mathrm{{m/s^2}}"]),
           ("Step 4 — Radius of curvature:", [rf"\rho = \frac{{v^2}}{{a_n}} = \frac{{145}}{{{d(an)}}} = {d(rho,1)}\ \mathrm m"])],
    answer=f"v = 8i + 9j m/s ({d(v)} m/s); a = 4i + 12j m/s² ({d(a)} m/s²); a_t = {d(at)}, a_n = {d(an)} m/s²; ρ = {d(rho,1)} m",
    check="sympy: sp.diff(2*t**2, t), sp.diff(t**3 - 3*t, t) · Colab Topic 03, Section 1", lines=10)
B.pair("3.1", 1, A, Bp)
B.uses("3.1", ["3–3", "3–4", "at", "3–12b"])

# ===================== Section 2: projectiles =====================
A = dict(title="Fire-Fighting Tug's Water Monitor",
    text=["A tug's water monitor, 4 m above the sea, fires a jet at 30 m/s at 40° above the horizontal. Neglecting air resistance, find:",
          "(a) the maximum height of the jet above the water;", "(b) the distance from the tug at which it lands on the water;", "(c) the speed and direction of the jet as it hits the water."],
    fig=("fig3_2.png", 6.0, 2.56, "Figure 3–2", "Jet from a nozzle 4 m above the water"),
    steps=[("Step 1 — Initial components:", [E["e21a"]]), ("Step 2 — (a) Maximum height, where v_y = 0 (Eq. 3–8a):", [E["e21b"]]),
           ("Step 3 — (b) Landing, y = 0 (Eq. 3–7); then the range (Eq. 3–6):", [E["e21c"]]), ("Step 4 — (c) Impact velocity:", [E["e21d"].replace(r"\ \text{at } 42.7^\circ\ \text{below horizontal}", r"\qquad 42.7^\circ\ \text{below the horizontal}")]),
           ("note", "Check: v² = v_0² + 2gh_0 = 900 + 78.5 = 978.5, so v = 31.3 m/s ✓. The level-ground formula would give 90.4 m: too short, because the nozzle is 4 m above the water.")],
    answer="h_max = 23.0 m; lands 94.9 m away after 4.13 s; 31.3 m/s at 42.7° below the horizontal",
    check="mec310dyn.projectile(30, 40, h0=4) · app: T03 → Solve → Projectile from a height")
P = m.projectile(15, 30, h0=12)
v0x, v0y = 15*math.cos(rad(30)), 15*math.sin(rad(30))
Bp = dict(title="Throwing a Heaving Line from a Deck",
    text=["A sailor throws a heaving line's weighted end from a deck 12 m above the quay at 15 m/s, 30° above the horizontal. Find:",
          "(a) the maximum height above the quay;", "(b) the time of flight and the horizontal distance to where it lands on the quay;", "(c) its speed and direction at landing."],
    steps=[("Step 1 — Components:", [rf"v_x = 15\cos 30^\circ = {d(v0x)}\ \mathrm{{m/s}} \qquad v_{{y0}} = 15\sin 30^\circ = {d(v0y)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (a) v_y = 0:", [rf"h_{{max}} = 12 + \frac{{{d(v0y)}^2}}{{2(9.81)}} = {d(P['h_max'])}\ \mathrm m"]),
           ("Step 3 — (b) y = 0 (Eq. 3–7):", [rf"0 = 12 + 7.5t - 4.905t^2 \;\Rightarrow\; t = {d(P['t_flight'],3)}\ \mathrm s \qquad x = {d(v0x)}({d(P['t_flight'],3)}) = {d(P['range'])}\ \mathrm m"]),
           ("Step 4 — (c) Landing velocity:", [rf"v_y = 7.5 - 9.81({d(P['t_flight'],3)}) = {d(v0y - g*P['t_flight'])}\ \mathrm{{m/s}} \qquad v = {d(P['v_impact'])}\ \mathrm{{m/s}},\ {d(-P['angle_impact_deg'],1)}^\circ\ \text{{below the horizontal}}"])],
    answer=f"h_max = {d(P['h_max'])} m; t = {d(P['t_flight'])} s, x = {d(P['range'])} m; {d(P['v_impact'])} m/s at {d(-P['angle_impact_deg'],1)}° below the horizontal",
    check="mec310dyn.projectile(15, 30, h0=12)", lines=10)
B.pair("3.2", 2, A, Bp)
B.uses("3.2", ["3–6", "3–7", "3–8a", "3–8b"])

A = dict(title="Aiming a Line-Throwing Gun",
    text=["A ship's line-throwing gun fires its projectile at 50 m/s. It must land on a deck 120 m away horizontally and 5 m higher than the gun. Find the launch angles, and the time of flight for each."],
    fig=("fig3_3.png", 5.6, 2.8, "Figure 3–3", "Two launch angles reach the same target"),
    steps=[("Step 1 — Write the trajectory (Eq. 3–9) as a quadratic in tan θ:", [E["e22a"].replace(r" \;\Rightarrow\; ", r" \qquad ")]),
           ("Step 2 — Substitute x = 120 m, y = 5 m and v_0 = 50 m/s:", [E["e22b"].replace(r" \;\Rightarrow\; ", r" \qquad ")]),
           ("Step 3 — Solve:", [E["e22c"]]), ("Step 4 — Time of flight for each angle:", [E["e22d"].replace(r":\quad 9.78", r": \qquad 9.78")]),
           ("note", "The low, flat shot is faster and less affected by wind, so it is the practical choice ✓.")],
    answer="θ = 16.6° (t = 2.50 s) or θ = 75.8° (t = 9.78 s)", check="app: T03 → Solve → Aiming at a target")
X, Y, V = 80.0, 10.0, 35.0
K = g*X*X/(2*V*V); roots = np.roots([K, -X, Y + K]); ang = sorted(deg(math.atan(r)) for r in roots)
tt = [X/(V*math.cos(rad(a))) for a in ang]
Bp = dict(title="Hitting a Target Above the Gun",
    text=["A projectile is fired at 35 m/s at a target 80 m away horizontally and 10 m higher than the launch point. Find both launch angles and the time of flight for each."],
    steps=[("Step 1 — Trajectory as a quadratic in tan θ (Eq. 3–9):", [rf"\frac{{g x^2}}{{2v_0^2}} = \frac{{9.81(80)^2}}{{2(35)^2}} = {d(K,3)}", rf"{d(K,3)}\tan^2\theta - 80\tan\theta + {d(Y+K,3)} = 0"]),
           ("Step 2 — Solve:", [rf"\tan\theta = {d(min(roots),4)}\ \text{{or}}\ {d(max(roots),4)} \;\Rightarrow\; \theta = {d(ang[0],1)}^\circ\ \text{{or}}\ {d(ang[1],1)}^\circ"]),
           ("Step 3 — Times, t = x/(v_0 cos θ):", [rf"t = {d(tt[0])}\ \mathrm s \qquad t = {d(tt[1])}\ \mathrm s"])],
    answer=f"θ = {d(ang[0],1)}° (t = {d(tt[0])} s) or θ = {d(ang[1],1)}° (t = {d(tt[1])} s)", check="app: T03 → Solve → Aiming at a target", lines=9)
B.pair("3.3", 2, A, Bp)
B.uses("3.3", ["3–9", "tan2"])

V0, TH, XW, HW = 22.0, 35.0, 30.0, 6.0
c, s_ = V0*math.cos(rad(TH)), V0*math.sin(rad(TH)); tw = XW/c; yw = s_*tw - 0.5*g*tw**2; hm = s_**2/(2*g); tap = s_/g
A = dict(title="Clearing a Wall",
    text=["A ball is kicked from the ground at 22 m/s at 35° above the horizontal towards a wall 6.0 m high and 30 m away. Find:",
          "(a) the time at which the ball reaches the wall;", "(b) whether it clears the wall, and by how much;", "(c) its maximum height, and whether it is rising or falling at the wall."],
    steps=[("Step 1 — Components:", [rf"v_x = 22\cos 35^\circ = {d(c)}\ \mathrm{{m/s}} \qquad v_{{y0}} = 22\sin 35^\circ = {d(s_)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (a) Uniform motion in x (Eq. 3–6):", [rf"t = \frac{{30}}{{{d(c)}}} = {d(tw,3)}\ \mathrm s"]),
           ("Step 3 — (b) Height at that time (Eq. 3–7):", [rf"y = {d(s_)}({d(tw,3)}) - 4.905({d(tw,3)})^2 = {d(yw)}\ \mathrm m", rf"\text{{clears by }} {d(yw)} - 6.00 = {d(yw-HW)}\ \mathrm m"]),
           ("Step 4 — (c) Top of the flight:", [rf"t_{{top}} = \frac{{{d(s_)}}}{{9.81}} = {d(tap,3)}\ \mathrm s \qquad h_{{max}} = \frac{{{d(s_)}^2}}{{2(9.81)}} = {d(hm)}\ \mathrm m"]),
           ("note", f"The ball passes the wall at t = {d(tw,2)} s, after its top at {d(tap,2)} s, so it is already falling.")],
    answer=f"(a) {d(tw)} s; (b) y = {d(yw)} m, clears by {d(yw-HW)} m; (c) h_max = {d(hm)} m, falling at the wall",
    check="mec310dyn.projectile(22, 35) gives t_apex and h_max · app: T03 → Simulate → Projectile")
V0, TH, H0, XS, HS = 18.0, 50.0, 1.0, 12.0, 5.2
c, s_ = V0*math.cos(rad(TH)), V0*math.sin(rad(TH)); ts = XS/c; ys = H0 + s_*ts - 0.5*g*ts**2; hm2 = H0 + s_**2/(2*g)
Bp = dict(title="Fire Hose over a Container Stack",
    text=["A fire hose nozzle 1.0 m above the ground aims a jet at 18 m/s, 50° above the horizontal, over a container stack 5.2 m high whose near face is 12 m away. Find:",
          "(a) the height of the jet as it passes the near face of the stack;", "(b) the clearance;", "(c) the maximum height of the jet."],
    steps=[("Step 1 — Components:", [rf"v_x = 18\cos 50^\circ = {d(c)}\ \mathrm{{m/s}} \qquad v_{{y0}} = 18\sin 50^\circ = {d(s_)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (a) Time to the stack, then the height:", [rf"t = \frac{{12}}{{{d(c)}}} = {d(ts,3)}\ \mathrm s", rf"y = 1.0 + {d(s_)}({d(ts,3)}) - 4.905({d(ts,3)})^2 = {d(ys)}\ \mathrm m"]),
           ("Step 3 — (b) Clearance:", [rf"{d(ys)} - 5.20 = {d(ys-HS)}\ \mathrm m"]),
           ("Step 4 — (c) Top:", [rf"h_{{max}} = 1.0 + \frac{{{d(s_)}^2}}{{2(9.81)}} = {d(hm2)}\ \mathrm m"])],
    answer=f"(a) y = {d(ys)} m; (b) clears by {d(ys-HS)} m; (c) h_max = {d(hm2)} m",
    check="mec310dyn.projectile(18, 50, h0=1.0) · Colab Topic 03, Section 2", lines=10)
B.pair("3.4", 2, A, Bp)
B.uses("3.4", ["3–6", "3–7", "3–8b"])

# ===================== Section 3: relative motion =====================
A = dict(title="Closest Approach of Two Ships",
    text=["Ship A sails north at 10 m/s. Ship B sails east at 8 m/s. At t = 0, B is 3000 m due west of A. Find:", "(a) the velocity of B relative to A;", "(b) the time and distance of closest approach."],
    fig=("fig3_4.png", 6.4, 2.77, "Figure 3–4", "Left: both ships seen from the shore. Right: B seen from A moves in a straight line"),
    steps=[("Step 1 — (a) Relative velocity (Eq. 3–11), x east and y north:", [E["e31a"], E["e31b"]]),
           ("Step 2 — Relative position from A:", [E["e31c"]]), ("Step 3 — (b) Minimise the distance:", [E["e31d"].replace(r"\qquad d_{min}", r"\qquad d_{min}")]),
           ("note", "In A's frame, B moves in a straight line at 12.8 m/s. The closest point is where r_B/A is perpendicular to v_B/A ✓.")],
    answer="v_B/A = 12.8 m/s at 51.3° south of east; closest approach 2340 m at t = 146 s", check="app: T03 → Solve → Relative velocity · T03 → Simulate → Two ships")
vb, vw, W = 3.0, 1.5, 100.0
t1 = W/vb; dr = vw*t1; sp1 = math.hypot(vb, vw); ang = deg(math.asin(vw/vb)); t2 = W/(vb*math.cos(rad(ang)))
Bp = dict(title="Crossing the Creek",
    text=["A pilot launch moves at 3.0 m/s relative to the water. It crosses a creek 100 m wide in which the current flows at 1.5 m/s.",
          "(a) If it heads straight across, find the crossing time, the distance it drifts downstream and its speed relative to the bank.",
          "(b) In which direction must it head to land directly opposite its start, and how long does the crossing then take?"],
    steps=[("Step 1 — (a) v_boat = v_water + v_boat/water, x across, y downstream:", [r"\mathbf v = 3.0\,\mathbf i + 1.5\,\mathbf j\ \mathrm{m/s}", rf"t = \frac{{100}}{{3.0}} = {d(t1,1)}\ \mathrm s \qquad \text{{drift}} = 1.5({d(t1,1)}) = {d(dr,1)}\ \mathrm m \qquad v = {d(sp1)}\ \mathrm{{m/s}}"]),
           ("Step 2 — (b) The downstream components must cancel:", [rf"3.0\sin\alpha = 1.5 \;\Rightarrow\; \alpha = {d(ang,1)}^\circ\ \text{{upstream}}"]),
           ("Step 3 — Crossing time with the across-component only:", [rf"t = \frac{{100}}{{3.0\cos {d(ang,1)}^\circ}} = {d(t2,1)}\ \mathrm s"])],
    answer=f"(a) {d(t1,1)} s, {d(dr,1)} m downstream, {d(sp1)} m/s; (b) head {d(ang,1)}° upstream, {d(t2,1)} s",
    check="app: T03 → Solve → Relative velocity", lines=10)
B.pair("3.5", 3, A, Bp)
B.uses("3.5", ["3–11", "3–10"])

# ===================== Section 4: tangential–normal =====================
A = dict(title="Container Truck Braking on a Curved Ramp",
    text=["A container truck drives down a curved terminal ramp of radius 50 m. At the instant its speed is 54 km/h, the driver brakes so that the speed decreases at 2 m/s². Find the truck's total acceleration and its direction."],
    steps=[("Step 1 — Components (Eq. 3–12):", [E["e41a"].replace(r":\quad a_n", r" \qquad a_n")]), ("Step 2 — Magnitude:", [E["e41b"]]),
           ("Step 3 — Direction, measured from the tangent:", [r"\tan\beta = \frac{a_n}{|a_t|} = \frac{4.50}{2.00} \;\Rightarrow\; \beta = 66.0^\circ"]),
           ("note", "a_t points backwards (braking) and a_n towards the centre; the total acceleration points inwards and backwards.")],
    answer="a_t = −2.00, a_n = 4.50 m/s²; a = 4.92 m/s² at 66.0° from the tangent", check="mec310dyn.nt_components(15, -2, 50) · app: T03 → Solve → Tangential–normal & curvature")
nt = m.nt_components(20, 1.5, 80); vmax = math.sqrt(6*80)
Bp = dict(title="Car on a Bend",
    text=["A car travels on a bend of radius 80 m. At the instant its speed is 72 km/h, it is accelerating along the road at 1.5 m/s². Find:",
          "(a) the normal and the total acceleration;", "(b) the highest constant speed on this bend if the total acceleration must not exceed 6 m/s²."],
    steps=[("Step 1 — (a) Units and components:", [r"v = 72/3.6 = 20\ \mathrm{m/s} \qquad a_n = \frac{20^2}{80} = 5.00\ \mathrm{m/s^2} \qquad a_t = 1.50\ \mathrm{m/s^2}", rf"a = \sqrt{{1.5^2 + 5^2}} = {d(nt['a'])}\ \mathrm{{m/s^2}}"]),
           ("Step 2 — (b) At constant speed a_t = 0, so a = a_n:", [rf"\frac{{v^2}}{{80}} = 6 \;\Rightarrow\; v = {d(vmax,1)}\ \mathrm{{m/s}} = {d(vmax*3.6,1)}\ \mathrm{{km/h}}"])],
    answer=f"(a) a_n = 5.00 m/s², a = {d(nt['a'])} m/s²; (b) v_max = {d(vmax,1)} m/s ({d(vmax*3.6,1)} km/h)", check="mec310dyn.nt_components(20, 1.5, 80)", lines=8)
B.pair("3.6", 4, A, Bp)
B.uses("3.6", ["3–12a", "3–12b"])

A = dict(title="Radius of Curvature of the Water Jet",
    text=["For the water jet of Illustrative Problem 3.2 (30 m/s at 40°), find the radius of curvature of the jet (a) at its highest point and (b) at the nozzle. Where does the jet curve most sharply?"],
    steps=[("Step 1 — The only acceleration is g, vertical. Its normal part bends the path: a_n = v²/ρ.", []),
           ("Step 2 — (a) At the top v is horizontal, so all of g is normal:", [E["e41c"].replace(r" \;\Rightarrow\; ", r" \qquad ")]),
           ("Step 3 — (b) At the nozzle only the part of g normal to v counts:", [E["e41d"].replace(r" \;\Rightarrow\; ", r" \qquad ")]),
           ("note", "The jet curves most sharply at its top, where it moves slowest and all of g turns it ✓.")],
    answer="ρ = 53.8 m at the top; ρ = 120 m at the nozzle; sharpest at the top", check="mec310dyn.nt_components(22.98, 0, 53.8) gives a_n = g ✓")
x0 = 100.0; y1, y2 = 2*x0/400, 2/400; rho2 = (1 + y1**2)**1.5/abs(y2); nt2 = m.nt_components(20, 1.0, rho2)
Bp = dict(title="Car on a Parabolic Road",
    text=["A road follows y = x²/400 (x, y in m). A car passes the point x = 100 m at 20 m/s while accelerating along the road at 1.0 m/s². Find:",
          "(a) the radius of curvature of the road at that point;", "(b) the car's normal and total acceleration."],
    steps=[("Step 1 — (a) Derivatives of the path:", [r"\frac{dy}{dx} = \frac{x}{200} = 0.5 \qquad \frac{d^2y}{dx^2} = \frac{1}{200}"]),
           ("Step 2 — Eq. (3–13):", [rf"\rho = \frac{{(1 + 0.5^2)^{{3/2}}}}{{1/200}} = {d(rho2,1)}\ \mathrm m"]),
           ("Step 3 — (b) Components:", [rf"a_n = \frac{{20^2}}{{{d(rho2,1)}}} = {d(nt2['a_n'],3)}\ \mathrm{{m/s^2}} \qquad a = \sqrt{{1^2 + {d(nt2['a_n'],3)}^2}} = {d(nt2['a'],3)}\ \mathrm{{m/s^2}}"])],
    answer=f"ρ = {d(rho2,1)} m; a_n = {d(nt2['a_n'])} m/s², a = {d(nt2['a'])} m/s²", check=f"mec310dyn.nt_components(20, 1.0, {d(rho2,1)})", lines=9)
B.pair("3.7", 4, A, Bp)
B.uses("3.7", ["3–12b", "3–13"])

# ===================== Section 5: radial–transverse =====================
A = dict(title="Trolley on a Slewing Harbour Crane",
    text=["A mobile harbour crane slews at a constant 0.15 rad/s while its trolley moves out along the jib according to r = 10 + 2t² (r in m, t in s). Find the velocity and acceleration of the trolley at t = 2 s."],
    fig=("fig3_6.png", 4.6, 3.07, "Figure 3–6", "A trolley on a slewing crane jib: r and θ both change with time"),
    steps=[("Step 1 — Derivatives:", [E["e51a"].replace(r";\qquad \dot\theta", r" \qquad \dot\theta"), E["e51b"].replace(r":\quad r", r": \qquad r")]),
           ("Step 2 — Velocity (Eq. 3–14):", [r"v_r = \dot r = 8.00\ \mathrm{m/s} \qquad v_\theta = r\dot\theta = 18(0.15) = 2.70\ \mathrm{m/s} \qquad v = 8.44\ \mathrm{m/s}"]),
           ("Step 3 — Acceleration (Eq. 3–15):", [r"a_r = \ddot r - r\dot\theta^2 = 4 - 18(0.15)^2 = 3.60\ \mathrm{m/s^2}", r"a_\theta = r\ddot\theta + 2\dot r\dot\theta = 0 + 2(8)(0.15) = 2.40\ \mathrm{m/s^2}", E["e51e"]]),
           ("note", "Although the jib turns at a steady rate (θ̈ = 0), the trolley has a transverse acceleration of 2.40 m/s². This is the Coriolis term, and the slewing drive must supply it ✓.")],
    answer="v_r = 8.00, v_θ = 2.70, v = 8.44 m/s; a_r = 3.60, a_θ = 2.40, a = 4.32 m/s²", check="mec310dyn.polar_components(10 + 2*t**2, 0.15*t, at=2) · app: T03 → Simulate → Slewing-crane trolley")
pc = m.polar_components(1 + 0.2*m.t, 0.5*m.t**2, at=2)
Bp = dict(title="Collar on a Rotating Rod",
    text=["A rod rotates in a horizontal plane with θ = 0.5t² rad. A collar slides along it with r = 1 + 0.2t m. At t = 2 s, find the radial and transverse components of the collar's velocity and acceleration, and their magnitudes."],
    steps=[("Step 1 — Derivatives at t = 2 s:", [r"r = 1.4\ \mathrm m,\ \dot r = 0.2\ \mathrm{m/s},\ \ddot r = 0 \qquad \theta = 2\ \mathrm{rad},\ \dot\theta = t = 2\ \mathrm{rad/s},\ \ddot\theta = 1\ \mathrm{rad/s^2}"]),
           ("Step 2 — Velocity:", [rf"v_r = 0.200\ \mathrm{{m/s}} \qquad v_\theta = 1.4(2) = 2.80\ \mathrm{{m/s}} \qquad v = {d(pc['v'],3)}\ \mathrm{{m/s}}"]),
           ("Step 3 — Acceleration:", [r"a_r = 0 - 1.4(2)^2 = -5.60\ \mathrm{m/s^2}", r"a_\theta = 1.4(1) + 2(0.2)(2) = 2.20\ \mathrm{m/s^2}", rf"a = {d(pc['a'],3)}\ \mathrm{{m/s^2}}"])],
    answer=f"v_r = 0.200, v_θ = 2.80, v = {d(pc['v'])} m/s; a_r = −5.60, a_θ = 2.20, a = {d(pc['a'])} m/s²", check="mec310dyn.polar_components(1 + 0.2*t, 0.5*t**2, at=2)", lines=9)
B.pair("3.8", 5, A, Bp)
B.uses("3.8", ["3–14", "3–15a", "3–15b"])

# ===================== cards =====================
B.card("3–3", "velocity components", r"v_x = \dot x,\quad v_y = \dot y")
B.card("3–4", "acceleration components", r"a_x = \ddot x,\quad a_y = \ddot y")
B.card("at", "a along the path", r"a_t = \frac{\mathbf a\cdot\mathbf v}{v}")
B.card("3–6", "projectile, horizontal", r"x = (v_0\cos\theta)\,t")
B.card("3–7", "vertical; v_{0y} = v_{0} sin θ", r"y = y_0 + v_{0y}t - \tfrac12 g t^2")
B.card("3–8a", "vertical velocity", r"v_y = v_0\sin\theta - g t")
B.card("3–8b", "vertical velocity", r"v_y^2 = (v_0\sin\theta)^2 - 2g\,\Delta y")
B.card("3–9", "trajectory", r"y = x\tan\theta - \frac{g x^2}{2v_0^2\cos^2\theta}")
B.card("tan2", "for aiming", r"\frac{1}{\cos^2\theta} = 1 + \tan^2\theta")
B.card("3–10", "relative position", r"\mathbf r_B = \mathbf r_A + \mathbf r_{B/A}")
B.card("3–11", "relative velocity", r"\mathbf v_B = \mathbf v_A + \mathbf v_{B/A}")
B.card("3–12a", "tangential", r"a_t = \frac{dv}{dt}")
B.card("3–12b", "normal", r"a_n = \frac{v^2}{\rho}")
B.card("3–13", "curvature of y = f(x)", r"\rho = \frac{(1 + y'^2)^{3/2}}{|y''|}")
B.card("3–14", "velocity", r"v_r = \dot r,\quad v_\theta = r\dot\theta")
B.card("3–15a", "radial", r"a_r = \ddot r - r\dot\theta^2")
B.card("3–15b", "transverse", r"a_\theta = r\ddot\theta + 2\dot r\dot\theta")

# ===================== more practice (old tutorial problems; answers verified previously) =====================
B.extra("M3.1", "Vector derivatives", "A particle has x = 3t² and y = 2t³ (m, s). Find its velocity, speed and acceleration magnitude at t = 1 s.", "v = 6i + 6j m/s, speed 8.49 m/s; a = 6i + 12j m/s², 13.4 m/s²")
B.extra("M3.2", "Two angles, one range", "A projectile is launched at 25 m/s over level ground. Find the maximum range and the height reached at that angle, and the two launch angles that give a range of 50 m.", "R_max = 63.7 m at 45°, h = 15.9 m; 25.9° and 64.1°")
B.extra("M3.3", "Supply drop", "An aircraft flies horizontally at 60 m/s at an altitude of 120 m. How far before the target, horizontally, must a supply package be released?", "Fall time 4.95 s; release 297 m before the target")
B.extra("M3.4", "Rain on a moving ship", "Rain falls vertically at 8 m/s. A ship moves east at 6 m/s. Find the speed of the rain relative to the ship and the angle it makes with the vertical. From which direction does it appear to come?", "10.0 m/s at 36.9° from the vertical; it appears to come from ahead (the east)")
B.extra("M3.5", "Steady curve", "A car travels at a constant 25 m/s around a bend of radius 150 m. Find its acceleration.", "a = a_n = 4.17 m/s² towards the centre")
B.extra("M3.6", "Braking train on a curve", "A train on a curve of radius 300 m brakes at 0.8 m/s². Find its total acceleration at the instant its speed is 25 m/s.", "a_n = 2.08 m/s², a_t = −0.80 m/s², a = 2.23 m/s²")
B.extra("M3.7", "Coriolis on an arm", "An arm rotates at a constant 2 rad/s while a collar slides outwards along it at a constant 0.5 m/s. At r = 0.8 m, find the collar's velocity and acceleration components. Which term would be missed without the 2ṙθ̇ term?", "v_r = 0.500, v_θ = 1.60, v = 1.68 m/s; a_r = −3.20, a_θ = 2.00 m/s² (all Coriolis), a = 3.77 m/s²")

if __name__ == "__main__":
    from eqlib import to_json
    eq = B.save(E)
    to_json(eq, "eqs.json")
