import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

import streamlit as st
import matplotlib.pyplot as plt
from mec310dyn import weight, cable_tension

st.title("T01 · Weight and cable tension")
st.caption("Eqs. (1–1) and (1–3) · Example 1.1 — container lifted by a quay crane")

G = {"Earth (9.81 m/s²)": 9.81, "Moon (1.62 m/s²)": 1.62, "Mars (3.71 m/s²)": 3.71}

c1, c2 = st.columns([1, 2])
with c1:
    m = st.number_input("Mass m (kg)", min_value=1.0, max_value=200000.0, value=24000.0, step=100.0)
    a = st.slider("Upward acceleration a (m/s²)", -3.0, 3.0, 0.50, 0.05)
    planet = st.selectbox("Planet", list(G))
    g = G[planet]

W = weight(m, g)
T = cable_tension(m, a, g)

with c2:
    k1, k2, k3 = st.columns(3)
    k1.metric("Weight W = mg", f"{W/1e3:,.1f} kN", f"{W/4.448:,.0f} lb")
    k2.metric("Tension T = m(g + a)", f"{T/1e3:,.1f} kN", f"{(T/W-1)*100:+.1f} % vs W")
    k3.metric("T / W", f"{T/W:.3f}")
    fig, ax = plt.subplots(figsize=(6, 2.6))
    ax.barh(["Weight W", "Tension T"], [W/1e3, T/1e3], color=["#C00000", "#2E75B6"])
    ax.set_xlabel("Force (kN)"); ax.spines[["top", "right"]].set_visible(False)
    st.pyplot(fig, width='stretch')
    if T < 0:
        st.error("T < 0 — a cable cannot push. The load is in free fall (a ≤ −g).")

with st.expander("Working (Example 1.1)"):
    st.latex(r"W = m g")
    st.latex(r"+\uparrow \sum F_y = m a_y:\quad T - mg = ma \;\Rightarrow\; T = m(g + a)")
    st.write(f"T = {m:,.0f} × ({g} + {a:+.2f}) = **{T:,.0f} N**")
