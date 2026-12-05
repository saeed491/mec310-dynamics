const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun, Header, Footer,
  AlignmentType, WidthType, ShadingType, BorderStyle, LevelFormat, PageNumber, TabStopType,
  VerticalAlign, PageBreak, TableLayoutType,
} = require("docx");

const NAVY = "1F3864", BLUE = "2E5D9B", LINK = "0070C0", GREY = "404040", LGREY = "767676";
const EX_FILL = "EBF3FB", PR_FILL = "F0F7EE", KC_FILL = "F2F2F2", GREEN = "2D6A1F", GBORDER = "00B050";
const FONT = "Calibri";
const W = 10466; // A4 width minus 2 x 0.5" margins

// ---------- inline text helpers ----------
// **bold**, *italic*, and _{sub} / ^{sup} markers
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\})/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const tok = m[0];
    if (tok.startsWith("**")) out.push(new TextRun({ text: tok.slice(2, -2), bold: true, font: FONT, ...base }));
    else if (tok.startsWith("*")) out.push(new TextRun({ text: tok.slice(1, -1), italics: true, font: FONT, ...base }));
    else if (tok.startsWith("_{")) out.push(new TextRun({ text: tok.slice(2, -1), subScript: true, font: FONT, ...base }));
    else out.push(new TextRun({ text: tok.slice(2, -1), superScript: true, font: FONT, ...base }));
    last = m.index + tok.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (text, opts = {}, base = {}) =>
  new Paragraph({ children: runs(text, base), spacing: { after: 100, line: 276 }, ...opts });
const blank = () => new Paragraph({ children: [new TextRun("")], spacing: { after: 0 } });

const H1 = (text) => new Paragraph({
  children: [new TextRun({ text, bold: true, color: NAVY, size: 28, font: FONT })],
  spacing: { before: 280, after: 80 }, keepNext: true,
});
const H2 = (text) => new Paragraph({
  children: [new TextRun({ text, bold: true, color: BLUE, size: 24, font: FONT })],
  spacing: { before: 200, after: 80 }, keepNext: true,
});
const READ = (text) => new Paragraph({
  children: [new TextRun({ text: "📖 " + text, italics: true, color: LINK, size: 20, font: FONT })],
  spacing: { after: 120 }, keepNext: true,
});
const DIVIDER = () => new Paragraph({
  children: [new TextRun("")], spacing: { before: 120, after: 120 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "BBBBBB", space: 1 } },
});

// lists
let listInstance = 0;
const bullets = (items, level = 0) => items.map((t) => new Paragraph({
  children: runs(t), numbering: { reference: "bul", level }, spacing: { after: 60, line: 276 },
}));
const numbered = (items) => {
  listInstance += 1;
  const inst = listInstance;
  return items.map((t) => new Paragraph({
    children: runs(t), numbering: { reference: "num", level: 0, instance: inst }, spacing: { after: 60, line: 276 },
  }));
};

// equations: placeholder runs replaced by OMML afterwards
const eqRun = (key) => new TextRun({ text: `EQ::${key}`, font: FONT });
const EQ = (key, opts = {}) => new Paragraph({ children: [eqRun(key)], alignment: AlignmentType.CENTER, spacing: { before: 60, after: 100 }, ...opts });
const EQL = (key) => new Paragraph({ children: [eqRun(key)], indent: { left: 400 }, spacing: { before: 40, after: 80 } });
const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
function EQN(key, num) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W - 1500, 1500], borders: noBorders,
    rows: [new TableRow({ children: [
      new TableCell({ width: { size: W - 1500, type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ children: [eqRun(key)], alignment: AlignmentType.CENTER, spacing: { before: 60, after: 60 } })] }),
      new TableCell({ width: { size: 1500, type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ children: [new TextRun({ text: `(${num})`, bold: true, font: FONT })], alignment: AlignmentType.RIGHT })] }),
    ] })],
  });
}

// boxes
const cellB = (color, size = 6) => ({ style: BorderStyle.SINGLE, size, color });
const allB = (c, s) => ({ top: cellB(c, s), bottom: cellB(c, s), left: cellB(c, s), right: cellB(c, s) });
const margins = { top: 120, bottom: 120, left: 180, right: 180 };

function stripeBox(children, stripe, fill, border) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [160, W - 160],
    rows: [new TableRow({ children: [
      new TableCell({ width: { size: 160, type: WidthType.DXA }, shading: { fill: stripe, type: ShadingType.CLEAR, color: "auto" },
        borders: allB(stripe, 4), children: [new Paragraph("")] }),
      new TableCell({ width: { size: W - 160, type: WidthType.DXA }, shading: { fill, type: ShadingType.CLEAR, color: "auto" },
        borders: allB(border, 4), margins, children }),
    ] })],
  });
}
function plainBox(children, fill, border, size = 6) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA },
      shading: { fill, type: ShadingType.CLEAR, color: "auto" }, borders: allB(border, size), margins, children })] })],
  });
}
const exampleTitle = (num, title) => new Paragraph({ keepNext: true, spacing: { after: 100 }, children: [
  new TextRun({ text: `Example ${num}  `, bold: true, color: NAVY, size: 23, font: FONT }),
  new TextRun({ text: title, bold: true, color: NAVY, size: 23, font: FONT }),
  new TextRun({ text: "  (Instructor)", italics: true, color: LGREY, size: 20, font: FONT })] });
const practiceTitle = (num, title) => new Paragraph({ keepNext: true, spacing: { after: 100 }, children: [
  new TextRun({ text: `Practice ${num}  `, bold: true, color: GREEN, size: 23, font: FONT }),
  new TextRun({ text: title, bold: true, color: GREEN, size: 23, font: FONT }),
  new TextRun({ text: "  (Your turn)", italics: true, color: LGREY, size: 20, font: FONT })] });
