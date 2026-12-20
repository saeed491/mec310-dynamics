"""Shared helpers for the MEC 310 app: paths, sign-in, tracker I/O, schedule data, practice engine, styling."""
import sys, pathlib, json, re, math, random, time, datetime as dt, urllib.request, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
import sympy as sp
import mec310dyn
from mec310dyn.tracking import TRACK_URL

GITHUB = "https://github.com/saeed491/mec310-dynamics"
RAW = "https://raw.githubusercontent.com/saeed491/mec310-dynamics/main"
COLAB = "https://colab.research.google.com/github/saeed491/mec310-dynamics/blob/main"
NAVY, BLUE, RED, GREEN, GREY = "#1F3864", "#2E75B6", "#C00000", "#375623", "#767676"

# ---------------------------------------------------------------- schedule
SESSIONS = [
    # n, date, code, title, kind, notes
    (1, "2027-01-04", "T01", "Introduction to Dynamics", "teach", "A1 issued"),
    (2, "2027-01-06", "T02", "Rectilinear Motion & Several Particles", "teach", ""),
    (3, "2027-01-11", "T03", "Curvilinear Motion", "teach", "A1 due 13:30 · A2 issued · Project announced"),
    (4, "2027-01-13", "T04", "Newton's Second Law", "teach", "Quiz 1 (first 30 min)"),
    (5, "2027-01-18", "T05", "Work & Energy", "teach", "A2 due 13:30 · A3 issued · Project proposal"),
    (6, "2027-01-20", "T06", "Impulse, Momentum & Impact", "teach", "Midterm review (last 30 min)"),
    (7, "2027-01-25", "MID", "Midterm Exam (Ch. 11–13)", "exam", "A3 due 13:30 · A4 issued"),
    (8, "2027-01-27", "T07", "Systems of Particles", "teach", "Project progress check 1"),
    (9, "2027-02-01", "T08", "Kinematics of Rigid Bodies", "teach", "A4 due 13:30 · A5 issued"),
    (10, "2027-02-03", "T09", "Rigid Bodies: Forces & Accelerations", "teach", "Quiz 2 (first 30 min) · Project progress check 2"),
    (11, "2027-02-08", "T10", "Rigid Bodies: Energy & Momentum", "teach", "A5 due 13:30 · A6 issued"),
    (12, "2027-02-10", "PRJ", "Project Presentations & Final Exam", "exam", "A6 due 13:30 · Project report due"),
]
ASSIGNMENTS = [
    ("A1", "T01–T02 Introduction; rectilinear motion", "2027-01-04", "2027-01-11", "assignments/MEC310_Assignment1.docx"),
    ("A2", "T03–T04 Curvilinear motion; Newton's 2nd law", "2027-01-11", "2027-01-18", "assignments/MEC310_Assignment2.docx"),
    ("A3", "T05–T06 Work–energy; impulse–momentum", "2027-01-18", "2027-01-25", "assignments/MEC310_Assignment3.docx"),
    ("A4", "T07 Systems of particles", "2027-01-25", "2027-02-01", "assignments/MEC310_Assignment4.docx"),
    ("A5", "T08–T09 Rigid-body kinematics and kinetics", "2027-02-01", "2027-02-08", "assignments/MEC310_Assignment5.docx"),
    ("A6", "T10 Rigid-body energy and momentum (short set)", "2027-02-08", "2027-02-10", "assignments/MEC310_Assignment6.docx"),
]
# Topic materials: code -> (title, notes path, notebook path)
MATERIALS = {
    "T01": ("Introduction to Dynamics", "notes/Topic01_LectureNotes.docx", "notebooks/Topic01_IntroDynamics.ipynb"),
    "T02": ("Rectilinear Motion & Several Particles", "notes/Topic02_LectureNotes.docx", "notebooks/Topic02_RectilinearMotion.ipynb"),
    "T03": ("Curvilinear Motion", "notes/Topic03_LectureNotes.docx", "notebooks/Topic03_CurvilinearMotion.ipynb"),
    "T04": ("Newton's Second Law", "notes/Topic04_LectureNotes.docx", "notebooks/Topic04_NewtonsSecondLaw.ipynb"),
    "T05": ("Work and Energy", "notes/Topic05_LectureNotes.docx", "notebooks/Topic05_WorkEnergy.ipynb"),
    "T06": ("Impulse, Momentum and Impact", "notes/Topic06_LectureNotes.docx", "notebooks/Topic06_ImpulseMomentum.ipynb"),
    "T07": ("Systems of Particles", "notes/Topic07_LectureNotes.docx", "notebooks/Topic07_SystemsOfParticles.ipynb"),
    "T08": ("Kinematics of Rigid Bodies", "notes/Topic08_LectureNotes.docx", "notebooks/Topic08_RigidBodyKinematics.ipynb"),
    "T09": ("Rigid Bodies: Forces & Accelerations", "notes/Topic09_LectureNotes.docx", "notebooks/Topic09_RigidBodyKinetics.ipynb"),
    "T10": ("Rigid Bodies: Energy & Momentum", "notes/Topic10_LectureNotes.docx", "notebooks/Topic10_RigidBodyEnergyMomentum.ipynb"),
}
TOPICS_READY = set(MATERIALS)


