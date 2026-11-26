import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))   # so `import mec310dyn` works on Streamlit Cloud

import streamlit as st
import mec310dyn

st.set_page_config(page_title="MEC 310 Dynamics", page_icon="⚙️", layout="wide")

st.title("MEC 310 — Dynamics")
st.caption("Abu Dhabi University · Winter 2026–27 · Dr. Muhammad Saeed")

st.markdown(
    """
This app is built from the **course library `mec310dyn`** — the Python functions we write together
in the last 30 minutes of every session. A new page appears here after each session.

**How to use it**
- Pick a topic page in the sidebar.
- Change the inputs; results and plots update at once.
- Every page names the equation numbers from the lecture notes, so you can check the working by hand.
"""
)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Library status")
    st.metric("Library version", mec310dyn.__version__)
    for s in mec310dyn.SESSIONS_INCLUDED:
        st.write("✅", s)
with col2:
    st.subheader("Course timeline")
    st.markdown(
        """
| Week | Session 1 | Session 2 |
|---|---|---|
| 1 · 4–6 Jan | T01 Introduction | T02 Rectilinear motion |
| 2 · 11–13 Jan | T03 Curvilinear motion | T04 Newton's 2nd law (Quiz 1) |
| 3 · 18–20 Jan | T05 Work & energy | T06 Impulse & momentum |
| 4 · 25–27 Jan | **Midterm** + project launch | T07 Systems of particles |
| 5 · 1–3 Feb | T08 Rigid-body kinematics | T09 Forces & accelerations (Quiz 2) |
| 6 · 8–10 Feb | T10 Rigid-body energy & momentum | **Project presentations & final** |
"""
    )

st.info("Install the same library in Colab:  `!pip install -q git+https://github.com/saeed491/mec310-dynamics`")