const STEP = (t) => new Paragraph({ children: [new TextRun({ text: t, bold: true, color: BLUE, font: FONT })], spacing: { before: 100, after: 40 }, keepNext: true });
const space = (n) => Array.from({ length: n }, () => new Paragraph({ children: [new TextRun("")], spacing: { after: 160 } }));
const PSET = (t) => new Paragraph({ children: [new TextRun({ text: t, bold: true, color: NAVY, size: 26, font: FONT })], spacing: { before: 200, after: 120 }, keepNext: true });

// figures
function figure(file, wIn, hIn, label, desc) {
  const img = fs.readFileSync(file);
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({ width: { size: W, type: WidthType.DXA }, borders: allB("BBBBBB", 4), margins,
      children: [
        new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: img, transformation: { width: wIn * 96, height: hIn * 96 },
          altText: { title: label, description: desc, name: label } })] }),
        new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 0 }, children: [new TextRun({ text: label, bold: true, font: FONT, size: 20 })] }),
        new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: desc, italics: true, font: FONT, size: 20, color: GREY })] }),
      ] })] })],
  });
}

// data tables
function dataTable(header, rows, widths, opts = {}) {
  const total = widths.reduce((a, b) => a + b, 0);
  const mk = (txt, isHead, i, r) => new TableCell({
    width: { size: widths[i], type: WidthType.DXA },
    shading: { fill: isHead ? NAVY : (r % 2 ? "F7F9FC" : "FFFFFF"), type: ShadingType.CLEAR, color: "auto" },
    borders: allB("BFBFBF", 4), margins: { top: 60, bottom: 60, left: 100, right: 100 },
    verticalAlign: VerticalAlign.CENTER,
    children: [txt.startsWith("EQ::")
      ? new Paragraph({ children: [eqRun(txt.slice(4))] })
      : new Paragraph({ children: runs(txt, isHead ? { bold: true, color: "FFFFFF", size: 20 } : { size: 20 }), spacing: { after: 0 } })],
  });
  return new Table({
    width: { size: total, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: header.map((h, i) => mk(h, true, i, 0)) }),
      ...rows.map((row, r) => new TableRow({ cantSplit: true, children: row.map((c, i) => mk(c, false, i, r)) }))],
  });
}
const gap = () => new Paragraph({ children: [new TextRun("")], spacing: { after: 80 } });

// =====================================================================
const body = [];

// Title block
body.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: NAVY, space: 4 } }, spacing: { after: 20 },
  children: [new TextRun({ text: "MEC 310 — Dynamics", bold: true, color: NAVY, size: 30, font: FONT })] }));
body.push(new Paragraph({ spacing: { before: 80, after: 120 },
  children: [new TextRun({ text: "TOPIC 01: Introduction to Dynamics — Week 1, Session 1", bold: true, color: BLUE, size: 28, font: FONT })] }));
body.push(P("**Monday, 4 January 2027  ·  13:30–17:25**  (break 15:20–15:30; Colab build 16:55–17:25)", {}, { color: NAVY }));
body.push(P("Textbook reference: *Beer, Johnston & Cornwell, Vector Mechanics for Engineers: Dynamics, 12th Ed. (McGraw Hill, 2024)*"));
body.push(P("Sections covered: **Chapter 11 introduction and §11.1A (Position, Velocity and Acceleration)**. Alternative reading: *Hibbeler, Engineering Mechanics: Dynamics, 15th Ed.*, §12.1–12.2."));
body.push(P("Course learning outcome supported: **CLO 1** — solve kinematics of particles and use Newton's laws to find the forces acting on particles (Quiz 1, Final Exam Q1)."));
body.push(new Paragraph({ children: [new TextRun({ text: "By the end of this session you should be able to:", bold: true, font: FONT })], spacing: { before: 120, after: 60 } }));
body.push(...numbered([
  "Explain what dynamics studies and distinguish **kinematics** from **kinetics**.",
  "Decide when a body can be modelled as a **particle** and when it must be treated as a **rigid body**.",
  "State Newton's three laws and the law of gravitation, and calculate weight from mass (Eqs. 1–1 to 1–3).",
  "Work consistently in SI and US customary units and check any equation for **dimensional homogeneity**.",
  "Define position, displacement, distance travelled, velocity and acceleration, and relate them by differentiation and integration (Eqs. 1–4 to 1–6).",
  "Read and sketch x–t, v–t and a–t graphs, using slopes and areas.",
  "Apply a systematic four-step method to introductory dynamics problems.",
]));

