const L = require("/home/claude/course/notes_lib.js");
const { pairs, morePractice, appendix } = require("/home/claude/course/pairs_lib.js");
const { DERIV } = require("/home/claude/course/board_lib.js");
const { P, H1, H2, READ, DIVIDER, bullets, numbered, EQ, EQN, PSET, figure, dataTable, gap, titleBlock, KEY, COLABBOX, NOTICE, WARN, NEXT, makeDoc } = L;

const M = {
  num: "08", title: "Kinematics of Rigid Bodies", week: 5, session: 9,
  date: "Monday, 1 February 2027",
  sections: "§15.1 (translation and rotation about a fixed axis), §15.2 (general plane motion: absolute and relative velocity), §15.3 (instantaneous centre of rotation) and §15.4 (absolute and relative acceleration); §15.5 (rotating frames) for reading",
  hibbeler: "§16.1–16.8", headerRef: "Ch. 15, §15.1–15.4",
  clo: "CLO 4 — analyse the plane kinematics of rigid bodies and mechanisms (Assignment 5, Quiz 2, Final Exam)",
  objectives: [
    "Recognise the three kinds of plane motion: **translation**, **rotation about a fixed axis** and **general plane motion**.",
    "Find the velocity and acceleration of any point of a body rotating about a fixed axis, using v = rω, a_{t} = rα and a_{n} = rω².",
    "Use the **relative-velocity** equation v_{B} = v_{A} + ω k × r_{B/A} to analyse slider-cranks, four-bars and sliding bars.",
    "Locate the **instantaneous centre** of zero velocity and use it to find velocities quickly.",
    "Use the **relative-acceleration** equation, including the normal term −ω²r_{B/A}, to find angular and linear accelerations.",
    "Apply the rolling condition v_{G} = rω, a_{G} = rα, and explain why a rolling contact point has zero velocity but not zero acceleration.",
  ],
};

const body = [...titleBlock(M)];
body.push(P("**Where we are.** Topics 01–07 treated bodies as particles, or as systems of particles that could move independently. A **rigid body** is a system whose particles keep fixed distances from each other. That one condition ties all their velocities together: once you know the motion of one point and the angular velocity, you know the motion of every point. Today is pure kinematics (no forces); in Session 10 we add the forces."));
body.push(NOTICE("📋 Assessments", [
  "**Assignment 4** is due **now (13:30)**. **Assignment 5** (Topics 08–09) is issued today and is due at the **start of Session 11 (Mon 8 Feb), 13:30**.",
  "**Quiz 2** (30 minutes, today's topic) is at the start of **Session 10 (Wed 3 Feb)**.",
  "**Project:** teams on Option 4 (slider-crank) and Option 5 (luffing linkage) can do their velocity and acceleration analysis from today; progress check 2 is in Session 10.",
]));
body.push(NOTICE("✏️ How these notes work", [
  "Each concept is followed by **problem pairs**. The **Illustrative Problem** (blue) is solved step by step in class. The **Your Turn** problem (green) uses the same method on a new situation: solve it in the working space, then compare with the full solution at the end of these notes.",
  "**Board layout.** Derivations have two columns: the derivation on the left as it goes on the board, an empty column on the right where you derive it yourself. Problem boxes have the main board on the left and a side board on the right with the **equations needed**.",
  "**Sign convention for the whole topic:** k points out of the page; **anticlockwise ω and α are positive**. Use k × i = j and k × j = −i, so k × (x i + y j) = −y i + x j.",
]));

// ---------- 1 ----------
body.push(DIVIDER());
body.push(H1("1. Three Kinds of Plane Motion"));
body.push(READ("Read: §15.1A, Translation (Beer); introduction to Ch. 15; Hibbeler §16.1–16.2"));
body.push(figure("fig8_1.png", 6.2, 2.07, "Figure 8–1", "Translation, rotation about a fixed axis, and general plane motion"));
body.push(...bullets([
  "**Translation:** every line in the body keeps its direction. All points have the same velocity and acceleration (paths may be straight or curved: a Ferris-wheel gondola translates).",
  "**Rotation about a fixed axis:** every point moves on a circle about the axis. Winch drums, propellers, pulleys and gears.",
  "**General plane motion:** anything else in the plane, which can always be seen as a **translation plus a rotation**. Connecting rods, rolling wheels, ladders, linkages.",
]));
body.push(EQ("trans"));
body.push(P("The **angular velocity ω** and **angular acceleration α** belong to the whole body, not to a point: every line drawn on the body turns at the same rate."));

