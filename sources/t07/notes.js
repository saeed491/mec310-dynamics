const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQN, PSET, figure, dataTable, gap, titleBlock, KEY, COLABBOX, NOTICE, WARN, NEXT, makeDoc } = L;

const M = {
  num: "07", title: "Kinetics of Systems of Particles", week: 4, session: 8,
  date: "Wednesday, 27 January 2027",
  sections: "§14.1 (Newton's law for a system; linear and angular momentum; motion of the mass centre; conservation of momentum), §14.2 (kinetic energy, work–energy, impulse–momentum for a system) and §14.3 (variable systems: steady streams and variable mass)",
  hibbeler: "§13.3, §15.2–15.3, §15.8–15.9", headerRef: "Ch. 14, §14.1–14.3",
  clo: "CLO 3 — apply momentum principles to particles and systems of particles (Assignment 4, Final Exam)",
  objectives: [
    "Write Newton's second law for a **system** of particles and explain why the internal forces drop out.",
    "Locate the **mass centre** and use ΣF_{ext} = mā: the mass centre moves as one particle carrying all the mass.",
    "Calculate the linear and angular momentum of a system, and use **conservation of momentum** when there is no external force.",
    "Split the kinetic energy into ½mv̄² and the energy of motion **relative to G**, and find the energy lost when bodies end up moving together.",
    "Find the forces caused by **steady streams**: jets, vanes and conveyors.",
    "Apply the **variable-mass** equation to rockets and find thrust, acceleration and burnout velocity.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Topics 04–06 treated one particle at a time. Many machines and accidents involve **several** bodies that push on each other: fragments of a burst shell, a crew walking on a barge, wagons coupling, water leaving a nozzle. Today we apply the same three principles to a **system**, and find that the internal forces drop out. This chapter also bridges to rigid bodies (Sessions 9–11), which are systems of particles that keep their shape."));