def fmt(d):
    return dt.date.fromisoformat(d).strftime("%a %d %b")


def today():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=4))).date()   # Abu Dhabi


# ---------------------------------------------------------------- styling / sign-in
CSS = """<style>
.block-container {padding-top: 1.6rem;}
div[data-testid="stMetric"] {background: #F4F7FB; border-radius: 8px; padding: 8px 12px;}
.eqbox {background:#EBF3FB; border-left:4px solid #2E75B6; padding:8px 14px; border-radius:4px; margin:6px 0;}
.warn {background:#FFF4F4; border-left:4px solid #C00000; padding:8px 14px; border-radius:4px; margin:6px 0;}
.ok {background:#F0F7EE; border-left:4px solid #00B050; padding:8px 14px; border-radius:4px; margin:6px 0;}
</style>"""


def setup(title=None, icon=None):
    """Per-page styling. Page config and sign-in are done once by the router (Home.py)."""
    st.markdown(CSS, unsafe_allow_html=True)


def sidebar_signin():
    with st.sidebar:
        st.markdown("#### 👤 Student sign-in (optional)")
        sid = st.text_input("Student ID", value=st.session_state.get("sid", ""), placeholder="e.g. 1098765", key="sid_input")
        name = st.text_input("Name", value=st.session_state.get("sname", ""), key="sname_input")
        st.session_state["sid"], st.session_state["sname"] = sid.strip(), name.strip()
        if sid.strip():
            st.success(f"Signed in as {sid.strip()} — practice results are saved to your progress.")
        else:
            st.caption("Enter your ID to save practice results and see your progress.")
        st.markdown("---")
        st.caption(f"Library `mec310dyn` v{mec310dyn.__version__}")
        st.caption(f"[GitHub repo]({GITHUB}) · Dr. Muhammad Saeed · ADU")


def student():
    return st.session_state.get("sid", ""), st.session_state.get("sname", "")


