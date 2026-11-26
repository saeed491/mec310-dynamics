import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

st.title("T01 · Integrating the acceleration a = A + Bt")
st.caption("Example 3.1 · exact integration (lines) vs numerical solve_ivp (dots)")

c = st.columns(5)
A = c[0].number_input("A (m/s²)", value=0.0, step=0.5)
B = c[1].number_input("B (m/s³)", value=6.0, step=0.5)
v0 = c[2].number_input("v₀ (m/s)", value=2.0, step=0.5)
x0 = c[3].number_input("x₀ (m)", value=0.0, step=0.5)
t_end = c[4].number_input("t_end (s)", min_value=0.5, value=3.0, step=0.5)

tt = np.linspace(0, t_end, 300)
v = v0 + A*tt + 0.5*B*tt**2
x = x0 + v0*tt + 0.5*A*tt**2 + B*tt**3/6
sol = solve_ivp(lambda s, y: [y[1], A + B*s], (0, t_end), [x0, v0], t_eval=np.linspace(0, t_end, 16), rtol=1e-9)

fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
axs[0].plot(tt, v, color="#2E75B6", lw=2, label="exact"); axs[0].plot(sol.t, sol.y[1], "o", color="#C00000", ms=5, label="numerical")
axs[1].plot(tt, x, color="#1F3864", lw=2, label="exact"); axs[1].plot(sol.t, sol.y[0], "o", color="#C00000", ms=5, label="numerical")
axs[0].set(xlabel="t (s)", ylabel="v (m/s)", title="Velocity"); axs[1].set(xlabel="t (s)", ylabel="x (m)", title="Position")
for ax in axs: ax.legend(frameon=False); ax.axhline(0, color="#999", lw=0.8); ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig, width='stretch')

k1, k2 = st.columns(2)
k1.metric(f"v({t_end:g} s)", f"{v[-1]:.3f} m/s")
k2.metric(f"x({t_end:g} s)", f"{x[-1]:.3f} m")
with st.expander("Working"):
    st.latex(r"\int_{v_0}^{v} dv = \int_0^t (A + Bt)\,dt \;\Rightarrow\; v = v_0 + At + \tfrac12 Bt^2")
    st.latex(r"\int_{x_0}^{x} dx = \int_0^t v\,dt \;\Rightarrow\; x = x_0 + v_0 t + \tfrac12 At^2 + \tfrac16 Bt^3")