// ---------- Section 1 ----------
body.push(DIVIDER());
body.push(H1("1. What Is Dynamics?"));
body.push(READ("Read: Chapter 11 introduction (Beer); Hibbeler §12.1"));
body.push(P("**Dynamics** is the branch of mechanics that deals with bodies in **accelerated motion**. In Statics (CIV 201) the resultant force on a body was zero, so it stayed at rest or moved at constant velocity. Dynamics removes that restriction: the resultant force is no longer zero, and the body accelerates."));
body.push(P("Galileo (1564–1642) made the first careful experiments on falling bodies and pendulums. Isaac Newton (1642–1727) then stated the laws of motion and universal gravitation. Because accurate measurement of time was needed, dynamics developed much later than statics."));
body.push(figure("fig1_1.png", 6.6, 2.75, "Figure 1–1", "The branches of mechanics; MEC 310 is the study of dynamics"));
body.push(gap());
body.push(H2("1.1 Kinematics and Kinetics"));
body.push(P("Dynamics has two parts, and kinematics always comes first: you cannot apply ΣF = ma until you can describe **a**."));
body.push(...bullets([
  "**Kinematics** — the *geometry of motion*. It relates position, velocity, acceleration and time **without** reference to the forces that cause the motion. *Example:* a car accelerates from rest to 100 km/h in 8 s; how far does it travel?",
  "**Kinetics** — the *causes of motion*. It relates the forces on a body to its mass and motion. *Example:* what traction force must the tyres supply for that acceleration?",
]));
body.push(H2("1.2 Particle or Rigid Body?"));
body.push(P("These are **modelling choices**, not properties of the object:"));
body.push(...bullets([
  "A **particle** has mass but negligible size and shape. Use it when the body's rotation does not affect the question — a satellite in orbit, a car on a long highway, a projectile.",
  "A **rigid body** has size and shape, and the distance between any two of its points never changes. Use it when rotation matters — a connecting rod, a gear, a ship rolling in waves, a turbine rotor.",
]));
body.push(P("The same object can be either. An aircraft is a particle when computing its flight path from Abu Dhabi to London, and a rigid body when studying its pitching motion on landing."));
body.push(H2("1.3 Course Map — 6-Week Intensive Semester"));
body.push(P("The course runs over **6 weeks**, with two 3.5-hour sessions per week (12 sessions): **10 teaching sessions**, one midterm session and one session for project presentations and the final exam. Each teaching session is 3 hours of lecture followed by a 30-minute hands-on **Colab build**, in which we write Python functions together for that session's topic."));
body.push(dataTable(["Week", "Session 1", "Session 2", "Chapter"], [
  ["1", "S1 · T01 Introduction to dynamics", "S2 · T02 Rectilinear motion; several particles", "11"],
  ["2", "S3 · T03 Curvilinear motion", "S4 · T04 Newton's second law (Quiz 1)", "11–12"],
  ["3", "S5 · T05 Work and energy", "S6 · T06 Impulse, momentum and impact", "13"],
  ["4", "S7 · Midterm exam (Ch. 11–13); project launch", "S8 · T07 Systems of particles", "14"],
  ["5", "S9 · T08 Kinematics of rigid bodies", "S10 · T09 Rigid bodies: forces and accelerations (Quiz 2)", "15–16"],
  ["6", "S11 · T10 Rigid bodies: energy and momentum", "S12 · Project presentations and final exam", "17"],
], [900, 4083, 4083, 1400]));
body.push(gap());
body.push(P("Dynamics is used wherever things move: vehicle braking and suspension, quay cranes and container handling, ship motion and mooring loads, rotating machinery (pumps, compressors, gas turbines), robots and mechanisms, aircraft and rocket trajectories, and structural vibration."));

// ---------- Section 2 ----------
body.push(DIVIDER());
body.push(H1("2. Fundamental Concepts and Newton's Laws"));
body.push(READ("Review: Beer & Johnston, Statics, Chapter 1 (fundamental concepts and principles)"));
body.push(P("Four basic quantities underpin all of mechanics:"));
body.push(...bullets([
  "**Space** — the region in which bodies move; positions are measured from a chosen origin along chosen axes.",
  "**Time** — the order and duration of events. In dynamics, time is the independent variable.",
  "**Mass** — a measure of a body's resistance to a change in velocity (its *inertia*). A scalar that does not depend on location.",
  "**Force** — the action of one body on another, by contact or at a distance (gravity, magnetism). A vector.",
]));
body.push(P("In Newtonian mechanics, space, time and mass are **absolute** and independent. Force is not independent: it is defined through Newton's second law. This model is accurate for speeds far below the speed of light and for bodies much larger than atoms."));
body.push(H2("2.1 Newton's Three Laws of Motion"));
body.push(P("**First law (inertia).** A particle at rest stays at rest, and a particle in motion keeps moving in a straight line at constant speed, unless an unbalanced force acts on it."));
body.push(P("**Second law.** A particle acted on by an unbalanced force accelerates in the direction of that force, with a magnitude proportional to the force:"));
body.push(EQN("newton2", "1–1"));
body.push(P("This is the central equation of the course. It is valid only when acceleration is measured in a **Newtonian (inertial) frame of reference** — one that is fixed or translates at constant velocity. For most engineering problems, axes fixed to the Earth are accurate enough."));
body.push(P("**Third law (action–reaction).** The forces of action and reaction between two bodies in contact have the same magnitude and line of action, and opposite sense. This is why every free-body diagram must isolate *one* body."));
body.push(H2("2.2 Newton's Law of Gravitation and Weight"));
body.push(P("Two particles of mass M and m, a distance r apart, attract each other with a force"));
body.push(EQN("grav", "1–2"));
body.push(EQ("Gval"));
body.push(P("At the Earth's surface (M = Earth's mass, r = Earth's radius R) this force is the **weight** of the body:"));
body.push(EQN("weight", "1–3"));
body.push(P("g varies slightly with latitude and altitude, from about 9.78 m/s² at the equator to 9.83 m/s² at the poles. Use **9.81 m/s²** unless the problem states otherwise."));
body.push(plainBox([
  new Paragraph({ children: [new TextRun({ text: "⚠ Mass is not weight", bold: true, color: "C00000", font: FONT })], spacing: { after: 60 } }),
  P("A 70 kg engineer has a mass of 70 kg on Earth and on the Moon. Their weight is 70 × 9.81 = 687 N on Earth, but only about 70 × 1.62 = 113 N on the Moon. Mass is in **kg**; weight is a force in **N**. Never write \"a 500 N mass\".", { spacing: { after: 0 } }),
], "FFF4F4", "E6B8B7"));

