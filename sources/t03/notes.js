const L = require("/home/claude/course/notes_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQL, EQN, STEP, PSET, figure, dataTable, gap, TP, tutBox, titleBlock,
  KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, PART, inlineFig, example, practice, makeDoc, Paragraph, PageBreak } = L;

const M = {
  num: "03", title: "Curvilinear Motion of Particles", week: 2, session: 3,
  date: "Monday, 11 January 2027",
  sections: "§11.4 (Curvilinear Motion: rectangular components, projectiles, translating frames) and §11.5 (Non-rectangular Components: tangential–normal and radial–transverse)",
  hibbeler: "§12.4–12.8 and §12.10", headerRef: "Ch. 11, §11.4–11.5",
  clo: "CLO 1 — solve kinematics of particles in different coordinate systems and use Newton's laws to find the forces acting on particles (Quiz 1, Final Exam Q1)",
  objectives: [
    "Describe curvilinear motion with position, velocity and acceleration **vectors**, and explain why v is tangent to the path but a is not.",
    "Use rectangular components to analyse motion in a plane, treating the x and y motions independently.",
    "Solve projectile problems: maximum height, range, time of flight, impact velocity and launch angles to hit a target.",
    "Find velocities and accelerations relative to a **translating** frame (Eqs. 3–10, 3–11).",
    "Resolve acceleration into **tangential and normal** components and find the radius of curvature of a path.",
    "Use **radial and transverse** components for rotating arms, and explain the 2ṙθ̇ (Coriolis) term.",
    "Choose the coordinate system that makes a given problem simplest.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Sessions 1–2 dealt with motion along a straight line, where one coordinate x described everything. Most real motion is **curved**: a jet of water, a ship turning, a crane trolley riding a slewing jib. Today we describe it with vectors and choose the components that make each problem easy."));
body.push(NOTICE("📝 Assignment 1 collected today · Assignment 2 issued today", [
  "Hand in Assignment 1 at the start of this session (13:30); paste your Colab link on the LMS.",
  "**Assignment 2** (Topics 03–04) is issued today and is due on **Monday 18 January 2027, 13:30**.",
]));

// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. Position, Velocity and Acceleration Vectors"));
body.push(READ("Read: §11.4A, Position Vector, Velocity and Acceleration (Beer); Hibbeler §12.4"));
body.push(P("A particle moving along a curve is located by its **position vector r**, drawn from a fixed origin O. As the particle moves, r changes in both magnitude and direction."));
body.push(figure("fig3_1.png", 6.0, 3.09, "Figure 3–1", "The velocity is tangent to the path; the acceleration points towards the inside of the curve"));
body.push(gap());
body.push(EQN("vel", "3–1"));
body.push(EQN("acc", "3–2"));
body.push(...bullets([
  "**v is always tangent to the path**, and its magnitude v is the speed.",
  "**a is generally not tangent to the path.** It has a part along the path (changing the speed) and a part towards the inside of the curve (changing the direction).",
  "A particle moving at **constant speed on a curve still accelerates**, because its direction changes.",
]));

