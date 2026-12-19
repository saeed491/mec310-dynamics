const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQL, EQN, STEP, PSET, figure, dataTable, gap, TP, tutBox, titleBlock,
  KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, PART, inlineFig, example, practice, makeDoc, Paragraph, PageBreak, TextRun, FONT, NAVY } = L;

const M = {
  num: "02", title: "Rectilinear Motion & Motion of Several Particles", week: 1, session: 2,
  date: "Wednesday, 6 January 2027",
  sections: "§11.1B (Determining the Motion of a Particle), §11.2 (Special Cases and Relative Motion) and §11.3 (Graphical Solutions)",
  hibbeler: "§12.2–12.3 and §12.9–12.10", headerRef: "Ch. 11, §11.1B–11.3",
  clo: "CLO 1 — solve kinematics of particles and use Newton's laws to find the forces acting on particles (Quiz 1, Final Exam Q1)",
  objectives: [
    "Find v and x when the acceleration is given as a function of **time**, **position** or **velocity** (Eqs. 2–1 to 2–3).",
    "Recognise uniform and uniformly accelerated motion, and use Eqs. (2–4) to (2–7) **only** when a is constant.",
    "Describe the motion of one particle relative to another (Eqs. 2–8 to 2–10).",
    "Write cable-length constraints for blocks and pulleys, count the degrees of freedom, and relate their velocities and accelerations (Eq. 2–11).",
    "Use areas under a–t and v–t curves to find changes in velocity and position.",
    "Choose the right method for a rectilinear-motion problem and check the answer.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Session 1 defined x, v and a and related them by differentiation. Today we go the other way: in engineering the **acceleration is usually what we know** — from a force, a spring, a drag law or a measurement — and we **integrate** to find the velocity and position."));

body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) next to it uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left (statement and working) and a narrow side board on the right with the **equations needed** for that problem.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand, not instead.",
]));

// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. Determining the Motion of a Particle"));
body.push(READ("Read: §11.1B, Determining the Motion of a Particle (Beer); Hibbeler §12.2"));
body.push(P("The motion is known when x is known at every instant. Three relations from Session 1 do all the work: v = dx/dt, a = dv/dt and a = v dv/dx. Which pair you use depends on **what the acceleration depends on**."));
body.push(figure("fig2_1.png", 6.8, 2.67, "Figure 2–1", "Choosing the integration from the way the acceleration is given"));
body.push(gap());
body.push(H2("1.1 Acceleration given as a function of time, a = f(t)"));
body.push(P("Separate the variables and integrate, using the initial conditions (t = 0, v = v_{0}, x = x_{0}) as the lower limits."));
body.push(DERIV("a = f(t)", [
  { text: "Start from the definition of acceleration and separate the variables:", eq: "d1_1" },
  { text: "Integrate from the initial state (0, v_{0}) to a general state (t, v):", eq: "d1_2" },
  { text: "Velocity at any time:", eq: "d1_3", num: "2–1a" },
  { text: "Repeat with v = dx/dt:", eq: "d1_4" },
  { text: "Position at any time:", eq: "d1_5", num: "2–1b" },
]));
body.push(gap());
body.push(H2("1.2 Acceleration given as a function of position, a = f(x)"));
body.push(P("This case covers **springs** (a = −kx) and **gravity at large distances** (a ∝ 1/r²). Time does not appear, so we need a form of a without dt:"));
body.push(DERIV("a = f(x)", [
  { text: "Use the chain rule to remove dt:", eq: "d2_1" },
  { text: "Separate the variables:", eq: "d2_2" },
  { text: "Integrate between the initial and the general state:", eq: "d2_3" },
  { text: "Result — v² as a function of x:", eq: "d2_4", num: "2–2" },
]));
body.push(gap());
body.push(P("The result is v² as a function of x. Take the square root with the **sign that matches the direction of motion**. If t is needed, use dt = dx/v and integrate again."));
body.push(H2("1.3 Acceleration given as a function of velocity, a = f(v)"));
body.push(P("This is the case for **drag and damping**: water or air resistance, shock absorbers. Use the time form or the distance form, depending on what is asked for:"));
body.push(DERIV("a = f(v)", [
  { text: "Time form — separate a = dv/dt:", eq: "d3_1" },
  { text: "Integrate:", eq: "d3_2", num: "2–3a" },
  { text: "Distance form — use a = v dv/dx and separate:", eq: "d3_3" },
  { text: "Integrate:", eq: "d3_4", num: "2–3b" },
]));
body.push(gap());
body.push(WARN("Use the initial conditions as integration limits", "Integrating between known limits (v_{0} at t = 0, x_{0} at t = 0) removes the constant C and avoids most sign errors. Always check the result by differentiating back: does dv/dt reproduce the given a?"));

// ---------- Problem Set 1 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Integrating the Acceleration"));
body.push(...pairs(1));