# ---------------------------------------------------------------- tracker
def log_event(session, functions, passed, total):
    """Post a row to the tracker sheet. Returns a short status string; never raises."""
    sid, name = student()
    if not sid or not TRACK_URL:
        return "not logged"
    row = {"timestamp": dt.datetime.now().isoformat(timespec="seconds"), "student_id": sid, "student_name": name,
           "session": session, "functions": functions, "tests_passed": int(passed), "tests_total": int(total)}
    req = urllib.request.Request(TRACK_URL, data=json.dumps(row).encode(), headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode()[:40]
    except Exception as e:
        return f"tracker error: {type(e).__name__}"


@st.cache_data(ttl=60, show_spinner=False)
def fetch_log(student_id="", pin=""):
    """Read rows back from the tracker (needs doGet in apps_script.gs v2). Returns list of dicts or None."""
    if not TRACK_URL:
        return None
    q = urllib.parse.urlencode({"student_id": student_id, "pin": pin})
    try:
        with urllib.request.urlopen(TRACK_URL + "?" + q, timeout=20) as r:
            data = json.loads(r.read().decode())
        return data if isinstance(data, list) else None
    except Exception:
        return None


# ---------------------------------------------------------------- maths helpers
def eq(latex, number=None):
    """Numbered display equation in the lecture-notes style."""
    c1, c2 = st.columns([8, 1])
    with c1:
        st.latex(latex)
    with c2:
        if number:
            st.markdown(f"<div style='text-align:right;font-weight:600;padding-top:14px'>({number})</div>", unsafe_allow_html=True)


_ALLOWED = {"t", "x", "v", "exp", "sin", "cos", "tan", "sqrt", "log", "pi", "E"}


def safe_expr(text, var, allowed=None):
    """Parse a short formula typed by a student. Only numbers, + − * / ^ ( ), the variable(s) and a few functions.
    allowed: names of symbols the formula may contain (default: just var)."""
    s = (text or "").strip().replace("^", "**").replace("−", "-")
    if not s or len(s) > 80:
        raise ValueError("enter a formula of at most 80 characters")
    if re.search(r"[^0-9A-Za-z+\-*/().\s]", s):
        raise ValueError("only numbers, letters, + − * / ^ and brackets are allowed")
    names = set(re.findall(r"[A-Za-z]+", s))
    bad = names - _ALLOWED
    if bad:
        raise ValueError(f"unknown name(s): {', '.join(sorted(bad))}")
    sym = sp.Symbol(var, real=True)
    loc = {"t": sp.Symbol("t", real=True), "x": sp.Symbol("x", real=True), "v": sp.Symbol("v", real=True),
           "exp": sp.exp, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "sqrt": sp.sqrt, "log": sp.log, "pi": sp.pi, "E": sp.E}
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
    e = parse_expr(s, local_dict=loc, global_dict={"__builtins__": {}, "Integer": sp.Integer, "Float": sp.Float, "Rational": sp.Rational, "Symbol": sp.Symbol},
                   transformations=standard_transformations + (implicit_multiplication_application,))
    ok = set(allowed or [var])
    others = {str(f) for f in e.free_symbols} - ok
    if others:
        raise ValueError(f"the formula may only contain {', '.join(sorted(ok))}")
    return e, sym


# ---------------------------------------------------------------- practice + quiz engine
def practice_page(BANK, tag, quiz_n=6, quiz_minutes=10):
    """Practice (hints, checking, solutions) and timed quiz for a dict {name: generator(rng) -> problem dict}."""
    mode = st.radio("Mode", ["Practice (hints and solutions)", f"Quiz ({quiz_n} questions, {quiz_minutes} min, scored)"],
                    horizontal=True, label_visibility="collapsed", key=f"{tag}_mode")
    sid, _ = student()
    pk, kk, tk, dk = f"{tag}_prob", f"{tag}_kind", f"{tag}_tries", f"{tag}_done"
    if mode.startswith("Practice"):
        kind = st.selectbox("Problem type", list(BANK), key=f"{tag}_sel")
        if st.button("🎲 New numbers", key=f"{tag}_new") or pk not in st.session_state or st.session_state.get(kk) != kind:
            st.session_state[pk] = BANK[kind](random.Random()); st.session_state[kk] = kind
            st.session_state[tk] = 0; st.session_state[dk] = False
        p = st.session_state[pk]
        st.markdown(f'<div class="eqbox">{p["text"]}</div>', unsafe_allow_html=True)
        c1, c2 = st.columns([2, 1])
        ans = c1.number_input(f"Your answer ({p['unit']})", value=None, placeholder="type a number", format="%.4f", key=f"{tag}_ans")
        if c2.button("Check", type="primary", key=f"{tag}_check"):
            if ans is None:
                st.warning("Enter a number first.")
            else:
                st.session_state[tk] += 1
                if math.isclose(ans, p["answer"], rel_tol=0.01, abs_tol=1e-6):
                    st.success(f"Correct: {p['answer']:.4g} {p['unit']} ✓" + (f" (after {st.session_state[tk]} tries)" if st.session_state[tk] > 1 else ""))
                    if not st.session_state[dk]:
                        st.session_state[dk] = True
                        log_event(f"APP-{tag}-practice", kind, 1, 1)
                else:
                    st.error("Not quite. Check your sign convention and units, then try again.")
                    if st.session_state[tk] == 2:
                        log_event(f"APP-{tag}-practice", kind, 0, 1)
        with st.expander("💡 Hint"):
            st.write(p["hint"])
        if st.session_state.get(tk, 0) >= 2 or st.session_state.get(dk):
            with st.expander("📖 Full solution"):
                st.markdown(p["solution"])
        st.caption(f"Signed in as {sid}: each first-time correct answer is saved to your progress." if sid else "Sign in with your student ID (sidebar) to save your results.")
    else:
        qk, sk, subk = f"{tag}_quiz", f"{tag}_qstart", f"{tag}_qsub"
        st.markdown(f"{quiz_n} questions drawn from all types, {quiz_minutes} minutes, no hints. Results are saved to your progress if you are signed in.")
        if st.button("Start new quiz", type="primary", key=f"{tag}_qnew") or qk not in st.session_state:
            rr = random.Random(); kinds = rr.sample(list(BANK), min(quiz_n, len(BANK)))
            st.session_state[qk] = [(k, BANK[k](rr)) for k in kinds]; st.session_state[sk] = time.time(); st.session_state[subk] = False
        q = st.session_state[qk]; elapsed = time.time() - st.session_state[sk]; lim = quiz_minutes*60; left = max(0, lim - elapsed)
        st.progress(min(1.0, elapsed/lim), text=f"Time left: {int(left//60)}:{int(left % 60):02d}")
        answers = []
        for i, (k, p) in enumerate(q, 1):
            st.markdown(f"**Q{i}.** {p['text']}")
            answers.append(st.number_input(f"Q{i} answer ({p['unit']})", value=None, key=f"{tag}_q{i}", format="%.4f",
                                           label_visibility="collapsed", placeholder=f"answer in {p['unit']}"))
        if st.button("Submit quiz", key=f"{tag}_qsubmit") and not st.session_state[subk]:
            st.session_state[subk] = True
            score = 0; rows = []
            for (k, p), a in zip(q, answers):
                ok = a is not None and math.isclose(a, p["answer"], rel_tol=0.01, abs_tol=1e-6); score += ok
                rows.append({"Question": k, "Your answer": "—" if a is None else f"{a:.4g}", "Correct": f"{p['answer']:.4g} {p['unit']}", "": "✅" if ok else "❌"})
            late = elapsed > lim
            st.metric("Score", f"{score} / {len(q)}", "over time" if late else f"in {int(elapsed//60)}:{int(elapsed % 60):02d}",
                      delta_color="inverse" if late else "normal")
            st.table(rows)
            status = log_event(f"APP-{tag}-quiz", f"{len(q)}-question quiz", score, len(q))
            if sid:
                st.caption(f"Saved to progress ({status}).")
            with st.expander("Solutions"):
                for i, (k, p) in enumerate(q, 1):
                    st.markdown(f"**Q{i}.** {p['solution']}")
