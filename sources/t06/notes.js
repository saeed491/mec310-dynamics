const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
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

body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand.",
]));
// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Impulse and the Principle of Impulse and Momentum"));
body.push(READ("Read: §13.3A, Principle of Impulse and Momentum (Beer); Hibbeler §15.1"));
body.push(P("Newton's law integrated over **time** gives the principle of impulse and momentum. The **impulse** of a force is its time integral, a vector with units of N·s:"));
body.push(EQN("imp", "6–1"));
body.push(DERIV("impulse and momentum", [
  { text: "Newton's second law:", eq: "d1_1" },
  { text: "Multiply by dt:", eq: "d1_2" },
  { text: "Integrate from t_{1} to t_{2}; the left side is the total impulse:", eq: "d1_3" },
  { text: "Rearrange:", eq: "d1_4", num: "6–2" },
]));
body.push(gap());
body.push(P("It is a vector equation, so in practice we write it in components:"));
body.push(EQN("IMc", "6–3"));
body.push(figure("fig6_1.png", 5.8, 2.34, "Figure 6–1", "The same impulse delivered quickly needs a much larger peak force"));
body.push(gap());
body.push(...bullets([
  "Impulse and momentum relate **forces, velocities and times**. Use it when a time is given or asked for.",
  "The impulse is the **area under the F–t curve**. The same impulse delivered over a shorter time needs a larger force: this is why fenders, buffers and crumple zones lengthen the contact time.",
  "Include **every** force in ΣImp, including the weight and the normal force if the motion lasts long enough for them to matter.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Impulse and Momentum"));
body.push(...pairs(1));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Conservation of Momentum and Impulsive Motion"));
body.push(READ("Read: §13.3B, Impulsive Motion (Beer); Hibbeler §15.2–15.3"));
body.push(P("For several particles, the internal forces come in equal and opposite pairs, so their impulses cancel:"));
body.push(DERIV("conservation of momentum", [
  { text: "A receives the internal impulse ∫F dt from B (no external impulse):", eq: "d2_1" },
  { text: "B receives the equal and opposite impulse (Newton's third law):", eq: "d2_2" },
  { text: "Add — the internal impulses cancel:", eq: "d2_3", num: "6–4" },
]));
body.push(gap());
body.push(WARN("Momentum is conserved; kinetic energy usually is not", "In an impact or a coupling, energy goes into deformation, heat and sound. Never use conservation of energy across an impact unless e = 1."));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Conservation of Momentum"));
body.push(...pairs(2));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Direct Central Impact"));
body.push(READ("Read: §13.4A, Direct Central Impact (Beer); Hibbeler §15.4"));
body.push(P("When two bodies collide with their velocities along the **line of impact** (the line through their mass centres), momentum is conserved and the **coefficient of restitution** e relates the speeds of separation and approach:"));
body.push(EQN("dmom", "6–5"));
body.push(P("The impact has two phases: **deformation**, until both bodies move at a common speed u, and **restitution**, while they spring apart. The coefficient of restitution e compares the impulses of the two phases:"));
body.push(DERIV("coefficient of restitution", [
  { text: "Deformation, body A (impulse P from B):", eq: "d3_1" },
  { text: "Restitution, body A (impulse R from B):", eq: "d3_2" },
  { text: "Define e as the ratio of the impulses; divide the two equations:", eq: "d3_3" },
  { text: "The same for B:", eq: "d3_4" },
  { text: "Add numerators and denominators to remove u — separation over approach:", eq: "d3_5", num: "6–6" },
]));
body.push(gap());
body.push(...bullets([
  "e = 1: **perfectly elastic**, no energy loss. e = 0: **perfectly plastic**, the bodies move together. Real impacts lie in between; e depends on the materials and on the impact speed.",
  "Choose one positive direction and keep it. A negative answer means the body moves the other way.",
]));
body.push(DERIV("drop test", [
  { text: "Speed before and after hitting a fixed floor (energy):", eq: "d4_1" },
  { text: "The floor does not move, so e is the ratio of the speeds:", eq: "d4_2", num: "6–7" },
]));
body.push(gap());
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Direct Central Impact"));
body.push(...pairs(3));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Oblique Central Impact"));
body.push(READ("Read: §13.4B, Oblique Central Impact (Beer); Hibbeler §15.4"));
body.push(P("When the velocities are not along the line of impact n, resolve them into n and the tangent t. For **smooth** bodies there is no impulse along t:"));
body.push(DERIV("oblique impact of smooth spheres", [
  { text: "Smooth spheres: no impulse along t, so each t-component is unchanged:", eq: "d5_1", num: "6–8" },
  { text: "Along n the total momentum is conserved:", eq: "d5_2" },
  { text: "Along n the restitution equation holds:", eq: "d5_3" },
]));
body.push(gap());
body.push(P("A ball bouncing off a **fixed** smooth surface is the special case m_{B} → ∞: the tangential velocity is unchanged and the normal velocity reverses and is multiplied by e."));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Oblique Impact"));
body.push(...pairs(4));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Problems Involving Several Principles"));
body.push(READ("Read: §13.4C, Problems Involving Multiple Principles (Beer)"));
body.push(P("Many real problems pass through several stages. Use **energy** for stages where only conservative forces work and the path is known, **momentum** across impacts (energy is not conserved there), and **work–energy** again for stages with friction or resistance."));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Multiple Principles"));
body.push(...pairs(5));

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

// ---------- 7: more practice and midterm review ----------
body.push(DIVIDER());
body.push(...morePractice("7. More Practice and Midterm Review"));
body.push(P("**Midterm review (last 30 minutes):** problems R1–R5 above, one from each of Topics 02–05, plus Your Turn 6.5 for Topic 06. Full working is required in the midterm."));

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
  "Section 2 — Crate with P = 25t: stick, then slip (Illustrative Problem 6.2).",
  "Section 3 — Conservation of momentum: pallet on a wagon (Illustrative Problem 6.4).",
  "Section 4 — Direct impact explorer: velocities and energy loss against e (Illustrative Problem 6.5).",
  "Section 5 — Oblique impact vector diagram (Illustrative Problem 6.6). Section 6 — Bouncing ball and drop test.",
  "Section 7 — Pile driver in three stages (Illustrative Problem 6.8).",
  "Section 8 — Practice (Your Turn checks). Section 9 — Build it together: impulse_of_force(), direct_impact(), oblique_impact().",
]));
body.push(gap());
body.push(NEXT("Session 7 (Mon 25 Jan) — **Midterm Exam (Chapters 11–13)** and **Project Launch**. Assignment 3 due at 13:30; Assignment 4 issued. Bring a calculator; a formula sheet is provided."));

body.push(...appendix());

makeDoc(body, M, "raw.docx");
