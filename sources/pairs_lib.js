// Renders the problem pairs written by plib.py: "Illustrative Problem" (solved, instructor) and
// "Your Turn" (students, with working space), plus the full-solutions appendix and extra practice.
const L = require("/home/claude/course/notes_lib.js");
const { fs, Paragraph, TextRun, PageBreak, NAVY, BLUE, GREEN, LGREY, GREY, FONT, EX_FILL, PR_FILL, GBORDER,
  runs, P, H1, H2, EQL, STEP, SOLN, stripeBox, plainBox, space, inlineFig, gap } = L;

const { boardBox, sideColumn, MAIN_IN } = require("/home/claude/course/board_lib.js");
const PJ = JSON.parse(fs.readFileSync("problems.json", "utf8"));

const title = (label, num, t, color, tag) => new Paragraph({ keepNext: true, spacing: { after: 100 }, children: [
  new TextRun({ text: `${label} ${num}  `, bold: true, color, size: 23, font: FONT }),
  ...runs(t, { bold: true, color, size: 23 }),
  new TextRun({ text: `  (${tag})`, italics: true, color: LGREY, size: 20, font: FONT })] });

const statement = (p) => {
  const out = p.text.map((t) => /^\([a-z]\)/.test(t) ? P(t, { indent: { left: 300 }, spacing: { after: 40 } }) : P(t));
  if (p.fig) {
    const [f, w, h, lab, cap] = p.fig, k = Math.min(1, MAIN_IN / w);
    out.push(...inlineFig(f, w * k, h * k, lab, cap));
  }
  return out;
};

const solution = (p) => {
  const out = [];
  for (const s of p.steps) {
    if (s.kind === "note") out.push(P(s.text, { indent: { left: 400 } }));
    else { out.push(STEP(s.text)); s.eqs.forEach((k) => out.push(EQL(k))); }
  }
  if (p.answer) out.push(new Paragraph({ spacing: { before: 80, after: 0 }, children: [
    new TextRun({ text: "Answer: ", bold: true, color: NAVY, font: FONT }), ...runs(p.answer, { bold: true })] }));
  return out;
};

const checkLine = (p) => p.check ? [new Paragraph({ spacing: { before: 60, after: 0 }, children: [
  new TextRun({ text: "🧮 Check it: ", bold: true, color: BLUE, size: 20, font: FONT }),
  ...p.check.split(" · ").flatMap((c, i) => [...(i ? [new TextRun({ text: "  ·  ", color: LGREY, size: 18, font: FONT })] : []),
    /^(app|Colab|sympy)/.test(c) ? new TextRun({ text: c, size: 19, color: GREY, font: FONT }) : new TextRun({ text: c, size: 18, color: "1F3864", font: "Consolas" })])] })] : [];

// All pairs of one section, in order
function pairs(section) {
  const out = [];
  for (const it of PJ.pairs.filter((q) => q.section === String(section))) {
    out.push(boardBox([title("Illustrative Problem", it.num, it.A.title, NAVY, "solved in class"), ...statement(it.A), SOLN(), ...solution(it.A), ...checkLine(it.A)],
      sideColumn(PJ.cards, it.A.uses), { stripe: BLUE, fill: EX_FILL, border: "9DC3E6" }));
    out.push(gap());
    out.push(boardBox([title("Your Turn", it.num, it.B.title, GREEN, "solve it yourself"), ...statement(it.B),
      new Paragraph({ children: [new TextRun({ text: "Working:", bold: true, font: FONT })], spacing: { before: 100 } }),
      ...space(it.B.lines || 10), ...checkLine(it.B),
      new Paragraph({ children: [new TextRun({ text: "Full solution: end of these notes.", italics: true, color: LGREY, size: 19, font: FONT })] })],
      sideColumn(PJ.cards, it.B.uses), { stripe: GBORDER, fill: PR_FILL, border: GBORDER }));
    out.push(gap());
  }
  return out;
}

// Extra practice (answers only), shown as a compact list
function morePractice(heading) {
  if (!PJ.more.length) return [];
  const out = [H1(heading || "More Practice")];
  out.push(P("Further problems for revision. Answers are given; work them the same way as the Your Turn problems."));
  for (const m of PJ.more) {
    out.push(new Paragraph({ keepNext: true, spacing: { before: 100, after: 40 }, children: [
      new TextRun({ text: m.code + "  ", bold: true, color: GREEN, font: FONT }), ...runs(m.title, { bold: true })] }));
    out.push(P(m.text, { indent: { left: 300 } }));
    out.push(P("Answer: " + m.answer, { indent: { left: 300 } }, { italics: true, color: GREY }));
  }
  return out;
}

// Appendix: full worked solutions to every Your Turn
function appendix() {
  const out = [new Paragraph({ children: [new PageBreak()] }), H1("Full Solutions to the Your Turn Problems")];
  out.push(P("Try each problem before reading its solution. The steps follow the same pattern as the Illustrative Problem it is paired with."));
  for (const it of PJ.pairs) {
    out.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 60 }, children: [
      new TextRun({ text: `Your Turn ${it.num}  `, bold: true, color: GREEN, size: 23, font: FONT }), ...runs(it.B.title, { bold: true, color: GREEN, size: 23 })] }));
    out.push(...solution(it.B));
  }
  return out;
}

module.exports = { pairs, morePractice, appendix, PJ };