// ---------- Section 2 ----------
body.push(DIVIDER());
body.push(H1("2. Special Cases: Uniform and Uniformly Accelerated Motion"));
body.push(READ("Read: §11.2A–B, Uniform and Uniformly Accelerated Rectilinear Motion (Beer); Hibbeler §12.2"));
body.push(H2("2.1 Uniform rectilinear motion (a = 0)"));
body.push(P("The velocity is constant, so integrating dx = v dt once gives"));
body.push(EQN("unif", "2–4"));
body.push(H2("2.2 Uniformly accelerated rectilinear motion (a = constant)"));
body.push(P("The three familiar equations are not new: they are Eqs. (2–1) and (2–2) with a held constant."));
body.push(DERIV("a = constant", [
  { text: "From Eq. (2–1a) with a constant, take a outside the integral:", eq: "d4_1" },
  { text: "Velocity:", eq: "d4_2", num: "2–5" },
  { text: "Substitute v into dx = v dt (Eq. 2–1b):", eq: "d4_3" },
  { text: "Position:", eq: "d4_4", num: "2–6" },
  { text: "From Eq. (2–2) with a constant:", eq: "d4_5" },
  { text: "Velocity–position:", eq: "d4_6", num: "2–7" },
]));
body.push(gap());
body.push(P("**Free fall** near the Earth's surface is the most common case: a = −g = −9.81 m/s² with the y-axis pointing **up**. Keep that sign through the whole problem."));
body.push(WARN("Only when a is constant", "Equations (2–4) to (2–7) are special cases. Using them when the acceleration varies (a spring, drag, gravity far from the Earth, Illustrative Problem 2.3) is one of the most common errors in this course. If a changes, go back to Eqs. (2–1) to (2–3)."));

// ---------- Problem Set 2 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Constant Acceleration"));
body.push(...pairs(2));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Motion of Several Particles"));
body.push(READ("Read: §11.2C, Motion of Several Particles (Beer); Hibbeler §12.9–12.10"));
body.push(H2("3.1 Relative motion of two particles"));
body.push(P("When two particles A and B move along the same line, with positions measured from the **same origin and the same positive direction**, the position of B relative to A is"));
body.push(figure("fig2_3.png", 6.3, 1.53, "Figure 2–3", "Positions of A and B measured from the same origin O"));
body.push(gap());
body.push(DERIV("relative motion", [
  { text: "Measure both positions from the same origin O. B's position is A's position plus the gap:", eq: "d5_1" },
  { text: "Relative position:", eq: "d5_2", num: "2–8" },
  { text: "Differentiate once — relative velocity:", eq: "d5_3", num: "2–9" },
  { text: "Differentiate again — relative acceleration:", eq: "d5_4", num: "2–10" },
]));
body.push(gap());
body.push(P("v_{B/A} is the velocity of B **as seen by an observer moving with A**. Two cars meet when x_{B/A} = 0; the gap between them is greatest or smallest when v_{B/A} = 0."));
body.push(H2("3.2 Dependent motion (blocks and pulleys)"));
body.push(P("When particles are connected by inextensible cables, their positions are linked. For each cable, add the lengths of its straight segments, measured from **fixed points** to the moving particles. The lengths around pulleys are constant and drop out:"));
body.push(DERIV("one cable, three blocks", [
  { text: "Measure each block from a fixed datum. Block A hangs on two cable segments, B on two, C on one:", eq: "d6_1" },
  { text: "L does not change. Differentiate:", eq: "d6_2" },
  { text: "Differentiate again:", eq: "d6_3" },
  { text: "General rule, one equation per cable:", eq: "d6_4", num: "2–11" },
]));
body.push(gap());
body.push(P("The number of **degrees of freedom** is the number of coordinates minus the number of cables: one cable and two blocks gives one degree of freedom (know one motion, find the other); one cable and three blocks gives two, so two of v_{A}, v_{B}, v_{C} must be known before the third can be found."));

// ---------- Problem Set 3 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Relative and Dependent Motion"));
body.push(...pairs(3));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Graphical Solutions"));
body.push(READ("Read: §11.3, Graphical Solution of Rectilinear-Motion Problems (Beer)"));
body.push(P("Measured accelerations (from an accelerometer or a test) are rarely neat formulas. Integration is still possible because an integral is an **area**:"));
body.push(DERIV("areas", [
  { text: "Separate a = dv/dt and integrate between two times:", eq: "d7_1" },
  { text: "The integral is the area under the curve:", eq: "d7_2", num: "2–12a" },
  { text: "Do the same with v = dx/dt:", eq: "d7_3" },
  { text: "Result:", eq: "d7_4", num: "2–12b" },
]));
body.push(gap());
body.push(P("Procedure:"));
body.push(...numbered([
  "Split the a–t curve into simple shapes (rectangles, triangles) and add their areas to build the v–t curve, starting from v_{0}.",
  "Do the same with the v–t curve to build the x–t curve, starting from x_{0}.",
  "Mark where v changes sign: the area below the axis is a negative displacement, and the total distance adds the absolute areas.",
  "Check: where a = 0 the v–t curve is flat; where v = 0 the x–t curve has a maximum or minimum.",
]));
body.push(P("The same idea works numerically for any curve: the Colab notebook integrates a sampled a–t record with the trapezoidal rule."));

