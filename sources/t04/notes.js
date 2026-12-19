const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQL, EQN, STEP, PSET, figure, dataTable, gap, TP, tutBox, titleBlock,
  KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, PART, inlineFig, example, practice, makeDoc, Paragraph, PageBreak } = L;

const M = {
  num: "04", title: "Kinetics of Particles: Newton's Second Law", week: 2, session: 4,
  date: "Wednesday, 13 January 2027",
  sections: "§12.1 (Newton's Second Law and Linear Momentum: equations of motion, dynamic equilibrium) and §12.2 (Angular Momentum and Orbital Motion: radial–transverse equations, conservation of angular momentum, Newton's law of gravitation)",
  hibbeler: "§13.1–13.7", headerRef: "Ch. 12, §12.1–12.2",
  clo: "CLO 1 — solve kinematics of particles in different coordinate systems and use Newton's laws to find the forces acting on particles (Quiz 1, Final Exam Q1)",
  objectives: [
    "State Newton's second law and its momentum form, and use consistent SI units (N = kg·m/s²).",
    "Draw a **free-body diagram** and a **kinetic diagram** for every problem, and write the equations of motion from them.",
    "Apply the static and kinetic **friction** models correctly, checking first whether the body slides.",
    "Solve **connected bodies** using the cable constraints from Topic 02.",
    "Handle forces that depend on velocity (drag) by integrating a = F(v)/m, and find the terminal velocity.",
    "Use **tangential–normal** equations of motion for pendulums, crane loads and banked curves.",
    "Use **radial–transverse** equations of motion, angular momentum H_{O} = mr²θ̇ and its conservation under central forces.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Topics 01–03 described motion (kinematics) without asking what causes it. From today we bring in **forces**. Newton's second law links the two halves of the course: the forces on a particle decide its acceleration, and the kinematics of Topics 01–03 turns that acceleration into velocity and position."));
body.push(NOTICE("📝 Quiz 1 — first 30 minutes of today's session", [
  "**Quiz 1 (10%)** covers Topics 01–03 (Chapter 11: rectilinear and curvilinear motion). Two questions, 30 minutes, closed book; a formula sheet is printed on the paper. Bring a calculator.",
  "**Assignment 2** (Topics 03–04) is due on **Monday 18 January 2027, 13:30**. Problem 6 uses today's material.",
]));

body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand.",
]));
// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. Newton's Second Law and Linear Momentum"));
body.push(READ("Read: §12.1A–C, Newton's Second Law, Linear Momentum, Systems of Units (Beer); Hibbeler §13.1–13.2"));
body.push(P("If the resultant force on a particle is not zero, the particle accelerates in the direction of that resultant, and the acceleration is proportional to it. The constant of proportionality is the **mass** m:"));
body.push(DERIV("Newton's second law", [
  { text: "Resultant force and acceleration have the same direction; the constant is the mass:", eq: "d1_1", num: "4–1" },
  { text: "Define the linear momentum:", eq: "d1_2" },
  { text: "For constant m, take m inside the derivative — the momentum form (the start of Topic 06):", eq: "d1_3", num: "4–2" },
]));
body.push(gap());
body.push(...bullets([
  "**Units:** 1 N is the force that gives 1 kg an acceleration of 1 m/s² (1 N = 1 kg·m/s²). Weight is a force: W = mg, with g = 9.81 m/s².",
  "**Inertial frame:** Eq. (4–1) holds in a frame that does not accelerate. For engineering problems on Earth, axes fixed to the ground are accurate enough.",
  "If ΣF = 0, then a = 0: the particle is at rest or moves in a straight line at constant speed. Statics is the special case a = 0.",
]));

