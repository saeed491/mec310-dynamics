const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQN, PSET, figure, dataTable, gap, titleBlock, KEY, COLABBOX, NOTICE, WARN, NEXT, makeDoc } = L;

const M = {
  num: "10", title: "Plane Motion of Rigid Bodies: Energy and Momentum Methods", week: 6, session: 11,
  date: "Monday, 8 February 2027",
  sections: "§17.1 (principle of work and energy; work of forces and couples; kinetic energy in plane motion; systems; conservation of energy; power), §17.2 (impulse and momentum; systems; conservation of angular momentum) and §17.3 (eccentric impact)",
  hibbeler: "§18.1–18.5, §19.1–19.4", headerRef: "Ch. 17, §17.1–17.3",
  clo: "CLO 4 — apply energy and momentum methods to the plane motion of rigid bodies (Assignment 6, Final Exam)",
  objectives: [
    "Write the kinetic energy of a rigid body as **½mv̄² + ½Īω²**, and as ½I_{O}ω² for fixed-axis rotation or rolling.",
    "Calculate the **work of a couple** and the **power** delivered by a torque, P = Mω.",
    "Apply **work–energy** and **conservation of energy** to single rigid bodies and connected systems.",
    "Use **angular impulse and momentum**, including the angular momentum of a load on a cable about a drum axis.",
    "Apply **conservation of angular momentum** to slewing cranes and clutches, and find the energy gained or lost.",
    "Solve **eccentric impact** problems: pinned bodies, free bodies, and a wheel hitting a kerb.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Topics 05 and 06 gave two shortcuts for particles: work–energy (speeds from positions) and impulse–momentum (speeds from times and impacts). Today we extend both to rigid bodies. Each picks up a rotational term: ½Īω² in the energy, Īω in the angular momentum. This is the last new topic of the course."));