// ---------- Section 3 ----------
body.push(DIVIDER());
body.push(H1("3. Units and Dimensional Homogeneity"));
body.push(READ("Review: Beer & Johnston, Statics, Chapter 1 (systems of units, numerical accuracy)"));
body.push(P("Three of the four basic quantities are chosen as **base units**. The fourth is **derived** from Eq. (1–1), so that ΣF = ma holds without a conversion constant."));
body.push(dataTable(["Quantity", "SI unit", "US customary unit"], [
  ["Length", "metre (m) — base", "foot (ft) — base"],
  ["Time", "second (s) — base", "second (s) — base"],
  ["Mass", "kilogram (kg) — base", "slug = lb·s²/ft — derived"],
  ["Force", "newton, N = kg·m/s² — derived", "pound (lb) — base"],
  ["Velocity", "m/s", "ft/s"],
  ["Acceleration", "m/s²", "ft/s²"],
  ["Standard g", "9.81 m/s²", "32.2 ft/s²"],
], [2600, 3933, 3933]));
body.push(gap());
body.push(EQ("newton_unit"));
body.push(EQ("slug"));
body.push(P("SI is an **absolute** system: mass is a base unit, so the units do not depend on where measurements are taken. US customary is a **gravitational** system: force is a base unit, so mass must be found from m = W/g."));
body.push(H2("3.1 Useful Conversions and Prefixes"));
body.push(dataTable(["Quantity", "Conversion"], [
  ["Length", "1 ft = 0.3048 m;  1 in = 25.4 mm;  1 mi = 1.609 km"],
  ["Force", "1 lb = 4.448 N;  1 kip = 1000 lb = 4.448 kN"],
  ["Mass", "1 slug = 14.59 kg;  1 lb (mass) = 0.4536 kg"],
  ["Speed", "1 km/h = 0.2778 m/s;  1 mi/h = 1.467 ft/s;  1 knot = 0.5144 m/s"],
], [2000, 8466]));
body.push(gap());
body.push(P("SI prefixes used most often: **k** (10³), **M** (10⁶), **G** (10⁹), **m** (10⁻³), **μ** (10⁻⁶). Write 5 kN, not 5 KN."));
body.push(H2("3.2 Dimensional Homogeneity"));
body.push(P("Every term in a physical equation must have the same dimensions. Writing [L] for length, [T] for time and [M] for mass:"));
body.push(EQ("dimcheck"));
body.push(P("Every term is a length, so the equation is homogeneous. A homogeneous equation can still be wrong (the factor ½ is not checked), but a non-homogeneous equation is **certainly** wrong. Check dimensions before you substitute numbers."));
body.push(H2("3.3 Numerical Accuracy"));
body.push(P("An answer cannot be more accurate than the data. Engineering data are rarely known better than about 0.2%, so this course follows the textbook convention:"));
body.push(...bullets([
  "Give **four significant figures** for numbers beginning with 1, and **three** otherwise (e.g. 1.536 m, 45.3 N, 0.872 s).",
  "Keep full calculator precision in intermediate steps; round only the final answer.",
  "State the units with every answer.",
]));

// ---------- Problem Set 1 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 1 · Units, Weight and Newton's Second Law"));
body.push(stripeBox([
  exampleTitle("1.1", "Container Lifted by a Quay Crane"),
  P("A loaded 20 ft shipping container has a mass of 24 000 kg. Determine:"),
  P("(a) its weight in kN and in lb;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(b) the cable tension when the crane lifts it with an upward acceleration of 0.50 m/s².", { indent: { left: 300 } }),
  new Paragraph({ children: [new TextRun({ text: "Solution:", bold: true, font: FONT })], spacing: { before: 80, after: 40 } }),
  STEP("Step 1 — Weight (Eq. 1–3):"),
  EQL("e11a"), EQL("e11b"),
  STEP("Step 2 — Model: particle; draw the free-body and kinetic diagrams (Figure 1–3). Take up as positive."),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync("fig1_3.png"), transformation: { width: 3.9 * 96, height: 2.17 * 96 },
    altText: { title: "Figure 1–3", description: "Free-body and kinetic diagrams of the container", name: "fig13" } })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, children: [new TextRun({ text: "Figure 1–3 ", bold: true, size: 20, font: FONT }), new TextRun({ text: "Free-body diagram = kinetic diagram for the container", italics: true, size: 20, color: GREY, font: FONT })] }),
  STEP("Step 3 — Newton's second law (Eq. 1–1):"),
  EQL("e11c"), EQL("e11d"),
  STEP("Step 4 — Reflect:"),
  EQL("e11e"),
  P("Check: T > W, as it must be for an upward acceleration ✓. The cable carries 5% more than the static weight while the load accelerates — this is why crane ratings include a **dynamic factor**.", { spacing: { after: 0 } }),
], BLUE, EX_FILL, "BDD7EE"));
body.push(gap());
body.push(plainBox([
  practiceTitle("1.2", "Weight, Units and Cable Tension"),
  P("(a) A car has a mass of 1500 kg. Find its weight in kN and in lb."),
  P("(b) Convert a highway speed of 120 km/h to m/s and to ft/s."),
  P("(c) A linear spring obeys F = kx. Give the units of k in SI and US units. Is the equation x = v_{0}t + at³ dimensionally homogeneous?"),
  P("(d) A crane lowers a 2000 kg load. Near the ground the load slows down at 1.2 m/s². Find the cable tension. *(Hint: which way does a point?)*"),
  new Paragraph({ children: [new TextRun({ text: "Solution space:", bold: true, font: FONT })], spacing: { before: 100 } }),
  ...space(7),
], PR_FILL, GBORDER));

// ---------- Section 4 ----------
body.push(DIVIDER());
body.push(H1("4. Mathematical Toolkit"));
body.push(READ("Review: MTT 204 calculus notes; Beer & Johnston, Statics, Chapters 2–3 (vectors)"));
body.push(P("Dynamics relies heavily on two mathematical tools: **vectors** and **calculus**. Both are reviewed briefly here."));
body.push(H2("4.1 Vectors"));
body.push(P("A vector has magnitude, direction and sense. In Cartesian components:"));
body.push(EQ("vecA"));
body.push(...bullets([
  "**Addition** — add the components. **Unit vector** — λ = A/|A|.",
  "**Dot product** (a scalar; used for work and for projections):",
]));
body.push(EQ("dot"));
body.push(...bullets(["**Cross product** (a vector; used for moments, angular velocity and angular momentum):"]));
body.push(EQ("cross"));
body.push(...bullets(["**Derivative of a vector** — when i, j, k are fixed in direction, differentiate each component:"]));
body.push(EQ("vecderiv"));
body.push(P("When the unit vectors rotate (normal–tangential and polar coordinates, Session 3), extra terms appear. This is a major idea later in the course."));
body.push(H2("4.2 Calculus"));
body.push(P("The derivatives and integrals that appear most often:"));
body.push(dataTable(["f(t)", "df/dt", "∫ f dt"], [
  ["tⁿ", "n tⁿ⁻¹", "tⁿ⁺¹/(n+1) + C,  n ≠ −1"],
  ["e^{kt}", "k e^{kt}", "e^{kt}/k + C"],
  ["sin ωt", "ω cos ωt", "−cos(ωt)/ω + C"],
  ["cos ωt", "−ω sin ωt", "sin(ωt)/ω + C"],
  ["1/t", "−1/t²", "ln|t| + C"],
].map((r) => r.map((c) => c.replace(/e\^\{kt\}/g, "e^{kt}"))), [3000, 3000, 4466]));
body.push(gap());
body.push(P("**Chain rule — the key identity for kinematics.** If a quantity depends on position x, and x depends on time t:"));
body.push(EQ("chain"));
body.push(P("This lets us solve problems in which the acceleration is a function of position, a(x) — springs and gravitational fields, for example. It is used heavily in Session 2."));
body.push(P("**Definite integrals and initial conditions.** Integrating between known limits removes the constant C. If v = dx/dt and x = x_{0} at t = 0:"));
body.push(EQ("defint"));
body.push(P("**Dot notation:** ẋ = dx/dt and ẍ = d²x/dt². Both Beer and Hibbeler use it."));

