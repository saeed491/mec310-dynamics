const L = require("/home/claude/course/notes_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQL, EQN, STEP, PSET, figure, dataTable, gap, TP, tutBox, titleBlock,
  KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, PART, inlineFig, example, practice, makeDoc, Paragraph, PageBreak } = L;

const M = {
  num: "06", title: "Kinetics of Particles: Impulse, Momentum and Impact", week: 3, session: 6,
  date: "Wednesday, 20 January 2027",
  sections: "§13.3 (Impulse and Momentum: principle of impulse and momentum, impulsive motion) and §13.4 (Impacts: direct central impact, oblique central impact, problems involving multiple principles)",
  hibbeler: "§15.1–15.4", headerRef: "Ch. 13, §13.3–13.4",
  clo: "CLO 3 — apply impulse and momentum principles to particles and impacts (Quiz 2, Final Exam)",
  objectives: [
    "Calculate the impulse of a constant or time-varying force as the area under its force–time graph.",
    "Apply the **principle of impulse and momentum** to find velocities after a given time, times to reach a speed, and average impact forces.",
    "Use **conservation of momentum** for systems with no external impulse, and calculate the energy lost.",
    "Solve **direct central impacts** with the coefficient of restitution e, including the plastic (e = 0) and elastic (e = 1) cases.",
    "Solve **oblique impacts** of smooth spheres and bounces off fixed surfaces.",
    "Combine energy, momentum and work–energy in one problem (pile driver), and choose the right principle for each stage.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Work–energy (Topic 05) integrated Newton's law over **distance**. Today we integrate it over **time**. That gives the third method of particle kinetics, and the only one that handles impacts, where huge forces act for milliseconds and the details of the force are unknown."));
