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
    if (tok.startsWith("**")) out.push(...runs(tok.slice(2, -2), { ...base, bold: true }));
    else if (tok.startsWith("*")) out.push(...runs(tok.slice(1, -1), { ...base, italics: true }));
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
const STEP = (t) => new Paragraph({ children: runs(t, { bold: true, color: BLUE }), spacing: { before: 100, after: 40 }, keepNext: true });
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
          altText: { title: label, description: desc.replace(/_\{([^}]*)\}/g, '$1').replace(/\^\{([^}]*)\}/g, '$1'), name: label } })] }),
        new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 0 }, children: [new TextRun({ text: label, bold: true, font: FONT, size: 20 })] }),
        new Paragraph({ alignment: AlignmentType.CENTER, children: runs(desc, { italics: true, size: 20, color: GREY }) }),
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


// ---------- tutorial problems ----------
const TP = (code, lvl, title, text) => [
  new Paragraph({ keepNext: true, spacing: { before: 100, after: 40 }, children: [
    new TextRun({ text: code + "  ", bold: true, color: GREEN, font: FONT }), new TextRun({ text: title, bold: true, font: FONT }),
    new TextRun({ text: "  [" + lvl + "]", italics: true, color: LGREY, size: 19, font: FONT })] }),
  P(text, { indent: { left: 300 } }),
];
const tutBox = (heading, items) => plainBox([
  new Paragraph({ children: [new TextRun({ text: heading, bold: true, color: GREEN, size: 23, font: FONT })], spacing: { after: 40 } }),
  ...items.flat()], PR_FILL, GBORDER);

// ---------- page-level building blocks ----------
function titleBlock(m) {
  return [
    new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: NAVY, space: 4 } }, spacing: { after: 20 },
      children: [new TextRun({ text: "MEC 310 — Dynamics", bold: true, color: NAVY, size: 30, font: FONT })] }),
    new Paragraph({ spacing: { before: 80, after: 120 },
      children: [new TextRun({ text: `TOPIC ${m.num}: ${m.title} — Week ${m.week}, Session ${m.session}`, bold: true, color: BLUE, size: 28, font: FONT })] }),
    P(`**${m.date}  ·  13:30–17:25**  (break 15:20–15:30; Colab build 16:55–17:25)`, {}, { color: NAVY }),
    P("Textbook reference: *Beer, Johnston & Cornwell, Vector Mechanics for Engineers: Dynamics, 12th Ed. (McGraw Hill, 2024)*"),
    P(`Sections covered: **${m.sections}**. Alternative reading: *Hibbeler, Engineering Mechanics: Dynamics, 15th Ed.*, ${m.hibbeler}.`),
    P(`Course learning outcome supported: **${m.clo}**.`),
    new Paragraph({ children: [new TextRun({ text: "By the end of this session you should be able to:", bold: true, font: FONT })], spacing: { before: 120, after: 60 } }),
    ...numbered(m.objectives),
  ];
}
const KEY = (items) => stripeBox([
  new Paragraph({ children: [new TextRun({ text: "Key Concepts to Take Away:", bold: true, color: NAVY, font: FONT })], spacing: { after: 80 } }),
  ...bullets(items)], NAVY, KC_FILL, "D9D9D9");
const COLABBOX = (nb, items) => plainBox([
  new Paragraph({ children: [new TextRun({ text: `Google Colab: ${nb}`, bold: true, color: NAVY, font: FONT })], spacing: { after: 80 } }),
  ...bullets(items)], KC_FILL, "BFBFBF");
const NOTICE = (title, lines) => plainBox([
  new Paragraph({ children: [new TextRun({ text: title, bold: true, color: "C00000", font: FONT })], spacing: { after: 60 } }),
  ...lines.map((l, i) => P(l, { spacing: { after: i === lines.length - 1 ? 0 : 40 } }))], "FFF4F4", "E6B8B7");
const WARN = (title, text) => NOTICE("⚠ " + title, [text]);
const NEXT = (text) => new Paragraph({ spacing: { before: 160 }, children: [
  new TextRun({ text: "Next: ", bold: true, font: FONT }), ...runs(text + " "),
  new TextRun({ text: "Read these sections before the next lecture.", italics: true, font: FONT })] });
const SOLN = () => new Paragraph({ children: [new TextRun({ text: "Solution:", bold: true, font: FONT })], spacing: { before: 80, after: 40 } });
const SPACE_LBL = () => new Paragraph({ children: [new TextRun({ text: "Solution space:", bold: true, font: FONT })], spacing: { before: 100 } });
const PART = (t) => P(t, { indent: { left: 300 }, spacing: { after: 40 } });
function inlineFig(file, wIn, hIn, label, desc) {
  return [new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: wIn * 96, height: hIn * 96 },
      altText: { title: label, description: desc.replace(/_\{([^}]*)\}/g, '$1').replace(/\^\{([^}]*)\}/g, '$1'), name: label } })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, children: [new TextRun({ text: label + " ", bold: true, size: 20, font: FONT }), ...runs(desc, { italics: true, size: 20, color: GREY })] })];
}
const example = (num, title, children) => stripeBox([exampleTitle(num, title), ...children], BLUE, EX_FILL, "BDD7EE");
const practice = (num, title, children, lines = 8) => plainBox([practiceTitle(num, title), ...children, SPACE_LBL(), ...space(lines)], PR_FILL, GBORDER);

function makeDoc(body, m, out) {
  const doc = new Document({
    creator: "Dr. Muhammad Saeed",
    title: `MEC 310 Dynamics — Topic ${m.num} Lecture Notes (Week ${m.week}, Session ${m.session})`,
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
        children: [new TextRun({ text: `MEC 310 Dynamics  |  Dr. Muhammad Saeed  |  Topic ${m.num}: ${m.title} (Week ${m.week}, Session ${m.session})   |   Beer et al., ${m.headerRef}`, size: 16, color: LGREY, font: FONT })] })] }) },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
        new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], size: 18, color: LGREY, font: FONT })] })] }) },
      children: body,
    }],
  });
  return Packer.toBuffer(doc).then((b) => { fs.writeFileSync(out, b); console.log(out + " written"); });
}

module.exports = { fs, Paragraph, TextRun, ImageRun, AlignmentType, PageBreak, NAVY, BLUE, LINK, GREY, LGREY, EX_FILL, PR_FILL, KC_FILL, GREEN, GBORDER, FONT, W,
  runs, P, blank, H1, H2, READ, DIVIDER, bullets, numbered, eqRun, EQ, EQL, EQN, stripeBox, plainBox, exampleTitle, practiceTitle, STEP, space, PSET,
  figure, dataTable, gap, TP, tutBox, titleBlock, KEY, COLABBOX, NOTICE, WARN, NEXT, SOLN, SPACE_LBL, PART, inlineFig, example, practice, makeDoc };
