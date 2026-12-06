const L = require("/home/claude/course/notes_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQL, EQN, STEP, PSET, figure, dataTable, gap, TP, tutBox, titleBlock,
  KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, PART, inlineFig, example, practice, makeDoc, Paragraph, PageBreak } = L;

const M = {
  num: "05", title: "Kinetics of Particles: Work and Energy", week: 3, session: 5,
  date: "Monday, 18 January 2027",
  sections: "§13.1 (Work and Energy: work of a force, kinetic energy, principle of work and energy, applications, power and efficiency) and §13.2 (Conservation of Energy: potential energy, conservative forces, conservation of energy, motion under a conservative central force)",
  hibbeler: "§14.1–14.6", headerRef: "Ch. 13, §13.1–13.2",
  clo: "CLO 2 — use work and energy principles for particle motion (Quiz 2, Final Exam)",
  objectives: [
    "Calculate the work of a force, of a weight, of a spring, of friction and of gravitation.",
    "Apply the **principle of work and energy**, T_{1} + U_{1→2} = T_{2}, to particles and to systems of connected particles.",
    "Choose between Newton's second law (accelerations, forces) and work–energy (speeds, distances).",
    "Calculate **power** and **efficiency** for hoists, winches and vehicles.",
    "Identify conservative forces, write gravitational and elastic potential energy, and apply **conservation of energy**.",
    "Combine energy with angular momentum for satellites, and find the escape velocity.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** In Topic 04, ΣF = ma gave accelerations, and to find a speed we had to integrate. The **work–energy method** integrates Newton's second law once, in general, so that speeds and distances come straight out of scalar sums: no accelerations, and no vector components."));
