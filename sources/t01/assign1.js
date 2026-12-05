const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun, Header, Footer, AlignmentType,
  WidthType, ShadingType, BorderStyle, VerticalAlign, PageNumber, TabStopType, PageBreak } = require("docx");

const NAVY = "1F3864", BLUE = "2E5D9B", GOLD = "C9A227", RED = "C00000", GREEN = "2D6A1F", LGREY = "767676", FONT = "Calibri";
const W = 10466;
const B = (c, s = 4) => ({ style: BorderStyle.SINGLE, size: s, color: c });
const allB = (c, s) => ({ top: B(c, s), bottom: B(c, s), left: B(c, s), right: B(c, s) });
const shade = (f) => ({ fill: f, type: ShadingType.CLEAR, color: "auto" });

function runs(text, base = {}) {
  const out = []; const re = /(\*\*[^*]+\*\*|\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\})/g; let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, font: FONT, ...base }));
    else if (t.startsWith("*")) out.push(new TextRun({ text: t.slice(1, -1), italics: true, font: FONT, ...base }));
    else if (t.startsWith("_{")) out.push(new TextRun({ text: t.slice(2, -1), subScript: true, font: FONT, ...base }));
    else out.push(new TextRun({ text: t.slice(2, -1), superScript: true, font: FONT, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (t, o = {}, b = {}) => new Paragraph({ children: runs(t, b), spacing: { after: 80, line: 276 }, ...o });
const PART = (t) => P(t, { indent: { left: 500, hanging: 380 }, spacing: { after: 70, line: 276 } });
const IND = (t, o = {}) => P(t, { indent: { left: 500 }, ...o });
const gap = (a = 100) => new Paragraph({ children: [new TextRun("")], spacing: { after: a } });
const space = (n) => Array.from({ length: n }, () => new Paragraph({ children: [new TextRun("")], spacing: { after: 200 } }));

function probHead(title, tag) {
  return new Paragraph({ keepNext: true, spacing: { before: 260, after: 120 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 2 } },
    tabStops: [{ type: TabStopType.RIGHT, position: W }],
    children: [new TextRun({ text: title, bold: true, color: NAVY, size: 26, font: FONT }),
      new TextRun({ text: "\t" + tag, color: LGREY, size: 19, font: FONT })] });
}
function box(children, fill, border) {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ cantSplit: true, children: [
    new TableCell({ width: { size: W, type: WidthType.DXA }, shading: shade(fill), borders: allB(border, 6), margins: { top: 100, bottom: 100, left: 160, right: 160 }, children })] })] });
}
function infoTable(rows) {
  const w = [1600, 3633, 1600, 3633];
  const c = (t, i) => new TableCell({ width: { size: w[i], type: WidthType.DXA }, borders: allB("BFBFBF"),
    shading: shade(i % 2 === 0 ? "EBF3FB" : "FFFFFF"), margins: { top: 70, bottom: 70, left: 100, right: 100 }, verticalAlign: VerticalAlign.CENTER,
    children: [new Paragraph({ children: typeof t === "string" ? runs(t, i % 2 === 0 ? { bold: true, color: NAVY, size: 20 } : { size: 20 }) : t })] });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: w, rows: rows.map((r) => new TableRow({ children: r.map(c) })) });
}
function simpleTable(header, rows, widths) {
  const c = (t, i, h) => new TableCell({ width: { size: widths[i], type: WidthType.DXA }, borders: allB("BFBFBF"),
    shading: shade(h ? NAVY : "FFFFFF"), margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ alignment: AlignmentType.CENTER, children: runs(t, h ? { bold: true, color: "FFFFFF", size: 20 } : { size: 20 }) })] });
  return new Table({ width: { size: widths.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ children: header.map((h, i) => c(h, i, true)) }), ...rows.map((r) => new TableRow({ children: r.map((t, i) => c(t, i, false)) }))] });
}
const img = (file, w, h) => new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync(file),
  transformation: { width: w * 96, height: h * 96 }, altText: { title: "Figure", description: "Block A on a table connected by a cable over pulleys to block B", name: "fig" } })] });