// ---------- Section 2 ----------
body.push(DIVIDER());
body.push(H1("2. Equations of Motion: Free-Body and Kinetic Diagrams"));
body.push(READ("Read: §12.1D–E, Equations of Motion, Dynamic Equilibrium (Beer); Hibbeler §13.3–13.4"));
body.push(P("Every kinetics problem starts with two pictures side by side. The **free-body diagram (FBD)** isolates the particle and shows every external force on it. The **kinetic diagram** shows the vector m**a**. Newton's second law says the two diagrams are equivalent:"));
body.push(figure("fig4_1.png", 6.0, 2.44, "Figure 4–1", "Free-body diagram (all external forces) equals kinetic diagram (ma)"));
body.push(gap());
body.push(P("Choosing **rectangular components**:"));
body.push(EQN("rect", "4–3"));
body.push(P("**Friction.** A dry contact can supply a friction force up to μ_{s}N without slipping. Once the surfaces slide, the friction is μ_{k}N, opposing the relative motion:"));
body.push(EQN("fric", "4–4"));
body.push(H2("2.1 Procedure"));
body.push(...numbered([
  "Choose axes. Put one axis along the expected acceleration (for example, along an incline), so that the other has zero acceleration.",
  "Draw the FBD: weight, normal forces, friction, cable tensions, applied forces. Draw the kinetic diagram: ma along your axes.",
  "If friction is involved and the body starts at rest, **check first**: find the friction needed for equilibrium and compare it with μ_{s}N.",
  "Write ΣF = ma in each direction. Add kinematic constraints (cable lengths, Topic 02) if there are several bodies.",
  "Solve, then check signs and units. A negative answer means the vector points opposite to the direction you assumed.",
]));
body.push(P("**Example of the procedure — a block sliding down an incline** (x down the slope, y normal to it):"));
body.push(DERIV("block on an incline", [
  { text: "No acceleration normal to the slope:", eq: "d2_1" },
  { text: "Normal force — not mg:", eq: "d2_2", num: "4–3a" },
  { text: "Along the slope, kinetic friction opposes the sliding:", eq: "d2_3" },
  { text: "Acceleration — independent of the mass:", eq: "d2_4", num: "4–3b" },
  { text: "It starts to slide from rest only if gravity beats the largest static friction:", eq: "d2_5", res: true },
]));
body.push(gap());
body.push(P("**Dynamic equilibrium (d'Alembert).** Moving ma to the other side turns the problem into statics with an extra **inertia vector** −ma. It is only a re-arrangement of Eq. (4–1), not a new law:"));
body.push(EQ("dyneq"));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Equations of Motion in Rectangular Components"));
body.push(...pairs(1));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Forces That Depend on Velocity: Drag"));
body.push(READ("Read: §12.1D, Equations of Motion (Beer); review Topic 02, a = f(v)"));
body.push(P("A body moving through water or air feels a **drag** force opposing its velocity. At high speed it is roughly F_{D} = cv². Newton's second law then gives an acceleration that depends on v, which is the a = f(v) case of Topic 02: separate the variables and integrate. The speed at which drag balances the driving force is the **terminal velocity**."));
body.push(DERIV("falling with drag F_{D} = cv²", [
  { text: "Equation of motion, x down, net weight W:", eq: "d3_1" },
  { text: "The acceleration vanishes at the terminal velocity:", eq: "d3_2", res: true },
  { text: "Write W = c v_{t}² and separate the variables:", eq: "d3_3" },
  { text: "Integrate from rest (standard integral, Topic 02):", eq: "d3_4", res: true },
]));
body.push(gap());
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Velocity-Dependent Forces"));
body.push(...pairs(2));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Tangential and Normal Components"));
body.push(READ("Read: §12.1D, Equations of Motion — tangential and normal components (Beer); Hibbeler §13.5"));
body.push(P("When a particle moves on a known curved path, use the components of Topic 03 (Eq. 3–12). The normal resultant force, pointing to the centre of curvature, is what turns the particle:"));
body.push(DERIV("tangential and normal", [
  { text: "The acceleration on a curved path (Topic 03, Eq. 3–12):", eq: "d4_1" },
  { text: "Multiply by m and resolve ΣF the same way:", eq: "d4_2", num: "4–5" },
  { text: "Banked curve, no friction — vertical:", eq: "d4_3" },
  { text: "Horizontal, towards the centre of the curve:", eq: "d4_4" },
  { text: "Divide the two equations — the design speed:", eq: "d4_5", res: true },
]));
body.push(gap());
body.push(WARN("There is no \"centrifugal force\" on the FBD", "Only real forces (weight, tension, normal force, friction) go on the FBD. m v²/ρ belongs on the kinetic diagram, pointing to the centre."));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Tangential and Normal Components"));
body.push(...pairs(3));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Radial–Transverse Components and Angular Momentum"));
body.push(READ("Read: §12.2A–D, Angular Momentum, Equations in Radial and Transverse Components, Conservation of Angular Momentum, Newton's Law of Gravitation (Beer); Hibbeler §13.6, §13.7, §15.5–15.7"));
body.push(P("For motion described by r and θ, combine Eq. (3–15) with Newton's second law. The **angular momentum** about a fixed point O is the moment of the linear momentum:"));
body.push(DERIV("radial–transverse and angular momentum", [
  { text: "Eq. (3–15) times m:", eq: "d5_1", num: "4–6" },
  { text: "Angular momentum about O; only v_{θ} has a moment arm:", eq: "d5_2", num: "4–7" },
  { text: "Differentiate; ṙ × mv = v × mv = 0:", eq: "d5_3" },
  { text: "The moment of the forces changes H_{O}:", eq: "d5_4", num: "4–8" },
  { text: "Central force (all forces pass through O):", eq: "d5_5", num: "4–9" },
]));
body.push(gap());
body.push(P("**Newton's law of gravitation** gives the central force between the Earth and a satellite:"));
body.push(EQN("grav", "4–10"));
body.push(gap());
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Radial–Transverse and Angular Momentum"));
body.push(...pairs(4));

