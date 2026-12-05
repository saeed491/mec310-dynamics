const L = require("/home/claude/course/notes_lib.js");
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

// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. Determining the Motion of a Particle"));
body.push(READ("Read: §11.1B, Determining the Motion of a Particle (Beer); Hibbeler §12.2"));
body.push(P("The motion is known when x is known at every instant. Three relations from Session 1 do all the work: v = dx/dt, a = dv/dt and a = v dv/dx. Which pair you use depends on **what the acceleration depends on**."));
body.push(figure("fig2_1.png", 6.8, 2.67, "Figure 2–1", "Choosing the integration from the way the acceleration is given"));
body.push(gap());
body.push(H2("1.1 Acceleration given as a function of time, a = f(t)"));
body.push(P("Separate dv = f(t) dt and integrate, using the initial conditions as the lower limits. Then integrate v(t) to get x(t):"));
body.push(EQN("c_t1", "2–1a"));
body.push(EQN("c_t2", "2–1b"));
body.push(H2("1.2 Acceleration given as a function of position, a = f(x)"));
body.push(P("Time does not appear, so use a = v dv/dx. This case covers **springs** (a = −kx) and **gravity at large distances** (a ∝ 1/r²):"));
body.push(EQN("c_x", "2–2"));
body.push(P("The result is v² as a function of x. Take the square root with the **sign that matches the direction of motion**. If t is needed, use dt = dx/v and integrate again."));
body.push(H2("1.3 Acceleration given as a function of velocity, a = f(v)"));
body.push(P("This is the case for **drag and damping**: water or air resistance, shock absorbers. Use either form, depending on whether time or distance is asked for:"));
body.push(EQN("c_v", "2–3"));
body.push(WARN("Use the initial conditions as integration limits", "Integrating between known limits (v_{0} at t = 0, x_{0} at t = 0) removes the constant C and avoids most sign errors. Always check the result by differentiating back: does dv/dt reproduce the given a?"));