// ---------- Problem Set 4 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Areas Under a–t and v–t"));
body.push(...pairs(4));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Choosing the Method"));
body.push(dataTable(["What you know", "Method", "Equations"], [
  ["a constant (including a = 0, free fall)", "Uniform or uniformly accelerated motion", "(2–4) to (2–7)"],
  ["a = f(t)", "Integrate dv = a dt, then dx = v dt", "(2–1)"],
  ["a = f(x) — springs, gravity at large r", "v dv = a dx", "(2–2)"],
  ["a = f(v) — drag, damping", "dt = dv/a or dx = v dv/a", "(2–3)"],
  ["x(t) given", "Differentiate (Session 1)", "(1–4), (1–5)"],
  ["Two particles, same line", "Common origin; relative motion", "(2–8) to (2–10)"],
  ["Particles joined by cables", "Cable-length constraint", "(2–11)"],
  ["a–t or v–t as a graph or data", "Areas (or numerical integration)", "(2–12)"],
], [3500, 4166, 2800]));
body.push(gap());
body.push(H2("5.1 Common Mistakes in Topic 02"));
body.push(...bullets([
  "Using v = v_{0} + at when a is not constant.",
  "Forgetting that g acts **down**: with y up, a = −9.81 m/s².",
  "Taking the wrong root: a negative time, or the wrong sign when taking √(v²).",
  "Measuring the two particles of a relative-motion problem from different origins.",
  "Including the constant cable lengths around pulleys in Eq. (2–11), or measuring from a moving point.",
  "Adding signed areas when the question asks for total distance.",
]));

// ---------- Section 6: more practice ----------
body.push(DIVIDER());
body.push(...morePractice("6. More Practice"));

// ---------- Section 7 ----------
body.push(DIVIDER());
body.push(H1("7. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 2–1**", "EQ::c_t1", "a = f(t); then integrate v for x"],
  ["**Eq. 2–2**", "EQ::c_x", "a = f(x); springs, gravity"],
  ["**Eq. 2–3**", "EQ::c_v", "a = f(v); drag, damping"],
  ["**Eq. 2–5**", "EQ::ua_v", "Constant a only"],
  ["**Eq. 2–6**", "EQ::ua_x", "Constant a only"],
  ["**Eq. 2–7**", "EQ::ua_vx", "Constant a only; no t"],
  ["**Eq. 2–9**", "EQ::rel_v", "Same origin and direction for A and B"],
  ["**Eq. 2–11**", "EQ::dep", "One equation per cable"],
], [1300, 6166, 3000]));
body.push(gap());
body.push(KEY([
  "The way the acceleration is given decides the method: f(t) → dv = a dt; f(x) → v dv = a dx; f(v) → dt = dv/a.",
  "Use the initial conditions as integration limits and check by differentiating back.",
  "Constant-acceleration formulas are a special case — never use them when a varies.",
  "Relative motion needs a common origin and direction; v_{B/A} = 0 marks the largest or smallest gap.",
  "Each cable gives one linear constraint; degrees of freedom = coordinates − cables.",
  "Area under a–t = change in v; area under v–t = change in x.",
]));
body.push(gap());
body.push(COLABBOX("Topic02_RectilinearMotion.ipynb", [
  "Section 1 — a = f(v) and a = f(x): the survey probe (sliders for k and v_{0}) and the launched probe with escape velocity.",
  "Section 2 — Free-fall explorer: wall height and launch speed sliders; time of flight and impact speed (Illustrative Problem 2.4).",
  "Section 3 — Two trucks: positions and gap x_{B/A} against time, with the overtaking point (Illustrative Problem 2.6).",
  "Section 4 — Crane hoist: rope and container motion for a chosen number of rope parts (Illustrative Problem 2.7).",
  "Section 5 — a–t builder: piecewise acceleration → v–t and x–t by numerical integration (Illustrative Problem 2.8).",
  "Section 6 — Practice cells to check More Practice M2.2 and Your Turn 2.4 and 2.6.",
  "Section 7 — Build it together: motion_from_a(), uniform_accel() and dependent_motion(), saved to mec310dyn.py.",
]));
body.push(gap());
body.push(NOTICE("📝 Assignment 1 — due next session", [
  "**Due:** Monday 11 January 2027, 13:30 — start of Session 3. Problems 3–5 use today's material (a = f(v), several particles, graphical method).",
  "**Submit:** hard copy in class, and your Colab notebook link (Problem 7) on the LMS. Late work loses 10% per day.",
]));
body.push(NEXT("Session 3 (Mon 11 Jan) — Topic 03: Curvilinear Motion of Particles, §11.4–11.5 (rectangular components, projectiles, tangential–normal and radial–transverse components). Assignment 2 is issued, and the **course project (Port Machinery Dynamics)** is announced."));

// ---------- Answers ----------
body.push(...appendix());

makeDoc(body, M, "raw.docx");
