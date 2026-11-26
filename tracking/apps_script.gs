/**
 * MEC 310 progress tracker — Google Apps Script web app.
 *
 * SET-UP (once, ~5 minutes):
 *  1. Create a Google Sheet called "MEC310 Tracker". Rename the first tab to "log".
 *  2. In the sheet: Extensions → Apps Script. Delete the sample code, paste this file, save.
 *  3. Deploy → New deployment → type "Web app".
 *       Execute as: Me        Who has access: Anyone
 *     Click Deploy, authorise, and copy the Web app URL (ends in /exec).
 *  4. Paste that URL into mec310dyn/tracking.py (TRACK_URL) and into the notebooks' setup cell.
 *  5. Open the sheet once: the "summary" tab builds itself from the log.
 *
 * Each save from a student notebook appends one row to "log".
 */
const HEADERS = ["timestamp", "student_id", "student_name", "session", "functions", "tests_passed", "tests_total"];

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

function doGet() {
  return ContentService.createTextOutput("MEC310 tracker is running").setMimeType(ContentService.MimeType.TEXT);
}

// A pivot-style "summary" tab: one row per student, one column per session, latest tests_passed/total.
function ensureSummary(ss) {
  let s = ss.getSheetByName("summary");
  if (!s) { s = ss.insertSheet("summary"); }
  s.getRange("A1").setValue("Student ID");
  s.getRange("B1").setValue("Name");
  s.getRange("C1").setValue("Sessions logged");
  s.getRange("D1").setValue("Last save");
  s.getRange("A2").setFormula(
    '=IFERROR(SORT(UNIQUE(FILTER(log!B2:B, log!B2:B<>""))), "")');
  s.getRange("B2").setFormula(
    '=ARRAYFORMULA(IF(A2:A="", "", IFERROR(VLOOKUP(A2:A, log!B:C, 2, FALSE), "")))');
  s.getRange("C2").setFormula(
    '=ARRAYFORMULA(IF(A2:A="", "", COUNTUNIQUEIFS(log!D:D, log!B:B, A2:A)))');
  s.getRange("D2").setFormula(
    '=ARRAYFORMULA(IF(A2:A="", "", IFERROR(TEXT(MAXIFS(log!A:A, log!B:B, A2:A), "ddd d mmm hh:mm"), "")))');
  s.setFrozenRows(1);
}
