const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, AlignmentType, WidthType,
  ShadingType, BorderStyle, VerticalAlign, Footer, PageNumber } = require("docx");

const NAVY = "1F3864", BLUE = "2E5D9B", GREEN = "2D6A1F", LGREY = "767676", FONT = "Calibri";
const W = 10466;
const B = (c, s = 4) => ({ style: BorderStyle.SINGLE, size: s, color: c });
const allB = (c, s) => ({ top: B(c, s), bottom: B(c, s), left: B(c, s), right: B(c, s) });
const shade = (f) => ({ fill: f, type: ShadingType.CLEAR, color: "auto" });
const run = (text, o = {}) => new TextRun({ text, font: FONT, size: 20, ...o });

function bar(text, fill, size = 26, sub) {
  const bd = { style: BorderStyle.SINGLE, size: 24, color: fill, space: 4 };
  const border = { top: bd, bottom: bd, left: bd, right: bd };
  const children = [run(text, { bold: true, color: "FFFFFF", size })];
  if (sub) children.push(new TextRun({ break: 1 }), run(sub, { bold: true, color: "FFFFFF", size: 22 }));
  return new Paragraph({ keepNext: true, keepLines: true, shading: shade(fill), border, indent: { left: 120, right: 120 },
    spacing: { before: 60, after: 60 }, children });
}
const gap = (a = 120, keep = false) => new Paragraph({ keepNext: keep, children: [run("")], spacing: { after: a } });

function table(header, rows, widths, opt = {}) {
  const cell = (content, i, head, r) => new TableCell({
    width: { size: widths[i], type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
    shading: shade(head ? NAVY : (opt.fills && opt.fills[r]) || (r % 2 ? "F7F9FC" : "FFFFFF")),
    borders: allB("BFBFBF"), margins: { top: 70, bottom: 70, left: 100, right: 100 },
    children: (Array.isArray(content) ? content : [content]).map((c) => typeof c === "string"
      ? new Paragraph({ alignment: (head || (opt.center || []).includes(i)) ? AlignmentType.CENTER : AlignmentType.LEFT,
          children: [run(c, head ? { bold: true, color: "FFFFFF" } : (i === 0 ? { bold: true, color: NAVY } : {}))] })
      : c),
  });
  return new Table({ width: { size: widths.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: header.map((h, i) => cell(h, i, true, 0)) }),
      ...rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, i, false, ri)) }))] });
}

// ---------------- data ----------------
const sessions = [
  // week, session, code, title, sections, status, contents[], colab, note
  [1, 1, "T01", "Introduction to Dynamics", "Ch. 11 intro, §11.1A", "done",
    ["Kinematics vs kinetics; particle vs rigid body", "Newton's laws, gravitation, weight; SI and US units; dimensional homogeneity",
     "Position, displacement, distance, velocity, acceleration; motion graphs"],
    "weight(), kinematics_from_x(), total_distance()", ""],
  [1, 2, "T02", "Rectilinear Motion & Motion of Several Particles", "§11.1B–11.3", "pending",
    ["Determining the motion from a = f(t), f(x), f(v)", "Uniform and uniformly accelerated motion",
     "Relative motion; dependent motion (blocks and pulleys); graphical solutions"],
    "motion_from_a(), uniform_accel(), dependent_motion()", ""],
  [2, 3, "T03", "Curvilinear Motion of Particles", "§11.4–11.5", "pending",
    ["Position, velocity and acceleration vectors; rectangular components", "Projectile motion; motion relative to a translating frame",
     "Tangential–normal and radial–transverse components"],
    "projectile(), nt_components(), polar_components()", ""],
  [2, 4, "T04", "Kinetics of Particles: Newton's Second Law", "§12.1–12.2", "pending",
    ["Equations of motion in rectangular, n–t and r–θ components", "Dynamic equilibrium; problems with friction and curves",
     "Angular momentum; central-force motion (overview)"],
    "newton2_rect(), banked_curve(), central_force_speed()", "Quiz 1 (Ch. 11) — first 30 min"],
  [3, 5, "T05", "Energy Methods for Particles", "§13.1–13.2", "pending",
    ["Work of a force (weight, spring, friction); kinetic energy", "Principle of work and energy; power and efficiency",
     "Potential energy, conservative forces, conservation of energy"],
    "work_of_force(), work_energy_speed(), power_efficiency()", ""],
  [3, 6, "T06", "Momentum Methods for Particles", "§13.3–13.4", "pending",
    ["Principle of impulse and momentum; impulsive motion", "Direct and oblique central impact; coefficient of restitution",
     "Choosing between Newton, energy and momentum methods"],
    "impulse(), direct_impact(), oblique_impact()", "Midterm review — last 30 min (replaces Colab build)"],
  [4, 7, "MID", "Midterm Exam (Ch. 11–13) & Project Launch", "—", "exam",
    ["Midterm exam (25%) — CLO 1–3", "Project briefing: teams, topics, deliverables, tools (Python/MATLAB/ANSYS/SOLIDWORKS)"],
    "—", ""],
  [4, 8, "T07", "Systems of Particles", "§14.1–14.2", "pending",
    ["Linear and angular momentum of a system; motion of the mass centre", "Conservation of momentum for a system",
     "Work–energy and impulse–momentum for systems of particles"],
    "mass_centre(), system_momentum(), explosion_split()", ""],
  [5, 9, "T08", "Kinematics of Rigid Bodies", "§15.1–15.4", "pending",
    ["Translation; rotation about a fixed axis", "General plane motion — absolute and relative velocity; instantaneous centre",
     "General plane motion — relative acceleration (linkages, rolling wheels)"],
    "rb_velocity(), instant_centre(), rb_acceleration()", ""],
  [5, 10, "T09", "Plane Kinetics of Rigid Bodies: Forces and Accelerations", "§16.1–16.2", "pending",
    ["Mass moment of inertia; ΣF = m a_G and ΣM_G = I α", "Translation, fixed-axis rotation and general plane motion",
     "Constrained plane motion: rolling, linkages"],
    "moment_of_inertia(), rb_equations(), rolling_disk()", "Quiz 2 (Ch. 15) — first 30 min"],
  [6, 11, "T10", "Rigid Bodies: Energy and Momentum Methods", "§17.1–17.3", "pending",
    ["Kinetic energy of a rigid body; work–energy; power", "Angular impulse and momentum; conservation of angular momentum",
     "Eccentric impact; final-exam overview"],
    "rb_kinetic_energy(), rb_work_energy(), angular_impulse()", ""],
  [6, 12, "PRJ", "Project Presentations & Final Exam", "All", "exam",
    ["Team project presentations and reports (15%) — CLO 7–9", "Final exam (40%) — CLO 1–6", "Demo: MEC 310 course app built from the class library"],
    "—", ""],
];