body.push(NOTICE("📋 Assessments", [
  "**Assignment 4** (Topic 07) was issued on Monday and is due at the **start of Session 9 (Mon 1 Feb), 13:30**.",
  "**Project progress check 1 today** (last 15 minutes): each team shows its hand analysis of the base case and its first Python model in 5 minutes.",
]));
body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Every pair has a 🧮 **Check it** line: the course library function or app page that verifies your answer. Use it after you have solved the problem by hand.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Newton's Second Law for a System of Particles"));
body.push(READ("Read: §14.1A–14.1B, Applying Newton's Laws to a System; Linear and Angular Momentum (Beer); Hibbeler §13.3"));
body.push(P("Each particle i of the system feels **external** forces F_{i} (from outside the system: weight, contact with the ground, a towline from another ship) and **internal** forces f_{ij} from the other particles j of the system."));
body.push(figure("fig7_1.png", 5.6, 2.9, "Figure 7–1", "A system of three particles: internal forces come in equal and opposite pairs"));
body.push(DERIV("a system of particles", [
  { text: "Newton's second law for particle i:", eq: "d1_1" },
  { text: "Add the equations for all the particles:", eq: "d1_2" },
  { text: "Newton's third law: the internal forces come in equal and opposite pairs along the same line:", eq: "d1_3" },
  { text: "Only the external forces remain:", eq: "d1_4", num: "7–1" },
]));
body.push(gap());
body.push(P("Because each internal pair also acts along one line, their moments about any point O cancel too:"));
body.push(EQN("sysM", "7–2"));
body.push(...bullets([
  "Choosing **what is in the system** decides which forces are internal. Draw a boundary around the system and show only the forces that cross it.",
  "Internal forces cannot change the motion of the system as a whole, but they can redistribute momentum and energy among its parts.",
]));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. The Mass Centre and Its Motion"));
body.push(READ("Read: §14.1C–14.1E, Motion of the Mass Centre; Conservation of Momentum (Beer); Hibbeler §15.3"));
body.push(DERIV("motion of the mass centre", [
  { text: "Define the mass centre G of the system (m = total mass):", eq: "d2_1", num: "7–3" },
  { text: "Differentiate: the total linear momentum is m times the velocity of G:", eq: "d2_2", num: "7–4" },
  { text: "Differentiate again and use Eq. (7–1):", eq: "d2_3", num: "7–5" },
]));
body.push(gap());
body.push(P("**The mass centre moves as if it were a single particle of mass m acted on by all the external forces.** A shell that bursts in flight: its fragments scatter, but their mass centre keeps following the original parabola until a fragment lands."));
body.push(P("If the resultant external force is zero, the momentum of the system and the velocity of G do not change:"));
body.push(EQN("cons", "7–8"));
body.push(WARN("G stays put — but only if it started at rest", "A person walking on a barge in still water (no horizontal external force) cannot move the mass centre of person + barge: if the person goes forward, the barge goes back. If the system was already moving, G keeps moving at the same velocity."));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Motion of the Mass Centre"));
body.push(...pairs(1));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Angular Momentum and Kinetic Energy of a System"));
body.push(READ("Read: §14.1B and §14.2A–14.2C, Kinetic Energy; Work–Energy; Impulse–Momentum for a System (Beer); Hibbeler §15.2"));
body.push(P("The **angular momentum** of the system about a fixed point O is the sum of the moments of the particles' momenta. Its rate of change equals the moment of the external forces alone:"));
body.push(EQN("HO", "7–6"));
body.push(P("The **kinetic energy** of a system splits into a part due to the motion of G and a part due to the motion of the particles **relative to G** (velocities v_{i}′):"));
body.push(DERIV("kinetic energy of a system", [
  { text: "Write each velocity as the velocity of G plus the velocity relative to G:", eq: "d3_1" },
  { text: "Kinetic energy, T = Σ ½m_{i}v_{i}·v_{i}:", eq: "d3_2" },
  { text: "Expand:", eq: "d3_3" },
  { text: "Σ m_{i}v_{i}′ is the momentum relative to G, which is zero by definition of G:", eq: "d3_4", num: "7–9" },
]));
body.push(gap());
body.push(...bullets([
  "**Work–energy for a system:** T_{1} + U_{1→2} = T_{2}, where U includes the work of the **internal** forces (they cancel in momentum, but not in work: a spring between two bodies, friction, an explosion).",
  "**Impulse–momentum for a system:** Σm_{i}v_{i1} + ΣImp_{ext} = Σm_{i}v_{i2}. Internal impulses cancel.",
  "When the bodies end up moving together (coupling, a line snatching taut, a plastic impact), **all of T′ is lost** and the part ½mv̄² survives. This is the clearest way to see why momentum is conserved while energy is not.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Momentum and Kinetic Energy of a System"));
body.push(...pairs(2));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Energy Lost Inside a System"));
body.push(...pairs(3));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Steady Streams of Particles"));
body.push(READ("Read: §14.3A, Steady Stream of Particles (Beer); Hibbeler §15.8"));
body.push(P("A stream of fluid or bulk material flows steadily through a device (a nozzle, a vane, a pump, a conveyor). Particles enter at A with velocity v_{A} and leave at B with v_{B}, at a mass flow rate ṁ (kg/s). Apply impulse and momentum to the small mass Δm that passes through in a time Δt:"));
body.push(DERIV("steady stream", [
  { text: "Impulse–momentum for the mass Δm passing through the device in Δt:", eq: "d4_1" },
  { text: "Divide by Δt:", eq: "d4_2" },
  { text: "Let Δt → 0. ΣF is the force on the **stream**; the stream pushes the device the other way:", eq: "d4_3", num: "7–10" },
]));
body.push(gap());
body.push(...bullets([
  "Draw a **control volume** around the device and use **vector** velocities: a jet turned back has v_{B} − v_{A} of nearly twice the jet speed.",
  "Applications: the recoil of fire monitors and hoses, forces on pipe bends and turbine blades, jet engines (ṁ_{out}v_{out} − ṁ_{in}v_{in}), and conveyors and loaders that bring material up to belt speed.",
  "A belt that picks up material at rest always wastes **half** of the power it supplies: the material slips on the belt until it reaches belt speed.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Steady Streams"));
body.push(...pairs(4));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Systems Gaining or Losing Mass"));
body.push(READ("Read: §14.3B, Systems Gaining or Losing Mass (Beer); Hibbeler §15.9"));
body.push(P("A rocket ejects mass at rate ṁ with speed u **relative to the rocket**. Apply impulse and momentum to the rocket and the mass Δm it ejects in Δt (vertical flight, weight W = mg):"));
body.push(DERIV("variable mass (rocket)", [
  { text: "Momentum before, plus the impulse of the weight, equals the momentum after:", eq: "d5_1" },
  { text: "Expand and drop the second-order term Δm Δv:", eq: "d5_2" },
  { text: "Divide by Δt. ṁu is the **thrust**:", eq: "d5_3", num: "7–11" },
  { text: "With m = m_{0} − ṁt, separate the variables:", eq: "d5_4" },
  { text: "Integrate from rest:", eq: "d5_5", num: "7–12" },
]));
body.push(gap());
body.push(P("The thrust is constant, but the mass falls, so the acceleration **grows** during the burn. Lift-off needs ṁu > m_{0}g."));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Variable Mass"));
body.push(...pairs(5));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Choosing the Method and Common Mistakes"));
body.push(dataTable(["The question asks for…", "Use", "Watch out for"], [
  ["Where a system ends up, with no external force", "Mass centre does not move (Eq. 7–3)", "Measure all displacements from the same fixed origin"],
  ["Velocities after an internal event (burst, coupling, spring)", "Momentum of the system (Eq. 7–4 or 7–8)", "Vectors: resolve into components"],
  ["Energy released or lost", "T before and after; T = ½mv̄² + T′ (Eq. 7–9)", "Internal forces do work even though their impulses cancel"],
  ["Force from a jet, vane, pump or belt", "Steady stream ΣF = ṁ(v_{B} − v_{A}) (Eq. 7–10)", "The force on the device is opposite to the force on the stream"],
  ["Rocket or a body losing mass", "Thrust ṁu and Eq. (7–11), (7–12)", "u is relative to the rocket, not to the ground"],
], [3200, 3600, 3666]));
body.push(gap());
body.push(...numbered([
  "**Including internal forces in ΣF.** Draw the system boundary first; only forces that cross it count.",
  "**Assuming energy is conserved in a burst or a coupling.** Momentum is; energy usually is not (it is created by an explosion and lost in a plastic impact).",
  "**Mixing frames.** In 'walking on a barge', the person's displacement relative to the barge is not the displacement relative to the water.",
  "**Scalar stream velocities.** A jet turned through 180° changes its momentum by 2ṁv, not zero.",
]));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(...morePractice("7. More Practice"));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 7–1**", "EQ::sysF", "Internal forces cancel"],
  ["**Eq. 7–3**", "EQ::rbar", "Mass centre"],
  ["**Eq. 7–4**", "EQ::Lsys", "Linear momentum of the system"],
  ["**Eq. 7–5**", "EQ::Gmot", "G moves as a particle of mass m"],
  ["**Eq. 7–6**", "EQ::HO", "Angular momentum about a fixed point"],
  ["**Eq. 7–8**", "EQ::cons", "Conservation of momentum"],
  ["**Eq. 7–9**", "EQ::Tsys", "Kinetic energy: motion of G + motion relative to G"],
  ["**Eq. 7–10**", "EQ::stream", "Steady stream (force on the stream)"],
  ["**Eq. 7–11**", "EQ::thrust", "Variable mass; thrust ṁu"],
  ["**Eq. 7–12**", "EQ::rocket", "Vertical burn from rest"],
], [1300, 5466, 3700]));
body.push(gap());
body.push(KEY([
  "Internal forces cancel in ΣF and ΣM, so **G moves as one particle** carrying all the mass and all the external forces.",
  "No external force → **momentum conserved** and G moves at constant velocity (or stays put).",
  "Kinetic energy = ½mv̄² + T′. Internal events can change T′, never ½mv̄².",
  "Streams: ΣF = ṁ(v_{B} − v_{A}), with vectors. Rockets: thrust = ṁu.",
]));
body.push(COLABBOX("Topic07_SystemsOfParticles.ipynb", [
  "Section 1 — Burst shell: fragments and the mass centre trajectory (Illustrative Problem 7.1).",
  "Section 2 — Walking on a barge: animation with G fixed (Illustrative Problem 7.2).",
  "Section 3 — Kinetic energy split, ½mv̄² + T′, for a coupling (Pairs 7.4–7.5).",
  "Section 4 — Jet on a vane: force against turning angle (Pair 7.6).",
  "Section 5 — Rocket: v(t), a(t) and the effect of burn rate (Pair 7.8).",
  "Section 6 — Practice (Your Turn checks).",
  "Section 7 — Build it together (last 30 minutes): mass_centre(), system_momentum(), stream_force(), rocket_velocity().",
]));
body.push(NEXT("Session 9 (Mon 1 Feb) — **Topic 08: Kinematics of Rigid Bodies** (Ch. 15): translation, rotation about a fixed axis, general plane motion, instantaneous centre. Assignment 4 due at 13:30; Assignment 5 issued. Project teams on Options 4–5: velocities and accelerations start here."));
body.push(...appendix());

makeDoc(body, M, "raw.docx");