// ---------- Section 5 ----------
body.push(DIVIDER());
body.push(H1("5. Position, Velocity and Acceleration of a Particle"));
body.push(READ("Read: §11.1A, Position, Velocity and Acceleration (Beer); Hibbeler §12.2"));
body.push(P("A particle moving along a straight line is in **rectilinear motion**. Its position at any instant is fully described by one coordinate x, measured from a fixed origin O on the line."));
body.push(figure("fig1_2.png", 6.4, 1.55, "Figure 1–2", "Position coordinate x and displacement Δx of a particle on a straight line"));
body.push(gap());
body.push(H2("5.1 Position, Displacement and Distance"));
body.push(...bullets([
  "**Position coordinate x(t)** — the signed distance from O. Choose a positive direction and keep it for the whole problem.",
  "**Displacement** — the change in position. It is signed and depends only on the start and end points:",
]));
body.push(EQ("disp"));
body.push(...bullets([
  "**Total distance travelled** — the sum of the magnitudes of the displacements over each interval in which the particle moves in one direction. Always positive, and larger than |Δx| whenever the particle reverses.",
]));
body.push(P("To find the total distance, first find every instant where v = 0 (the **reversal points**), then add |Δx| for each sub-interval."));
body.push(H2("5.2 Velocity"));
body.push(P("The **average velocity** over a time interval Δt is"));
body.push(EQ("vavg"));
body.push(P("The **instantaneous velocity** is its limit as Δt → 0:"));
body.push(EQN("vel", "1–4"));
body.push(P("v > 0 means the particle moves in the +x direction; v < 0 means it moves in the −x direction. **Speed** is |v|. Average speed = total distance ÷ time, which differs from |average velocity| when the particle reverses."));
body.push(H2("5.3 Acceleration"));
body.push(EQN("acc", "1–5"));
body.push(P("Using the chain rule (Section 4.2), acceleration can also be written in terms of position:"));
body.push(EQN("accx", "1–6"));
body.push(plainBox([
  new Paragraph({ children: [new TextRun({ text: "⚠ The sign of a is not \"speeding up\" or \"slowing down\"", bold: true, color: "C00000", font: FONT })], spacing: { after: 60 } }),
  P("The particle **speeds up** when a and v have the **same** sign, and **slows down** when they have **opposite** signs. A particle moving in the −x direction with a negative acceleration is speeding up.", { spacing: { after: 0 } }),
], "FFF4F4", "E6B8B7"));
body.push(gap());
body.push(H2("5.4 Reading Motion Graphs"));
body.push(P("The x–t, v–t and a–t curves are linked by **slopes** (differentiation) and **areas** (integration):"));
body.push(dataTable(["Graph", "Slope at a point gives", "Area under curve from t_{1} to t_{2} gives"], [
  ["x–t", "velocity v", "—"],
  ["v–t", "acceleration a", "displacement x_{2} − x_{1}"],
  ["a–t", "(jerk — not used here)", "change in velocity v_{2} − v_{1}"],
], [2000, 3800, 4666]));
body.push(gap());
body.push(P("Rules for sketching:"));
body.push(...numbered([
  "Where x–t has a maximum or minimum, v = 0 — the particle reverses.",
  "Where v–t has a maximum or minimum, a = 0.",
  "Area below the t-axis is negative displacement; add the absolute areas for total distance.",
  "Constant a → v–t is a straight line and x–t is a parabola. Zero a → v–t is horizontal and x–t is a straight line.",
]));
body.push(H2("5.5 How the Motion Is Usually Specified"));
body.push(P("In practice the motion is rarely given as x(t). More often the acceleration is known — from a force, a spring or a measurement. §11.1B (Session 2) treats each case in full:"));
body.push(dataTable(["Given", "Separate the variables", "Integrate to obtain"], [
  ["a = f(t)", "dv = a dt", "v(t), then x(t)"],
  ["a = f(x)", "v dv = a dx", "v(x), then x(t) if needed"],
  ["a = f(v)", "dt = dv/a  or  dx = v dv/a", "t(v) or x(v)"],
], [2400, 4000, 4066]));