const DATES = {1: "Mon 4 Jan", 2: "Wed 6 Jan", 3: "Mon 11 Jan", 4: "Wed 13 Jan", 5: "Mon 18 Jan", 6: "Wed 20 Jan", 7: "Mon 25 Jan", 8: "Wed 27 Jan", 9: "Mon 1 Feb", 10: "Wed 3 Feb", 11: "Mon 8 Feb", 12: "Wed 10 Feb"};
const ASSIGN = {1:["📝 A1 issued (T01–T02) — due S3, Mon 11 Jan 13:30"],3:["✅ A1 due 13:30","📝 A2 issued (T03–T04) — due S5, Mon 18 Jan 13:30"],
  5:["✅ A2 due 13:30","📝 A3 issued (T05–T06) — due S7, Mon 25 Jan 13:30"],7:["✅ A3 due 13:30 (before the midterm)","📝 A4 issued (T07) — due S9, Mon 1 Feb 13:30"],
  9:["✅ A4 due 13:30","📝 A5 issued (T08–T09) — due S11, Mon 8 Feb 13:30"],11:["✅ A5 due 13:30","📝 A6 issued (T10, short set) — due S12, Wed 10 Feb 13:30"],12:["✅ A6 due 13:30"]};
const tag = { done: ["[done]", GREEN], pending: ["[pending]", "C55A11"], exam: ["[assessment]", "7030A0"] };