// ---------- 2 ----------
body.push(DIVIDER());
body.push(H1("2. Rotation about a Fixed Axis"));
body.push(READ("Read: §15.1B–15.1C, Rotation about a Fixed Axis; Equations Defining the Rotation (Beer); Hibbeler §16.3"));
body.push(DERIV("velocity and acceleration in fixed-axis rotation", [
  { text: "A point at distance r from the axis, at angle θ:", eq: "d1_1" },
  { text: "Differentiate with r constant; ω = θ̇:", eq: "d1_2", num: "8–1" },
  { text: "Differentiate again; α = ω̇ and ṙ = ω k × r:", eq: "d1_3" },
  { text: "Use k × (k × r) = −r:", eq: "d1_4", num: "8–2" },
]));
body.push(gap());
body.push(P("The tangential part a_{t} = rα changes the speed; the normal part a_{n} = rω² points towards the axis and turns the velocity. The definitions of ω and α match those of v and a for a particle (Topic 01):"));
body.push(EQN("wdef", "8–3"));
body.push(DERIV("uniformly accelerated rotation (α constant)", [
  { text: "From α = dω/dt:", eq: "d2_1" },
  { text: "From ω = dθ/dt:", eq: "d2_2" },
  { text: "From α = ω dω/dθ:", eq: "d2_3", num: "8–4" },
]));
body.push(gap());
body.push(WARN("Use radians", "Every formula above needs θ in radians and ω in rad/s. Convert first: 1 rev = 2π rad, and n rpm = 2πn/60 rad/s. A belt, rope or rack that does not slip moves with the **tangential** motion of the rim: v = rω and a = rα, never rω²."));
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Rotation about a Fixed Axis"));
body.push(...pairs(1));

// ---------- 3 ----------
body.push(DIVIDER());
body.push(H1("3. General Plane Motion: Relative Velocity"));
body.push(READ("Read: §15.2A–15.2B, Absolute and Relative Velocity in Plane Motion (Beer); Hibbeler §16.4–16.5"));
body.push(P("Pick a reference point A whose velocity you know. Seen from a frame translating with A, point B of the same rigid body moves on a circle about A, because AB has a fixed length."));
body.push(DERIV("relative velocity in a rigid body", [
  { text: "Position of B:", eq: "d3_1" },
  { text: "Differentiate:", eq: "d3_2" },
  { text: "r_{B/A} has fixed length and turns at the body's ω, exactly as in fixed-axis rotation:", eq: "d3_3" },
  { text: "Hence:", eq: "d3_4", num: "8–5" },
]));
body.push(gap());
body.push(figure("fig8_2.png", 5.6, 2.9, "Figure 8–2", "Slider-crank: A moves on a circle, B along the guide, AB in general plane motion"));
body.push(P("**Method.** (1) Choose A with known velocity (a pin on a crank, the centre of a wheel). (2) Write r_{B/A} in components. (3) Write what you know about v_{B}: usually its **direction** (along a guide, perpendicular to a rocker). (4) Eq. (8–5) gives two scalar equations, enough for two unknowns, typically ω and the size of v_{B}."));
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Relative Velocity"));
body.push(...pairs(2));

