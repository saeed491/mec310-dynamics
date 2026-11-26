"""Shared helpers for the MEC 310 app: paths, sidebar sign-in, tracker I/O, schedule data, styling."""
import sys, pathlib, json, datetime as dt, urllib.request, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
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
    (3, "2027-01-11", "T03", "Curvilinear Motion", "teach", "A1 due 13:30 · A2 issued"),
    (4, "2027-01-13", "T04", "Newton's Second Law", "teach", "Quiz 1 (first 30 min)"),
    (5, "2027-01-18", "T05", "Work & Energy", "teach", "A2 due 13:30 · A3 issued"),
    (6, "2027-01-20", "T06", "Impulse, Momentum & Impact", "teach", "Midterm review (last 30 min)"),
    (7, "2027-01-25", "MID", "Midterm Exam (Ch. 11–13) + Project Launch", "exam", "A3 due 13:30 · A4 issued"),
    (8, "2027-01-27", "T07", "Systems of Particles", "teach", ""),
    (9, "2027-02-01", "T08", "Kinematics of Rigid Bodies", "teach", "A4 due 13:30 · A5 issued"),
    (10, "2027-02-03", "T09", "Rigid Bodies: Forces & Accelerations", "teach", "Quiz 2 (first 30 min)"),
    (11, "2027-02-08", "T10", "Rigid Bodies: Energy & Momentum", "teach", "A5 due 13:30 · A6 issued"),
    (12, "2027-02-10", "PRJ", "Project Presentations & Final Exam", "exam", "A6 due 13:30"),
]
ASSIGNMENTS = [
    ("A1", "T01–T02 Introduction; rectilinear motion", "2027-01-04", "2027-01-11", "assignments/MEC310_Assignment1.docx"),
    ("A2", "T03–T04 Curvilinear motion; Newton's 2nd law", "2027-01-11", "2027-01-18", ""),
    ("A3", "T05–T06 Work–energy; impulse–momentum", "2027-01-18", "2027-01-25", ""),
    ("A4", "T07 Systems of particles", "2027-01-25", "2027-02-01", ""),
    ("A5", "T08–T09 Rigid-body kinematics and kinetics", "2027-02-01", "2027-02-08", ""),
    ("A6", "T10 Rigid-body energy and momentum (short set)", "2027-02-08", "2027-02-10", ""),
]
TOPICS_READY = {"T01"}          # pages exist for these topics


def fmt(d):
    return dt.date.fromisoformat(d).strftime("%a %d %b")


def today():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=4))).date()   # Abu Dhabi


# ---------------------------------------------------------------- page setup + sidebar
def setup(title, icon="⚙️"):
    st.set_page_config(page_title=f"{title} · MEC 310", page_icon=icon, layout="wide")
    st.markdown(
        """<style>
        .block-container {padding-top: 1.6rem;}
        div[data-testid="stMetric"] {background: #F4F7FB; border-radius: 8px; padding: 8px 12px;}
        .eqbox {background:#EBF3FB; border-left:4px solid #2E75B6; padding:8px 14px; border-radius:4px; margin:6px 0;}
        .warn {background:#FFF4F4; border-left:4px solid #C00000; padding:8px 14px; border-radius:4px; margin:6px 0;}
        .ok {background:#F0F7EE; border-left:4px solid #00B050; padding:8px 14px; border-radius:4px; margin:6px 0;}
        </style>""",
        unsafe_allow_html=True,
    )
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


def eq(latex, number=None):
    """Numbered display equation in the lecture-notes style."""
    c1, c2 = st.columns([8, 1])
    with c1:
        st.latex(latex)
    with c2:
        if number:
            st.markdown(f"<div style='text-align:right;font-weight:600;padding-top:14px'>({number})</div>", unsafe_allow_html=True)
