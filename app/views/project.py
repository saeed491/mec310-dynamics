import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

setup("Course project", "🏗️")
ROOT = pathlib.Path(__file__).resolve().parents[2]
st.title("Course project — Port Machinery Dynamics")
st.markdown("Teams of 3–4 model one real port machine by hand and in Python, find its **operating window**, and check the model "
            "against a simulation package. **15% of the course** · announced Mon 11 Jan (S3) · presented Wed 10 Feb (S12).")
c1, c2 = st.columns(2)
c1.link_button("📄 Project brief (Word)", f"{RAW}/project/MEC310_Project_Brief.docx", width="stretch")
c2.link_button("▶ Starter notebook in Colab", f"{COLAB}/project/Project_Starter.ipynb", width="stretch")

st.subheader("Timeline")
t0 = today()
MILESTONES = [("S3", "2027-01-11", "Project announced", "Form teams of 3–4 by S4"),
              ("S5", "2027-01-18", "Proposal", "One page: team, option, plan, who does what"),
              ("S8", "2027-01-27", "Progress check 1", "Hand analysis of the base case + first Python model (5-minute talk)"),
              ("S10", "2027-02-03", "Progress check 2", "Parameter study + first software results (5-minute talk)"),
              ("S12", "2027-02-10", "Final", "Report (≤ 12 pages), notebook, 10-minute presentation, peer evaluation")]
rows = []
for s_, d, m, w in MILESTONES:
    dd = dt.date.fromisoformat(d)
    rows.append({"Session": s_, "Date": fmt(d), "Milestone": m, "Hand in": w,
                 "Status": "done" if dd < t0 else ("today" if dd == t0 else f"in {(dd - t0).days} d")})
st.dataframe(rows, hide_index=True, width="stretch")

st.subheader("The five options")
OPT = [
    ("1 · Ship-to-shore crane: stopping the load from swinging", "fig_p1.png", "Start now · Topics 03–05",
     "Container 40 t, trolley 30 t, travel 30 m, v_max 3.5 m/s, rope L = 10–35 m, a = 0.2–1.0 m/s². Find the residual sway after a move and the operating window where it stays below 1°.",
     "L = 20 m, a = 0.3 m/s² → residual sway 0.87°"),
    ("2 · Ship berthing: choosing the fender", "fig_p2.png", "Start now · Topics 05–06",
     "Ship 60 000 t, C_m = 1.6, C_e = 0.4–0.7, v = 0.10–0.25 m/s; fender H = 1.6 m, R = 2.0 MN with a buckling-type curve. Find the safe berthing speeds.",
     "v = 0.15 m/s, C_e = 0.5 → 540 kJ, 0.436 m, 1.94 MN"),
    ("3 · Free-fall lifeboat launch", "fig_p3.png", "Start now · Topics 03–06",
     "Lifeboat 8 t, ramp 6 m at 30–45°, μ_k = 0.05, drop 10–30 m. Find where it lands and the entry deceleration; recommend a ramp angle and a safe drop height.",
     "Base case → exit 7.92 m/s, entry 21.3 m/s at 72.3°, about 8.7 g"),
    ("4 · Harbour generator engine: piston dynamics", "fig_p4.png", "Geometry now, dynamics after S9 · Topics 08–09",
     "Slider-crank r = 0.2 m, l = 0.8 m, piston 50 kg, 300–750 rpm. Piston kinematics and inertia forces; the operating speed range.",
     "600 rpm → a_TDC = −987 m/s², inertia force 49.3 kN"),
    ("5 · Level-luffing crane: keeping the hook level", "fig_p5.png", "Geometry now, velocities after S9 · Topic 08",
     "Crossed four-bar AD = 20 m, AB = DC = 25 m, BC = 10 m, hook at the middle of BC, φ = 40°–80°. How level is the hook path, and can a better linkage be found?",
     "Hook height 20.00–20.05 m over a reach of 2.3–16.1 m"),
]
for title, fig, when, text, chk in OPT:
    with st.expander(f"Option {title}", expanded=False):
        a, b = st.columns([1, 1.3])
        p = ROOT / "project" / fig
        if p.exists():
            a.image(str(p))
        b.markdown(f"**{when}**\n\n{text}")
        b.markdown(f'<div class="ok"><b>Check value for your model:</b> {chk}</div>', unsafe_allow_html=True)

st.subheader("What every team delivers")
st.markdown(
    """
1. **Hand analysis** of the base case (it must reproduce the check value).
2. **Python model** in Colab, using `mec310dyn` and your own functions, with a **parameter study**.
3. **Operating window and one recommendation.**
4. **Software check** in SolidWorks Motion, MATLAB Simscape, ANSYS Rigid Dynamics or COMSOL Multibody — within 5% of Python, or explained.
5. **Report** ≤ 12 pages, **presentation** 10 min + 5 min questions, **peer evaluation**.
"""
)
st.subheader("Rubric (100 marks)")
st.dataframe([{"Component": c, "Marks": m} for c, m in [("Hand analysis", 30), ("Python model and parameter study", 25), ("Software check", 15),
              ("Report", 15), ("Presentation", 10), ("Process and peer evaluation", 5)]], hide_index=True)
st.caption("AI tools may help with code or wording, but say where in the report, and be ready to explain every line of your notebook.")