// ---------- 4 ----------
body.push(DIVIDER());
body.push(H1("4. The Instantaneous Centre of Rotation"));
body.push(READ("Read: §15.3, Instantaneous Center of Rotation in Plane Motion (Beer); Hibbeler §16.6"));
body.push(P("At any instant, a body in general plane motion has velocities **as if** it were rotating about one point I, the instantaneous centre (IC). I is found where the perpendiculars to two known velocity directions meet:"));
body.push(EQN("ic", "8–7"));
body.push(figure("fig8_3.png", 5.4, 2.9, "Figure 8–3", "Locating the instantaneous centre from two velocity directions"));
body.push(...bullets([
  "If two perpendiculars are **parallel**, I is at infinity: the body translates at that instant (ω = 0). A slider-crank at θ = 90° is an example.",
  "A wheel that **rolls without slipping** has its IC at the contact point: v_{G} = rω, and the top of the wheel moves at 2v_{G}.",
  "I is only for **velocities**. It moves from instant to instant, and in general its acceleration is not zero, so never take moments of accelerations about I.",
]));
body.push(DERIV("rolling without slipping", [
  { text: "No slip: the contact point C is at rest, so it is the IC:", eq: "d5_1" },
  { text: "With |r_{G/C}| = r, and G moving parallel to the ground:", eq: "d5_2", num: "8–8" },
]));
body.push(gap());
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Instantaneous Centre"));
body.push(...pairs(3));

// ---------- 5 ----------
body.push(DIVIDER());
body.push(H1("5. General Plane Motion: Relative Acceleration"));
body.push(READ("Read: §15.4A–15.4B, Absolute and Relative Acceleration in Plane Motion (Beer); Hibbeler §16.7"));
body.push(DERIV("relative acceleration in a rigid body", [
  { text: "Differentiate Eq. (8–5):", eq: "d4_1" },
  { text: "The last term, with ṙ_{B/A} = ω k × r_{B/A}:", eq: "d4_2" },
  { text: "Hence:", eq: "d4_3", num: "8–6" },
]));
body.push(gap());
body.push(...bullets([
  "Relative to A, B moves on a circle: a **tangential** part α k × r_{B/A} and a **normal** part −ω²r_{B/A} directed from B towards A.",
  "Solve the **velocity** problem first: the normal terms need every ω.",
  "Eq. (8–6) again gives two scalar equations, usually for α and the size of a_{B} (whose direction is known from a guide).",
]));
body.push(DIVIDER());
body.push(PSET("Problem Set 4 · Relative Acceleration"));
body.push(...pairs(4));

// ---------- 6 ----------
body.push(DIVIDER());
body.push(H1("6. Rolling Bodies and Gears: Accelerations"));
body.push(READ("Read: §15.4 Sample Problems on rolling (Beer); Hibbeler §16.7"));
body.push(DERIV("acceleration of the contact point", [
  { text: "Apply Eq. (8–6) from G to C, with a_{G} = rα along the ground:", eq: "d5_3" },
  { text: "The tangential terms cancel (a_{G} + α k × r_{C/G} = 0); only the normal term is left:", eq: "d5_4" },
]));
body.push(gap());
body.push(P("The same reasoning covers a **planet gear** rolling round a fixed sun gear: the contact tooth is the planet's IC, so ω_{planet} = v_{A}/r_{planet}, but the tooth accelerates towards the planet centre. Slewing drives, winch gearboxes and differentials all work this way."));
body.push(DIVIDER());
body.push(PSET("Problem Set 5 · Rolling and Gears"));
body.push(...pairs(5));