// ---------- Problem Set 2 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 2 · Position, Velocity and Acceleration"));
body.push(stripeBox([
  exampleTitle("2.1", "Motion Defined by x(t)"),
  P("The position of a particle moving along a straight line is"),
  EQL("e21x"),
  P("where x is in metres and t in seconds. Determine:"),
  P("(a) the times at which the velocity is zero;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(b) the position and acceleration at those times;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(c) the displacement and the total distance travelled from t = 0 to t = 5 s;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(d) the intervals in which the particle is speeding up.", { indent: { left: 300 } }),
  new Paragraph({ children: [new TextRun({ text: "Solution:", bold: true, font: FONT })], spacing: { before: 80, after: 40 } }),
  STEP("Step 1 — Differentiate (Eqs. 1–4 and 1–5):"),
  EQL("e21v"), EQL("e21a"),
  STEP("Step 2 — Zero velocity:"),
  P("v = 0 when (t − 1)(t − 4) = 0, so **t = 1 s** and **t = 4 s**.", { indent: { left: 400 } }),
  STEP("Step 3 — Tabulate the motion:"),
  dataTable(["t (s)", "x (m)", "v (m/s)", "a (m/s²)", "Comment"], [
    ["0", "4", "24", "−30", "start"],
    ["1", "15", "0", "−18", "reverses"],
    ["2.5", "1.5", "−13.5", "0", "maximum speed in −x"],
    ["4", "−12", "0", "18", "reverses"],
    ["5", "−1", "24", "30", "end"],
  ], [1400, 1500, 1600, 1700, 3880]),
  STEP("Step 4 — Displacement and total distance:"),
  EQL("e21d"), EQL("e21dist"),
  P("Total distance = **49 m**, nearly ten times the 5 m displacement, because the particle reverses twice.", { indent: { left: 400 } }),
  STEP("Step 5 — Speeding up or slowing down (compare the signs of v and a):"),
  dataTable(["Interval", "Sign of v", "Sign of a", "Motion"], [
    ["0 < t < 1 s", "+", "−", "slowing down"],
    ["1 < t < 2.5 s", "−", "−", "**speeding up**"],
    ["2.5 < t < 4 s", "−", "+", "slowing down"],
    ["t > 4 s", "+", "+", "**speeding up**"],
  ], [2600, 1600, 1600, 4280]),
  gap(),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync("fig1_4.png"), transformation: { width: 5.0 * 96, height: 5.0 * 96 },
    altText: { title: "Figure 1–4", description: "x–t, v–t and a–t graphs for Example 2.1", name: "fig14" } })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, children: [new TextRun({ text: "Figure 1–4 ", bold: true, size: 20, font: FONT }), new TextRun({ text: "x–t, v–t and a–t curves for Example 2.1; reversals at t = 1 s and 4 s", italics: true, size: 20, color: GREY, font: FONT })] }),
  P("Check: the slope of x–t is zero exactly where v = 0, and the slope of v–t is zero where a = 0 ✓. The shaded area under v–t from 1 s to 4 s equals −27 m, the displacement in that interval ✓.", { spacing: { after: 0 } }),
], BLUE, EX_FILL, "BDD7EE"));
body.push(gap());
body.push(plainBox([
  practiceTitle("2.2", "Reversal Points and Total Distance"),
  P("A particle moves along a straight line with x = t³ − 9t² + 24t, where x is in metres and t in seconds."),
  new Paragraph({ children: [new TextRun({ text: "Find:", bold: true, font: FONT })], spacing: { after: 40 } }),
  P("(a) the times at which v = 0, and the acceleration at those times;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(b) the displacement and the total distance travelled from t = 0 to t = 6 s;", { indent: { left: 300 }, spacing: { after: 40 } }),
  P("(c) a sketch of the x–t, v–t and a–t curves, with the reversal points marked.", { indent: { left: 300 } }),
  new Paragraph({ children: [new TextRun({ text: "Solution space:", bold: true, font: FONT })], spacing: { before: 100 } }),
  ...space(8),
], PR_FILL, GBORDER));

// ---------- Problem Set 3 ----------
body.push(DIVIDER());
body.push(PSET("Problem Set 3 · Integrating the Acceleration"));
body.push(stripeBox([
  exampleTitle("3.1", "Acceleration Given as a Function of Time"),
  P("A particle starts from x = 0 with v = 2 m/s at t = 0. Its acceleration is a = 6t m/s². Determine its velocity and position at t = 3 s."),
  new Paragraph({ children: [new TextRun({ text: "Solution:", bold: true, font: FONT })], spacing: { before: 80, after: 40 } }),
  STEP("Step 1 — Velocity: a = dv/dt, so dv = a dt. Use the initial conditions as limits:"),
  EQL("e31v"),
  STEP("Step 2 — Position: v = dx/dt, so dx = v dt:"),
  EQL("e31x"),
  STEP("Step 3 — Evaluate at t = 3 s:"),
  EQL("e31r"),
  STEP("Step 4 — Check by differentiating back:"),
  EQL("e31chk"),
  P("v never changes sign, so the total distance travelled in 3 s also equals 33 m.", { spacing: { after: 0 } }),
], BLUE, EX_FILL, "BDD7EE"));
body.push(gap());
body.push(plainBox([
  practiceTitle("3.2", "Integrating a(t) and a(x)"),
  P("(a) A particle starts from rest at x = 0, and its acceleration is a = 4 − 2t m/s². Find its maximum velocity, the time at which it next comes to rest, and its position at that instant."),
  P("(b) *Challenge — preview of Session 2.* A particle has a = −4x m/s² and is released from rest at x = 0.5 m. Using a = v dv/dx (Eq. 1–6), find its speed as it passes x = 0."),
  new Paragraph({ children: [new TextRun({ text: "Solution space:", bold: true, font: FONT })], spacing: { before: 100 } }),
  ...space(8),
], PR_FILL, GBORDER));

// ---------- Section 6 ----------
body.push(DIVIDER());
body.push(H1("6. A Method for Solving Dynamics Problems"));
body.push(P("Use the same four steps on every problem in this course. Beer & Johnston call this the **SMART** approach (Strategy, Modelling, Analysis, Reflect & Think)."));
body.push(...numbered([
  "**Strategy.** Read the problem twice. List what is given and what is required. Decide which principle applies: kinematics only, Newton's second law, energy, or momentum.",
  "**Modelling.** Choose the body and decide whether it is a particle or a rigid body. Fix an origin, axes and a positive direction. Draw a clear sketch; for kinetics, draw the free-body diagram **and** the kinetic diagram.",
  "**Analysis.** Write the governing equations symbolically. Check their dimensions. Then substitute numbers with units and solve.",
  "**Reflect & think.** Does the sign agree with your sketch? Is the size sensible (a car does not accelerate at 50 m/s²)? Are the units and significant figures right?",
]));
body.push(H2("6.1 Common Mistakes in Topic 01"));
body.push(...bullets([
  "Mixing kg and N — mass is in kg, weight is a force in N.",
  "Treating distance and displacement as the same when the particle reverses.",
  "Assuming a negative acceleration always means slowing down.",
  "Forgetting the integration constant, or not using the initial conditions as limits.",
  "Changing the positive direction part-way through a problem.",
  "Rounding intermediate results and losing accuracy in the final answer.",
]));

