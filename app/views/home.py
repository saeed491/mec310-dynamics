import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

setup("Home")

st.title("MEC 310 — Dynamics")
st.caption("Abu Dhabi University · Winter 2026–27 · Mon & Wed 13:30–17:25 · Dr. Muhammad Saeed")

# ---- next-up strip
t0 = today()
upcoming = [s for s in SESSIONS if dt.date.fromisoformat(s[1]) >= t0]
due = [a for a in ASSIGNMENTS if dt.date.fromisoformat(a[3]) >= t0]
c1, c2, c3, c4 = st.columns(4)
if upcoming:
    n, d, code, title, kind, note = upcoming[0]
    days = (dt.date.fromisoformat(d) - t0).days
    c1.metric("Next session", f"S{n} · {code}", f"{fmt(d)} · in {days} d" if days else "today")
    c2.metric("Topic", title if len(title) < 28 else title[:26] + "…")
else:
    c1.metric("Course", "Completed", "Well done")
if due:
    a = due[0]; days = (dt.date.fromisoformat(a[3]) - t0).days
    c3.metric("Next deadline", f"{a[0]} · {fmt(a[3])} 13:30", f"{days} days left" if days else "due today", delta_color="inverse")
c4.metric("Course library", f"v{mec310dyn.__version__}", f"{len(mec310dyn.SESSIONS_INCLUDED)} session(s) built")

st.markdown("---")
left, right = st.columns([3, 2])
with left:
    st.subheader("How this course works")
    st.markdown(
        """
Each 3.5-hour session has three parts:

1. **Lecture (2.5–3 h)** — theory, worked examples and tutorial problems you solve in pairs. Notes are on the *Schedule & downloads* page.
2. **Colab build (last 30 min)** — together we write 3 small Python functions for the topic, test them, and save them to **your own course library** in Google Drive. By Week 6 that library solves the whole course — and it is the engine behind this app.
3. **Assignment** — one per week, issued in the first session, due at the start of the third session after it (Mondays 13:30).

**New to Colab or Python?** Start with the **Start here: Colab** page — it takes you from zero to running your first dynamics notebook in 20 minutes.
"""
    )
    st.subheader("What's in this app")
    st.markdown(
        """
| Section | What you can do |
|---|---|
| **Start here: Colab** | Learn Colab and the Python we use, step by step |
| **Schedule & downloads** | Dates, deadlines, notes, assignments and Colab notebooks for every topic |
| **Each topic (sidebar)** | **Learn** the ideas with interactive figures · **Solve** step by step with your own numbers · **Simulate** the motion · **Practice** with fresh numbers, hints and a timed quiz |
| **Course library** | The `mec310dyn` functions we built in class, with examples |
| **My progress** | Your library saves and practice results (sign in with your ID) |

A new topic group appears in the sidebar after each session.
"""
    )
with right:
    st.subheader("Timeline")
    rows = []
    for n, d, code, title, kind, note in SESSIONS:
        flag = "✅" if code in TOPICS_READY else ("📝" if kind == "exam" else "⏳")
        rows.append({"S": n, "Date": fmt(d), "Topic": f"{code} {title}", "": flag})
    st.dataframe(rows, hide_index=True, height=460, width="stretch")
    st.caption("✅ pages ready · ⏳ coming after the session · 📝 assessment")

st.info(f"Install the course library in Colab:  `!pip install -q git+{GITHUB}`")