function titleBlock(title, key) {
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 }, children: [new TextRun({ text: "ABU DHABI UNIVERSITY", bold: true, size: 32, color: NAVY, font: FONT })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 20 }, children: [new TextRun({ text: "Department of Mechanical Engineering", size: 22, font: FONT })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 200 }, children: [new TextRun({ text: "MEC 310 – Dynamics | Winter 2026–2027", size: 22, font: FONT })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, shading: shade(key ? "7A1F1F" : NAVY), spacing: { before: 60, after: 0 },
      border: { top: B(key ? "7A1F1F" : NAVY, 24), bottom: B(key ? "7A1F1F" : NAVY, 24), left: B(key ? "7A1F1F" : NAVY, 24), right: B(key ? "7A1F1F" : NAVY, 24) },
      children: [new TextRun({ text: title, bold: true, size: 28, color: "FFFFFF", font: FONT })] }),
  ];
}
function makeDoc(children, headerRight) {
  return new Document({
    creator: "Dr. Muhammad Saeed", title: headerRight,
    styles: { default: { document: { run: { font: FONT, size: 21 } } } },
    sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 720, right: 720, bottom: 720, left: 720, header: 400, footer: 400 } } },
      headers: { default: new Header({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }],
        border: { bottom: B("BBBBBB", 4) }, children: [new TextRun({ text: "MEC 310 – Dynamics | Abu Dhabi University", size: 17, color: LGREY, font: FONT }),
          new TextRun({ text: "\t" + headerRight, size: 17, color: LGREY, font: FONT })] })] }) },
      footers: { default: new Footer({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { top: B("BBBBBB", 4) },
        children: [new TextRun({ text: "Department of Mechanical Engineering", size: 17, color: LGREY, font: FONT }),
          new TextRun({ children: ["\tPage ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], size: 17, color: LGREY, font: FONT })] })] }) },
      children }] });
}

// ======================= ASSIGNMENT =======================
const A = [];
A.push(...titleBlock("ASSIGNMENT 1  —  KINEMATICS OF PARTICLES: RECTILINEAR MOTION", false));
A.push(infoTable([
  ["Course:", "MEC 310 – Dynamics", "Student Name:", ""],
  ["Instructor:", "Dr. Muhammad Saeed", "Student ID:", ""],
  ["Issue Date:", "Monday, 4 January 2027 (Session 1)", "Section:", "AD 05-101"],
  ["Due Date:", [new TextRun({ text: "Monday, 11 January 2027, 13:30 (start of Session 3)", bold: true, color: RED, size: 20, font: FONT })], "Total Marks:", "100 marks (5 Problems + 2 Concept Questions + 1 Colab Task)"],
  ["Covers:", "Sessions 1–2 (Ch. 11 §11.1–11.3 | Beer, Johnston & Cornwell, 12th Ed.)", "Submission:", "Hard copy in class + Colab link on the LMS"],
]));
A.push(gap(160));
A.push(box([
  new Paragraph({ children: [new TextRun({ text: "INSTRUCTIONS", bold: true, color: NAVY, font: FONT })], spacing: { after: 60 } }),
  ...[
    "1.  Show all working steps and state all assumptions. Answers without supporting work receive zero credit.",
    "2.  Draw a sketch with your origin, axes and positive direction for every problem. Use SI units; take g = 9.81 m/s².",
    "3.  Report answers to three significant figures (four if the number begins with 1), with units.",
    "4.  Problems 1 and 2 use Session 1 material; Problems 3–5 use Session 2 material (§11.1B–11.3).",
    "5.  Problem 7 must be done in Google Colab using your course library mec310dyn.py. Share the notebook (Share → Anyone with the link can view) and paste the link on the LMS.",
    "6.  Late submissions lose 10% per day. This is individual work; you may discuss ideas, but write your own solutions.",
  ].map((t) => P(t, { spacing: { after: 40 } }, { size: 20 })),
], "EBF3FB", "9DC3E6"));

A.push(probHead("Problem 1:  Motion Defined by x(t)", "[20 marks | Session 1]"));
A.push(P("A particle moves along a straight line. Its position is x = t³ − 6t² + 9t + 5, where x is in metres and t in seconds."));
A.push(PART("(a)  Derive expressions for the velocity v(t) and acceleration a(t). Evaluate both at t = 0 and t = 5 s.  [4 marks]"));
A.push(PART("(b)  Find the times at which the particle reverses direction, and its position at each reversal.  [4 marks]"));
A.push(PART("(c)  Determine the displacement and the total distance travelled between t = 0 and t = 5 s.  [6 marks]"));
A.push(PART("(d)  Find the average velocity and the average speed over the same interval.  [2 marks]"));
A.push(PART("(e)  Identify the time intervals in 0 ≤ t ≤ 5 s during which the particle is speeding up. Justify using the signs of v and a.  [4 marks]"));

A.push(probHead("Problem 2:  Ship's Crane Lowering a Load", "[15 marks | Sessions 1–2]"));
A.push(P("A ship's deck crane lowers a 15 000 kg cargo unit vertically from rest. The unit accelerates downward uniformly at 0.80 m/s² for 2.0 s, moves at constant speed for 6.0 s, then decelerates uniformly to rest in 2.0 s."));
A.push(PART("(a)  Draw a free-body diagram and find the cable tension in each of the three phases.  [7 marks]"));
A.push(PART("(b)  Find the maximum speed and the total distance through which the unit is lowered.  [4 marks]"));
A.push(PART("(c)  Express the maximum cable tension in kN and in lb.  [2 marks]"));
A.push(PART("(d)  Which phase governs the design of the cable? Explain briefly.  [2 marks]"));

A.push(probHead("Problem 3:  Boat Coasting Against Water Resistance — a = f(v)", "[20 marks | Session 2]"));
A.push(P("A harbour launch is moving at 8.0 m/s when its engine is shut off. While coasting, water resistance gives it an acceleration a = −k v², where k = 0.020 m⁻¹ and v is in m/s."));
A.push(PART("(a)  Using a = v dv/dx, find the speed of the launch after it has coasted 50 m.  [7 marks]"));
A.push(PART("(b)  Using a = dv/dt, find the time required for its speed to fall to 4.0 m/s.  [6 marks]"));
A.push(PART("(c)  Find the distance travelled while the speed falls from 8.0 m/s to 4.0 m/s.  [4 marks]"));
A.push(PART("(d)  According to this model, does the launch ever come to rest? Comment on the validity of the model at low speed.  [3 marks]"));

A.push(probHead("Problem 4:  Motion of Several Particles", "[20 marks | Session 2]"));
A.push(P("**(a) Relative motion.** A car A travelling at a constant 72 km/h passes a parked police car B at point O. Two seconds later, car B starts from rest at O and accelerates uniformly at 3.0 m/s² in the same direction."));
A.push(PART("(i)  When and where does B overtake A? Reject any non-physical root and explain why.  [6 marks]"));
A.push(PART("(ii)  Find the speed of B and the velocity of B relative to A at the moment of overtaking.  [3 marks]"));
A.push(PART("(iii)  Find the maximum distance between the two cars before B overtakes A, and when it occurs.  [3 marks]"));
A.push(P("**(b) Dependent motion.** Block A rests on a horizontal table and is connected to block B by the cable arrangement shown in Figure P4. Block B is released from rest and moves downward with a constant acceleration of 0.10 m/s².", { spacing: { before: 120, after: 80 } }));
A.push(img("fig_a1_p4.png", 4.4, 2.83));
A.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, children: [new TextRun({ text: "Figure P4", bold: true, size: 19, font: FONT }), new TextRun({ text: "  Cable from A passes over a fixed pulley, under the movable pulley carrying B, and is fixed to the ceiling", italics: true, size: 19, color: LGREY, font: FONT })] }));
A.push(PART("(i)  Write the cable-length constraint and derive the relations between the velocities and accelerations of A and B.  [4 marks]"));
A.push(PART("(ii)  Find the velocity of A and the distance A has moved 4.0 s after release. State the direction.  [4 marks]"));