// ---------- Problem Set 1 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Integrating a = f(v) and a = f(x)"));
body.push(example("1.1", "Survey Probe Slowed by Water Resistance — a = f(v)", [
  P("A torpedo-shaped survey probe is launched horizontally into still water at 10 m/s. Water resistance gives it an acceleration a = −0.5v (a in m/s², v in m/s). Determine:"),
  PART("(a) v(t) and x(t);"), PART("(b) v as a function of x;"), P("(c) the time and distance needed to slow to 1 m/s, and the maximum distance the probe can travel.", { indent: { left: 300 } }),
  SOLN(),
  STEP("Step 1 — Velocity–time (Eq. 2–3, time form):"), EQL("e11a"),
  STEP("Step 2 — Position–time (Eq. 2–1b):"), EQL("e11b"),
  STEP("Step 3 — Velocity–position (Eq. 2–3, distance form): v dv/dx = a:"), EQL("e11c"),
  STEP("Step 4 — Slowing to 1 m/s:"), EQL("e11d"),
  ...inlineFig("fig2_2.png", 6.4, 2.02, "Figure 2–2", "The probe never stops in finite time, but it never passes x = 20 m"),
  P("Maximum distance: as t → ∞, x → 20(1 − 0) = **20.0 m** — the same answer as setting v = 0 in v = 10 − 0.5x. Check: dx/dt = 10e^{−0.5t} = v ✓; dv/dt = −5e^{−0.5t} = −0.5v ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("1.2", "How High Does a Vertically Launched Probe Go? — a = f(x)", [
  P("A probe is launched vertically from the Earth's surface at v_{0} = 8.0 km/s. Ignore air resistance. Gravity decreases with distance r from the Earth's centre as a = −gR²/r², where R = 6370 km and g = 9.81 m/s². Find (a) the maximum distance r_{max} reached, and (b) the escape velocity, the launch speed for which the probe never returns."),
  SOLN(),
  STEP("Step 1 — a depends on position, so use a = v dv/dr (Eq. 2–2):"), EQL("e12a"),
  STEP("Step 2 — Integrate from the surface (r = R, v = v_{0}):"), EQL("e12b"),
  STEP("Step 3 — Maximum distance: v = 0"), EQL("e12c"),
  P("Altitude = 13.06 − 6.37 = **6690 km**. A constant-g calculation (v_{0}²/2g = 3260 km) would be wrong by a factor of two: g is not constant over this distance.", { indent: { left: 400 } }),
  STEP("Step 4 — Escape velocity: the probe reaches r → ∞ with v → 0"), EQL("e12d"),
  P("Reflect: v_{esc} = 11.2 km/s is the textbook value ✓, and 8.0 km/s < 11.2 km/s, so the probe must return ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("1.3", "Spring and Coasting Car", [
  P("(a) A particle attached to a spring has a = −16x m/s² (x in m). It is released from rest at x = 0.25 m. Find its speed as it passes x = 0 and x = 0.10 m."),
  P("(b) A car coasts in neutral from 30 m/s. Rolling resistance and aerodynamic drag give a = −(0.4 + 0.0012v²) m/s². Find the distance and time needed to stop. *Hint:* ∫ v dv/(p + qv²) = (1/2q) ln(p + qv²) and ∫ dv/(p + qv²) = (1/√(pq)) tan⁻¹(v√(q/p))."),
]));

// ---------- Section 2 ----------
body.push(DIVIDER());
body.push(H1("2. Special Cases: Uniform and Uniformly Accelerated Motion"));
body.push(READ("Read: §11.2A–B, Uniform and Uniformly Accelerated Rectilinear Motion (Beer); Hibbeler §12.2"));
body.push(H2("2.1 Uniform rectilinear motion (a = 0)"));
body.push(P("The velocity is constant, so integrating dx = v dt once gives"));
body.push(EQN("unif", "2–4"));
body.push(H2("2.2 Uniformly accelerated rectilinear motion (a = constant)"));
body.push(P("Integrating Eq. (2–1) with a constant, and Eq. (2–2) with f(x) = a, gives the three familiar equations:"));
body.push(EQN("ua_v", "2–5"));
body.push(EQN("ua_x", "2–6"));
body.push(EQN("ua_vx", "2–7"));
body.push(P("**Free fall** near the Earth's surface is the most common case: a = −g = −9.81 m/s² with the y-axis pointing **up**. Keep that sign through the whole problem."));
body.push(WARN("Only when a is constant", "Equations (2–4) to (2–7) are special cases. Using them when the acceleration varies (a spring, drag, gravity far from the Earth, Example 1.2) is one of the most common errors in this course. If a changes, go back to Eqs. (2–1) to (2–3)."));

// ---------- Problem Set 2 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Uniformly Accelerated Motion"));
body.push(example("2.1", "Stone Thrown from a Quay Wall", [
  P("A stone is thrown vertically upward at 15 m/s from the top of a quay wall 10 m above the water. Determine (a) the maximum height above the water, (b) the time at which the stone hits the water, and (c) its speed at impact."),
  SOLN(),
  STEP("Step 1 — Model: particle, y up from the water surface, a = −9.81 m/s² (Eqs. 2–5, 2–6):"), EQL("e21a"),
  STEP("Step 2 — Maximum height (v = 0):"), EQL("e21b"),
  STEP("Step 3 — Time to reach the water (y = 0):"), EQL("e21c"),
  STEP("Step 4 — Impact speed, and an independent check with Eq. (2–7):"), EQL("e21d"),
  P("The negative sign means the stone is moving **down** ✓. The two methods agree ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("2.2", "Stone Dropped Down a Mine Shaft", [
  P("A stone is released from rest at the top of a 45 m vertical shaft. Sound travels at 340 m/s."),
  P("(a) How long after release is the impact heard?"),
  P("(b) With what downward speed must the stone be thrown for the impact to be heard exactly 2.5 s after release?"),
], 7));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Motion of Several Particles"));
body.push(READ("Read: §11.2C, Motion of Several Particles (Beer); Hibbeler §12.9–12.10"));
body.push(H2("3.1 Relative motion of two particles"));
body.push(P("When two particles A and B move along the same line, with positions measured from the **same origin and the same positive direction**, the position of B relative to A is"));
body.push(figure("fig2_3.png", 6.3, 1.53, "Figure 2–3", "Positions of A and B measured from the same origin O"));
body.push(gap());
body.push(EQN("rel_x", "2–8"));
body.push(P("Differentiating once and twice gives the relative velocity and relative acceleration:"));
body.push(EQN("rel_v", "2–9"));
body.push(EQN("rel_a", "2–10"));
body.push(P("v_{B/A} is the velocity of B **as seen by an observer moving with A**. Two cars meet when x_{B/A} = 0; the gap between them is greatest or smallest when v_{B/A} = 0."));
body.push(H2("3.2 Dependent motion (blocks and pulleys)"));
body.push(P("When particles are connected by inextensible cables, their positions are linked. For each cable, add the lengths of its straight segments, measured from **fixed points** to the moving particles. The lengths around pulleys are constant and drop out:"));
body.push(EQN("dep", "2–11"));
body.push(P("The same coefficients hold for positions, velocities and accelerations. The number of **degrees of freedom** is the number of coordinates minus the number of cables: one cable and two blocks gives one degree of freedom (know one motion, find the other); one cable and three blocks gives two. For example:"));
body.push(EQ("dep_ex"));
body.push(P("Here two of v_{A}, v_{B}, v_{C} must be known before the third can be found."));

// ---------- Problem Set 3 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Relative and Dependent Motion"));
body.push(example("3.1", "Container Truck Catching a Slower Truck", [
  P("At t = 0 a container truck A starts from rest at the port gate and accelerates at 1.2 m/s². At the same instant truck B is 60 m ahead, travelling in the same direction at a constant 8 m/s. Determine (a) when and where A overtakes B, (b) the velocity of A relative to B at that moment, and (c) the largest gap between the trucks before A overtakes."),
  SOLN(),
  STEP("Step 1 — Common origin at the gate, + in the direction of travel:"), EQL("e31a"),
  STEP("Step 2 — Overtaking, x_{A} = x_{B} (reject the negative root):"), EQL("e31b"),
  STEP("Step 3 — Relative velocity (Eq. 2–9):"), EQL("e31c"),
  STEP("Step 4 — Largest gap (Eq. 2–8): the gap stops growing when the relative velocity is zero"), EQL("e31d"),
  P("Reflect: before t = 6.67 s, B is faster and pulls away; after it, A closes the gap ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(example("3.2", "Quay Crane Hoisting a Container with a Two-Part Line", [
  P("The hoist rope of a quay crane is anchored to the boom, passes under the hook block that carries container B, over a fixed sheave and onto the winch drum (Figure 2–4). The winch starts from rest and reels in rope with a constant acceleration of 0.6 m/s². Find the acceleration of the container, and its velocity and the height it has risen after 4 s."),
  ...inlineFig("fig2_4.png", 4.3, 2.95, "Figure 2–4", "y_{B} measured down from the boom; s is the rope wound onto the drum"),
  SOLN(),
  STEP("Step 1 — Rope length: two segments support the hook block, plus the rope already on the drum:"), EQL("e32a"),
  STEP("Step 2 — Acceleration (s̈ = +0.6 m/s²):"), EQL("e32b"),
  STEP("Step 3 — After 4 s:"), EQL("e32c"),
  P("Reflect: the container rises at half the rope speed — the price of the two-part line is speed; the gain is that the winch rope carries only half the load ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("3.3", "Two Cars on a Highway", [
  P("Car A travels at a constant 90 km/h. At t = 0 it passes car B, which is moving in the same direction at 54 km/h and at that instant starts to accelerate at 1.5 m/s²."),
  P("Find: (a) when and where B passes A; (b) the speed of B and the velocity of B relative to A at that moment."),
], 7));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Graphical Solutions"));
body.push(READ("Read: §11.3, Graphical Solution of Rectilinear-Motion Problems (Beer)"));
body.push(P("Measured accelerations (from an accelerometer or a test) are rarely neat formulas. Integration is still possible because an integral is an **area**:"));
body.push(EQN("graph", "2–12"));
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
body.push(example("4.1", "Lift in a Port Control Tower", [
  P("A lift starts from rest. Its acceleration is +1.2 m/s² for 2 s, zero for the next 6 s, and −0.8 m/s² for the final 3 s. Find the maximum speed, show that the lift stops at t = 11 s, and find the height it rises."),
  SOLN(),
  STEP("Step 1 — Areas under a–t give the changes in v:"), EQL("e41a"),
  STEP("Step 2 — Area under v–t gives the height:"), EQL("e41b"),
  ...inlineFig("fig2_5.png", 5.0, 4.38, "Figure 2–5", "a–t, v–t and y–t of the lift; the area under v–t is the height risen"),
  P("Check: the y–t curve is a parabola where a ≠ 0 and a straight line where a = 0 ✓.", { spacing: { after: 0 } }),
]));
body.push(gap());
body.push(practice("4.2", "From a–t to x–t", [
  P("A particle starts from rest at x = 0. Its acceleration is 2 m/s² for 0 ≤ t < 5 s and −1 m/s² for 5 ≤ t ≤ 15 s. Sketch the a–t, v–t and x–t curves. Find v at t = 5 s, the time at which the particle comes to rest, and its position at t = 15 s."),
], 7));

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

// ---------- Section 6: tutorial ----------
body.push(DIVIDER());
body.push(H1("6. Tutorial Problems — Solve in Class"));
body.push(P("Work in pairs. Each block takes about 20 minutes, and we discuss solutions at the end of the block. Final answers are on the last page; full solutions are posted on the LMS after the session."));
body.push(tutBox("Block A · Integrating the acceleration; constant acceleration  (after Section 2)", [
  TP("T2.1", "Basic", "Acceleration in time", "A particle has a = 3t² − 2 m/s². At t = 0, x = 0 and v = 4 m/s. Find v and x at t = 2 s."),
  TP("T2.2", "Basic", "Spring", "A particle has a = −25x m/s² and passes x = 0 with a speed of 5 m/s. Find v as a function of x and the maximum displacement."),
  TP("T2.3", "Intermediate", "Linear damping", "A particle has a = −0.8v m/s² and an initial velocity of 12 m/s. Find the time and the distance needed to slow to 3 m/s, and the maximum distance it can travel."),
  TP("T2.4", "Basic", "Braking car", "A car travelling at 100 km/h stops in 45 m with constant deceleration. Find the deceleration and the stopping time."),
  TP("T2.5", "Intermediate", "Stopping distance", "A driver travelling at 72 km/h sees an obstacle. Her reaction time is 0.75 s, after which the car decelerates at 6 m/s². Find the total stopping distance, split into reaction and braking distance."),
]));
body.push(gap());
body.push(tutBox("Block B · Several particles; graphical method  (after Section 4)", [
  TP("T2.6", "Intermediate", "Two balls", "A ball is thrown vertically upward at 20 m/s. One second later a second ball is thrown upward from the same point at 20 m/s. When and at what height do they meet, and what is each ball's velocity then?"),
  TP("T2.7", "Intermediate", "Coin in a lift", "A ship's lift rises at a constant 2 m/s. A passenger releases a coin from 1.5 m above the lift floor. How long does the coin take to reach the floor? Explain why the lift's speed does not matter."),
  TP("T2.8", "Intermediate", "Three-part line", "A load B hangs from a hook block supported by three parts of rope. The free end of the rope runs over a fixed pulley to a tractor A, which drives away at 1.5 m/s and accelerates at 0.3 m/s². Write the constraint and find the velocity and acceleration of the load."),
  TP("T2.9", "Challenge", "Two degrees of freedom", "For blocks connected so that 2y_{A} + 2y_{B} + y_{C} = constant (all y measured downward), block A moves down at 0.3 m/s and block C moves up at 0.2 m/s. Find the velocity of B. If A accelerates downward at 0.1 m/s² and C has zero acceleration, find the acceleration of B."),
  TP("T2.10", "Challenge", "Reading a v–t graph", "A particle's velocity rises linearly from 0 to 12 m/s in 4 s, stays constant until t = 10 s, then falls linearly to −6 m/s at t = 16 s. Find the acceleration in each phase, when the particle reverses, and the displacement and total distance from t = 0 to 16 s."),
]));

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
  "Section 2 — Free-fall explorer: wall height and launch speed sliders; time of flight and impact speed (Example 2.1).",
  "Section 3 — Two trucks: positions and gap x_{B/A} against time, with the overtaking point (Example 3.1).",
  "Section 4 — Crane hoist: rope and container motion for a chosen number of rope parts (Example 3.2).",
  "Section 5 — a–t builder: piecewise acceleration → v–t and x–t by numerical integration (Example 4.1).",
  "Section 6 — Practice cells for Practice 1.3, 2.2 and 3.3.",
  "Section 7 — Build it together: motion_from_a(), uniform_accel() and dependent_motion(), saved to mec310dyn.py.",
]));
body.push(gap());
body.push(NOTICE("📝 Assignment 1 — due next session", [
  "**Due:** Monday 11 January 2027, 13:30 — start of Session 3. Problems 3–5 use today's material (a = f(v), several particles, graphical method).",
  "**Submit:** hard copy in class, and your Colab notebook link (Problem 7) on the LMS. Late work loses 10% per day.",
]));
body.push(NEXT("Session 3 (Mon 11 Jan) — Topic 03: Curvilinear Motion of Particles, §11.4–11.5 (rectangular components, projectiles, tangential–normal and radial–transverse components). Assignment 2 is issued."));

// ---------- Answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice and Tutorial Problems (for self-check)"));
body.push(P("Final answers only. Full solutions are expected in your work."));
body.push(dataTable(["Problem", "Answer"], [
  ["1.3 (a)", "v² = 16(0.0625 − x²): v = 1.00 m/s at x = 0; v = 0.917 m/s at x = 0.10 m"],
  ["1.3 (b)", "Distance to stop = 545 m; time to stop = 46.7 s"],
  ["2.2 (a)", "3.03 s fall + 0.132 s sound = 3.16 s"],
  ["2.2 (b)", "v_{0} = 7.39 m/s downward (fall time 2.368 s)"],
  ["3.3", "t = 13.3 s, x = 333 m; v_{B} = 35.0 m/s; v_{B/A} = 10.0 m/s"],
  ["4.2", "v(5) = 10 m/s; at rest at t = 15 s; x(15) = 75 m (also the maximum x)"],
  ["T2.1", "v = t³ − 2t + 4 → v(2) = 8 m/s; x = t⁴/4 − t² + 4t → x(2) = 8 m"],
  ["T2.2", "v² = 25 − 25x²; x_{max} = 1.00 m"],
  ["T2.3", "t = ln 4 / 0.8 = 1.73 s; distance 11.25 m; maximum distance 15.0 m"],
  ["T2.4", "a = −8.57 m/s²; t = 3.24 s"],
  ["T2.5", "15.0 m reaction + 33.3 m braking = 48.3 m"],
  ["T2.6", "t = 2.54 s after the first throw, y = 19.2 m; first ball −4.91 m/s (down), second +4.91 m/s (up)"],
  ["T2.7", "0.553 s: relative to the lift, the coin starts from rest with acceleration g, exactly as in a stationary lift"],
  ["T2.8", "3y_{B} + x_{A} = const; v_{B} = 0.500 m/s up; a_{B} = 0.100 m/s² up"],
  ["T2.9", "v_{B} = 0.200 m/s up; a_{B} = 0.100 m/s² up (2 degrees of freedom)"],
  ["T2.10", "a = 3, 0, −3 m/s²; reverses at t = 14 s; displacement 114 m; distance 126 m"],
], [1800, 8666]));

makeDoc(body, M, "raw.docx");
