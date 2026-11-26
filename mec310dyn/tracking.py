"""Progress tracking: one row per library save, posted to the instructor's Google Sheet.

The sheet is fed by a Google Apps Script web app (see tracking/apps_script.gs).
Nothing is sent if TRACK_URL is empty, so the notebooks keep working before the sheet exists.
"""
import json
import datetime as _dt
import urllib.request

TRACK_URL = "https://script.google.com/macros/s/AKfycbxmLeyPWhmX5AXpLZPbPy_fpP0KrT-Ju2Pu5wPPVBqGQ05YGlsMbxPC4LluAkRfFoED/exec"


def log_save(student_id, student_name, session, functions, tests_passed, tests_total, url=None):
    """Append a row (timestamp, id, name, session, functions, passed/total) to the tracker sheet."""
    url = url or TRACK_URL
    row = {
        "timestamp": _dt.datetime.now().isoformat(timespec="seconds"),
        "student_id": str(student_id).strip(),
        "student_name": str(student_name).strip(),
        "session": session,
        "functions": ", ".join(functions),
        "tests_passed": int(tests_passed),
        "tests_total": int(tests_total),
    }
    if not url:
        return "tracking off (no TRACK_URL)"
    data = json.dumps(row).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode()[:200]
    except Exception as e:             # never let tracking break a student's notebook
        return f"tracking failed: {type(e).__name__}"