A.push(probHead("Problem 5:  Train Between Two Stations — Graphical Method", "[10 marks | Session 2]"));
A.push(P("A metro train starts from rest. Its acceleration is 1.0 m/s² for 0 ≤ t < 20 s, zero for 20 ≤ t < 80 s, and −0.80 m/s² for 80 ≤ t ≤ 105 s."));
A.push(PART("(a)  Find the maximum speed of the train and show that it is at rest at t = 105 s.  [2 marks]"));
A.push(PART("(b)  Sketch the a–t, v–t and x–t curves on aligned time axes, labelling key values.  [4 marks]"));
A.push(PART("(c)  Using areas under the v–t curve, find the distance between the stations.  [4 marks]"));

A.push(probHead("Problem 6:  Conceptual Questions", "[10 marks | Sessions 1–2]"));
A.push(P("Answer each question concisely in 3–5 sentences."));
A.push(box([P("**C1 [5 marks] Particle or rigid body?** A container ship sails from Khalifa Port to Rotterdam. For each of the following analyses, state whether the ship can be modelled as a particle or must be treated as a rigid body, and justify your choice: (i) estimating the voyage time; (ii) predicting the ship's roll angle in beam seas; (iii) computing the berthing speed at the quay.", { spacing: { after: 0 } }), ...space(4)], "F7F9FC", "BFBFBF"));
A.push(gap(80));
A.push(box([P("**C2 [5 marks] Signs of v and a.** A student says: \"The car has a negative acceleration, so it must be slowing down.\" Explain why this statement is not always true, and give one physical example in which a < 0 but the speed is increasing.", { spacing: { after: 0 } }), ...space(4)], "F7F9FC", "BFBFBF"));

