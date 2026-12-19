const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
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

body.push(NOTICE("🏗️ Course project announced today — Port Machinery Dynamics", [
  "Teams of 3–4 model one real port machine (crane sway, ship berthing, lifeboat launch, generator piston or level-luffing linkage) by hand and in Python, find its operating window, and check it in a simulation package. 15% of the course.",
  "Form your team by Session 4. **Proposal due Session 5 (Mon 18 Jan)**; progress checks in Sessions 8 and 10; report and presentation in Session 12 (Wed 10 Feb). Brief and starter notebook: course app → Course project.",
]));
body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand.",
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
body.push(DERIV("rectangular components", [
  { text: "Write the position with fixed unit vectors i, j, k:", eq: "d1_1" },
  { text: "i, j, k do not change, so differentiate the components only:", eq: "d1_2", num: "3–3" },
  { text: "Differentiate again:", eq: "d1_3", num: "3–4" },
]));
body.push(gap());
body.push(P("Each component behaves like the rectilinear motion of Sessions 1–2. **The x, y and z motions can be analysed independently**, and are then combined. This is what makes projectile problems simple."));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Rectangular Components"));
body.push(...pairs(1));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Projectile Motion"));
body.push(READ("Read: §11.4C, Motion of a Projectile (Beer); Hibbeler §12.6"));
body.push(P("Neglecting air resistance, the only acceleration is gravity. Take x horizontal and y vertically **up**, and launch at speed v_{0} and angle θ:"));
body.push(DERIV("projectile", [
  { text: "Gravity is the only acceleration:", eq: "d2_1", num: "3–5" },
  { text: "Integrate a_{x} = 0: the horizontal velocity never changes:", eq: "d2_2" },
  { text: "Integrate again — horizontal position (uniform motion):", eq: "d2_3", num: "3–6" },
  { text: "Integrate a_{y} = −g twice — vertical position (Session 2, Eq. 2–6):", eq: "d2_4", num: "3–7" },
  { text: "Vertical velocity (Eq. 2–5):", eq: "d2_5", num: "3–8a" },
  { text: "Velocity–height form (Eq. 2–7):", eq: "d2_6", num: "3–8b" },
  { text: "Origin at the launch point; solve (3–6) for t:", eq: "d2_7" },
  { text: "Substitute into (3–7) — the trajectory is a parabola:", eq: "d2_8", num: "3–9" },
]));
body.push(gap());
body.push(P("Only for launch and landing at the **same height**:"));
body.push(EQ("level"));
body.push(P("The range on level ground is greatest at θ = 45°, and any smaller range is reached by two angles that add up to 90°."));
body.push(WARN("Level-ground formulas", "R = v_{0}² sin 2θ / g only holds when the projectile lands at its launch height. For a cliff, a ship's deck or a nozzle above the water, use Eqs. (3–6) and (3–7) directly."));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Projectiles"));
body.push(...pairs(2));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Motion Relative to a Translating Frame"));
body.push(READ("Read: §11.4D, Motion Relative to a Frame in Translation (Beer); Hibbeler §12.10"));
body.push(P("When observer A moves without rotating (a **translating** frame), the position of B is the sum of A's position and B's position relative to A. Differentiating gives the velocity and acceleration:"));
body.push(DERIV("translating frame", [
  { text: "Position of B = position of the observer A + position of B seen from A:", eq: "d3_1", num: "3–10" },
  { text: "A's axes do not rotate, so differentiate term by term:", eq: "d3_2", num: "3–11" },
  { text: "Differentiate again — the same rule holds for accelerations:", eq: "d3_3" },
]));
body.push(gap());
body.push(P("This is the vector form of Eqs. (2–8) to (2–10). Draw the vector triangle v_{B} = v_{A} + v_{B/A} and solve it by components or by trigonometry."));
body.push(WARN("Translating frames only", "These equations assume the observer's axes do not rotate. A rotating frame (a turntable, a turning ship's deck) adds extra terms, which are treated with rigid bodies in Session 9."));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Relative Motion"));
body.push(...pairs(3));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Tangential and Normal Components"));
body.push(READ("Read: §11.5A, Tangential and Normal Components (Beer); Hibbeler §12.7"));
body.push(P("When the **path is known** (a road, a rail, a ramp), it is natural to use axes that move with the particle: **e_{t}** tangent to the path in the direction of motion, and **e_{n}** normal to it, pointing towards the centre of curvature."));
body.push(figure("fig3_5.png", 4.8, 2.91, "Figure 3–5", "a_t changes the speed; a_n = v²/ρ changes the direction and always points to the centre of curvature"));
body.push(gap());
body.push(DERIV("tangential and normal", [
  { text: "The velocity is tangent to the path:", eq: "d4_1" },
  { text: "Differentiate with the product rule — e_{t} turns as the particle moves:", eq: "d4_2" },
  { text: "e_{t} turns through dθ while the particle moves ds = ρ dθ, and de_{t} = dθ e_{n}:", eq: "d4_3" },
  { text: "Result:", eq: "d4_4", num: "3–12" },
]));
body.push(gap());
body.push(...bullets([
  "**a_{t} = dv/dt** changes the speed. It is zero at constant speed.",
  "**a_{n} = v²/ρ** changes the direction. It is never negative and is zero only on a straight path (ρ → ∞).",
  "Magnitude: a = √(a_{t}² + a_{n}²). On a circle of radius R, ρ = R.",
]));
body.push(P("For a path given as y = f(x), the radius of curvature is"));
body.push(EQN("rho", "3–13"));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Tangential and Normal Components"));
body.push(...pairs(4));

