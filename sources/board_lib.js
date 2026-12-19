// Board-style layouts for the lecture notes.
//  DERIV(title, rows): derivation table. Left = the derivation step by step (what goes on the board),
//                      right = empty column where the student writes the same derivation.
//  boardBox(...):      problem box. Wide left = statement and working (main board),
//                      narrow right = "Equations needed" (side board).
const { Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, VerticalAlign, TabStopType } = require("docx");
const L = require("/home/claude/course/notes_lib.js");
const { Paragraph, TextRun, NAVY, BLUE, GREY, LGREY, FONT, W, runs } = L;

const B = (color, size = 4, style = BorderStyle.SINGLE) => ({ style, size, color });
const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const M = { top: 100, bottom: 100, left: 160, right: 160 };
const cell = (width, children, o = {}) => new TableCell({ width: { size: width, type: WidthType.DXA }, margins: M, children, ...o });
const shade = (fill) => ({ fill, type: ShadingType.CLEAR, color: "auto" });
const eqRun = (k) => new TextRun({ text: `EQ::${k}`, font: FONT });
const CIRC = ["①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨", "⑩"];

// ---------------- derivations ----------------
const DL = 5900, DR = W - DL;
function DERIV(title, rows) {
  const hb = { top: B(NAVY), bottom: B(NAVY), left: B(NAVY), right: B(NAVY) };
  const head = new TableRow({ tableHeader: true, cantSplit: true, children: [
    cell(DL, [new Paragraph({ children: [new TextRun({ text: "Derivation  ", bold: true, color: "FFFFFF", font: FONT }),
      ...runs(title, { color: "FFFFFF", bold: true })] })], { shading: shade(NAVY), borders: hb }),
    cell(DR, [new Paragraph({ children: [new TextRun({ text: "✍ Derive it yourself, step by step", bold: true, color: "FFFFFF", font: FONT })] })],
      { shading: shade(NAVY), borders: hb }),
  ] });
  const body = rows.map((r, i) => {
    const res = !!r.num || !!r.res;
    const kids = [new Paragraph({ spacing: { after: 40 }, children: [
      new TextRun({ text: CIRC[i] + "  ", bold: true, color: BLUE, font: FONT, size: 24 }), ...runs(r.text, { size: 21 })] })];
    if (r.eq) kids.push(new Paragraph({ spacing: { before: 40, after: 40 }, indent: { left: 360 },
      tabStops: [{ type: TabStopType.RIGHT, position: DL - 340 }],
      children: [eqRun(r.eq), ...(r.num ? [new TextRun({ text: `\t(${r.num})`, bold: true, color: NAVY, font: FONT })] : [])] }));
    const bd = { top: B("BFBFBF"), bottom: B("BFBFBF"), left: B(NAVY), right: B("BFBFBF") };
    const bdR = { top: B("BFBFBF"), bottom: B("BFBFBF"), left: B("BFBFBF"), right: B(NAVY) };
    const blank = Array.from({ length: r.space || 2 }, () => new Paragraph({ children: [new TextRun("")] }));
    return new TableRow({ cantSplit: true, children: [
      cell(DL, kids, { borders: bd, shading: res ? shade("EBF3FB") : undefined }),
      cell(DR, blank, { borders: bdR }),
    ] });
  });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [DL, DR], rows: [head, ...body] });
}

// ---------------- problem box with side column ----------------
const S = 160, SIDE = 3000, MAIN = W - S - SIDE;
function sideColumn(cards, uses) {
  const out = [new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: "Equations needed", bold: true, color: NAVY, size: 21, font: FONT })],
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: NAVY, space: 2 } } })];
  for (const u of uses) {
    const c = cards[u];
    out.push(new Paragraph({ spacing: { before: 80, after: 0 }, keepNext: true, children: [
      new TextRun({ text: /^\d/.test(u) ? `(${u})  ` : "", bold: true, color: NAVY, size: 18, font: FONT }),
      ...runs(c.label, { italics: true, color: GREY, size: 18 })] }));
    out.push(new Paragraph({ spacing: { before: 20, after: 40 }, children: [eqRun(c.key)] }));
  }
  if (!uses.length) out.push(new Paragraph({ children: [new TextRun({ text: "—", color: LGREY, font: FONT })] }));
  return out;
}
function boardBox(main, side, o) {
  const b = B(o.border, 6);
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [S, MAIN, SIDE], rows: [new TableRow({ cantSplit: true, children: [
    new TableCell({ width: { size: S, type: WidthType.DXA }, shading: shade(o.stripe), borders: { top: B(o.stripe), bottom: B(o.stripe), left: B(o.stripe), right: B(o.stripe) }, children: [new Paragraph("")] }),
    cell(MAIN, main, { shading: shade(o.fill), borders: { top: b, bottom: b, left: b, right: B(o.border, 4, BorderStyle.DASHED) } }),
    cell(SIDE, side, { shading: shade("FFFFFF"), borders: { top: b, bottom: b, left: B(o.border, 4, BorderStyle.DASHED), right: b } }),
  ] })] });
}
const MAIN_IN = (MAIN - 2 * M.left) / 1440 - 0.1;   // usable figure width in the main column, inches

module.exports = { DERIV, boardBox, sideColumn, MAIN_IN };