// ---------- 7 ----------
body.push(DIVIDER());
body.push(H1("7. Choosing the Method and Common Mistakes"));
body.push(dataTable(["The question asks for…", "Use", "Watch out for"], [
  ["Speeds, accelerations of a drum, pulley or gear", "v = rω, a_{t} = rα, a_{n} = rω² (8–1, 8–2); α constant: (8–4)", "rpm → rad/s; ropes and belts take rα, not rω²"],
  ["ω of a link, velocity of a slider", "Relative velocity (8–5) or the IC (8–7)", "Write the known direction of v_{B} before solving"],
  ["Quick velocities of several points", "Instantaneous centre", "IC at infinity → ω = 0"],
  ["α of a link, acceleration of a slider", "Relative acceleration (8–6) after the velocity solution", "Don't forget −ω²r_{B/A}; never use the IC for accelerations"],
  ["Rolling wheels, gears, reels", "v_{G} = rω, a_{G} = rα (8–8)", "The contact point has a = rω² towards the centre"],
], [3200, 3600, 3666]));
body.push(gap());
body.push(...numbered([
  "**Degrees and rpm in the formulas.** Convert to rad and rad/s first.",
  "**Getting the sense of ω wrong.** Keep k out of the page and let the sign of the answer tell you: negative = clockwise.",
  "**Using the IC for accelerations.** The IC has zero velocity, not zero acceleration.",
  "**Cross products in the wrong order.** It is ω k × r, and k × (x i + y j) = −y i + x j.",
  "**Treating a sliding collar on a rotating rod as a rigid-body point.** That needs a rotating frame and the Coriolis term 2Ω × v (§15.5, below).",
]));
body.push(P("**For reading (§15.5).** When a point P moves **relative** to a rotating body (a collar on a turning rod, a trolley on a slewing jib), its acceleration is"));
body.push(EQN("cor", "8–9"));
body.push(P("where a_{P′} is the acceleration of the body's point that coincides with P, a_{P/F} is the acceleration relative to the body, and 2Ω × v_{P/F} is the **Coriolis** acceleration. More Practice M8.5 is an example."));

// ---------- 8 ----------
body.push(DIVIDER());
body.push(...morePractice("8. More Practice"));

// ---------- 9 ----------
body.push(DIVIDER());
body.push(H1("9. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 8–1**", "EQ::rotv", "Fixed axis: velocity"],
  ["**Eq. 8–2**", "EQ::rota", "Fixed axis: tangential and normal acceleration"],
  ["**Eq. 8–3**", "EQ::wdef", "Angular velocity and acceleration"],
  ["**Eq. 8–4**", "EQ::consta", "Constant α"],
  ["**Eq. 8–5**", "EQ::relv", "Relative velocity, two points of one body"],
  ["**Eq. 8–6**", "EQ::rela", "Relative acceleration"],
  ["**Eq. 8–7**", "EQ::ic", "Instantaneous centre I"],
  ["**Eq. 8–8**", "EQ::roll", "Rolling without slipping"],
  ["**Eq. 8–9**", "EQ::cor", "Rotating frame (reading)"],
], [1300, 5466, 3700]));
body.push(gap());
body.push(KEY([
  "A rigid body has **one ω and one α**; every point's motion follows from one known point plus ω and α.",
  "v_{B} = v_{A} + ω k × r_{B/A}; a_{B} = a_{A} + α k × r_{B/A} − ω²r_{B/A}. Two scalar equations each.",
  "The instantaneous centre gives velocities fast; it is never used for accelerations.",
  "Rolling without slip: v_{G} = rω, a_{G} = rα, and the contact point accelerates at rω² towards G.",
]));
body.push(COLABBOX("Topic08_RigidBodyKinematics.ipynb", [
  "Section 1 — Winch drum with constant α: ω(t), revolutions, rim acceleration (Illustrative Problem 8.1).",
  "Section 2 — Slider-crank over one revolution: ω_{AB}, v_{B} and a_{B} against θ (Pairs 8.3, 8.6).",
  "Section 3 — Four-bar linkage with its instantaneous centre drawn live (Illustrative Problem 8.5).",
  "Section 4 — Rolling wheel: velocity field and the cycloid traced by a rim point (Pairs 8.4, 8.7).",
  "Section 5 — Planetary gear: planet speed and contact-tooth acceleration (Pair 8.8).",
  "Section 6 — Practice (Your Turn checks).",
  "Section 7 — Build it together (last 30 minutes): rotation_point(), rel_velocity(), rel_acceleration(), slider_crank().",
]));
body.push(NEXT("Session 10 (Wed 3 Feb) — **Quiz 2** (first 30 minutes, Topic 08), then **Topic 09: Plane Motion of Rigid Bodies — Forces and Accelerations** (Ch. 16): mass moment of inertia, ΣF = mā, ΣM_{G} = Īα. Project progress check 2 in the last 15 minutes."));
body.push(...appendix());

makeDoc(body, M, "raw.docx");