// ---------- Section 6 ----------
body.push(DIVIDER());
body.push(H1("6. Choosing Components and Common Mistakes"));
body.push(dataTable(["The problem involves …", "Use", "Equations"], [
  ["Straight-line motion, inclines, blocks and cables", "Rectangular (one axis along a)", "(4–3), (4–4)"],
  ["A curved path with known radius: pendulums, crane loads, curves, humps", "Tangential–normal", "(4–5)"],
  ["Rotating arms, rods and strings through a hole", "Radial–transverse", "(4–6)"],
  ["All forces pass through one point (strings through a hole, orbits)", "Conservation of angular momentum", "(4–9), (4–10)"],
  ["Force depends on v, x or t (drag, springs)", "Integrate a = F/m (Topic 02) or simulate", "(4–1)"],
], [4400, 3266, 2800]));
body.push(gap());
body.push(H2("6.1 Common Mistakes in Topic 04"));
body.push(...bullets([
  "Using F = μ_{s}N automatically. Static friction is only as large as needed, up to μ_{s}N; check for sliding first.",
  "Taking N = mg on an incline or when a force pulls at an angle. Write ΣF_{y} = 0 every time.",
  "Putting \"ma\" or a \"centrifugal force\" on the FBD. ma goes on the kinetic diagram only.",
  "Forgetting the cable constraint between connected bodies (a_{A} = 2a_{B} for a movable pulley).",
  "Using mass instead of weight in force sums: forces are in N, so use mg, not m.",
  "Conserving angular momentum when the force does not pass through the point O.",
]));

// ---------- Section 7: more practice ----------
body.push(DIVIDER());
body.push(...morePractice("7. More Practice"));

// ---------- Section 8 ----------
body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 4–1**", "EQ::n2", "Inertial frame; forces in N"],
  ["**Eq. 4–3**", "EQ::rect", "One axis along a"],
  ["**Eq. 4–4**", "EQ::fric", "Check for sliding first"],
  ["**Eq. 4–5**", "EQ::ntk", "ΣF_{n} points to the centre"],
  ["**Eq. 4–6**", "EQ::polk", "Rotating arms; Coriolis in F_{θ}"],
  ["**Eq. 4–9**", "EQ::central", "Central force: H_{O} conserved"],
  ["**Eq. 4–10**", "EQ::grav", "Satellites"],
], [1300, 6166, 3000]));
body.push(gap());
body.push(KEY([
  "ΣF = ma: always draw the free-body diagram and the kinetic diagram before writing equations.",
  "Static friction is whatever is needed, up to μ_{s}N. Check for sliding; then sliding friction is μ_{k}N against the relative motion.",
  "Connected bodies need one equation per body plus the cable constraint from Topic 02.",
  "Drag makes a a function of v. Integrate (Topic 02) or simulate; the terminal velocity is where ΣF = 0.",
  "On a curve, ΣF_{n} = mv²/ρ towards the centre. There is no centrifugal force on the FBD.",
  "If all forces pass through O, r²θ̇ = constant: the particle speeds up as r decreases.",
]));
body.push(gap());
body.push(COLABBOX("Topic04_NewtonsSecondLaw.ipynb", [
  "Section 1 — Incline explorer: angle, μ_{s}, μ_{k} and push P; stick or slip, friction and acceleration (Illustrative Problems 4.1, 4.3).",
  "Section 2 — Connected bodies with a movable pulley, solved with SymPy (Illustrative Problem 4.2).",
  "Section 3 — ROV with drag: exact solution against simulate_force(); change c and the net weight (Illustrative Problem 4.4).",
  "Section 4 — Crane load swinging: cable tension through the swing; banked-curve speed window (Illustrative Problems 4.5, 4.6).",
  "Section 5 — Collar on a rotating rod and puck on a string: angular momentum (Illustrative Problems 4.7, 4.8).",
  "Section 6 — Practice cells (Your Turn checks). Section 7 — Build it together: incline_block(), banked_curve(), simulate_force().",
]));
body.push(gap());
body.push(NEXT("Session 5 (Mon 18 Jan) — Topic 05: Kinetics of Particles: Energy and Momentum Methods (work and energy), Chapter 13. **Assignment 2 due at 13:30; Assignment 3 issued.**"));

body.push(...appendix());

makeDoc(body, M, "raw.docx");
