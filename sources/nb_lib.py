"""Shared building blocks for the MEC 310 session notebooks."""
import nbformat as nbf

GITHUB = "https://github.com/saeed491/mec310-dynamics"
TRACK_URL = "https://script.google.com/macros/s/AKfycbxmLeyPWhmX5AXpLZPbPy_fpP0KrT-Ju2Pu5wPPVBqGQ05YGlsMbxPC4LluAkRfFoED/exec"


class NB:
    def __init__(self):
        self.cells = []

    def md(self, s):
        self.cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))

    def code(self, s):
        self.cells.append(nbf.v4.new_code_cell(s.strip("\n")))

    def save(self, path):
        nb = nbf.v4.new_notebook()
        nb.cells = self.cells
        nb.metadata = {"colab": {"provenance": []}, "kernelspec": {"name": "python3", "display_name": "Python 3"},
                       "language_info": {"name": "python"}}
        nbf.write(nb, path)
        print(path, "written,", len(self.cells), "cells")


def header(nb, num, title, session_line, book, rows):
    table = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in rows)
    nb.md(f"""
# MEC 310 — Dynamics
## Topic {num}: {title} — {session_line}

**Textbook:** Beer, Johnston & Cornwell, *Vector Mechanics for Engineers: Dynamics*, 12th Ed.
**Sections:** {book}

---

| Section | Content | Sliders |
|---|---|---|
{table}

> **How to use:** fill in your student ID and name in the Setup cell, then `Runtime → Run all`. Move any slider and the plots update instantly.
> **Your own copy:** `File → Save a copy in Drive`. The course library you build in the last section is saved to your Google Drive and grows every session.
> **Course app:** every tool here also lives in the MEC 310 web app (link on the LMS).
""")


def setup(nb, extra_imports=""):
    nb.code(f"""
# ── Setup (run once) ──────────────────────────────────────────────
import sys, os
IN_COLAB = 'google.colab' in sys.modules
if IN_COLAB:
    !pip install ipywidgets --quiet

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, Markdown
from scipy.integrate import solve_ivp, quad
{extra_imports}
plt.rcParams.update({{
    'font.family': 'serif', 'font.size': 11,
    'axes.labelsize': 12, 'axes.titlesize': 13,
    'axes.spines.top': False, 'axes.spines.right': False,
    'figure.dpi': 110,
}})

NAVY = '#1F3864'; BLUE = '#2E75B6'; RED = '#C00000'
GREEN = '#375623'; GRAY = '#767676'; LGRAY = '#DDDDDD'

SL  = {{'description_width': '150px'}}          # slider label style
LAY = widgets.Layout(width='480px')

def sliders(*ws):
    return widgets.VBox(list(ws))

# ── Your details (used only to log your library saves to the course tracker) ──
STUDENT_ID   = ''      # e.g. '1098765'
STUDENT_NAME = ''      # e.g. 'Fatima Al Mansoori'
TRACK_URL    = '{TRACK_URL}'   # course tracker (instructor)
print('Setup complete ✓' + ('' if STUDENT_ID else '   ⚠ fill in STUDENT_ID and STUDENT_NAME above, then re-run'))
""")


