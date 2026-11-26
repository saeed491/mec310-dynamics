/**
 * MEC 310 progress tracker — Google Apps Script web app  (v2: adds read-back for the course app)
 *
 * SET-UP (once):
 *  1. Google Sheet "MEC310 Tracker", first tab renamed "log".
 *  2. Extensions → Apps Script → paste this file → save.
 *  3. Deploy → New deployment → Web app → Execute as: Me · Who has access: Anyone → Deploy → copy the /exec URL.
 *  4. Paste the URL into mec310dyn/tracking.py (TRACK_URL) and the notebooks' setup cell.
 *
 * UPDATING (after editing this file): Deploy → Manage deployments → ✎ → Version: New version → Deploy.
 *          The URL does not change.
 *
 * INSTRUCTOR_PIN protects the full-class read-back used by the app's instructor dashboard. Change it.
 */
const HEADERS = ["timestamp", "student_id", "student_name", "session", "functions", "tests_passed", "tests_total"];
const INSTRUCTOR_PIN = "mec310";

function doPost(e) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName("log");
  if (!sheet) { sheet = ss.insertSheet("log"); }
  if (sheet.getLastRow() === 0) { sheet.appendRow(HEADERS); sheet.setFrozenRows(1); }
  const d = JSON.parse(e.postData.contents);
  sheet.appendRow(HEADERS.map(h => d[h] !== undefined ? d[h] : ""));
  ensureSummary(ss);
  return ContentService.createTextOutput("ok").setMimeType(ContentService.MimeType.TEXT);
}

// GET ?student_id=123            → that student's rows (JSON)
// GET ?pin=<INSTRUCTOR_PIN>      → all rows (JSON)
// GET (no params)                → "MEC310 tracker is running"
function doGet(e) {
  const p = (e && e.parameter) || {};
  if (!p.student_id && p.pin !== INSTRUCTOR_PIN) {
    return ContentService.createTextOutput("MEC310 tracker is running").setMimeType(ContentService.MimeType.TEXT);
  }
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("log");
  const out = [];
  if (sheet && sheet.getLastRow() > 1) {
    const rows = sheet.getRange(2, 1, sheet.getLastRow() - 1, HEADERS.length).getValues();
    rows.forEach(r => {
      const obj = {}; HEADERS.forEach((h, i) => obj[h] = r[i] instanceof Date ? r[i].toISOString() : r[i]);
      if (p.pin === INSTRUCTOR_PIN || String(obj.student_id) === String(p.student_id)) out.push(obj);
    });
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

function ensureSummary(ss) {
  let s = ss.getSheetByName("summary");
  if (!s) { s = ss.insertSheet("summary"); }
  s.getRange("A1").setValue("Student ID");
  s.getRange("B1").setValue("Name");
  s.getRange("C1").setValue("Sessions logged");
  s.getRange("D1").setValue("Last save");
  s.getRange("A2").setFormula('=IFERROR(SORT(UNIQUE(FILTER(log!B2:B, log!B2:B<>""))), "")');
  s.getRange("B2").setFormula('=ARRAYFORMULA(IF(A2:A="", "", IFERROR(VLOOKUP(A2:A, log!B:C, 2, FALSE), "")))');
  s.getRange("C2").setFormula('=ARRAYFORMULA(IF(A2:A="", "", COUNTUNIQUEIFS(log!D:D, log!B:B, A2:A)))');
  s.getRange("D2").setFormula('=ARRAYFORMULA(IF(A2:A="", "", IFERROR(TEXT(MAXIFS(log!A:A, log!B:B, A2:A), "ddd d mmm hh:mm"), "")))');
  s.setFrozenRows(1);
}