body.push(NOTICE("📋 Midterm and assignments", [
  "**Midterm review** in the last 30 minutes of today's session (Section 7 below). **Midterm Exam: Monday 25 January 2027** — Chapters 11–13 (Topics 01–06).",
  "**Assignment 3** (Topics 05–06) is due at the **start of the Midterm session, 13:30**. Problems 5 and 6 use today's material.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Impulse and the Principle of Impulse and Momentum"));
body.push(READ("Read: §13.3A, Principle of Impulse and Momentum (Beer); Hibbeler §15.1"));
body.push(P("Writing ΣF = m dv/dt and integrating over time from t_{1} to t_{2} gives the **principle of impulse and momentum**. The **impulse** of a force is its time integral, a vector with units of N·s:"));
body.push(EQN("imp", "6–1"));
body.push(EQN("IM", "6–2"));
body.push(P("It is a vector equation, so in practice we write it in components:"));
body.push(EQN("IMc", "6–3"));
body.push(figure("fig6_1.png", 5.8, 2.34, "Figure 6–1", "The same impulse delivered quickly needs a much larger peak force"));
body.push(gap());
body.push(...bullets([
  "Impulse and momentum relate **forces, velocities and times**. Use it when a time is given or asked for.",
  "The impulse is the **area under the F–t curve**. The same impulse delivered over a shorter time needs a larger force: this is why fenders, buffers and crumple zones lengthen the contact time.",
  "Include **every** force in ΣImp, including the weight and the normal force if the motion lasts long enough for them to matter.",
]));
body.push(PSET("Problem Set 1 · Impulse and Momentum"));
body.push(example("1.1", "Tug Stopping a Ship", [
  P("A 40 000 t ship drifts towards a berth at 2.0 m/s. A tug pushes against it with a constant 400 kN. Neglecting water resistance, find (a) the time to stop the ship and (b) the distance it travels, and check (b) with work and energy."),
  SOLN(),
  STEP("Step 1 — (a) Impulse and momentum along the motion:"), EQL("e11a"),
  STEP("Step 2 — (b) Constant deceleration, so the average speed is 1 m/s:"), EQL("e11b"),
  P("Reflect: momentum gives the **time**; energy gives the **distance**. Both agree because they come from the same law ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("1.2", "Crate Pushed by a Growing Force", [
  P("A 20 kg crate rests on a floor (μ_{s} = 0.40, μ_{k} = 0.30). A horizontal force P = 25t (N, t in s) is applied from t = 0. Find the speed of the crate at t = 6 s."),
  ...inlineFig("fig6_2.png", 6.0, 2.27, "Figure 6–2", "The crate does not move until P exceeds μ_{s}mg"),
  SOLN(),
  STEP("Step 1 — It cannot move until P overcomes static friction:"), EQL("e12a"),
  STEP("Step 2 — Impulse and momentum from 3.14 s to 6 s (kinetic friction):"), EQL("e12b"),
  P("Reflect: integrating from t = 0 would wrongly count the impulse before the crate moves ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("1.3", "Average Force in a Collision", [
  P("A 1500 kg car hits a rigid barrier at 50 km/h and rebounds at 5 km/h. The contact lasts 0.12 s. Find the average force on the car."),
  SOLN(),
  STEP("Step 1 — Impulse and momentum (positive towards the barrier):"), EQL("e13a"),
  STEP("Step 2 — Solve:"), EQL("e13b"),
  P("Reflect: a force of 13 times the car's weight acts for 0.12 s. Impulsive forces dwarf the weight, which is why we neglect non-impulsive forces during impacts ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("1.4", "Kick and Launch", [
  P("(a) A 0.45 kg ball at rest is kicked to 25 m/s; the contact lasts 0.01 s. Find the impulse and the average force."),
  P("(b) A 1200 kg car accelerates from rest to 100 km/h in 8 s. Find the average net force."),
], 5));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Conservation of Momentum and Impulsive Motion"));
body.push(READ("Read: §13.3B, Impulsive Motion (Beer); Hibbeler §15.2–15.3"));
body.push(P("For several particles, the internal forces come in equal and opposite pairs and their impulses cancel. If the **external** impulse is zero (or negligible, as during a short impact), the total momentum is conserved:"));
body.push(EQN("cons", "6–4"));
body.push(WARN("Momentum is conserved; kinetic energy usually is not", "In an impact or a coupling, energy goes into deformation, heat and sound. Never use conservation of energy across an impact unless e = 1."));
body.push(PSET("Problem Set 2 · Conservation of Momentum"));
body.push(example("2.1", "Sailor Jumping from a Boat", [
  P("A 60 kg sailor jumps horizontally from a 200 kg boat at rest, leaving at 3.0 m/s. Neglecting water resistance during the jump, find the boat's recoil velocity."),
  SOLN(),
  STEP("Step 1 — No external horizontal impulse; momentum before = after:"), EQL("e21"),
]));
body.push(gap());
body.push(example("2.2", "Pallet Dropped onto a Moving Wagon", [
  P("A 2 t pallet is lowered quickly onto a 6 t flatbed wagon rolling at 1.5 m/s. The pallet has no horizontal velocity before it lands and does not slide after the wagon has carried it along. Find the final speed and the energy lost."),
  ...inlineFig("fig6_3.png", 4.6, 1.95, "Figure 6–3", "The pallet has no horizontal momentum before it lands"),
  SOLN(),
  STEP("Step 1 — Horizontal momentum is conserved (the vertical impulse comes from the rails):"), EQL("e22a"),
  STEP("Step 2 — Energy lost to friction between the pallet and the deck:"), EQL("e22b"),
]));
body.push(gap());
body.push(practice("2.3", "Clay Ball", [
  P("A 0.5 kg clay ball at 10 m/s hits and sticks to a 2 kg block at rest on a smooth floor. Find the common velocity and the percentage of kinetic energy lost."),
], 4));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Direct Central Impact"));
body.push(READ("Read: §13.4A, Direct Central Impact (Beer); Hibbeler §15.4"));
body.push(P("When two bodies collide with their velocities along the **line of impact** (the line through their mass centres), momentum is conserved and the **coefficient of restitution** e relates the speeds of separation and approach:"));
body.push(EQN("dmom", "6–5"));
body.push(EQN("e", "6–6"));
body.push(...bullets([
  "e = 1: **perfectly elastic**, no energy loss. e = 0: **perfectly plastic**, the bodies move together. Real impacts lie in between; e depends on the materials and on the impact speed.",
  "Choose one positive direction and keep it. A negative answer means the body moves the other way.",
  "Measure e with a **drop test**: a ball dropped from h_{1} that rebounds to h_{2} has e = √(h_{2}/h_{1}).",
]));
body.push(EQN("drop", "6–7"));
body.push(PSET("Problem Set 3 · Direct Central Impact"));
body.push(example("3.1", "Head-on Impact of Two Balls", [
  P("A 2.0 kg ball A moving at 6 m/s hits a 3.0 kg ball B moving at 2 m/s in the opposite direction. The coefficient of restitution is 0.60. (a) Find the velocities after the impact and the energy lost. (b) A drop test on the same steel gives a rebound from 2.0 m to 1.2 m. What is e?"),
  ...inlineFig("fig6_4.png", 4.8, 2.49, "Figure 6–4", "Both balls reverse direction"),
  SOLN(),
  STEP("Step 1 — Momentum (positive to the right):"), EQL("e31a"),
  STEP("Step 2 — Restitution:"), EQL("e31b"),
  STEP("Step 3 — Solve, and compare kinetic energies:"), EQL("e31c"),
  STEP("Step 4 — (b) Drop test:"), EQL("e31d"),
  P("Reflect: with e = 1 the loss would be zero (v_{A}′ = −3.6, v_{B}′ = 4.4 m/s); with e = 0 both move at 1.2 m/s and 38.4 J is lost ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("3.2", "Rail Wagons Coupling", [
  P("Wagon A (30 t) at 1.5 m/s catches up with wagon B (20 t) moving at 0.5 m/s in the same direction, and they couple. Find their common speed and the energy lost."),
], 4));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Oblique Central Impact"));
body.push(READ("Read: §13.4B, Oblique Central Impact (Beer); Hibbeler §15.4"));
body.push(P("When the velocities are not along the line of impact n, resolve them into n and the tangent t. For **smooth** bodies there is no impulse along t:"));
body.push(EQN("obl", "6–8"));
body.push(P("A ball bouncing off a **fixed** smooth surface is the special case m_{B} → ∞: the tangential velocity is unchanged and the normal velocity reverses and is multiplied by e."));
body.push(PSET("Problem Set 4 · Oblique Impact"));
body.push(example("4.1", "Two Equal Spheres", [
  P("A 0.2 kg sphere A moving at 4 m/s at 30° to the line of centres strikes an identical sphere B at rest. The spheres are smooth and e = 0.8. Find the velocities of both after the impact."),
  ...inlineFig("fig6_5.png", 4.8, 2.49, "Figure 6–5", "B moves off along n; A keeps its tangential velocity"),
  SOLN(),
  STEP("Step 1 — Components:"), EQL("e41a"),
  STEP("Step 2 — Momentum and restitution along n; t-components unchanged:"), EQL("e41b"),
  STEP("Step 3 — Solve and combine:"), EQL("e41c"),
  P("Reflect: B can only move along n, because the only impulse on it is along n ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("4.2", "Ball Bouncing off a Smooth Deck", [
  P("A ball hits a smooth deck at 10 m/s, 40° to the deck. With e = 0.6, find its speed and direction after the bounce."),
  ...inlineFig("fig6_6.png", 6.0, 2.27, "Figure 6–6", "(a) The bounce flattens the path. (b) Each rebound height is e² times the previous one"),
  SOLN(),
  STEP("Step 1 — Tangential component unchanged; normal component reversed and scaled by e:"), EQL("e42"),
]));
body.push(gap());
body.push(practice("4.3", "Bounce off the Floor", [
  P("A ball strikes a smooth floor at 8 m/s, 30° below the horizontal; e = 0.7. Find the rebound speed and angle."),
], 4));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Problems Involving Several Principles"));
body.push(READ("Read: §13.4C, Problems Involving Multiple Principles (Beer)"));
body.push(P("Many real problems pass through several stages. Use **energy** for stages where only conservative forces work and the path is known, **momentum** across impacts (energy is not conserved there), and **work–energy** again for stages with friction or resistance."));
body.push(PSET("Problem Set 5 · Multiple Principles"));
body.push(example("5.1", "Pile Driver for a Quay Wall", [
  P("A 500 kg hammer falls 2 m onto a 100 kg pile and does not rebound (e = 0). The ground resists with an average force of 150 kN. Find how far the pile is driven by one blow."),
  ...inlineFig("fig6_7.png", 6.0, 2.45, "Figure 6–7", "Three stages, three principles"),
  SOLN(),
  STEP("Step 1 — Free fall:"), EQL("e51a"),
  STEP("Step 2 — Impact (impulsive forces only):"), EQL("e51b"),
  STEP("Step 3 — Hammer and pile together against the ground resistance:"), EQL("e51c"),
  P("Reflect: using energy straight through the impact would ignore the 1.64 kJ lost in it and overestimate the set by 20% ✓.", { spacing: { after: 0 } }),
]));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Choosing a Principle and Common Mistakes"));
body.push(dataTable(["Given / asked", "Principle", "Notes"], [
  ["force and acceleration at an instant", "ΣF = ma (Topic 04)", "vector; FBD + kinetic diagram"],
  ["speed after a distance", "Work–energy (Topic 05)", "scalar; no time"],
  ["speed after a time, or a time", "Impulse–momentum (6–2)", "vector; components"],
  ["collision, explosion, coupling", "Conservation of momentum (6–4) + e (6–6)", "energy lost unless e = 1"],
  ["several stages", "One principle per stage", "momentum across every impact"],
], [3400, 3700, 3366]));
body.push(gap());
body.push(H2("6.1 Common Mistakes in Topic 06"));
body.push(...bullets([
  "Forgetting that momentum and impulse are **vectors**: signs matter in every component.",
  "Using conservation of energy across an impact.",
  "Writing e = (v_{A}′ − v_{B}′)/(v_{A} − v_{B}): separation over approach must keep the same order, (v_{B}′ − v_{A}′)/(v_{A} − v_{B}).",
  "Applying e to the tangential components in an oblique impact. e acts along n only.",
  "Integrating a force over time before the body has started to move (static friction phase).",
]));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(H1("7. Tutorial and Midterm Review"));
body.push(P("Block A is for today's material (about 30 minutes). Block B is the **midterm review** for the last 30 minutes: one problem from each topic of Chapters 11–13. Answers are on the last page."));
body.push(tutBox("Block A · Impulse, momentum and impact", [
  TP("T6.1", "Intermediate", "Half-sine pulse", "A 0.2 kg puck moving at 3 m/s is hit head-on by a force F = 60 sin(πt/0.05) N acting for 0.05 s against its motion. Find the impulse and its velocity afterwards."),
  TP("T6.2", "Basic", "Drop test", "A ball dropped from 3 m rebounds to 1.92 m. Find e, and the height of the second rebound."),
  TP("T6.3", "Challenge", "Pile driver", "An 800 kg hammer falls 1.5 m onto a 200 kg pile (e = 0). The ground resists with 250 kN. How far does one blow drive the pile?"),
]));
body.push(gap());
body.push(tutBox("Block B · Midterm review (Chapters 11–13)", [
  TP("R1", "T02", "Coasting boat", "A boat switches off its engine at 8 m/s and slows with a = −0.02v² (m/s²). How far and how long does it travel before its speed is 2 m/s?"),
  TP("R2", "T03", "Ball off a cliff", "A ball is thrown horizontally at 25 m/s from a 20 m cliff. Find where it lands and its speed and angle of impact."),
  TP("R3", "T03", "Radar tracking", "A radar tracks a ship: r = 500 m, ṙ = 20 m/s, r̈ = 1 m/s², θ̇ = 0.04 rad/s, θ̈ = 0.002 rad/s². Find its speed and acceleration."),
  TP("R4", "T04", "Rope at an angle", "An 80 kg crate is pulled across a floor (μ_{k} = 0.25) by a 400 N force at 20° above the horizontal. Find the normal force and the acceleration."),
  TP("R5", "T05", "Spring and friction", "A 0.5 kg block is pushed against a spring (k = 500 N/m), compressing it 0.2 m, and released on a floor with μ_{k} = 0.30. Find its speed as it leaves the spring and how far it slides in total."),
  TP("R6", "T06", "Impact", "A 3 kg ball at 5 m/s strikes a 2 kg ball at rest; e = 0.5. Find both velocities after the impact and the energy lost."),
]));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 6–1**", "EQ::imp", "Area under F–t"],
  ["**Eq. 6–2**", "EQ::IM", "Vector equation"],
  ["**Eq. 6–4**", "EQ::cons", "Impacts, couplings, jumps"],
  ["**Eq. 6–6**", "EQ::e", "Separation over approach"],
  ["**Eq. 6–7**", "EQ::drop", "Measuring e"],
  ["**Eq. 6–8**", "EQ::obl", "Smooth spheres"],
], [1300, 6166, 3000]));
body.push(gap());
body.push(KEY([
  "Impulse = ∫F dt = area under F–t. Impulse and momentum links forces, velocities and **times**.",
  "With no external impulse, total momentum is conserved. Kinetic energy is lost unless e = 1.",
  "Direct impact: momentum + restitution, e = (v_{B}′ − v_{A}′)/(v_{A} − v_{B}).",
  "Oblique impact of smooth bodies: t-components unchanged; e and momentum along n.",
  "Multi-stage problems: one principle per stage, momentum across every impact.",
  "Chapter 13 now gives three methods: ΣF = ma (instants), work–energy (distances), impulse–momentum (times and impacts).",
]));
body.push(gap());
body.push(COLABBOX("Topic06_ImpulseMomentum.ipynb", [
  "Section 1 — Impulse as area: same impulse, different pulse shapes and peak forces.",
  "Section 2 — Crate with P = 25t: stick, then slip (Example 1.2).",
  "Section 3 — Conservation of momentum: pallet on a wagon (Example 2.2).",
  "Section 4 — Direct impact explorer: velocities and energy loss against e (Example 3.1).",
  "Section 5 — Oblique impact vector diagram (Example 4.1). Section 6 — Bouncing ball and drop test.",
  "Section 7 — Pile driver in three stages (Example 5.1).",
  "Section 8 — Practice. Section 9 — Build it together: impulse_of_force(), direct_impact(), oblique_impact().",
]));
body.push(gap());
body.push(NEXT("Session 7 (Mon 25 Jan) — **Midterm Exam (Chapters 11–13)** and **Project Launch**. Assignment 3 due at 13:30; Assignment 4 issued. Bring a calculator; a formula sheet is provided."));

// ---------- answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice, Tutorial and Review Problems (for self-check)"));
body.push(P("Final answers only. In the midterm, full working is required."));
body.push(dataTable(["Problem", "Answer"], [
  ["1.4", "(a) 11.3 N·s, 1.13 kN; (b) 4.17 kN"],
  ["2.3", "v = 2.00 m/s; 80% of the kinetic energy is lost"],
  ["3.2", "v = 1.10 m/s; 6.00 kJ lost"],
  ["4.3", "v′ = 7.47 m/s at 22.0° above the floor"],
  ["T6.1", "Impulse 1.91 N·s; v = 6.55 m/s (reversed)"],
  ["T6.2", "e = 0.800; second rebound 1.23 m"],
  ["T6.3", "d = 39.2 mm"],
  ["R1", "x = 69.3 m; t = 18.8 s"],
  ["R2", "50.5 m from the foot of the cliff; 31.9 m/s at 38.4° below the horizontal"],
  ["R3", "v = 28.3 m/s; a_{r} = 0.200, a_{θ} = 2.60, a = 2.61 m/s²"],
  ["R4", "N = 648 N; a = 2.67 m/s²"],
  ["R5", "v = 6.23 m/s; total distance 6.80 m from release"],
  ["R6", "v_{A}′ = 2.00 m/s, v_{B}′ = 4.50 m/s; 11.3 J lost"],
], [1800, 8666]));

makeDoc(body, M, "raw.docx");
