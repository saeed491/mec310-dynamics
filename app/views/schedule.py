import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

setup("Schedule & downloads", "📅")
st.title("Schedule, deadlines and downloads")
t0 = today()

st.subheader("Sessions")
rows = []
for n, d, code, title, kind, note in SESSIONS:
    dd = dt.date.fromisoformat(d)
    status = "done" if dd < t0 else ("today" if dd == t0 else f"in {(dd - t0).days} d")
    rows.append({"Session": n, "Date": fmt(d), "Time": "13:30–17:25", "Code": code, "Topic": title, "Also": note, "Status": status})
st.dataframe(rows, hide_index=True, width="stretch", height=460)

st.subheader("Assignments")
arows = []
for code, covers, issued, due, path in ASSIGNMENTS:
    dd = dt.date.fromisoformat(due)
    left = "closed" if dd < t0 else ("due today 13:30" if dd == t0 else f"{(dd - t0).days} days left")
    arows.append({"No.": code, "Covers": covers, "Issued": fmt(issued), "Due 13:30": fmt(due), "Countdown": left,
                  "Download": f"{RAW}/{path}" if path else "—"})
st.dataframe(arows, hide_index=True, width="stretch", column_config={"Download": st.column_config.LinkColumn(display_text="Word file")})
st.caption("Hand in a hard copy at the start of the session and paste your Colab link on the LMS. Late work loses 10% per day.")

st.subheader("Materials by topic")
ASSIGN_BY_TOPIC = {"T01": "assignments/MEC310_Assignment1.docx", "T03": "assignments/MEC310_Assignment2.docx", "T05": "assignments/MEC310_Assignment3.docx", "T07": "assignments/MEC310_Assignment4.docx", "T08": "assignments/MEC310_Assignment5.docx", "T10": "assignments/MEC310_Assignment6.docx"}
for code, (title, notes, nb) in MATERIALS.items():
    c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
    c1.markdown(f"**{code} {title}**")
    c2.link_button("📄 Notes", f"{RAW}/{notes}")
    c3.link_button("▶ Colab", f"{COLAB}/{nb}")
    if code in ASSIGN_BY_TOPIC:
        c4.link_button("📝 Assignment", f"{RAW}/{ASSIGN_BY_TOPIC[code]}")
st.caption("Further topics appear here after each session.")
st.link_button("📘 Full 6-week schedule (Word)", f"{RAW}/notes/MEC310_6Week_Schedule.docx")

st.subheader("Assessment")
st.markdown(
    """
| Assessment | Weight | When | Covers |
|---|---|---|---|
| Quiz 1 | 10% | S4 · Wed 13 Jan, 13:30–14:00 | Ch. 11 kinematics of particles |
| Midterm | 25% | S7 · Mon 25 Jan | Ch. 11–13 |
| Quiz 2 | 10% | S10 · Wed 3 Feb, 13:30–14:00 | Ch. 15 rigid-body kinematics |
| Project | 15% | Announced S3 (Mon 11 Jan), presented S12 (Wed 10 Feb) | Port Machinery Dynamics: model, software check, report (see the Project page) |
| Final exam | 40% | S12 or exam period | All chapters |

**Textbook:** Beer, Johnston & Cornwell, *Vector Mechanics for Engineers: Dynamics*, 12th ed. · Alternative: Hibbeler, *Engineering Mechanics: Dynamics*, 15th ed.
"""
)