A.push(probHead("Problem 7:  Colab Task — Use Your Course Library", "[5 marks | Session 1 Colab build]"));
A.push(P("In a new Colab notebook, import mec310dyn from your Google Drive (MyDrive/MEC310) and:"));
A.push(PART("(a)  Use kinematics_from_x() and total_distance() to verify your answers to Problem 1(a) and 1(c).  [3 marks]"));
A.push(PART("(b)  Plot the v–t and x–t curves of Problem 5 and compare them with your hand sketches.  [2 marks]"));
A.push(gap(160));
A.push(new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Reference: Beer, F. P., Johnston, E. R. & Cornwell, P. J., Vector Mechanics for Engineers: Dynamics, 12th Ed., McGraw Hill. Ch. 11, §11.1–11.3.", size: 19, font: FONT })] }));
A.push(new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "CLOs Assessed: CLO 1 (kinematics of particles; Newton's laws) | CLO 7 (computational tools)", size: 19, bold: true, font: FONT })] }));

// ======================= SOLUTION KEY =======================
const K = [];
const S = (t) => new Paragraph({ keepNext: true, spacing: { before: 120, after: 50 }, children: runs(t, { bold: true, color: BLUE }) });
const M = (t, mk) => new Paragraph({ indent: { left: 500 }, spacing: { after: 50, line: 276 }, tabStops: [{ type: TabStopType.RIGHT, position: W }],
  children: [...runs(t), ...(mk ? [new TextRun({ text: "\t[" + mk + "]", bold: true, color: GREEN, font: FONT, size: 19 })] : [])] });
const ANS = (t) => new Paragraph({ indent: { left: 500 }, spacing: { after: 80 }, children: runs("➜ " + t, { bold: true, color: RED }) });

K.push(...titleBlock("ASSIGNMENT 1  —  SOLUTION KEY & MARKING SCHEME  (INSTRUCTOR COPY)", true));
K.push(gap(100));
K.push(P("Marks in green brackets are awarded for each step. Accept equivalent methods and answers within ±1% from rounding. Award follow-through (FT) marks where an earlier error is carried correctly.", {}, { italics: true, color: LGREY }));

K.push(probHead("Problem 1:  Motion Defined by x(t)", "[20 marks]"));
K.push(S("(a) Velocity and acceleration"));
K.push(M("v = dx/dt = 3t² − 12t + 9 = 3(t − 1)(t − 3) m/s", "2"));
K.push(M("a = dv/dt = 6t − 12 m/s²", "1"));
K.push(M("t = 0: v = 9 m/s, a = −12 m/s²;   t = 5 s: v = 24 m/s, a = 18 m/s²", "1"));
K.push(S("(b) Reversals (v = 0)"));
K.push(M("3(t − 1)(t − 3) = 0  →  t = 1 s and t = 3 s", "2"));
K.push(M("x(1) = 1 − 6 + 9 + 5 = 9 m;   x(3) = 27 − 54 + 27 + 5 = 5 m", "2"));
K.push(S("(c) Displacement and total distance"));
K.push(M("x(0) = 5 m, x(5) = 125 − 150 + 45 + 5 = 25 m  →  Δx = 25 − 5 = 20 m", "2"));
K.push(M("d = |9 − 5| + |5 − 9| + |25 − 5| = 4 + 4 + 20 = 28 m", "4"));
K.push(ANS("Displacement = 20 m (in +x direction); total distance = 28 m"));
K.push(S("(d) Averages"));
K.push(M("v_{avg} = 20/5 = 4.00 m/s;   average speed = 28/5 = 5.60 m/s", "2"));
K.push(S("(e) Speeding up or slowing down"));
K.push(simpleTable(["Interval", "v", "a", "Motion"], [
  ["0 < t < 1 s", "+", "−", "slowing down"], ["1 < t < 2 s", "−", "−", "speeding up"],
  ["2 < t < 3 s", "−", "+", "slowing down"], ["3 < t ≤ 5 s", "+", "+", "speeding up"]], [2600, 1400, 1400, 3000]));