def build_section(nb, sec, session_code, topic_label, func_rows, todo_code, tests_code, ref_code, func_names, use_code, steps_note=""):
    table = "\n".join(f"| `{a}` | {b} | {c} |" for a, b, c in func_rows)
    fl = ", ".join(func_names)
    nb.md(f"""
---
## Section {sec} — Build It Together (last 30 minutes) 🛠️

We add **{len([f for f in func_names if not f.startswith('_')])} tested functions** for today's topic to your course library `mec310dyn.py` in Google Drive. {steps_note}

| Function | Input | Output |
|---|---|---|
{table}

**Steps:** {sec}.1 connect your Drive → {sec}.2 write the functions together → {sec}.3 run the tests → {sec}.4 save to the library (each save is logged to the course tracker under your student ID).

> Missed a session or lost your file? `!pip install -q git+{GITHUB}` gives you the reference version.
""")
    nb.code(f"""
# ── {sec}.1 Connect Google Drive and locate the course library ────────
if IN_COLAB:
    from google.colab import drive
    drive.mount('/content/drive')
    LIB_DIR = '/content/drive/MyDrive/MEC310'
else:
    LIB_DIR = os.path.abspath('MEC310')
os.makedirs(LIB_DIR, exist_ok=True)
LIB_FILE = os.path.join(LIB_DIR, 'mec310dyn.py')
if LIB_DIR not in sys.path:
    sys.path.append(LIB_DIR)
print('Course library:', LIB_FILE, '(exists)' if os.path.exists(LIB_FILE) else '(will be created)')
""")
    nb.code(f"""
# ── {sec}.2 Write the functions together ──────────────────────────────
# Fill in each TODO in class. Keep the docstrings: they become the app's help text.
{todo_code}
""")
    nb.code(f"""
# ── {sec}.3 Tests: every function must pass before it is saved ────────
def run_tests():
{tests_code}
    results = {{}}
    for name, test in tests.items():
        try:
            results[name] = bool(test())
            print(('✅ ' if results[name] else '❌ ') + name)
        except NotImplementedError:
            results[name] = False; print('⏳ ' + name + ' — not written yet')
        except Exception as e:
            results[name] = False; print('❌ ' + name + f' — {{type(e).__name__}}: {{e}}')
    return all(results.values()), sum(results.values()), len(results)

ALL_PASS, N_PASS, N_TOTAL = run_tests()
""")
    nb.code(f"""
# ── {sec}.4 Save today's functions to the course library ──────────────
import inspect

SESSION, TOPIC = {session_code!r}, {topic_label!r}

def save_to_library(funcs, passed, total):
    \"\"\"Append (or replace) functions in mec310dyn.py, grouped by session.\"\"\"
    existing = open(LIB_FILE).read() if os.path.exists(LIB_FILE) else (
        '\"\"\"mec310dyn — MEC 310 Dynamics course library, built in class session by session.\"\"\"\\n'
        'import numpy as np\\nimport sympy as sp\\n')
    for f in funcs:                                  # drop an older copy of the same function
        start = existing.find(f'\\ndef {{f.__name__}}(')
        if start != -1:
            nxt = existing.find('\\ndef ', start + 1)
            nxt_hdr = existing.find('\\n# ===', start + 1)
            ends = [e for e in (nxt, nxt_hdr) if e != -1]
            existing = existing[:start] + (existing[min(ends):] if ends else '\\n')
    header = f'# ===== {{SESSION}} — {{TOPIC}} ====='
    block = ('' if header in existing else f'\\n\\n{{header}}\\n') + '\\n\\n'.join(inspect.getsource(f) for f in funcs)
    with open(LIB_FILE, 'w') as fh:
        fh.write(existing.rstrip() + '\\n\\n' + block.lstrip('\\n') + '\\n')
    print(f'Saved {{[f.__name__ for f in funcs]}} → {{LIB_FILE}}')
    log_save([f.__name__ for f in funcs], passed, total)


def log_save(functions, passed, total):
    \"\"\"Append one row (time, ID, name, session, functions, tests) to the course tracker sheet.\"\"\"
    import json, datetime, urllib.request
    if not TRACK_URL or not STUDENT_ID:
        print('   (not logged: STUDENT_ID or TRACK_URL missing in the setup cell)'); return
    row = {{'timestamp': datetime.datetime.now().isoformat(timespec='seconds'), 'student_id': STUDENT_ID,
           'student_name': STUDENT_NAME, 'session': SESSION, 'functions': ', '.join(functions),
           'tests_passed': passed, 'tests_total': total}}
    req = urllib.request.Request(TRACK_URL, data=json.dumps(row).encode(),
                                 headers={{'Content-Type': 'application/json'}}, method='POST')
    try:
        urllib.request.urlopen(req, timeout=15); print(f'   Logged for {{STUDENT_ID}} ✓')
    except Exception as e:
        print(f'   (tracker not reached: {{type(e).__name__}})')

ok, n_pass, n_total = run_tests()
if ok:
    save_to_library([{fl}], n_pass, n_total)
else:
    print('\\nNot saved: finish the functions until every test shows ✅.')
""")
    nb.md(f"""
---
### {sec}.5 Instructor reference (run after class, or if you get stuck)
""")
    nb.code(f"""
# ── Reference solutions ───────────────────────────────────────────
{ref_code}

ok, n_pass, n_total = run_tests()
if ok:
    save_to_library([{fl}], n_pass, n_total)
""")
    nb.code(f"""
# ── {sec}.6 Use the library like any other Python package ─────────────
import importlib, mec310dyn
importlib.reload(mec310dyn)
{use_code}
""")
