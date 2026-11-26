import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

import numpy as np
import sympy as sp
import streamlit as st
import matplotlib.pyplot as plt
from mec310dyn import t, kinematics_from_x, total_distance, reversal_times

st.title("T01 · Motion explorer: x(t) → v(t), a(t)")
st.caption("Eqs. (1–4) and (1–5) · Example 2.1 and Practice 2.2")

st.markdown("Position **x(t) = c₃t³ + c₂t² + c₁t + c₀** (metres, seconds). Defaults reproduce Example 2.1.")
c = st.columns(5)
c3 = c[0].number_input("c₃", value=2.0, step=0.5)
c2 = c[1].number_input("c₂", value=-15.0, step=0.5)
c1 = c[2].number_input("c₁", value=24.0, step=1.0)
c0 = c[3].number_input("c₀", value=4.0, step=1.0)
t_end = c[4].number_input("t_end (s)", min_value=0.5, value=5.0, step=0.5)

x = c3*t**3 + c2*t**2 + c1*t + c0
v, a = kinematics_from_x(x)
roots = reversal_times(x, 0, t_end)
fx, fv, fa = (sp.lambdify(t, e, "numpy") for e in (x, v, a))
tt = np.linspace(0, t_end, 500)
xs, vs, as_ = (np.broadcast_to(f(tt), tt.shape) for f in (fx, fv, fa))

left, right = st.columns([3, 2])
with left:
    fig, axs = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
    for ax, y, lab, col in zip(axs, [xs, vs, as_], ["x (m)", "v (m/s)", "a (m/s²)"], ["#1F3864", "#2E75B6", "#C00000"]):
        ax.plot(tt, y, color=col, lw=2); ax.axhline(0, color="#999", lw=0.8); ax.set_ylabel(lab)
        for r in roots: ax.axvline(r, color="#375623", ls="--", lw=1)
        ax.spines[["top", "right"]].set_visible(False)
    axs[1].fill_between(tt, vs, 0, where=vs >= 0, color="#2E75B6", alpha=0.15)
    axs[1].fill_between(tt, vs, 0, where=vs < 0, color="#C00000", alpha=0.15)
    axs[2].set_xlabel("t (s)")
    st.pyplot(fig, width='stretch')
with right:
    st.latex("x(t) = " + sp.latex(sp.nsimplify(x)))
    st.latex("v(t) = " + sp.latex(sp.nsimplify(v)))
    st.latex("a(t) = " + sp.latex(sp.nsimplify(a)))
    st.metric("Displacement Δx", f"{float(fx(t_end) - fx(0)):.3f} m")
    st.metric("Total distance", f"{total_distance(x, 0, t_end):.3f} m")
    if roots:
        st.write("**Reversals (v = 0):**")
        for r in roots:
            st.write(f"t = {r:.3f} s → x = {float(fx(r)):.3f} m, a = {float(fa(r)):.3f} m/s²")
    else:
        st.write("No reversal in this interval.")