// ---------- Section 2 ----------
body.push(DIVIDER());
body.push(H1("2. Rectangular Components"));
body.push(READ("Read: §11.4B, Derivatives of Vector Functions, and §11.4C, Rectangular Components (Beer); Hibbeler §12.5"));
body.push(P("With fixed unit vectors i, j, k, differentiating r = x i + y j + z k term by term gives"));
body.push(EQN("rect_v", "3–3"));
body.push(EQN("rect_a", "3–4"));
body.push(P("Each component behaves like the rectilinear motion of Sessions 1–2. **The x, y and z motions can be analysed independently**, and are then combined. This is what makes projectile problems simple."));
body.push(PSET("Problem Set 1 · Rectangular Components"));
body.push(example("1.1", "Survey Drone over a Container Yard", [
  P("A drone's position is x = 4t and y = 0.5t² − 2t + 10, with x and y in metres and t in seconds. At t = 3 s, find (a) its velocity and speed, (b) its acceleration, and (c) the tangential and normal components of acceleration and the radius of curvature of its path."),
  SOLN(),
  STEP("Step 1 — Differentiate (Eqs. 3–3, 3–4):"), EQL("e11a"),
  STEP("Step 2 — Velocity at t = 3 s:"), EQL("e11b"),
  STEP("Step 3 — Split a into components along and across the path (a preview of Section 5):"), EQL("e11c"),
  STEP("Step 4 — Radius of curvature:"), EQL("e11d"),
  P("Reflect: a is constant and vertical, yet the path still curves, because v is not parallel to a ✓.", { spacing: { after: 0 } }),
]));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Projectile Motion"));
body.push(READ("Read: §11.4C, Motion of a Projectile (Beer); Hibbeler §12.6"));
body.push(P("Neglecting air resistance, the only acceleration is gravity. With x horizontal and y vertically **up**:"));
body.push(EQN("proj_a", "3–5"));
body.push(P("So the horizontal motion is **uniform** and the vertical motion is **uniformly accelerated** (Session 2):"));
body.push(EQN("proj_x", "3–6"));
body.push(EQN("proj_y", "3–7"));
body.push(EQN("proj_vy", "3–8"));
body.push(P("Eliminating t between (3–6) and (3–7), with the origin at the launch point, gives the **trajectory**, a parabola:"));
body.push(EQN("traj", "3–9"));
body.push(P("Only for launch and landing at the **same height**:"));
body.push(EQ("level"));
body.push(P("The range on level ground is greatest at θ = 45°, and any smaller range is reached by two angles that add up to 90°."));
body.push(WARN("Level-ground formulas", "R = v_{0}² sin 2θ / g only holds when the projectile lands at its launch height. For a cliff, a ship's deck or a nozzle above the water, use Eqs. (3–6) and (3–7) directly."));
body.push(PSET("Problem Set 2 · Projectiles"));
body.push(example("2.1", "Fire-Fighting Tug's Water Monitor", [
  P("A tug's water monitor, 4 m above the sea, fires a jet at 30 m/s at 40° above the horizontal. Neglecting air resistance, find (a) the maximum height of the jet above the water, (b) the distance from the tug at which it lands on the water, and (c) the speed and direction of the water at impact."),
  ...inlineFig("fig3_2.png", 6.0, 2.56, "Figure 3–2", "Jet from a nozzle 4 m above the water"),
  SOLN(),
  STEP("Step 1 — Initial components:"), EQL("e21a"),
  STEP("Step 2 — Maximum height, where v_{y} = 0 (Eq. 3–8):"), EQL("e21b"),
  STEP("Step 3 — Landing, y = 0 (Eq. 3–7); then the range (Eq. 3–6):"), EQL("e21c"),
  STEP("Step 4 — Impact velocity:"), EQL("e21d"),
  P("Check: v² = v_{0}² + 2gh_{0} = 900 + 78.5 = 978.5, so v = 31.3 m/s ✓. The level-ground formula would give 90.4 m, which is too short because the nozzle is 4 m above the water.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("2.2", "Aiming a Line-Throwing Gun", [
  P("A ship's line-throwing gun fires its projectile at 50 m/s. It must land on a deck 120 m away horizontally and 5 m higher than the gun. Find the launch angles, and the time of flight for each."),
  ...inlineFig("fig3_3.png", 5.6, 2.8, "Figure 3–3", "Two launch angles reach the same target"),
  SOLN(),
  STEP("Step 1 — Write the trajectory (Eq. 3–9) as a quadratic in tan θ:"), EQL("e22a"),
  STEP("Step 2 — Substitute x = 120 m, y = 5 m and v_{0} = 50 m/s:"), EQL("e22b"),
  STEP("Step 3 — Solve:"), EQL("e22c"),
  STEP("Step 4 — Time of flight for each angle:"), EQL("e22d"),
  P("Reflect: the low, flat shot is faster and less affected by wind, so it is the practical choice ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("2.3", "Clearing a Wall", [
  P("A ball is kicked from the ground at 22 m/s at 35° above the horizontal towards a wall 6.0 m high and 30 m away."),
  P("Find: (a) the time at which the ball reaches the wall; (b) whether it clears the wall, and by how much; (c) its maximum height."),
], 7));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Motion Relative to a Translating Frame"));
body.push(READ("Read: §11.4D, Motion Relative to a Frame in Translation (Beer); Hibbeler §12.10"));
body.push(P("When observer A moves without rotating (a **translating** frame), the position of B is the sum of A's position and B's position relative to A. Differentiating gives the velocity and acceleration:"));
body.push(EQN("rel_r", "3–10"));
body.push(EQN("rel_v", "3–11"));
body.push(P("This is the vector form of Eqs. (2–8) to (2–10). Draw the vector triangle v_{B} = v_{A} + v_{B/A} and solve it by components or by trigonometry."));
body.push(WARN("Translating frames only", "These equations assume the observer's axes do not rotate. A rotating frame (a turntable, a turning ship's deck) adds extra terms, which are treated with rigid bodies in Session 9."));
body.push(PSET("Problem Set 3 · Relative Motion"));
body.push(example("3.1", "Closest Approach of Two Ships", [
  P("Ship A sails north at 10 m/s. Ship B sails east at 8 m/s. At t = 0, B is 3000 m due west of A. Find (a) the velocity of B relative to A, and (b) the time and distance of closest approach."),
  ...inlineFig("fig3_4.png", 6.4, 2.77, "Figure 3–4", "Left: both ships seen from the shore. Right: B seen from A moves in a straight line"),
  SOLN(),
  STEP("Step 1 — Relative velocity (Eq. 3–11), x east and y north:"), EQL("e31a"), EQL("e31b"),
  STEP("Step 2 — Relative position from A:"), EQL("e31c"),
  STEP("Step 3 — Minimise the distance:"), EQL("e31d"),
  P("Reflect: in A's frame, B moves in a straight line at 12.8 m/s. The closest point is where r_{B/A} is perpendicular to v_{B/A} ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("3.2", "Rain on a Moving Ship", [
  P("Rain falls vertically at 8 m/s. A ship moves east at 6 m/s."),
  P("Find the speed of the rain relative to the ship and the angle it makes with the vertical. From which direction does the rain appear to come?"),
], 6));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Tangential and Normal Components"));
body.push(READ("Read: §11.5A, Tangential and Normal Components (Beer); Hibbeler §12.7"));
body.push(P("When the **path is known** (a road, a rail, a ramp), it is natural to use axes that move with the particle: **e_{t}** tangent to the path in the direction of motion, and **e_{n}** normal to it, pointing towards the centre of curvature."));
body.push(figure("fig3_5.png", 4.8, 2.91, "Figure 3–5", "a_t changes the speed; a_n = v²/ρ changes the direction and always points to the centre of curvature"));
body.push(gap());
body.push(EQN("nt", "3–12"));
body.push(...bullets([
  "**a_{t} = dv/dt** changes the speed. It is zero at constant speed.",
  "**a_{n} = v²/ρ** changes the direction. It is never negative and is zero only on a straight path (ρ → ∞).",
  "Magnitude: a = √(a_{t}² + a_{n}²). On a circle of radius R, ρ = R.",
]));
body.push(P("For a path given as y = f(x), the radius of curvature is"));
body.push(EQN("rho", "3–13"));
body.push(PSET("Problem Set 4 · Tangential and Normal Components"));
body.push(example("4.1", "Truck on a Curved Ramp; Curvature of the Water Jet", [
  P("(a) A container truck drives down a curved terminal ramp of radius 50 m. At the instant its speed is 54 km/h, the driver brakes so that the speed decreases at 2 m/s². Find the truck's total acceleration."),
  P("(b) For the water jet of Example 2.1, find the radius of curvature of the jet at the nozzle and at its highest point."),
  SOLN(),
  STEP("Step 1 — (a) Components (Eq. 3–12):"), EQL("e41a"),
  STEP("Step 2 — (a) Magnitude:"), EQL("e41b"),
  STEP("Step 3 — (b) At the top the velocity is horizontal, so the normal direction is vertical and a_{n} = g:"), EQL("e41c"),
  STEP("Step 4 — (b) At the nozzle, a_{n} is the part of g normal to the velocity:"), EQL("e41d"),
  P("Reflect: the jet curves most sharply at its top, where it moves slowest ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("4.2", "Car on a Bend", [
  P("A car travels on a bend of radius 80 m. At the instant its speed is 72 km/h, it is accelerating along the road at 1.5 m/s²."),
  P("Find: (a) the normal and total acceleration; (b) the maximum constant speed on this bend if the total acceleration must not exceed 6 m/s²."),
], 6));

// ---------- Section 6 ----------
body.push(DIVIDER());
body.push(H1("6. Radial and Transverse Components"));
body.push(READ("Read: §11.5B, Radial and Transverse Components (Beer); Hibbeler §12.8"));
body.push(P("When the particle is located by a distance r from a fixed point and an angle θ — a rotating arm, a slewing crane, radar tracking — use **e_{r}** along r (outwards) and **e_{θ}** perpendicular to it, in the direction of increasing θ."));
body.push(figure("fig3_6.png", 4.6, 3.07, "Figure 3–6", "A trolley on a slewing crane jib: r and θ both change with time"));
body.push(gap());
body.push(EQN("pol_v", "3–14"));
body.push(EQN("pol_a", "3–15"));
body.push(...bullets([
  "**−rθ̇²** is the centripetal term, pointing inwards.",
  "**2ṙθ̇** is the **Coriolis** term. It appears whenever the particle moves along a rotating arm, which is why a trolley on a slewing jib is pushed sideways.",
  "With r constant (a circle), these reduce to v = rθ̇, a_{t} = rθ̈ and a_{n} = rθ̇², matching Eq. (3–12).",
]));
body.push(PSET("Problem Set 5 · Radial and Transverse Components"));
body.push(example("5.1", "Trolley on a Slewing Harbour Crane", [
  P("A mobile harbour crane slews at a constant 0.15 rad/s while its trolley moves out along the jib according to r = 10 + 2t² (r in m, t in s). Find the velocity and acceleration of the trolley at t = 2 s."),
  SOLN(),
  STEP("Step 1 — Derivatives:"), EQL("e51a"), EQL("e51b"),
  STEP("Step 2 — Velocity (Eq. 3–14):"), EQL("e51c"),
  STEP("Step 3 — Acceleration (Eq. 3–15):"), EQL("e51d"), EQL("e51e"),
  P("Reflect: although the jib turns at a steady rate (θ̈ = 0), the trolley has a transverse acceleration of 2.40 m/s². This is the Coriolis term, and it acts on the load and the slewing drive ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("5.2", "Collar on a Rotating Rod", [
  P("A rod rotates in a horizontal plane with θ = 0.5t² rad. A collar slides along it with r = 1 + 0.2t m. At t = 2 s, find the radial and transverse components of the collar's velocity and acceleration, and their magnitudes."),
], 7));

// ---------- Section 7 ----------
body.push(DIVIDER());
body.push(H1("7. Choosing the Coordinate System"));
body.push(dataTable(["The problem gives …", "Use", "Equations"], [
  ["x(t), y(t), or constant a in a fixed direction (projectiles)", "Rectangular components", "(3–3) to (3–9)"],
  ["Two moving bodies; one is the observer", "Relative motion, translating frame", "(3–10), (3–11)"],
  ["The path (road, rail, ramp), speed and its rate", "Tangential–normal components", "(3–12), (3–13)"],
  ["A distance and an angle from a fixed point (rotating arm, radar)", "Radial–transverse components", "(3–14), (3–15)"],
], [4300, 3366, 2800]));
body.push(gap());
body.push(H2("7.1 Common Mistakes in Topic 03"));
body.push(...bullets([
  "Using R = v_{0}² sin 2θ / g when launch and landing heights differ.",
  "Treating a constant-speed curve as having no acceleration.",
  "Taking a_{n} as negative, or pointing it away from the centre of curvature.",
  "Forgetting the 2ṙθ̇ term, or using v_{θ} = θ̇ without the r.",
  "Mixing degrees and radians: θ̇ must be in rad/s.",
  "Subtracting vectors as magnitudes: |v_{B} − v_{A}| ≠ v_{B} − v_{A}.",
]));

// ---------- Section 8: tutorial ----------
body.push(DIVIDER());
body.push(H1("8. Tutorial Problems — Solve in Class"));
body.push(P("Work in pairs. Each block takes about 20 minutes, and we discuss solutions at the end of the block. Final answers are on the last page."));
body.push(tutBox("Block A · Rectangular components, projectiles, relative motion  (after Section 4)", [
  TP("T3.1", "Basic", "Vector derivatives", "A particle has x = 3t² and y = 2t³ (m, s). Find its velocity, speed and acceleration magnitude at t = 1 s."),
  TP("T3.2", "Basic", "Thrown from a cliff", "A ball is thrown horizontally at 15 m/s from the top of a 20 m cliff. Find the time of flight, the horizontal distance and the impact speed."),
  TP("T3.3", "Intermediate", "Two angles, one range", "A projectile is launched at 25 m/s over level ground. Find the maximum range and the height reached at that angle. Find the two launch angles that give a range of 50 m."),
  TP("T3.4", "Intermediate", "Supply drop", "An aircraft flies horizontally at 60 m/s at an altitude of 120 m. How far before the target, horizontally, must a supply package be released?"),
  TP("T3.5", "Intermediate", "Crossing the creek", "A boat that moves at 3 m/s relative to the water crosses a 100 m wide creek with a 1.5 m/s current. (a) Heading straight across, find the crossing time, the downstream drift and the speed relative to the bank. (b) Find the heading and crossing time needed to land directly opposite."),
]));
body.push(gap());
body.push(tutBox("Block B · Tangential–normal and radial–transverse components  (after Section 6)", [
  TP("T3.6", "Basic", "Steady curve", "A car travels at a constant 25 m/s around a bend of radius 150 m. Find its acceleration."),
  TP("T3.7", "Intermediate", "Braking train on a curve", "A train on a curve of radius 300 m brakes at 0.8 m/s². Find its total acceleration at the instant its speed is 25 m/s."),
  TP("T3.8", "Intermediate", "Curvature of a road", "A road follows y = x²/400 (m). Find the radius of curvature at x = 100 m, and the normal acceleration of a car passing there at 20 m/s."),
  TP("T3.9", "Intermediate", "Coriolis on an arm", "An arm rotates at a constant 2 rad/s while a collar slides outwards along it at a constant 0.5 m/s. At r = 0.8 m, find the collar's velocity and acceleration components and magnitudes. Which term would be missed if the arm were treated as fixed?"),
  TP("T3.10", "Challenge", "Hit the target", "A projectile is fired at 35 m/s at a target 80 m away horizontally and 10 m higher. Find both launch angles."),
]));

// ---------- Section 9 ----------
body.push(DIVIDER());
body.push(H1("9. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 3–1**", "EQ::vel", "v is tangent to the path"],
  ["**Eq. 3–4**", "EQ::rect_a", "Components are independent"],
  ["**Eq. 3–7**", "EQ::proj_y", "Projectile; with x = (v_{0} cos θ)t"],
  ["**Eq. 3–9**", "EQ::traj", "Trajectory; aiming problems"],
  ["**Eq. 3–11**", "EQ::rel_v", "Translating frames only"],
  ["**Eq. 3–12**", "EQ::nt", "Known path; a_{n} points to the centre"],
  ["**Eq. 3–13**", "EQ::rho", "Radius of curvature of y = f(x)"],
  ["**Eq. 3–15**", "EQ::pol_a", "Rotating arms; 2ṙθ̇ is Coriolis"],
], [1300, 6166, 3000]));
body.push(gap());
body.push(KEY([
  "v is tangent to the path; a is not, and points towards the inside of the curve.",
  "Rectangular components are independent: a projectile is uniform motion in x plus free fall in y.",
  "Level-ground range and height formulas apply only when launch and landing heights are equal.",
  "v_{B} = v_{A} + v_{B/A} holds for translating observers; solve the vector triangle.",
  "a_{t} = dv/dt changes the speed; a_{n} = v²/ρ changes the direction. Constant speed on a curve still means acceleration.",
  "On a rotating arm, a_{r} = r̈ − rθ̇² and a_{θ} = rθ̈ + 2ṙθ̇. Do not forget the Coriolis term.",
]));
body.push(gap());
body.push(COLABBOX("Topic03_CurvilinearMotion.ipynb", [
  "Section 1 — Path explorer: x(t), y(t) with v and a arrows at any instant; a_{t}, a_{n} and ρ (Example 1.1).",
  "Section 2 — Projectile explorer: speed, angle and launch height; trajectory, h_{max}, range and impact (Example 2.1).",
  "Section 3 — Aiming: both launch angles to hit a target; trajectories plotted (Example 2.2).",
  "Section 4 — Two ships: tracks seen from the shore and from ship A; closest approach (Example 3.1).",
  "Section 5 — Tangential–normal: car on a bend and curvature of y = f(x) (Example 4.1).",
  "Section 6 — Radial–transverse: slewing-crane trolley with each acceleration term plotted (Example 5.1).",
  "Section 7 — Practice cells. Section 8 — Build it together: projectile(), nt_components(), polar_components().",
]));
body.push(gap());
body.push(NOTICE("📝 Assignment 2 — issued today", [
  "**Covers:** Topics 03–04 (Sessions 3–4: curvilinear motion; Newton's second law).   **Due:** Monday 18 January 2027, 13:30 — start of Session 5.",
  "**Submit:** hard copy in class, and your Colab notebook link on the LMS. Late work loses 10% per day.",
]));
body.push(NEXT("Session 4 (Wed 13 Jan) — Topic 04: Kinetics of Particles: Newton's Second Law, §12.1–12.2. **Quiz 1 (Topics 01–03, Chapter 11) in the first 30 minutes.**"));

// ---------- Answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice and Tutorial Problems (for self-check)"));
body.push(P("Final answers only. Full solutions are expected in your work."));
body.push(dataTable(["Problem", "Answer"], [
  ["2.3", "(a) t = 1.66 s; (b) y = 7.41 m at the wall, so it clears by 1.41 m; (c) h_{max} = 8.12 m"],
  ["3.2", "10.0 m/s at 36.9° from the vertical; it appears to come from ahead (from the east)"],
  ["4.2", "(a) a_{n} = 5.00 m/s², a = 5.22 m/s²; (b) v_{max} = 21.9 m/s (78.9 km/h)"],
  ["5.2", "v_{r} = 0.200, v_{θ} = 2.80 m/s, v = 2.81 m/s; a_{r} = −5.60, a_{θ} = 2.20 m/s², a = 6.02 m/s²"],
  ["T3.1", "v = 6i + 6j m/s, speed 8.49 m/s; a = 6i + 12j m/s², 13.4 m/s²"],
  ["T3.2", "t = 2.02 s; x = 30.3 m; v = 24.8 m/s"],
  ["T3.3", "R_{max} = 63.7 m at 45°, h = 15.9 m; 25.9° and 64.1° for 50 m"],
  ["T3.4", "Fall time 4.95 s; release 297 m before the target"],
  ["T3.5", "(a) 33.3 s, 50.0 m downstream, 3.35 m/s; (b) head 30.0° upstream, 38.5 s"],
  ["T3.6", "a = a_{n} = 4.17 m/s² towards the centre"],
  ["T3.7", "a_{n} = 2.08 m/s², a_{t} = −0.80 m/s², a = 2.23 m/s²"],
  ["T3.8", "ρ = 280 m; a_{n} = 1.43 m/s²"],
  ["T3.9", "v_{r} = 0.500, v_{θ} = 1.60, v = 1.68 m/s; a_{r} = −3.20, a_{θ} = 2.00 (Coriolis), a = 3.77 m/s²"],
  ["T3.10", "θ = 28.3° or 68.8°"],
], [1800, 8666]));

makeDoc(body, M, "raw.docx");