body.push(NOTICE("📋 Assignments", [
  "**Assignment 2** is due **today at 13:30** (start of this session).",
  "**Assignment 3** (Topics 05–06) is issued today and is due on **Monday 25 January 2027, 13:30** — the start of the Midterm session. Problems 5–6 use Wednesday's material on impulse and impact.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Work of a Force"));
body.push(READ("Read: §13.1A, Work of a Force (Beer); Hibbeler §14.1"));
body.push(P("A force does **work** when its point of application moves in the direction of the force. Only the component along the path counts:"));
body.push(EQN("dU", "5–1"));
body.push(EQN("U", "5–2"));
body.push(P("Work is a **scalar**, measured in joules (1 J = 1 N·m). It is positive when the force helps the motion and negative when it opposes it. On a force–displacement graph, the work is the area under the curve (Figure 5–1)."));
body.push(figure("fig5_1.png", 6.0, 2.36, "Figure 5–1", "Work is the area under the force–displacement curve; for a spring the area is a trapezoid"));
body.push(gap());
body.push(H2("1.1 Work of Common Forces"));
body.push(P("**Weight** — depends only on the change in height, not on the path:"));
body.push(EQN("Uw", "5–3"));
body.push(P("**Spring** (force kx towards the free length) — negative while the spring is being stretched or compressed further:"));
body.push(EQN("Us", "5–4"));
body.push(P("**Gravitation** (satellites, Topic 04 Eq. 4–10):"));
body.push(EQN("Ug", "5–5"));
body.push(...bullets([
  "**Kinetic friction** opposes the sliding: U = −μ_{k}N s. It depends on the path length s and always removes energy.",
  "**Forces that do no work:** the normal force on a body sliding on a fixed surface, the reaction at a fixed pin, the weight when motion is horizontal, and the tension inside an inextensible cable joining two bodies (the work at its two ends cancels).",
]));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Kinetic Energy and the Principle of Work and Energy"));
body.push(READ("Read: §13.1B–C, Kinetic Energy of a Particle, Principle of Work and Energy, Applications (Beer); Hibbeler §14.2–14.3"));
body.push(P("Writing ΣF_{t} = m dv/dt as m v dv/ds and integrating from position 1 to position 2 gives the **principle of work and energy**:"));
body.push(EQN("T", "5–6"));
body.push(EQN("WE", "5–7"));
body.push(P("The kinetic energy at 2 equals the kinetic energy at 1 plus the work of **all** the forces acting on the particle between 1 and 2. For several connected bodies, add their kinetic energies and the work of all the external forces: the internal cable forces do no net work."));
body.push(H2("2.1 Procedure"));
body.push(...numbered([
  "Choose positions 1 and 2 and sketch the particle at both.",
  "Draw an FBD at a general position. Mark which forces do work and which do not.",
  "Write the work of each force (Eqs. 5–2 to 5–5, friction −μ_{k}Ns) with its sign.",
  "Write T_{1} and T_{2}, then apply Eq. (5–7) and solve for the unknown speed or distance.",
  "If you need a force that does no work (a normal force, a tension), go back to ΣF = ma at that position.",
]));
body.push(PSET("Problem Set 1 · Principle of Work and Energy"));
body.push(example("1.1", "Parcel on a Warehouse Chute", [
  P("A 50 kg parcel enters a 6 m chute inclined at 30° at 1 m/s (point A). The coefficient of kinetic friction is 0.20 on the chute and 0.25 on the horizontal floor. Find (a) the speed of the parcel at the bottom of the chute, B, and (b) how far it slides along the floor before stopping at C."),
  ...inlineFig("fig5_2.png", 5.6, 2.26, "Figure 5–2", "Parcel on the chute AB and the floor BC"),
  SOLN(),
  STEP("Step 1 — Work of the weight and of friction from A to B (N = mg cos 30°):"), EQL("e11a"),
  STEP("Step 2 — (a) Principle of work and energy, A to B:"), EQL("e11b"),
  STEP("Step 3 — (b) B to C on the floor (N = mg, T_{C} = 0):"), EQL("e11c"),
  P("Reflect: with Newton's second law we would need the acceleration on each part and two kinematic equations. Work–energy gives the speed in one line ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("1.2", "Gantry Trolley Hitting a Buffer", [
  P("A 2000 kg rail-mounted trolley hits a spring buffer (k = 50 kN/m) at 1.5 m/s. (a) Find the maximum compression, the peak buffer force and the peak deceleration, neglecting friction. (b) Repeat (a) for the compression with a constant rolling resistance of 500 N."),
  ...inlineFig("fig5_3.png", 4.8, 1.71, "Figure 5–3", "Trolley approaching the end-stop buffer"),
  SOLN(),
  STEP("Step 1 — (a) The trolley stops at maximum compression; all its kinetic energy goes into the spring:"), EQL("e12a"),
  STEP("Step 2 — (a) Peak force and deceleration:"), EQL("e12b"),
  STEP("Step 3 — (b) With rolling resistance, part of the energy goes into friction:"), EQL("e12c"),
  P("Reflect: a 2 t trolley at walking pace produces a 15 kN buffer force. This is why end-stop buffers are sized from kinetic energy ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("1.3", "Braking Distance", [
  P("A car locks its wheels at 20 m/s on a road with μ_{k} = 0.70."),
  P("Find the stopping distance (a) on level road and (b) going down a 5° slope."),
], 5));
body.push(practice("1.4", "Block Hitting a Spring", [
  P("A 5 kg block slides at 3 m/s into a spring of stiffness 2000 N/m."),
  P("Find the maximum compression (a) on a smooth floor, (b) when μ_{k} = 0.20."),
], 5));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Systems of Connected Particles"));
body.push(READ("Read: §13.1C, Applications of the Principle of Work and Energy (Beer); Hibbeler §14.3"));
body.push(P("For bodies joined by an inextensible cable, apply Eq. (5–7) to the whole system. The cable tension does equal and opposite work on the two bodies and drops out, so one equation is enough to find the common speed."));
body.push(PSET("Problem Set 2 · Systems"));
body.push(example("2.1", "Block on a Ramp Pulled by a Hanging Block", [
  P("Block A (20 kg) rests on a 30° ramp with μ_{k} = 0.20. A cable over a light pulley at the top connects it to block B (30 kg), which hangs freely. The system is released from rest. Find the speed of the blocks when B has fallen 2 m."),
  ...inlineFig("fig5_4.png", 4.4, 2.28, "Figure 5–4", "A moves up the ramp as B falls"),
  SOLN(),
  STEP("Step 1 — Work of the external forces on the system (B falls 2 m; A rises 2 sin 30° = 1 m):"), EQL("e21a"),
  STEP("Step 2 — Work and energy for both blocks together:"), EQL("e21b"),
  P("Reflect: v² = 2a(2) gives a = 3.24 m/s², the same as ΣF = ma would give (Topic 04). The two methods are the same law used in two ways ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("2.2", "Atwood Machine by Energy", [
  P("Masses of 30 kg and 20 kg hang over a light frictionless pulley and are released from rest. Find their speed when they have moved 1.5 m (compare Practice 1.4 of Topic 04)."),
], 4));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Power and Efficiency"));
body.push(READ("Read: §13.1D, Power and Efficiency (Beer); Hibbeler §14.4"));
body.push(P("**Power** is the rate of doing work. A machine is rated by its power, not its work, because what matters is how fast the work is done:"));
body.push(EQN("P", "5–8"));
body.push(P("Units: 1 W = 1 J/s; 1 kW = 1000 W (1 hp = 746 W). The **mechanical efficiency** η is always less than 1 because of friction, heat and other losses."));
body.push(PSET("Problem Set 3 · Power"));
body.push(example("3.1", "Container Crane Hoist", [
  P("A ship-to-shore crane hoists a 30 t container at a steady 1.2 m/s. The hoist drive has an efficiency of 0.85. (a) Find the power delivered to the container and the electrical power drawn. (b) During start-up the container accelerates upwards at 0.3 m/s². Find the power at 0.6 m/s and at the end of the acceleration (1.2 m/s)."),
  SOLN(),
  STEP("Step 1 — (a) Constant speed: tension = weight:"), EQL("e31a"),
  STEP("Step 2 — (b) Accelerating: ΣF = ma gives the tension; P = Tv:"), EQL("e31b"),
  ...inlineFig("fig5_5.png", 5.6, 2.33, "Figure 5–5", "Hoist power through a lift: the peak comes at the end of the acceleration"),
  P("Reflect: the motor must be sized for the peak (364 kW at the hook, 428 kW electrical), not for the steady hoist ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("3.2", "Car Climbing a Hill", [
  P("A 1500 kg car climbs a 6% grade (6 m rise per 100 m horizontal) at a steady 90 km/h against rolling and air resistance of 600 N. Find the power delivered to the wheels."),
], 4));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Potential Energy and Conservation of Energy"));
body.push(READ("Read: §13.2A–D, Potential Energy, Conservative Forces, Conservation of Energy, Motion Under a Conservative Central Force (Beer); Hibbeler §14.5–14.6"));
body.push(P("The work of a weight, a spring or gravitation depends only on the start and end positions, not on the path. Such forces are **conservative**, and their work can be written as a decrease in **potential energy**, U_{1→2} = V_{1} − V_{2}:"));
body.push(EQN("V", "5–9"));
body.push(P("If only conservative forces do work, the total mechanical energy is **conserved**. If friction or applied forces also do work, add their work:"));
body.push(EQN("CE", "5–10"));
body.push(EQN("CEnc", "5–11"));
body.push(WARN("Choose the datum once and keep it", "V_{g} = Wy is measured from a datum that you choose. Any datum works, as long as positions 1 and 2 use the same one. V_{e} = ½kx² always uses x measured from the spring's free length, never from the datum."));
body.push(PSET("Problem Set 4 · Conservation of Energy"));
body.push(example("4.1", "Collar on a Vertical Rod with a Spring", [
  P("A 2 kg collar slides on a smooth vertical rod. It is attached to a spring (k = 300 N/m, free length 0.4 m) anchored 0.4 m from the rod. The collar is released from rest at A, level with the anchor, and slides down 0.3 m to B. Find its speed at B."),
  ...inlineFig("fig5_6.png", 6.0, 2.64, "Figure 5–6", "The collar between A and B, and the energy accounts at A and B"),
  SOLN(),
  STEP("Step 1 — Energy at A (datum through B):"), EQL("e41a"),
  STEP("Step 2 — Energy at B:"), EQL("e41b"),
  STEP("Step 3 — Conservation of energy (smooth rod: the normal force does no work):"), EQL("e41c"),
]));
body.push(gap());
body.push(example("4.2", "Swinging Container Revisited", [
  P("In Topic 04, Example 3.1, the 20 t container on a 12 m cable was moving at 1.2 m/s with the cable at 20° to the vertical, and we were **given** its speed at the bottom. (a) Find that speed from energy. (b) Find the largest angle of the swing."),
  SOLN(),
  STEP("Step 1 — (a) Tension is always perpendicular to the path, so it does no work; only gravity works:"), EQL("e42a"),
  STEP("Step 2 — (b) At the end of the swing the speed is zero:"), EQL("e42b"),
  P("Reflect: energy gives the speed, and ΣF_{n} = mv²/L then gives the tension (222 kN). Energy and Newton's law work together ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("4.3", "Satellite Speeds and Escape Velocity", [
  P("(a) Use energy to check the apogee speed of the satellite in Topic 04, Example 4.2(b): perigee 6970 km at 8.00 km/s, apogee 8855 km (GM = 398 600 km³/s²). (b) Find the escape velocity from the Earth's surface."),
  SOLN(),
  STEP("Step 1 — (a) Conservation of energy with V_{g} = −GMm/r:"), EQL("e43a"),
  STEP("Step 2 — (b) Escape: the satellite just reaches r → ∞ with zero speed:"), EQL("e43b"),
  P("Reflect: energy and angular momentum give the same 6.30 km/s. Two independent principles agree ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("4.4", "Ball in a Vertical Loop", [
  P("A 0.2 kg ball is released from rest on a smooth track and enters a vertical loop of radius 0.4 m."),
  P("Find: (a) the smallest release height (above the bottom of the loop) for the ball to stay on the track at the top; (b) the normal force at the bottom of the loop for that height."),
], 6));
body.push(practice("4.5", "Escape from Orbit", [
  P("Find the escape velocity of a spacecraft at 500 km altitude (R = 6370 km, GM = gR²)."),
], 3));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Choosing a Method and Common Mistakes"));
body.push(dataTable(["You need …", "Use", "Why"], [
  ["an acceleration or a force at an instant", "ΣF = ma (Topic 04)", "work–energy has no accelerations"],
  ["a speed after a distance, or a distance to stop", "Work–energy (5–7)", "scalars; no integration of a(t)"],
  ["only conservative forces work (weight, springs, gravity)", "Conservation of energy (5–10)", "just compare T + V at two positions"],
  ["friction or applied forces as well", "Eq. (5–11)", "conservative forces as V; the rest as U"],
  ["the rate of doing work", "Power (5–8)", "P = Fv"],
  ["a time", "Kinematics or impulse–momentum (Topic 06)", "energy has no time in it"],
], [3700, 3300, 3466]));
body.push(gap());
body.push(H2("6.1 Common Mistakes in Topic 05"));
body.push(...bullets([
  "Counting the weight twice: as work U = −WΔy **and** as potential energy V_{g}. Use one or the other.",
  "Measuring spring deflection from the wrong point. x is always the change from the free length.",
  "Using ½k(x_{2} − x_{1})² instead of ½k(x_{2}² − x_{1}²).",
  "Forgetting that friction work is −μ_{k}N × path length, with N found from ΣF = ma normal to the surface.",
  "Using energy to find a time, or a force that does no work. Go back to Newton's law for those.",
  "Mixing kW and W, or km/h and m/s, in power calculations.",
]));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(H1("7. Tutorial Problems — Solve in Class"));
body.push(P("Work in pairs. Sketch positions 1 and 2 and list the forces that do work before you write anything else. Final answers are on the last page."));
body.push(tutBox("Block A · Work and the principle of work and energy  (after Section 3)", [
  TP("T5.1", "Basic", "Hoisting a container", "Find the work done by a crane lifting a 2 t container 25 m at constant speed. What is the work of gravity?"),
  TP("T5.2", "Basic", "Stretching a spring", "How much work is needed to stretch a spring (k = 800 N/m) from a deflection of 0.05 m to 0.20 m?"),
  TP("T5.3", "Basic", "Stone thrown down", "A stone is thrown vertically downwards at 5 m/s from a 20 m quay wall. Find its speed as it reaches the water."),
  TP("T5.4", "Intermediate", "Pushed block", "A 10 kg block starts from rest and is pushed 5 m across a floor (μ_{k} = 0.30) by a constant 100 N horizontal force. Find the total work and the final speed."),
  TP("T5.5", "Intermediate", "Launched up a ramp", "A crate is launched at 8 m/s up a 20° ramp (μ_{k} = 0.25). How far up the ramp does it travel?"),
  TP("T5.6", "Intermediate", "Variable force", "A force F = 50x − 10x² (N, x in m) pushes a 4 kg body from rest at x = 0 to x = 3 m on a smooth surface. Find the work and the final speed."),
]));
body.push(gap());
body.push(tutBox("Block B · Power, potential energy and conservation  (after Section 5)", [
  TP("T5.7", "Intermediate", "Lift with counterweight", "A 1200 kg lift cage with a 900 kg counterweight rises at a constant 2 m/s. Find the motor output power, and the input if the drive is 80% efficient."),
  TP("T5.8", "Basic", "Pendulum", "A 0.5 kg bob on a 1.5 m string is released from rest at 60° to the vertical. Find its speed and the string tension at the bottom."),
  TP("T5.9", "Intermediate", "Collar on a horizontal rod", "A 3 kg collar slides on a smooth horizontal rod. A spring (k = 200 N/m, free length 0.5 m) connects it to a point 0.5 m from the rod. The collar is released from rest 0.5 m along the rod from the point nearest the anchor. Find its speed as it passes that nearest point."),
  TP("T5.10", "Challenge", "Satellite by energy", "A satellite has perigee and apogee radii of 7000 km and 12 000 km and a perigee speed of 8.48 km/s (GM = 398 600 km³/s²). Find the apogee speed by energy and compare with T4.10. What is the escape speed at perigee?"),
]));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 5–2**", "EQ::U", "Area under F–s"],
  ["**Eq. 5–3**", "EQ::Uw", "Path-independent"],
  ["**Eq. 5–4**", "EQ::Us", "x from free length"],
  ["**Eq. 5–7**", "EQ::WE", "All forces that do work"],
  ["**Eq. 5–8**", "EQ::P", "W = J/s"],
  ["**Eq. 5–9**", "EQ::V", "Same datum at 1 and 2"],
  ["**Eq. 5–11**", "EQ::CEnc", "General energy equation"],
], [1300, 6166, 3000]));
body.push(gap());
body.push(KEY([
  "Work is a scalar: U = ∫F cos α ds. Normal forces, fixed-pin reactions and inextensible cable forces inside a system do no work.",
  "T_{1} + U_{1→2} = T_{2} gives speeds and distances directly, without accelerations.",
  "For connected bodies, use one energy equation for the whole system.",
  "Power P = Fv; size motors for the peak power and divide by the efficiency.",
  "Weights, springs and gravitation are conservative: T_{1} + V_{1} = T_{2} + V_{2}. Friction is not: add its work separately.",
  "Energy has no time and no direction. For times use kinematics or impulse–momentum (Topic 06); for forces that do no work use ΣF = ma.",
]));
body.push(gap());
body.push(COLABBOX("Topic05_WorkEnergy.ipynb", [
  "Section 1 — Work as area: integrate any F(x) with SymPy and shade the area.",
  "Section 2 — Parcel on the chute: energy bars from A to C; change the friction (Example 1.1).",
  "Section 3 — Buffer design: compression and peak force against impact speed and stiffness (Example 1.2).",
  "Section 4 — Connected blocks by energy, checked against ΣF = ma (Example 2.1).",
  "Section 5 — Hoist power over a full lift cycle (Example 3.1).",
  "Section 6 — Conservation: collar and spring energy curves; vertical loop (Examples 4.1, Practice 4.4).",
  "Section 7 — Practice. Section 8 — Build it together: work_of_force(), speed_after(), spring_stop().",
]));
body.push(gap());
body.push(NEXT("Session 6 (Wed 20 Jan) — Topic 06: Impulse, Momentum and Impact, Chapter 13 §13.3–13.4. **Midterm review in the last 30 minutes.** Midterm Exam (Chapters 11–13) on Mon 25 Jan."));

// ---------- answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice and Tutorial Problems (for self-check)"));
body.push(P("Final answers only. Full solutions with positions 1 and 2 are expected in your work."));
body.push(dataTable(["Problem", "Answer"], [
  ["1.3", "(a) 29.1 m; (b) 33.4 m"],
  ["1.4", "(a) 0.150 m; (b) 0.145 m"],
  ["2.2", "v = 2.43 m/s"],
  ["3.2", "P = 37.0 kW"],
  ["4.4", "(a) h = 2.5R = 1.00 m; (b) N = 6mg = 11.8 N"],
  ["4.5", "v_{esc} = 10.8 km/s"],
  ["T5.1", "U_{crane} = 491 kJ; U_{gravity} = −491 kJ"],
  ["T5.2", "15.0 J"],
  ["T5.3", "20.4 m/s"],
  ["T5.4", "U = 353 J; v = 8.40 m/s"],
  ["T5.5", "5.65 m"],
  ["T5.6", "U = 135 J; v = 8.22 m/s"],
  ["T5.7", "5.89 kW output; 7.36 kW input"],
  ["T5.8", "v = 3.84 m/s; T = 9.81 N (= 2mg)"],
  ["T5.9", "spring stretch 0.207 m; v = 1.69 m/s"],
  ["T5.10", "v_{A} = 4.95 km/s (same as T4.10); v_{esc} = 10.7 km/s"],
], [1800, 8666]));

makeDoc(body, M, "raw.docx");