K.push(M("Speeding up for 1 < t < 2 s and 3 < t ≤ 5 s (v and a have the same sign).", "4"));

K.push(probHead("Problem 2:  Ship's Crane Lowering a Load", "[15 marks]"));
K.push(S("(a) Tension — take up as positive: T − mg = m a_{y}  →  T = m(g + a_{y})"));
K.push(M("FBD: T up, W = mg down; correct sign of a_{y} in each phase", "1"));
K.push(M("Phase 1 (moving down, speeding up, a_{y} = −0.80): T = 15 000(9.81 − 0.80) = 135 150 N = 135 kN", "2"));
K.push(M("Phase 2 (constant speed, a_{y} = 0): T = 15 000 × 9.81 = 147 150 N = 147 kN", "2"));
K.push(M("Phase 3 (moving down, slowing, a_{y} = +0.80): T = 15 000(9.81 + 0.80) = 159 150 N = 159 kN", "2"));
K.push(S("(b) Speed and distance"));
K.push(M("v_{max} = 0.80 × 2.0 = 1.60 m/s;  check phase 3: 1.60/2.0 = 0.80 m/s² ✓", "1"));
K.push(M("d = ½(1.60)(2.0) + (1.60)(6.0) + ½(1.60)(2.0) = 1.60 + 9.60 + 1.60 = 12.8 m", "3"));
K.push(S("(c) Maximum tension"));
K.push(M("T_{max} = 159 kN = 159 150/4.448 = 35 800 lb (35.8 kip)", "2"));
K.push(S("(d) Design phase"));
K.push(M("Phase 3 (stopping the load) gives the largest tension, 8.2% above the static weight, so it governs the cable design. Sudden stops (large deceleration) would raise it further.", "2"));

K.push(probHead("Problem 3:  Boat Coasting — a = −kv²", "[20 marks]"));
K.push(S("(a) Speed after 50 m"));
K.push(M("v dv/dx = −k v²  →  dv/v = −k dx", "2"));
K.push(M("∫ from 8 to v of dv/v = −k ∫ from 0 to x of dx  →  ln(v/8) = −k x  →  v = 8 e^{−kx}", "3"));
K.push(M("x = 50 m: v = 8 e^{−1.0} = 2.94 m/s", "2"));
K.push(S("(b) Time to slow to 4.0 m/s"));
K.push(M("dv/dt = −k v²  →  −dv/v² = k dt  →  1/v − 1/v_{0} = k t", "3"));
K.push(M("t = (1/4.0 − 1/8.0)/0.020 = 0.125/0.020 = 6.25 s", "3"));
K.push(S("(c) Distance to slow to 4.0 m/s"));
K.push(M("x = (1/k) ln(v_{0}/v) = 50 ln 2 = 34.7 m", "4"));
K.push(S("(d) Comment"));
K.push(M("v = 8e^{−kx} > 0 for all x, and t → ∞ as v → 0: the model never brings the launch to rest. At low speed, viscous (linear) drag dominates, so a = −kv² underestimates the resistance; real launches stop in finite time.", "3"));

