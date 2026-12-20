const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQN, PSET, figure, dataTable, gap, titleBlock, KEY, COLABBOX, NOTICE, WARN, NEXT, makeDoc } = L;

const M = {
  num: "09", title: "Plane Motion of Rigid Bodies: Forces and Accelerations", week: 5, session: 10,
  date: "Wednesday, 3 February 2027",
  sections: "§16.1 (equations of motion of a rigid body; angular momentum in plane motion; D'Alembert's principle and the kinetic diagram) and §16.2 (constrained plane motion: rotation about a fixed axis, rolling); mass moments of inertia (Appendix B)",
  hibbeler: "§17.1–17.5", headerRef: "Ch. 16, §16.1–16.2",
  clo: "CLO 4 — apply Newton's laws to the plane motion of rigid bodies (Assignment 5, Final Exam)",
  objectives: [
    "Calculate **mass moments of inertia** of common shapes and composite bodies, using the parallel-axis theorem.",
    "Write the three equations of plane motion, ΣF_{x} = mā_{x}, ΣF_{y} = mā_{y}, ΣM_{G} = Īα, and draw the matching **free-body and kinetic diagrams**.",
    "Solve **translation** problems, including sliding-or-tipping and axle-load transfer.",
    "Solve **rotation about a fixed axis** using ΣM_{O} = I_{O}α, and find pin reactions.",
    "Solve **rolling** problems: decide whether a body rolls or slips, and find ā, α and the friction force.",
    "Analyse **connected systems** of drums, cables and hanging loads.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** In Session 9 we described the motion of rigid bodies (kinematics). Today we connect that motion to the forces that cause it. The mass centre still obeys ΣF = mā (Topic 07); the new equation is ΣM_{G} = Īα, which governs the rotation. Together they let us size motors, brakes, pins and hinges in real port machinery."));