// ---------- Section 7 Summary ----------
body.push(DIVIDER());
body.push(H1("7. Tutorial Problems — Solve in Class"));
body.push(P("Work in pairs. Each block takes about 20 minutes, and we discuss solutions at the end of the block. Final answers are on the last page; full solutions are posted on the LMS after the session."));
const TP = (code, lvl, title, text) => [
  new Paragraph({ keepNext: true, spacing: { before: 100, after: 40 }, children: [
    new TextRun({ text: code + "  ", bold: true, color: GREEN, font: FONT }), new TextRun({ text: title, bold: true, font: FONT }),
    new TextRun({ text: "  [" + lvl + "]", italics: true, color: LGREY, size: 19, font: FONT })] }),
  P(text, { indent: { left: 300 } }),
];
const tutBox = (heading, items) => plainBox([
  new Paragraph({ children: [new TextRun({ text: heading, bold: true, color: GREEN, size: 23, font: FONT })], spacing: { after: 40 } }),
  ...items.flat()], PR_FILL, GBORDER);
body.push(tutBox("Block A · Units, Newton's laws and weight  (after Section 3)", [
  TP("T1.1", "Basic", "Forklift load", "A forklift lifts a 1200 kg pallet. Find the weight of the pallet in N and in lb, and its mass in slugs."),
  TP("T1.2", "Basic", "Speed conversions", "A tug sails at 25 knots and a truck drives at 60 mi/h. Express the tug's speed in m/s and km/h, and the truck's speed in ft/s and m/s."),
  TP("T1.3", "Basic", "Dimensional checks", "(a) Show that v² = v_{0}² + 2a(x − x_{0}) is dimensionally homogeneous. (b) A damper produces a force F = cv; give the units of c in SI and US units. (c) Show that the pendulum period T = 2π√(L/g) has units of seconds."),
  TP("T1.4", "Intermediate", "Elevator scale", "A 75 kg person stands on a bathroom scale in an elevator. Find the scale reading (N) when the elevator (a) accelerates upward at 1.5 m/s², and (b) moves upward while slowing down at 1.5 m/s². Draw the free-body diagram in each case."),
  TP("T1.5", "Intermediate", "Gravity at the ISS", "The International Space Station orbits about 400 km above the Earth's surface. Taking R = 6370 km and g = 9.81 m/s² at the surface, use Eq. (1–2) to find g at the station's altitude. Why do astronauts appear weightless if gravity is still this strong?"),
]));
body.push(gap());
body.push(tutBox("Block B · Position, velocity and acceleration  (after Section 5)", [
  TP("T1.6", "Basic", "Reversal and distance", "A particle moves with x = 6t² − t³ (x in m, t in s). Find v(t) and a(t); the time and position of reversal for t > 0; the maximum velocity; and the displacement and total distance travelled from t = 0 to t = 6 s."),
  TP("T1.7", "Intermediate", "Oscillating particle", "A particle oscillates with x = 3 sin(πt/2) m. Find the maximum speed and the maximum magnitude of the acceleration, and the positions where each occurs. What distance does the particle travel in the first 4 s? Show that a = −(π/2)² x."),
  TP("T1.8", "Intermediate", "Integrating a(t)", "A particle has a = 6 − 2t m/s². At t = 0, x = 0 and v = −8 m/s. Find v(t) and x(t), the times at which the particle reverses, and the total distance travelled from t = 0 to t = 6 s."),
  TP("T1.9", "Intermediate", "Reading a v–t graph", "A car accelerates uniformly from rest to 20 m/s in 10 s, travels at 20 m/s for 30 s, then brakes uniformly to rest in 8 s. Sketch the a–t, v–t and x–t curves. Find the acceleration in each phase, the total distance and the average speed."),
  TP("T1.10", "Challenge", "Spring-like acceleration", "A particle has a = −9x m/s² and passes x = 0 with v = 6 m/s. Using a = v dv/dx (Eq. 1–6), find v as a function of x and the maximum displacement of the particle."),
]));

body.push(DIVIDER());
body.push(H1("8. Summary"));
body.push(dataTable(["Eq. No.", "Expression", "Notes"], [
  ["**Eq. 1–1**", "EQ::newton2", "Newton's second law; valid in an inertial frame"],
  ["**Eq. 1–2**", "EQ::grav", "Universal gravitation"],
  ["**Eq. 1–3**", "EQ::weight", "Weight; mass in kg, weight in N"],
  ["**Eq. 1–4**", "EQ::vel", "Velocity = slope of x–t"],
  ["**Eq. 1–5**", "EQ::acc", "Acceleration = slope of v–t"],
  ["**Eq. 1–6**", "EQ::accx", "Use when a is given as a function of x"],
], [1300, 5466, 3700]));
body.push(gap());
body.push(stripeBox([
  new Paragraph({ children: [new TextRun({ text: "Key Concepts to Take Away:", bold: true, color: NAVY, font: FONT })], spacing: { after: 80 } }),
  ...bullets([
    "Dynamics = **kinematics** (describing motion) + **kinetics** (relating forces to motion). Kinematics comes first.",
    "Particle or rigid body is a modelling decision: does rotation matter for the question being asked?",
    "ΣF = ma (Eq. 1–1) holds only in an inertial frame; mass (kg) and weight (N) are different quantities.",
    "Every valid equation is dimensionally homogeneous — check before substituting numbers.",
    "v = dx/dt and a = dv/dt = v dv/dx. Slopes of graphs give rates; areas give changes.",
    "Total distance ≠ displacement when the particle reverses — always find where v = 0 first.",
  ]),
], NAVY, KC_FILL, "D9D9D9"));
body.push(gap());
body.push(plainBox([
  new Paragraph({ children: [new TextRun({ text: "Google Colab: Topic01_IntroDynamics.ipynb", bold: true, color: NAVY, font: FONT })], spacing: { after: 80 } }),
  ...bullets([
    "Section 1 — Units and weight calculator: mass, g and acceleration → weight and cable tension (Example 1.1); sliders for each input.",
    "Section 2 — Motion explorer: enter x(t) as a cubic, get v(t) and a(t) symbolically; stacked x–t, v–t, a–t plots with reversal points and total distance (Example 2.1).",
    "Section 3 — Integrating a(t): sliders for a = A + Bt, v_{0} and x_{0}; exact and numerical solutions plotted together (Example 3.1).",
    "Section 4 — Practice cells: check Practice 2.2 and 3.2 against your hand solutions.",
    "Section 5 — Build it together (last 30 minutes): write weight(), kinematics_from_x() and total_distance() and save them to the course library mec310dyn.py.",
  ]),
  ], KC_FILL, "BFBFBF"));