// ---------------- build ----------------
const body = [];
body.push(bar("MEC 310 — Dynamics", NAVY, 28, "Winter 2026–27  |  Mon & Wed 13:30–17:25  |  4 Jan – 10 Feb 2027  |  12 Sessions"));
body.push(gap());
body.push(new Paragraph({ spacing: { after: 100 }, children: [run("10 teaching sessions · 1 midterm session · 1 project presentation and final exam session. Session times: 13:30–15:20, break, 15:30–17:25; the last 30 minutes (16:55–17:25) of every teaching session is the Colab build. Each teaching session has its own lecture notes (.docx) and Colab notebook (.ipynb). One assignment per week: issued in the week's first session, due at the start of the third session after it.", { size: 21 })] }));
body.push(bar("Schedule Overview", BLUE, 24));
body.push(gap(80));
const weeks = [
  ["Wk 1", "Kinematics of Particles I (Ch. 11)", "T01 Introduction to Dynamics  |  T02 Rectilinear Motion & Several Particles", "S1–S2"],
  ["Wk 2", "Particles: Curvilinear Motion & Newton's Law (Ch. 11–12)", "T03 Curvilinear Motion  |  T04 Newton's Second Law  (Quiz 1)", "S3–S4"],
  ["Wk 3", "Energy & Momentum Methods (Ch. 13)", "T05 Work & Energy  |  T06 Impulse, Momentum & Impact", "S5–S6"],
  ["Wk 4", "Midterm & Systems of Particles (Ch. 14)", "MIDTERM (Ch. 11–13) + Project Launch  |  T07 Systems of Particles", "S7–S8"],
  ["Wk 5", "Rigid Bodies: Kinematics & Kinetics (Ch. 15–16)", "T08 Rigid-Body Kinematics  |  T09 Forces & Accelerations  (Quiz 2)", "S9–S10"],
  ["Wk 6", "Rigid Bodies: Energy & Momentum (Ch. 17) & Close", "T10 Energy & Momentum Methods  |  Project Presentations & Final Exam", "S11–S12"],
];
const wkDates = ["4 & 6 Jan", "11 & 13 Jan", "18 & 20 Jan", "25 & 27 Jan", "1 & 3 Feb", "8 & 10 Feb"];
body.push(table(["Week", "Dates", "Theme", "Topics covered", "Sessions"], weeks.map((w, i) => [w[0], wkDates[i], w[1], w[2], w[3]]), [800, 1300, 2700, 4566, 1100], { center: [1, 4] }));
body.push(gap(200));

body.push(bar("Assessment Map (from the course syllabus)", BLUE, 24));
body.push(gap(80));
body.push(table(["Assessment", "Weight", "When", "Content / CLOs"], [
  ["Quiz 1", "10%", "S4 Wed 13 Jan, 13:30–14:00", "Ch. 11 kinematics of particles — CLO 1"],
  ["Midterm", "25%", "S7 Mon 25 Jan", "Ch. 11–13 — CLO 1–3"],
  ["Quiz 2", "10%", "S10 Wed 3 Feb, 13:30–14:00", "Ch. 15 kinematics of rigid bodies — CLO 4"],
  ["Project", "15%", "Launched S7 (25 Jan); presented S12 (10 Feb)", "Computational dynamics model and report — CLO 7–9"],
  ["Final exam", "40%", "S12 Wed 10 Feb (or exam period)", "All chapters — CLO 1–6"],
  ["Assignments A1–A6", "TBC", "Weekly — see below", "Not in the current syllabus weights — confirm"],
], [1700, 1100, 3000, 4666], { center: [1] }));
body.push(gap(200));