body.push(NOTICE("📋 Assessments", [
  "**Assignment 5** is due **now (13:30)**. **Assignment 6** (Topic 10, short set) is issued today and is due at the **start of Session 12 (Wed 10 Feb), 13:30**.",
  "**Session 12 (Wed 10 Feb):** project presentations (first half), then the **final exam**. Project reports are due at 13:30.",
  "Final exam scope: all topics, with emphasis on Ch. 14–17. The last 30 minutes of today are a final review.",
]));
body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "Several problems revisit Topic 09 problems by energy or momentum: compare the two solutions and notice which unknowns disappear.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Kinetic Energy of a Rigid Body"));
body.push(READ("Read: §17.1A–17.1C, Work–Energy; Work of Forces; Kinetic Energy in Plane Motion (Beer); Hibbeler §18.1"));
body.push(DERIV("kinetic energy in plane motion", [
  { text: "Sum over the particles; each velocity is v̄ plus rotation about G (Topic 08):", eq: "d1_1" },
  { text: "Expand the square:", eq: "d1_2" },
  { text: "", eq: "d1_2b" },
  { text: "Σm_{i}r_{i}′ = 0 by the definition of G:", eq: "d1_3", num: "10–1" },
]));
body.push(gap());
body.push(DERIV("fixed axis, or rolling about the contact point", [
  { text: "G moves on a circle of radius r̄ about O (or about the IC):", eq: "d2_1" },
  { text: "Parallel-axis theorem:", eq: "d2_2", num: "10–2" },
]));
body.push(gap());
body.push(P("For a body rolling without slipping use I_{C} about the contact point; for any body in general plane motion you may use the instantaneous centre in the same way."));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Work, Energy and Power"));
body.push(READ("Read: §17.1B, §17.1D–17.1F, Work of a Couple; Systems; Conservation of Energy; Power (Beer); Hibbeler §18.2–18.5"));
body.push(DERIV("work of a couple", [
  { text: "A couple M turns the body through dθ; each force moves r dθ:", eq: "d3_1" },
  { text: "Integrate:", eq: "d3_2", num: "10–3" },
]));
body.push(gap());
body.push(EQN("WE", "10–4"));
body.push(EQN("P", "10–5"));
body.push(...bullets([
  "**Forces that do no work:** a fixed pin, the normal force, and the **friction force on a body rolling without slipping** (the contact point does not move). Internal forces of an inextensible cable also do no net work on a system.",
  "For a **system**, add the kinetic energies of all its parts and link their speeds by the kinematics of Topic 08 (v = rω, the top of a rolling wheel at 2v̄, and so on).",
  "Use energy for **speeds at positions**. It cannot give accelerations or forces directly; go back to Topic 09 for those.",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Work and Energy"));
body.push(...pairs(1));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Systems and the Instantaneous Centre"));
body.push(...pairs(2));
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Power and Springs"));
body.push(...pairs(3));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. Impulse and Momentum of a Rigid Body"));
body.push(READ("Read: §17.2A–17.2B, Principle of Impulse and Momentum; Systems of Rigid Bodies (Beer); Hibbeler §19.1–19.2"));
body.push(DERIV("momentum of a rigid body", [
  { text: "The momenta of the particles reduce to a vector at G and a couple:", eq: "d4_1" },
  { text: "About a fixed axis O (G on a circle of radius r̄):", eq: "d4_2" },
  { text: "Integrate ΣM_{O} = dH_{O}/dt over the time of the motion:", eq: "d4_3", num: "10–7" },
]));
body.push(gap());
body.push(EQ("IMlin"));
body.push(EQN("IMang", "10–6"));
body.push(P("For a **system** (a drum and its load), add the angular momenta about the same fixed axis: a load moving at v on a cable at radius r contributes r(mv). Internal impulses (the cable tension) cancel."));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Angular Impulse and Momentum"));
body.push(...pairs(4));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. Conservation of Angular Momentum"));
body.push(READ("Read: §17.2C, Conservation of Angular Momentum (Beer); Hibbeler §19.3"));
body.push(EQN("consH", "10–8"));
body.push(...bullets([
  "Holds about an axis when the external forces have **no moment about it** over the time considered: a freely slewing crane, two shafts during a clutch engagement, the corner of a kerb during an impact.",
  "Kinetic energy is usually **not** conserved at the same time: it rises if internal work is done (a trolley pulling a load inwards) and falls if there is internal slip (a clutch).",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Conservation of Angular Momentum"));
body.push(...pairs(5));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. Eccentric Impact"));
body.push(READ("Read: §17.3, Eccentric Impact (Beer); Hibbeler §19.4"));
body.push(P("When bodies collide and the line of impact does not pass through both mass centres, the impact also changes their rotation. Two kinds of equation are used:"));
body.push(...numbered([
  "**Momentum**: about a fixed pin (for a pinned body), or linear and angular momentum about G (for free bodies), or about the point of contact with a kerb. Choose the point so that the unknown impulses have no moment.",
  "**Restitution** between the **contact points** along the line of impact:",
]));
body.push(EQN("ecc", "10–9"));
body.push(DERIV("a round body hitting a kerb (no rebound, no slip at P)", [
  { text: "Before: moment of mv̄ about P plus the spin Īω:", eq: "d5_1" },
  { text: "After: rotation about P:", eq: "d5_2" },
]));
body.push(gap());
body.push(WARN("Momentum through the impact, energy after it", "Kinetic energy is lost in an impact unless e = 1. Always cross the impact with momentum (and restitution), then use energy for the motion before and after it."));
body.push(DIVIDER());
body.push(PSET("Problem Set 6 · Eccentric Impact"));
body.push(...pairs(6));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Choosing the Method — the Whole Course"));
body.push(dataTable(["Given / asked for", "Method", "Topics"], [
  ["Forces ↔ accelerations, at one instant", "Newton: ΣF = mā, ΣM_{G} = Īα", "04, 09"],
  ["Speeds ↔ positions (displacements)", "Work–energy, conservation of energy", "05, 10"],
  ["Speeds ↔ times; impulsive forces", "Impulse–momentum (linear and angular)", "06, 10"],
  ["Impacts", "Momentum (choose the point!) + restitution", "06, 10"],
  ["Velocities and accelerations of linkages", "Kinematics: relative motion, IC", "08"],
  ["Several bodies", "System equations; internal forces cancel", "07, 09, 10"],
], [3600, 4300, 2566]));
body.push(gap());
body.push(...numbered([
  "**Forgetting ½Īω².** A rolling coil has a third of its kinetic energy in the spin.",
  "**Conserving energy through an impact or a clutch.** Conserve momentum there.",
  "**Conserving linear momentum for a pinned body.** The pin applies an impulse; conserve H about the pin instead.",
  "**Leaving out the load's angular momentum** r(mv) when a drum and load are treated as one system.",
]));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(...morePractice("7. More Practice"));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 10–1**", "EQ::T", "Kinetic energy in plane motion"],
  ["**Eq. 10–2**", "EQ::TO", "Fixed axis or rolling"],
  ["**Eq. 10–3**", "EQ::Ucouple", "Work of a couple"],
  ["**Eq. 10–4**", "EQ::WE", "Work–energy; conservation"],
  ["**Eq. 10–5**", "EQ::P", "Power"],
  ["**Eq. 10–6**", "EQ::IMang", "Angular impulse–momentum about G (with mv̄ for G)"],
  ["**Eq. 10–7**", "EQ::IMO", "Fixed axis O"],
  ["**Eq. 10–8**", "EQ::consH", "Conservation of angular momentum"],
  ["**Eq. 10–9**", "EQ::ecc", "Eccentric impact: restitution at the contact points"],
], [1300, 5466, 3700]));
body.push(gap());
body.push(KEY([
  "Energy: T = ½mv̄² + ½Īω²; couples do work Mθ; rolling friction and pins do no work.",
  "Momentum: mv̄ at G plus the couple Īω; about a fixed axis H_{O} = I_{O}ω.",
  "Conserve H about a point where the unknown impulses have no moment (a pin, a kerb corner, the slewing axis).",
  "Cross impacts and clutches with momentum, never with energy.",
]));
body.push(COLABBOX("Topic10_RigidBodyEnergyMomentum.ipynb", [
  "Section 1 — Race down a ramp by energy: block, sphere, cylinder, pipe (Pair 10.2).",
  "Section 2 — Falling boom with hook block: ω and tip speed against angle (Your Turn 10.3).",
  "Section 3 — Slewing crane: pulling the load in, ω and energy against radius (Illustrative Problem 10.6).",
  "Section 4 — Pendulum impact tester: the effect of e and the block mass (Illustrative Problem 10.7).",
  "Section 5 — Kerb climbing: minimum speed against kerb height for different shapes (Pair 10.8).",
  "Section 6 — Practice (Your Turn checks).",
  "Section 7 — Build it together (last 30 minutes): rigid_KE(), spin_change(), pinned_impact(), kerb_climb() — the last functions of your course library.",
]));
body.push(NEXT("Session 12 (Wed 10 Feb) — **Project presentations** (10 minutes per team) and the **Final Exam**. Assignment 6 and project reports are due at 13:30. Revise with the Summary tables of Topics 01–10 and the course app's practice quizzes."));
body.push(...appendix());

makeDoc(body, M, "raw.docx");