body.push(gap());
body.push(plainBox([
  new Paragraph({ children: [new TextRun({ text: "📝 Assignment 1 — issued today", bold: true, color: "C00000", font: FONT })], spacing: { after: 60 } }),
  P("**Covers:** Topics 01–02 (Sessions 1–2, §11.1–11.3).   **Due:** Monday 11 January 2027, 13:30 — start of Session 3.", { spacing: { after: 40 } }),
  P("**Submit:** hard copy in class, and your Colab notebook link (Problem 7) on the LMS. Late work loses 10% per day.", { spacing: { after: 0 } }),
], "FFF4F4", "E6B8B7"));
body.push(new Paragraph({ spacing: { before: 160 }, children: [
  new TextRun({ text: "Next: ", bold: true, font: FONT }),
  new TextRun({ text: "Session 2 — Topic 02: Rectilinear motion and motion of several particles, §11.1B–§11.2. ", font: FONT }),
  new TextRun({ text: "Read these sections before the next lecture.", italics: true, font: FONT }),
] }));

// ---------- Answers ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(H1("Answers to Practice and Tutorial Problems (for self-check)"));
body.push(P("Final answers only. Full solutions are expected in your work."));
body.push(dataTable(["Practice", "Answer"], [
  ["1.2 (a)", "W = 14.7 kN = 3310 lb"],
  ["1.2 (b)", "33.3 m/s = 109 ft/s"],
  ["1.2 (c)", "k in N/m and lb/ft; x = v_{0}t + at³ is **not** homogeneous (the at³ term has units m·s)"],
  ["1.2 (d)", "T = 22.0 kN (a = 1.2 m/s² upward while the load moves down)"],
  ["2.2 (a)", "v = 0 at t = 2 s and t = 4 s; a = −6 m/s² and +6 m/s²"],
  ["2.2 (b)", "Displacement = 36 m; total distance = 44 m (x = 0, 20, 16, 36 m at t = 0, 2, 4, 6 s)"],
  ["3.2 (a)", "v_{max} = 4 m/s at t = 2 s; at rest again at t = 4 s; x = 10.7 m"],
  ["3.2 (b)", "v = 1.00 m/s"],
  ["T1.1", "W = 11.8 kN = 2650 lb; m = 82.2 slug"],
  ["T1.2", "Tug: 12.9 m/s = 46.3 km/h. Truck: 88.0 ft/s = 26.8 m/s"],
  ["T1.3", "(a) every term is m²/s² ✓; (b) c in N·s/m = kg/s, and lb·s/ft = slug/s; (c) √(m ÷ m/s²) = s ✓"],
  ["T1.4", "(a) 848 N; (b) 623 N"],
  ["T1.5", "g = 8.69 m/s² (88.5% of the surface value); astronauts and station are in free fall together"],
  ["T1.6", "v = 12t − 3t², a = 12 − 6t; reverses at t = 4 s, x = 32 m; v_{max} = 12 m/s at t = 2 s; displacement 0, distance 64 m"],
  ["T1.7", "v_{max} = 4.71 m/s at x = 0 (t = 0, 2, 4 s); |a|_{max} = 7.40 m/s² at x = ±3 m (t = 1, 3 s); distance 12 m"],
  ["T1.8", "v = −8 + 6t − t², x = −8t + 3t² − t³/3; reverses at t = 2 s and 4 s; distance 14.7 m (displacement −12.0 m)"],
  ["T1.9", "a = 2.0, 0, −2.5 m/s²; distance 780 m; average speed 16.3 m/s"],
  ["T1.10", "v² = 36 − 9x²; x_{max} = 2.00 m"],
], [1800, 8666]));

// =====================================================================
const doc = new Document({
  creator: "Dr. Muhammad Saeed",
  title: "MEC 310 Dynamics — Topic 01 Lecture Notes (Week 1, Session 1)",
  styles: { default: { document: { run: { font: FONT, size: 22, color: "111111" } } } },
  numbering: { config: [
    { reference: "bul", levels: [
      { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
      { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1000, hanging: 270 } } } }] },
    { reference: "num", levels: [
      { level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 330 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 720, right: 720, bottom: 720, left: 720, header: 400, footer: 400 } } },
    headers: { default: new Header({ children: [new Paragraph({
      border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BBBBBB", space: 2 } },
      children: [new TextRun({ text: "MEC 310 Dynamics  |  Dr. Muhammad Saeed  |  Topic 01: Introduction to Dynamics (Week 1, Session 1)   |   Beer et al., Ch. 11, §11.1A", size: 16, color: LGREY, font: FONT })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], size: 18, color: LGREY, font: FONT })] })] }) },
    children: body,
  }],
});

Packer.toBuffer(doc).then((b) => { fs.writeFileSync("raw.docx", b); console.log("raw.docx written"); });
