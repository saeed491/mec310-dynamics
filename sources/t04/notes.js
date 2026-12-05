const L = require("/home/claude/course/notes_lib.js");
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

// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. Newton's Second Law and Linear Momentum"));
body.push(READ("Read: §12.1A–C, Newton's Second Law, Linear Momentum, Systems of Units (Beer); Hibbeler §13.1–13.2"));
body.push(P("If the resultant force on a particle is not zero, the particle accelerates in the direction of that resultant, and the acceleration is proportional to it. The constant of proportionality is the **mass** m:"));
body.push(EQN("n2", "4–1"));
body.push(P("Written with the **linear momentum** L = mv, the law says the resultant force equals the rate of change of momentum. For constant mass the two forms are identical; the momentum form is the starting point of Topic 06."));
body.push(EQN("mom", "4–2"));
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
body.push(P("**Dynamic equilibrium (d'Alembert).** Moving ma to the other side turns the problem into statics with an extra **inertia vector** −ma. It is only a re-arrangement of Eq. (4–1), not a new law:"));
body.push(EQ("dyneq"));
body.push(PSET("Problem Set 1 · Equations of Motion in Rectangular Components"));
body.push(example("1.1", "Crate on a Ro-Ro Stern Ramp", [
  P("A 120 kg crate sits on a ship's stern ramp inclined at 20°. The coefficients of friction are μ_{s} = 0.30 and μ_{k} = 0.25. (a) The crate is released from rest: does it slide, and if so with what acceleration? (b) Find the push P, parallel to the ramp, that moves the crate **up** the ramp with an acceleration of 0.5 m/s². (c) Find the smallest P that stops the crate sliding down."),
  ...inlineFig("fig4_2.png", 5.4, 2.43, "Figure 4–2", "Crate on a ramp inclined at 20°; P acts parallel to the ramp"),
  SOLN(),
  STEP("Step 1 — Normal force (no acceleration normal to the ramp):"), EQL("e11a"),
  STEP("Step 2 — Check for sliding (static friction):"), EQL("e11b"),
  STEP("Step 3 — (a) Sliding down; kinetic friction acts up the ramp:"), EQL("e11c"),
  STEP("Step 4 — (b) Moving up; kinetic friction now acts down the ramp:"), EQL("e11d"),
  STEP("Step 5 — (c) On the point of sliding down; full static friction acts up the ramp:"), EQL("e11e"),
  P("Reflect: friction always opposes the motion (or the tendency to move), so its direction changes between parts (a)–(c). Pushing up needs ten times the force that holds the crate ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("1.2", "Deck Block Pulled by a Hanging Load", [
  P("Block A (50 kg) lies on a deck with μ_{k} = 0.20. Its cable passes over a fixed pulley and under a movable pulley that carries block B (40 kg); the cable's end is fixed overhead. The pulleys are light and frictionless. The system is released and A slides. Find the accelerations of A and B and the cable tension."),
  ...inlineFig("fig4_3.png", 4.6, 2.71, "Figure 4–3", "One cable: A on the deck, B on a movable pulley (Topic 02 constraint)"),
  SOLN(),
  STEP("Step 1 — Cable constraint (Topic 02):"), EQL("e12a"),
  STEP("Step 2 — Block A, horizontal (N_{A} = m_{A}g):"), EQL("e12b"),
  STEP("Step 3 — Block B, vertical; two cable segments hold the pulley:"), EQL("e12c"),
  STEP("Step 4 — Solve together:"), EQL("e12d"),
  P("Reflect: T = 180 N is less than half of B's weight (196 N), as it must be for B to accelerate downwards ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("1.3", "Drum Pulled up a Ramp", [
  P("A 40 kg drum rests on a 30° ramp (μ_{s} = 0.40, μ_{k} = 0.30). A rope parallel to the ramp pulls it with P = 350 N."),
  P("Find: (a) whether the drum moves; (b) its acceleration; (c) its speed after it has moved 2 m."),
], 6));
body.push(practice("1.4", "Atwood Machine", [
  P("Masses of 30 kg and 20 kg hang from the two ends of a light cable over a frictionless pulley. Find their acceleration and the cable tension."),
], 4));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Forces That Depend on Velocity: Drag"));
body.push(READ("Read: §12.1D, Equations of Motion (Beer); review Topic 02, a = f(v)"));
body.push(P("A body moving through water or air feels a **drag** force opposing its velocity. At high speed it is roughly F_{D} = cv². Newton's second law then gives an acceleration that depends on v, which is the a = f(v) case of Topic 02: separate the variables and integrate. The speed at which drag balances the driving force is the **terminal velocity**."));
body.push(PSET("Problem Set 2 · Velocity-Dependent Forces"));
body.push(example("2.1", "ROV Descending to a Subsea Pipeline", [
  P("A 200 kg remotely operated vehicle (ROV) is released from rest under water. Its weight minus buoyancy is 500 N, and the water drag is F_{D} = 20v² (N, with v in m/s). Find (a) its terminal velocity, (b) its speed as a function of time and the time to reach 95% of terminal velocity, and (c) the depth it has descended by then."),
  SOLN(),
  STEP("Step 1 — Equation of motion (x downwards):"), EQL("e21a"),
  STEP("Step 2 — (a) Terminal velocity, where the acceleration is zero:"), EQL("e21b"),
  STEP("Step 3 — (b) Separate and integrate (a = f(v), Topic 02):"), EQL("e21c"),
  STEP("Step 4 — (c) Depth, using a = v dv/dx:"), EQL("e21d"),
  ...inlineFig("fig4_4.png", 6.2, 2.44, "Figure 4–4", "The ROV approaches 5 m/s; after that the depth grows almost linearly"),
  P("Reflect: the Colab notebook gets the same curves numerically with simulate_force(), which also works when no exact solution exists ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("2.2", "Falling Ball with Drag", [
  P("A 0.5 kg ball falls from rest in air with drag F_{D} = 0.05v² (N)."),
  P("Find: (a) its terminal velocity; (b) the time to reach 90% of it; (c) the distance fallen by then."),
], 6));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Tangential and Normal Components"));
body.push(READ("Read: §12.1D, Equations of Motion — tangential and normal components (Beer); Hibbeler §13.5"));
body.push(P("When a particle moves on a known curved path, use the components of Topic 03 (Eq. 3–12). The normal resultant force, pointing to the centre of curvature, is what turns the particle:"));
body.push(EQN("ntk", "4–5"));
body.push(WARN("There is no \"centrifugal force\" on the FBD", "Only real forces (weight, tension, normal force, friction) go on the FBD. m v²/ρ belongs on the kinetic diagram, pointing to the centre."));
body.push(PSET("Problem Set 3 · Tangential and Normal Components"));
body.push(example("3.1", "Container Swinging on a Crane Cable", [
  P("A 20 t container hangs from a crane on a 12 m cable and swings in a vertical plane. (a) When the cable is at 20° to the vertical, the container's speed is 1.2 m/s. Find the cable tension and the tangential acceleration. (b) It passes the lowest point at 3.95 m/s. Find the cable tension there and compare it with the container's weight."),
  ...inlineFig("fig4_5.png", 3.8, 2.77, "Figure 4–5", "FBD of the swinging container with e_t and e_n"),
  SOLN(),
  STEP("Step 1 — (a) Normal direction, along the cable towards the hook:"), EQL("e31a"),
  STEP("Step 2 — (a) Tangential direction:"), EQL("e31b"),
  STEP("Step 3 — (b) Lowest point:"), EQL("e31c"),
  P("Reflect: a swinging load raises the cable tension 13% above its static weight. This is why crane ratings include dynamic factors and why slew and trolley motions are kept smooth ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("3.2", "Banked Port Access Road", [
  P("A port access road curves with radius 80 m and is banked at 15°. (a) Find the speed at which a vehicle needs no friction. (b) With μ_{s} = 0.25 between the tyres and the road, find the highest and lowest speeds at which a vehicle can take the curve without sliding."),
  ...inlineFig("fig4_6.png", 4.6, 2.47, "Figure 4–6", "Above the design speed, friction acts down the slope"),
  SOLN(),
  STEP("Step 1 — (a) Design speed (W, N only; vertical and normal-to-centre equations):"), EQL("e32a"),
  STEP("Step 2 — (b) Highest speed; friction acts down the slope:"), EQL("e32b"), EQL("e32c"),
  STEP("Step 3 — (b) Lowest speed; friction acts up the slope:"), EQL("e32d"),
  P("Reflect: between 13 and 75 km/h friction is enough. At exactly 52 km/h the tyres feel no sideways friction at all ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("3.3", "Car over a Hump", [
  P("A 1200 kg car drives over a hump whose top is a circular arc of radius 40 m."),
  P("Find: (a) the normal force on the car at the top when its speed is 15 m/s; (b) the speed at which the wheels would just leave the road."),
], 5));
body.push(practice("3.4", "Hanging Strap in a Bus", [
  P("A bus rounds a flat curve of radius 60 m at 15 m/s. At what angle to the vertical does a hanging strap settle?"),
], 4));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Radial–Transverse Components and Angular Momentum"));
body.push(READ("Read: §12.2A–D, Angular Momentum, Equations in Radial and Transverse Components, Conservation of Angular Momentum, Newton's Law of Gravitation (Beer); Hibbeler §13.6, §13.7, §15.5–15.7"));
body.push(P("For motion described by r and θ, combine Eq. (3–15) with Newton's second law:"));
body.push(EQN("polk", "4–6"));
body.push(P("The **angular momentum** of a particle about a fixed point O is the moment of its linear momentum. Its rate of change equals the moment of the forces about O:"));
body.push(EQN("H", "4–7"));
body.push(EQN("Hdot", "4–8"));
body.push(P("If every force on the particle passes through O (a **central force**: a string through a hole, gravity on a satellite), the moment about O is zero and the angular momentum is **conserved**:"));
body.push(EQN("central", "4–9"));
body.push(P("**Newton's law of gravitation** gives the central force between the Earth and a satellite:"));
body.push(EQN("grav", "4–10"));
body.push(figure("fig4_7.png", 6.2, 2.82, "Figure 4–7", "(a) Collar on a rotating smooth rod. (b) Puck whirled on a string pulled through a hole"));
body.push(gap());
body.push(PSET("Problem Set 4 · Radial–Transverse and Angular Momentum"));
body.push(example("4.1", "Collar on a Rotating Rod", [
  P("A 0.5 kg collar slides without friction on a rod that rotates in a horizontal plane at a constant 4 rad/s. It is released at r = 0.2 m with no radial velocity. When r = 0.6 m, find (a) its radial velocity, (b) the transverse force the rod exerts on it, and (c) the time taken."),
  SOLN(),
  STEP("Step 1 — Radial equation (Eq. 4–6); a smooth rod exerts no radial force:"), EQL("e41a"),
  STEP("Step 2 — (a) Integrate with r̈ = ṙ dṙ/dr:"), EQL("e41b"),
  STEP("Step 3 — (b) Transverse equation (θ̈ = 0):"), EQL("e41c"),
  STEP("Step 4 — (c) Solve r̈ = 16r with r(0) = 0.2 m, ṙ(0) = 0:"), EQL("e41d"),
  P("Reflect: the rod pushes the collar sideways only because of the Coriolis term 2ṙθ̇. Without it the collar could not keep up with the rotating rod ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("4.2", "Conservation of Angular Momentum", [
  P("(a) A 0.3 kg puck on a smooth table moves in a circle of radius 0.8 m at 2 m/s, held by a string through a hole at the centre. The string is pulled slowly until the radius is 0.4 m. Find the new speed and the string tension before and after."),
  P("(b) A satellite passes perigee at an altitude of 600 km with a speed of 8.00 km/s. Its apogee is at 8855 km from the Earth's centre. Find its speed at apogee."),
  SOLN(),
  STEP("Step 1 — (a) The string force passes through the hole, so r v_{θ} is constant (Eq. 4–9):"), EQL("e42a"),
  STEP("Step 2 — (b) Gravity is central; at perigee and apogee the velocity is perpendicular to r:"), EQL("e42b"),
  P("Reflect: halving the radius doubles the speed and multiplies the tension by eight (T ∝ v²/r). A satellite is fastest at perigee and slowest at apogee ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("4.3", "Satellite in a Circular Orbit", [
  P("A satellite moves in a circular orbit 500 km above the Earth (R = 6370 km, GM = gR²)."),
  P("Find: (a) its orbital speed; (b) its period in minutes."),
], 5));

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

// ---------- Section 7: tutorial ----------
body.push(DIVIDER());
body.push(H1("7. Tutorial Problems — Solve in Class"));
body.push(P("Work in pairs and draw an FBD and a kinetic diagram for every problem. Each block takes about 20 minutes. Final answers are on the last page."));
body.push(tutBox("Block A · Rectangular components, friction, connected bodies, drag  (after Section 3)", [
  TP("T4.1", "Basic", "Braking car", "A 1500 kg car braking uniformly stops from 90 km/h in 50 m. Find the deceleration and the braking force."),
  TP("T4.2", "Basic", "Lift cage", "An 800 kg lift cage accelerates upwards at 1.5 m/s². Find the cable tension, and the reading of a scale under a 70 kg passenger."),
  TP("T4.3", "Intermediate", "Up and back down", "A block is launched up a 25° incline at 6 m/s (μ_{k} = 0.20, μ_{s} = 0.30). Find its deceleration going up, how far it goes, and its acceleration if it slides back."),
  TP("T4.4", "Intermediate", "Rope at an angle", "A 60 kg crate is dragged across a floor (μ_{k} = 0.30) by a rope pulling with 300 N at 30° above the horizontal. Find the normal force and the acceleration."),
  TP("T4.5", "Basic", "Blocks in contact", "A horizontal force of 100 N pushes a 10 kg block, which pushes a 15 kg block, on a smooth floor. Find the acceleration and the contact force between them."),
  TP("T4.6", "Intermediate", "Linear drag", "A 5 kg body starts from rest under a net force F = 20 − 2v (N). Find its terminal velocity, v(t), and the time to reach 8 m/s."),
]));
body.push(gap());
body.push(tutBox("Block B · Tangential–normal, radial–transverse, angular momentum  (after Section 5)", [
  TP("T4.7", "Basic", "Ball on a string", "A 0.2 kg ball whirls in a vertical circle on a 0.8 m string. Find the tension at the bottom when its speed is 4 m/s, and the smallest speed at the top for the string to stay taut."),
  TP("T4.8", "Basic", "Flat curve", "Find the highest speed at which a car can take a flat curve of radius 50 m if μ_{s} = 0.6."),
  TP("T4.9", "Intermediate", "Collar on a rod", "A 0.4 kg collar slides on a smooth rod rotating in a horizontal plane at a constant 3 rad/s. At r = 0.5 m, ṙ = 1.2 m/s. Find r̈ and the transverse force from the rod."),
  TP("T4.10", "Challenge", "Elliptical orbit", "A 500 kg satellite has perigee and apogee radii of 7000 km and 12 000 km, and a perigee speed of 8.48 km/s. Find its speed at apogee and the gravitational force on it there (GM = 3.986 × 10^{14} m³/s²)."),
]));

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
  "Section 1 — Incline explorer: angle, μ_{s}, μ_{k} and push P; stick or slip, friction and acceleration (Example 1.1).",
  "Section 2 — Connected bodies with a movable pulley, solved with SymPy (Example 1.2).",
  "Section 3 — ROV with drag: exact solution against simulate_force(); change c and the net weight (Example 2.1).",
  "Section 4 — Crane load swinging: cable tension through the swing; banked-curve speed window (Examples 3.1, 3.2).",
  "Section 5 — Collar on a rotating rod and puck on a string: angular momentum (Examples 4.1, 4.2).",
  "Section 6 — Practice cells. Section 7 — Build it together: incline_block(), banked_curve(), simulate_force().",
]));
body.push(gap());
body.push(NEXT("Session 5 (Mon 18 Jan) — Topic 05: Kinetics of Particles: Energy and Momentum Methods (work and energy), Chapter 13. **Assignment 2 due at 13:30; Assignment 3 issued.**"));

// ---------- Answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice and Tutorial Problems (for self-check)"));
body.push(P("Final answers only. Full solutions, with FBDs, are expected in your work."));
body.push(dataTable(["Problem", "Answer"], [
  ["1.3", "(a) Needed friction 153.8 N > μ_{s}N = 135.9 N, so it moves up; (b) a = 1.30 m/s² up the ramp; (c) v = 2.28 m/s"],
  ["1.4", "a = 1.96 m/s²; T = 235 N"],
  ["2.2", "(a) v_{t} = 9.90 m/s; (b) t = 1.49 s; (c) x = 8.30 m"],
  ["3.3", "(a) N = 5.02 kN; (b) v = √(gR) = 19.8 m/s"],
  ["3.4", "tan φ = v²/(gR): φ = 20.9°"],
  ["4.3", "(a) v = 7.61 km/s; (b) period = 94.5 min"],
  ["T4.1", "a = 6.25 m/s²; F = 9.38 kN"],
  ["T4.2", "T = 9.05 kN; scale reads 792 N"],
  ["T4.3", "Up: 5.92 m/s², 3.04 m; it slides back (tan 25° > 0.30) at 2.37 m/s²"],
  ["T4.4", "N = 439 N; a = 2.14 m/s²"],
  ["T4.5", "a = 4.00 m/s²; contact force 60.0 N"],
  ["T4.6", "v_{t} = 10 m/s; v = 10(1 − e^{−0.4t}); t = 4.02 s"],
  ["T4.7", "T = 5.96 N; v_{top,min} = 2.80 m/s"],
  ["T4.8", "v_{max} = 17.2 m/s (61.8 km/h)"],
  ["T4.9", "r̈ = 4.50 m/s²; F_{θ} = 2.88 N"],
  ["T4.10", "v_{A} = 4.95 km/s; F = 1.38 kN"],
], [1800, 8666]));

makeDoc(body, M, "raw.docx");
