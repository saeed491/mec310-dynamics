const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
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

body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand.",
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
body.push(DERIV("work of a weight and of a spring", [
  { text: "Start from the definition:", eq: "d1_1" },
  { text: "Weight, y upwards: only the vertical displacement counts:", eq: "d1_2" },
  { text: "Integrate — the path does not matter:", eq: "d1_3", num: "5–3" },
  { text: "Spring, x = deflection from the free length; the force points back to x = 0:", eq: "d1_4" },
  { text: "Integrate:", eq: "d1_5", num: "5–4" },
]));
body.push(gap());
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
body.push(DERIV("principle of work and energy", [
  { text: "Newton's law along the path; use the chain rule to remove dt:", eq: "d2_1" },
  { text: "Separate the variables:", eq: "d2_2" },
  { text: "Integrate from position 1 to position 2; the left side is the total work:", eq: "d2_3" },
  { text: "With T = ½mv² (5–6):", eq: "d2_4", num: "5–7" },
]));
body.push(gap());
body.push(P("The kinetic energy at 2 equals the kinetic energy at 1 plus the work of **all** the forces acting on the particle between 1 and 2. For several connected bodies, add their kinetic energies and the work of all the external forces: the internal cable forces do no net work."));
body.push(H2("2.1 Procedure"));
body.push(...numbered([
  "Choose positions 1 and 2 and sketch the particle at both.",
  "Draw an FBD at a general position. Mark which forces do work and which do not.",
  "Write the work of each force (Eqs. 5–2 to 5–5, friction −μ_{k}Ns) with its sign.",
  "Write T_{1} and T_{2}, then apply Eq. (5–7) and solve for the unknown speed or distance.",
  "If you need a force that does no work (a normal force, a tension), go back to ΣF = ma at that position.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Principle of Work and Energy"));
body.push(...pairs(1));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Systems of Connected Particles"));
body.push(READ("Read: §13.1C, Applications of the Principle of Work and Energy (Beer); Hibbeler §14.3"));
body.push(P("For bodies joined by an inextensible cable, apply Eq. (5–7) to the whole system. The cable tension does equal and opposite work on the two bodies and drops out, so one equation is enough to find the common speed."));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Systems"));
body.push(...pairs(2));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Power and Efficiency"));
body.push(READ("Read: §13.1D, Power and Efficiency (Beer); Hibbeler §14.4"));
body.push(P("**Power** is the rate of doing work. A machine is rated by its power, not its work, because what matters is how fast the work is done:"));
body.push(DERIV("power", [
  { text: "Power is the rate of doing work:", eq: "d3_1" },
  { text: "dr/dt is the velocity:", eq: "d3_2", num: "5–8" },
]));
body.push(gap());
body.push(P("Units: 1 W = 1 J/s; 1 kW = 1000 W (1 hp = 746 W). The **mechanical efficiency** η is always less than 1 because of friction, heat and other losses."));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Power"));
body.push(...pairs(3));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Potential Energy and Conservation of Energy"));
body.push(READ("Read: §13.2A–D, Potential Energy, Conservative Forces, Conservation of Energy, Motion Under a Conservative Central Force (Beer); Hibbeler §14.5–14.6"));
body.push(P("The work of a weight, a spring or gravitation depends only on the start and end positions, not on the path. Such forces are **conservative**, and their work can be written as a decrease in **potential energy**, U_{1→2} = V_{1} − V_{2}:"));
body.push(EQN("V", "5–9"));
body.push(DERIV("conservation of energy", [
  { text: "For a conservative force the work is the drop in potential energy:", eq: "d4_1" },
  { text: "Substitute into the principle of work and energy (5–7):", eq: "d4_2" },
  { text: "Only conservative forces work:", eq: "d4_3", num: "5–10" },
  { text: "Friction or applied forces also work — add their work U^{nc}:", eq: "d4_4", num: "5–11" },
]));
body.push(gap());
body.push(WARN("Choose the datum once and keep it", "V_{g} = Wy is measured from a datum that you choose. Any datum works, as long as positions 1 and 2 use the same one. V_{e} = ½kx² always uses x measured from the spring's free length, never from the datum."));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Conservation of Energy"));
body.push(...pairs(4));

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

// ---------- 7: more practice ----------
body.push(DIVIDER());
body.push(...morePractice("7. More Practice"));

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
  "Section 2 — Parcel on the chute: energy bars from A to C; change the friction (Illustrative Problem 5.1).",
  "Section 3 — Buffer design: compression and peak force against impact speed and stiffness (Illustrative Problem 5.2).",
  "Section 4 — Connected blocks by energy, checked against ΣF = ma (Illustrative Problem 5.4).",
  "Section 5 — Hoist power over a full lift cycle (Illustrative Problem 5.5).",
  "Section 6 — Conservation: collar and spring energy curves; vertical loop (Illustrative Problem 5.6, Your Turn 5.7).",
  "Section 7 — Practice (Your Turn checks). Section 8 — Build it together: work_of_force(), speed_after(), spring_stop().",
]));
body.push(gap());
body.push(NEXT("Session 6 (Wed 20 Jan) — Topic 06: Impulse, Momentum and Impact, Chapter 13 §13.3–13.4. **Midterm review in the last 30 minutes.** Midterm Exam (Chapters 11–13) on Mon 25 Jan."));

body.push(...appendix());

makeDoc(body, M, "raw.docx");