body.push(bar("Weekly Assignments", BLUE, 24));
body.push(gap(80));
body.push(table(["No.", "Covers", "Issued", "Due (hard copy + Colab link)"], [
  ["A1", "T01–T02  Introduction; rectilinear motion", "S1 Mon 4 Jan", "S3 Mon 11 Jan, 13:30"],
  ["A2", "T03–T04  Curvilinear motion; Newton's 2nd law", "S3 Mon 11 Jan", "S5 Mon 18 Jan, 13:30"],
  ["A3", "T05–T06  Work–energy; impulse–momentum", "S5 Mon 18 Jan", "S7 Mon 25 Jan, 13:30"],
  ["A4", "T07  Systems of particles", "S7 Mon 25 Jan", "S9 Mon 1 Feb, 13:30"],
  ["A5", "T08–T09  Rigid-body kinematics and kinetics", "S9 Mon 1 Feb", "S11 Mon 8 Feb, 13:30"],
  ["A6", "T10  Rigid-body energy and momentum (short set)", "S11 Mon 8 Feb", "S12 Wed 10 Feb, 13:30"],
], [800, 4366, 2300, 3000], { center: [2, 3] }));
body.push(new Paragraph({ spacing: { before: 60, after: 200 }, children: [run("Solutions are released on the LMS after each due time. A3 is due before the midterm starts, so its solutions can be reviewed for the exam only if released the same morning — consider an earlier deadline (Sat 23 Jan) if you want them as revision. A6 has a 2-day window, so keep it to 2–3 problems.", { italics: true, color: LGREY, size: 18 })] }));
body.push(bar("Detailed Session Plan", BLUE, 24));
body.push(gap(80));
const weekTitles = {
  1: "Week 1 — Kinematics of Particles I — Chapter 11", 2: "Week 2 — Curvilinear Motion & Newton's Second Law — Ch. 11–12",
  3: "Week 3 — Energy and Momentum Methods for Particles — Ch. 13", 4: "Week 4 — Midterm & Systems of Particles — Ch. 14",
  5: "Week 5 — Rigid Bodies: Kinematics and Kinetics — Ch. 15–16", 6: "Week 6 — Rigid Bodies: Energy & Momentum — Ch. 17 & Close",
};
let lastWeek = 0;
for (const [wk, s, code, title, secs, st, contents, colab, note] of sessions) {
  if (wk !== lastWeek) { if (lastWeek) body.push(gap(160)); body.push(bar(weekTitles[wk], NAVY, 22)); body.push(gap(60, true)); lastWeek = wk; }
  const [tg, tc] = tag[st];
  const right = [
    new Paragraph({ spacing: { after: 60 }, children: [run(code + "  ", { bold: true, color: NAVY, size: 22 }), run(title, { bold: true, size: 22 }),
      run("  " + tg, { italics: true, color: tc }), run("   " + (secs === "—" || secs === "All" ? "" : "Beer " + secs), { italics: true, color: LGREY, size: 18 })] }),
    ...contents.map((c) => new Paragraph({ spacing: { after: 30 }, indent: { left: 200 }, children: [run("•  " + c)] })),
  ];
  if (colab !== "—") right.push(new Paragraph({ spacing: { before: 60, after: 0 }, children: [run("Colab build (last 30 min): ", { bold: true, color: GREEN }), run(colab, { font: "Consolas", size: 18 })] }));
  if (note) right.push(new Paragraph({ spacing: { before: 40 }, children: [run("★ " + note, { bold: true, color: "C00000", size: 19 })] }));
  for (const a of (ASSIGN[s] || [])) right.push(new Paragraph({ spacing: { before: 30 }, children: [run(a, { bold: true, color: "7A4B00", size: 19 })] }));
  const fill = st === "exam" ? "F3EEF8" : "EBF3FB";
  body.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [1500, W - 1500], rows: [new TableRow({ cantSplit: true, children: [
    new TableCell({ width: { size: 1500, type: WidthType.DXA }, shading: shade(st === "exam" ? "5B3B8C" : BLUE), borders: allB("BFBFBF"), verticalAlign: VerticalAlign.CENTER,
      children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [run(`Session ${s}`, { bold: true, color: "FFFFFF", size: 22 })] }),
                 new Paragraph({ alignment: AlignmentType.CENTER, children: [run(DATES[s], { bold: true, color: "FFFFFF", size: 19 })] }),
                 new Paragraph({ alignment: AlignmentType.CENTER, children: [run("13:30–17:25", { color: "FFFFFF", size: 17 })] })] }),
    new TableCell({ width: { size: W - 1500, type: WidthType.DXA }, shading: shade(fill), borders: allB("BFBFBF"), margins: { top: 100, bottom: 100, left: 160, right: 160 }, children: right }),
  ] })] }));
  body.push(gap(60));
}
body.push(gap(160));
body.push(bar("Course Library → Course App", BLUE, 24));
body.push(gap(80, true));
body.push(new Paragraph({ spacing: { after: 80 }, children: [run("Every Colab build adds tested functions to one Python file, ", {}), run("mec310dyn.py", { font: "Consolas", size: 19 }),
  run(", saved in each student's Google Drive (MyDrive/MEC310). By Session 11 it holds about 30 functions covering the whole course. Projects use it, and the MEC 310 web app (Streamlit or Flet) is a front end that calls these same functions.")] }));
body.push(new Paragraph({ spacing: { before: 120 }, children: [
  run("Legend: ", { bold: true, size: 18 }), run("[done] ", { italics: true, color: GREEN, size: 18 }), run("= notes .docx + Colab .ipynb complete   ", { size: 18 }),
  run("[pending] ", { italics: true, color: "C55A11", size: 18 }), run("= to be built   ", { size: 18 }),
  run("[assessment] ", { italics: true, color: "7030A0", size: 18 }), run("= exam / presentation session", { size: 18 })] }));
body.push(new Paragraph({ children: [run("Textbook: Beer, Johnston & Cornwell, Vector Mechanics for Engineers: Dynamics, 12th Ed. | Abu Dhabi University | MEC 310", { size: 18, color: LGREY })] }));
body.push(new Paragraph({ children: [run("Section numbers follow the 12th-edition layout; check them against your copy of the book.", { size: 18, italics: true, color: LGREY })] }));

const doc = new Document({
  creator: "Dr. Muhammad Saeed", title: "MEC 310 Dynamics — 6-Week Schedule",
  styles: { default: { document: { run: { font: FONT, size: 20 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 720, right: 720, bottom: 720, left: 720 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], size: 16, color: LGREY, font: FONT })] })] }) },
    children: body }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("MEC310_6Week_Schedule.docx", b); console.log("ok"); });
