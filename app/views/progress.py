import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import pandas as pd

setup("My progress", "📈")
st.title("My progress")
sid, name = student()

if not sid:
    st.info("Enter your student ID in the sidebar to see your progress.")
    st.markdown(
        """
What is recorded, and only when you are signed in:
- each time you **save functions to your course library** in Colab (session, functions, tests passed);
- each **first correct answer** in Practice and each **quiz** score in this app.

Nothing else. The instructor sees the same data for the class on the dashboard below.
"""
    )
else:
    rows = fetch_log(student_id=sid)
    if rows is None:
        st.warning("The tracker could not be reached (or it has not been updated to version 2 yet). Try again in a minute.")
    elif not rows:
        st.info(f"No records yet for ID {sid}. Save your library in Colab or answer a practice problem to get started.")
    else:
        df = pd.DataFrame(rows); df["timestamp"] = pd.to_datetime(df["timestamp"]); df = df.sort_values("timestamp", ascending=False)
        lib = df[~df["session"].astype(str).str.startswith("APP")]; prac = df[df["session"].astype(str).str.endswith("practice")]; quiz = df[df["session"].astype(str).str.endswith("quiz")]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Library sessions saved", lib["session"].nunique()); c2.metric("Practice problems correct", int(prac["tests_passed"].sum()))
        c3.metric("Quizzes taken", len(quiz)); c4.metric("Best quiz", f"{int(quiz['tests_passed'].max())}/6" if len(quiz) else "—")
        st.markdown("#### Library saves (Colab builds)")
        if len(lib): st.dataframe(lib[["timestamp", "session", "functions", "tests_passed", "tests_total"]], hide_index=True, width="stretch")
        else: st.caption("None yet — run Section 5 of the session notebook.")
        st.markdown("#### Practice and quizzes")
        if len(prac) + len(quiz): st.dataframe(pd.concat([prac, quiz])[["timestamp", "session", "functions", "tests_passed", "tests_total"]].sort_values("timestamp", ascending=False), hide_index=True, width="stretch")
        else: st.caption("None yet.")

st.markdown("---")
with st.expander("Instructor dashboard"):
    pin = st.text_input("Instructor PIN", type="password")
    if pin:
        rows = fetch_log(pin=pin)
        if not rows:
            st.error("No data, wrong PIN, or tracker not yet on version 2.")
        else:
            df = pd.DataFrame(rows); df["timestamp"] = pd.to_datetime(df["timestamp"]); df["student_id"] = df["student_id"].astype(str)
            lib = df[~df["session"].astype(str).str.startswith("APP")]
            st.metric("Students with any record", df["student_id"].nunique())
            st.markdown("**Library saves by session** (1 = saved, blank = not yet)")
            if len(lib):
                piv = lib.pivot_table(index=["student_id", "student_name"], columns="session", values="tests_passed", aggfunc="max")
                st.dataframe(piv, width="stretch")
            prac = df[df["session"].astype(str).str.startswith("APP")]
            if len(prac):
                st.markdown("**App activity**")
                agg = prac.groupby(["student_id", "student_name"]).agg(attempts=("tests_passed", "size"), correct=("tests_passed", "sum"), last=("timestamp", "max")).reset_index()
                st.dataframe(agg, hide_index=True, width="stretch")
            st.download_button("Download full log (CSV)", df.to_csv(index=False).encode(), "mec310_tracker_log.csv", "text/csv")
