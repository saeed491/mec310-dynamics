"""MEC 310 course app — router. Each page lives in views/; add a topic by adding its four views and one block below."""
import streamlit as st
from common import sidebar_signin

st.set_page_config(page_title="MEC 310 Dynamics", page_icon="⚙️", layout="wide")


def P(file, title, icon, default=False):
    return st.Page(f"views/{file}.py", title=title, icon=icon, default=default, url_path=file)


def topic(code):
    return [P(f"{code}_learn", "Learn", "📘"), P(f"{code}_solve", "Solve", "🧮"),
            P(f"{code}_simulate", "Simulate", "🎬"), P(f"{code}_practice", "Practice & quiz", "✏️")]


nav = st.navigation({
    "Course": [P("home", "Home", "🏠", default=True), P("colab", "Start here: Colab", "🚀"), P("schedule", "Schedule & downloads", "📅"), P("project", "Course project", "🏗️")],
    "T01 · Introduction to Dynamics": topic("t01"),
    "T02 · Rectilinear Motion": topic("t02"),
    "T03 · Curvilinear Motion": topic("t03"),
    "T04 · Newton's Second Law": topic("t04"),
    "T05 · Work and Energy": topic("t05"),
    "T06 · Impulse, Momentum and Impact": topic("t06"),
    "T07 · Systems of Particles": topic("t07"),
    "T08 · Rigid-Body Kinematics": topic("t08"),
    "T09 · Rigid-Body Kinetics": topic("t09"),
    "T10 · Energy & Momentum (RB)": topic("t10"),
    "Tools": [P("library", "Course library", "📚"), P("progress", "My progress", "📈")],
})
sidebar_signin()
nav.run()