// ---------- Section 6 ----------
body.push(DIVIDER());
body.push(H1("6. Radial and Transverse Components"));
body.push(READ("Read: §11.5B, Radial and Transverse Components (Beer); Hibbeler §12.8"));
body.push(P("When the particle is located by a distance r from a fixed point and an angle θ — a rotating arm, a slewing crane, radar tracking — use **e_{r}** along r (outwards) and **e_{θ}** perpendicular to it, in the direction of increasing θ."));
body.push(DERIV("radial and transverse", [
  { text: "Position along the radial unit vector:", eq: "d5_1" },
  { text: "The unit vectors turn with θ:", eq: "d5_2" },
  { text: "Differentiate r e_{r} — velocity:", eq: "d5_3", num: "3–14" },
  { text: "Differentiate v term by term:", eq: "d5_4" },
  { text: "Substitute the unit-vector derivatives and collect — radial:", eq: "d5_5", num: "3–15a" },
  { text: "Transverse:", eq: "d5_6", num: "3–15b" },
]));
body.push(gap());
body.push(...bullets([
  "**−rθ̇²** is the centripetal term, pointing inwards.",
  "**2ṙθ̇** is the **Coriolis** term. It appears whenever the particle moves along a rotating arm, which is why a trolley on a slewing jib is pushed sideways.",
  "With r constant (a circle), these reduce to v = rθ̇, a_{t} = rθ̈ and a_{n} = rθ̇², matching Eq. (3–12).",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Radial and Transverse Components"));
body.push(...pairs(5));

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

// ---------- Section 8: more practice ----------
body.push(DIVIDER());
body.push(...morePractice("8. More Practice"));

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
  "Section 1 — Path explorer: x(t), y(t) with v and a arrows at any instant; a_{t}, a_{n} and ρ (Illustrative Problem 3.1).",
  "Section 2 — Projectile explorer: speed, angle and launch height; trajectory, h_{max}, range and impact (Illustrative Problems 3.2, 3.4).",
  "Section 3 — Aiming: both launch angles to hit a target; trajectories plotted (Illustrative Problem 3.3).",
  "Section 4 — Two ships: tracks seen from the shore and from ship A; closest approach (Illustrative Problem 3.5).",
  "Section 5 — Tangential–normal: car on a bend and curvature of y = f(x) (Illustrative Problems 3.6, 3.7).",
  "Section 6 — Radial–transverse: slewing-crane trolley with each acceleration term plotted (Illustrative Problem 3.8).",
  "Section 7 — Practice cells (Your Turn checks). Section 8 — Build it together: projectile(), nt_components(), polar_components().",
]));
body.push(gap());
body.push(NOTICE("📝 Assignment 2 — issued today", [
  "**Covers:** Topics 03–04 (Sessions 3–4: curvilinear motion; Newton's second law).   **Due:** Monday 18 January 2027, 13:30 — start of Session 5.",
  "**Submit:** hard copy in class, and your Colab notebook link on the LMS. Late work loses 10% per day.",
]));
body.push(NEXT("Session 4 (Wed 13 Jan) — Topic 04: Kinetics of Particles: Newton's Second Law, §12.1–12.2. **Quiz 1 (Topics 01–03, Chapter 11) in the first 30 minutes.**"));

body.push(...appendix());

makeDoc(body, M, "raw.docx");