body.push(NOTICE("📋 Assessments", [
  "**Quiz 2** — first 30 minutes today (Topic 08, rigid-body kinematics). Closed book; the equation sheet is provided.",
  "**Assignment 5** (Topics 08–09) is due at the **start of Session 11 (Mon 8 Feb), 13:30**. Problems 4–6 use today's material.",
  "**Project progress check 2** — last 15 minutes today: each team shows its full Python model and first results (5 minutes per team).",
]));
body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "**Every problem starts with two diagrams side by side:** the free-body diagram (forces) and the kinetic diagram (mā and Īα). Most mistakes come from skipping them.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Mass Moment of Inertia"));
body.push(READ("Read: Appendix B, Moments of Inertia of Masses (Beer); Hibbeler §17.1"));
body.push(P("The **mass moment of inertia** measures how hard it is to change a body's rotation, just as mass measures how hard it is to change its translation. Mass far from the axis counts most, because it enters as r²:"));
body.push(EQN("Idef", "9–1"));
body.push(EQ("Ishapes"));
body.push(P("k is the **radius of gyration**: the radius at which all the mass could be concentrated without changing I. For a body about an axis that does not pass through G:"));
body.push(DERIV("the parallel-axis theorem", [
  { text: "Measure each particle from G: r_{i} = r̄ + r_{i}′, where r̄ is the position of G from the axis:", eq: "d2_1" },
  { text: "Expand the square:", eq: "d2_2" },
  { text: "Σm_{i}r_{i}′ = 0 by the definition of G:", eq: "d2_3", num: "9–2" },
]));
body.push(gap());
body.push(WARN("Ī is always the smallest", "Of all parallel axes, the one through G has the smallest moment of inertia; moving the axis away adds md². For a composite body, find each part's I about the **same** axis (parallel-axis theorem for each), then add. Holes count negative."));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Moments of Inertia"));
body.push(...pairs(1));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Equations of Motion of a Rigid Body"));
body.push(READ("Read: §16.1A–16.1D, Equations of Motion; Angular Momentum; D'Alembert's Principle (Beer); Hibbeler §17.2"));
body.push(P("A rigid body is a system of particles, so its mass centre obeys Eq. (7–5). For the rotation, take angular momentum about G:"));
body.push(DERIV("angular momentum and rotation of a rigid slab", [
  { text: "Angular momentum about G, using velocities relative to G:", eq: "d1_1" },
  { text: "In a rigid body every particle moves on a circle about G:", eq: "d1_2" },
  { text: "Σm_{i}r_{i}′² is the centroidal moment of inertia:", eq: "d1_3", num: "9–5" },
  { text: "Moments of the external forces about G (Eq. 7–6, applied at G):", eq: "d1_4", num: "9–4" },
]));
body.push(gap());
body.push(EQN("Fma", "9–3"));
body.push(figure("fig9_1.png", 5.6, 2.3, "Figure 9–1", "The external forces are equivalent to mā at G plus the couple Īα"));
body.push(P("**D'Alembert's principle:** the external forces on the free-body diagram are equivalent to the **effective forces** on the kinetic diagram: the vector mā acting at G and the couple Īα. So you may take moments about **any** point P, as long as you include the moment of mā:"));
body.push(EQN("MP", "9–6"));
body.push(P("Choosing P where unknown forces meet (a pin, a contact point) often gives one equation in one unknown."));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Translation"));
body.push(READ("Read: §16.1E, Sample Problems 16.1–16.3 (Beer); Hibbeler §17.3"));
body.push(P("In translation α = 0, so **ΣM_{G} = 0**: the forces must have zero moment about G, though not about other points. Typical questions: when does a load **tip** rather than **slide**; how much load moves to the front axle when a vehicle brakes."));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Translation"));
body.push(...pairs(2));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Rotation about G and General Plane Motion"));
body.push(READ("Read: §16.1E, Sample Problems 16.4–16.6 (Beer); Hibbeler §17.4–17.5"));
body.push(...bullets([
  "**Centroidal rotation** (drums, pulleys, flywheels on their own axis): ā = 0, so ΣF = 0 and ΣM_{G} = Īα.",
  "**Connected bodies**: write one set of equations per body, then link them with the kinematics of Topic 08 (a = rα for a cable that does not slip).",
  "**General plane motion**: use all three equations. At the instant a body is released, ω = 0, so only the tangential acceleration terms remain.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Rotation about G and General Plane Motion"));
body.push(...pairs(3));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Rotation about a Fixed Axis"));
body.push(READ("Read: §16.2A–16.2B, Constrained Plane Motion; Noncentroidal Rotation (Beer); Hibbeler §17.4"));
body.push(P("A body pinned at O (a hatch, a boom, a pendulum) has G moving on a circle of radius r̄: ā_{t} = r̄α and ā_{n} = r̄ω². Take moments about the pin, so that the unknown pin reaction drops out:"));
body.push(DERIV("moments about a fixed axis", [
  { text: "Eq. (9–6) about O; only m ā_{t} has a moment about O:", eq: "d3_1" },
  { text: "Substitute ā_{t} = r̄α:", eq: "d3_2" },
  { text: "Parallel-axis theorem:", eq: "d3_3", num: "9–7" },
]));
body.push(gap());
body.push(P("Then find the pin reaction from ΣF = mā, written in the **normal and tangential** directions: R_{n} supplies m r̄ω² (towards O) and R_{t} the rest of m r̄α."));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Rotation about a Fixed Axis"));
body.push(...pairs(4));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Rolling Motion"));
body.push(READ("Read: §16.2C, Rolling Motion (Beer); Hibbeler §17.5"));
body.push(P("A wheel, reel or coil that rolls **without slipping** satisfies ā = rα (Topic 08), and the friction force F is whatever is needed, up to μ_{s}N. Taking moments about the contact point C removes both F and N:"));
body.push(DERIV("moments about the contact point", [
  { text: "Eq. (9–6) about C, for a balanced wheel (G at the centre):", eq: "d4_1" },
  { text: "Rolling, ā = rα:", eq: "d4_2", num: "9–9" },
]));
body.push(gap());
body.push(DERIV("a round body on a slope", [
  { text: "Along the slope and about G:", eq: "d5_1" },
  { text: "Eliminate α:", eq: "d5_2" },
  { text: "Rolling needs F ≤ μ_{s}N with N = mg cos θ:", eq: "d5_3" },
]));
body.push(gap());
body.push(EQN("roll", "9–8"));
body.push(EQN("slip", "9–10"));
body.push(...bullets([
  "**Method:** assume rolling, solve, then check F ≤ μ_{s}N. If the check fails, it slips: set F = μ_{k}N and solve for ā and α **separately**.",
  "On a slope only the shape factor Ī/(mr²) matters: ½ for a solid cylinder, 1 for a thin pipe, ⅖ for a solid sphere. Mass and radius cancel.",
  "A body pulled by a cable from its hub can roll **towards** the pull even when the friction acts backwards (Your Turn 9.6).",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Rolling, With and Without Slipping"));
body.push(...pairs(5));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(H1("7. Systems of Connected Rigid Bodies"));
body.push(P("Hoists, lifts and winches combine rotating drums with translating loads. Draw a free-body diagram for **each** body, write its equations, and add one kinematic link per rope. Count unknowns and equations before you start solving."));
body.push(DIVIDER());
body.push(PSET("Problem Set 6 · Connected Bodies"));
body.push(...pairs(6));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(H1("8. Choosing the Method and Common Mistakes"));
body.push(dataTable(["Motion", "Equations", "Watch out for"], [
  ["Translation", "ΣF = mā; ΣM_{G} = 0", "Moments about other points are not zero"],
  ["Rotation about G (drum on its axle)", "ΣM_{G} = Īα; ā = 0", "Cable loads: tension ≠ weight while accelerating"],
  ["Rotation about a fixed pin O", "ΣM_{O} = I_{O}α; then ΣF_{n}, ΣF_{t}", "I_{O} = Ī + mr̄²; include m r̄ω² in R_{n}"],
  ["Rolling without slipping", "ā = rα; ΣM_{C} = I_{C}α", "Check F ≤ μ_{s}N"],
  ["Rolling and slipping", "F = μ_{k}N; ā and α independent", "Friction opposes the sliding of the contact point"],
], [3200, 3400, 3866]));
body.push(gap());
body.push(...numbered([
  "**ΣM_{P} = I_{P}α about any point.** It holds only about G, a fixed pin, or the contact point of a balanced rolling wheel. Elsewhere use Eq. (9–6).",
  "**Weight in place of tension.** A cable that accelerates a load carries more (or less) than the load's weight.",
  "**Forgetting the normal acceleration.** A rotating body with ω ≠ 0 has ā_{n} = r̄ω², which loads the pin.",
  "**Assuming F = μN for rolling.** Static friction is only as large as needed.",
  "**Inconsistent signs.** Choose the positive sense of α to match the positive direction of ā (a = rα).",
]));

// ---------- 9 ----------
body.push(DIVIDER());
body.push(...morePractice("9. More Practice"));

// ---------- 10 ----------
body.push(DIVIDER());
body.push(H1("10. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 9–1**", "EQ::Idef", "Mass moment of inertia"],
  ["**Eq. 9–2**", "EQ::pax", "Parallel-axis theorem"],
  ["**Eq. 9–3**", "EQ::Fma", "Motion of G"],
  ["**Eq. 9–4**", "EQ::MG", "Rotation about G"],
  ["**Eq. 9–5**", "EQ::HG", "Angular momentum about G"],
  ["**Eq. 9–6**", "EQ::MP", "Moments about any point P"],
  ["**Eq. 9–7**", "EQ::MO", "Fixed axis O"],
  ["**Eq. 9–8**", "EQ::roll", "Rolling without slipping"],
  ["**Eq. 9–9**", "EQ::d4_2", "Moments about the contact point"],
  ["**Eq. 9–10**", "EQ::slip", "Rolling and slipping"],
], [1300, 5466, 3700]));
body.push(gap());
body.push(KEY([
  "Three equations of plane motion: ΣF_{x} = mā_{x}, ΣF_{y} = mā_{y}, ΣM_{G} = Īα.",
  "Draw the free-body diagram **and** the kinetic diagram (mā at G, couple Īα); then take moments about the most useful point.",
  "Fixed axis: ΣM_{O} = I_{O}α with I_{O} = Ī + mr̄². Rolling: ā = rα and ΣM_{C} = I_{C}α; always check friction.",
  "Connected bodies: one set of equations per body, linked by the kinematics of ropes and contacts.",
]));
body.push(COLABBOX("Topic09_RigidBodyKinetics.ipynb", [
  "Section 1 — Moment of inertia explorer: boom with a hook block, parallel axes (Pair 9.1).",
  "Section 2 — Sliding or tipping: crate on an accelerating trailer (Illustrative Problem 9.2).",
  "Section 3 — Hoist drum: load acceleration and cable tension against motor torque (Pair 9.3).",
  "Section 4 — Falling hatch cover: α, ω and the hinge reaction through 90° (Illustrative Problem 9.5).",
  "Section 5 — Rolling or slipping on a ramp: ā against slope for different shapes (Pairs 9.6–9.7).",
  "Section 6 — Practice (Your Turn checks).",
  "Section 7 — Build it together (last 30 minutes): inertia(), parallel_axis(), pin_reaction(), rolling_incline().",
]));
body.push(NEXT("Session 11 (Mon 8 Feb) — **Topic 10: Plane Motion of Rigid Bodies — Energy and Momentum Methods** (Ch. 17): kinetic energy ½mv̄² + ½Īω², work of couples, angular impulse and momentum, eccentric impact. Assignment 5 due at 13:30; Assignment 6 issued."));
body.push(...appendix());

makeDoc(body, M, "raw.docx");