K.push(probHead("Problem 4:  Motion of Several Particles", "[20 marks]"));
K.push(S("(a)(i) Overtaking — origin at O, t = 0 when A passes O, v_{A} = 72 km/h = 20 m/s"));
K.push(M("x_{A} = 20t;   x_{B} = ½(3.0)(t − 2)² = 1.5(t − 2)² for t ≥ 2 s", "2"));
K.push(M("20t = 1.5(t − 2)²  →  1.5t² − 26t + 6 = 0  →  t = 17.10 s or 0.234 s", "2"));
K.push(M("Reject t = 0.234 s: B has not started (requires t ≥ 2 s). So t = 17.1 s, x = 20 × 17.10 = 342 m", "2"));
K.push(S("(a)(ii) Speeds at overtaking"));
K.push(M("v_{B} = 3.0(17.10 − 2) = 45.3 m/s (163 km/h);   v_{B/A} = 45.3 − 20 = 25.3 m/s", "3"));
K.push(S("(a)(iii) Maximum separation"));
K.push(M("Gap grows while v_{A} > v_{B}; maximum when v_{B} = v_{A}: 3.0(t − 2) = 20 → t = 8.67 s", "1"));
K.push(M("Gap = 20(8.67) − 1.5(6.67)² = 173.3 − 66.7 = 107 m", "2"));
K.push(S("(b)(i) Constraint"));
K.push(M("Cable length: x_{A} + 2y_{B} + constant = L  →  v_{A} + 2v_{B} = 0,  a_{A} + 2a_{B} = 0", "4"));
K.push(S("(b)(ii) After 4.0 s"));
K.push(M("v_{B} = 0.10 × 4.0 = 0.40 m/s (down);  Δy_{B} = ½(0.10)(4.0)² = 0.80 m (down)", "2"));
K.push(M("v_{A} = −2(0.40) = −0.80 m/s;  Δx_{A} = −1.60 m  →  A moves 1.60 m toward the pulley, at 0.80 m/s", "2"));

K.push(probHead("Problem 5:  Train Between Two Stations", "[10 marks]"));
K.push(M("(a) v_{max} = 1.0 × 20 = 20.0 m/s;  v(105) = 20.0 − 0.80 × 25 = 0 ✓", "2"));
K.push(M("(b) a–t: three steps (1.0, 0, −0.80). v–t: ramp 0→20 m/s, flat 20–80 s, ramp 20→0. x–t: parabola (concave up), straight line, parabola (concave down); x = 200 m at 20 s, 1400 m at 80 s, 1650 m at 105 s.", "4"));
K.push(M("(c) d = ½(20)(20) + 20(60) + ½(20)(25) = 200 + 1200 + 250 = 1650 m", "4"));

K.push(probHead("Problem 6:  Conceptual Questions", "[10 marks]"));
K.push(M("**C1** (i) Particle — only the path and average speed matter over thousands of km. (ii) Rigid body — roll is a rotation, so size, shape and mass distribution matter. (iii) Particle for the berthing speed of the hull as a whole (rigid body only if yaw or contact at one end is analysed). Award 1 mark per correct choice and 2 for justification.", "5"));
K.push(M("**C2** The sign of a refers to direction along the axis, not to speeding up. Speed increases when v and a have the same sign. Example: a car moving in the −x direction and pressing the accelerator has v < 0, a < 0 and is speeding up; a ball falling with up taken as positive also has a = −g while its speed increases.", "5"));

K.push(probHead("Problem 7:  Colab Task", "[5 marks]"));
K.push(M("(a) Output shows v = 3t² − 12t + 9, a = 6t − 12 and total_distance(x, 0, 5) = 28.0 m.", "3"));
K.push(M("(b) Correct piecewise v–t and x–t plots matching Problem 5 (v_{max} = 20 m/s; x(105) = 1650 m).", "2"));
K.push(gap(120));
K.push(P("**Total: 100 marks.**  Quick answers: P1 28 m, 4.00 m/s, 5.60 m/s · P2 135/147/159 kN, 12.8 m · P3 2.94 m/s, 6.25 s, 34.7 m · P4 17.1 s, 342 m, 45.3 m/s, 107 m, v_{A} = 0.80 m/s, 1.60 m · P5 20.0 m/s, 1650 m"));

Promise.all([
  Packer.toBuffer(makeDoc(A, "Assignment 1 — Rectilinear Motion")).then((b) => fs.writeFileSync("MEC310_Assignment1.docx", b)),
  Packer.toBuffer(makeDoc(K, "Assignment 1 — Solution Key")).then((b) => fs.writeFileSync("MEC310_Assignment1_SolutionKey.docx", b)),
]).then(() => console.log("assignment + key written"));
