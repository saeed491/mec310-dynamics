import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import rigid_KE, spin_change, pinned_impact, kerb_climb

setup()
st.title("T10 · Step-by-step solvers")
st.caption("Cross impacts with momentum; use energy before and after.")
G = 9.81
tool = st.radio("Solver", ["Energy of a system", "Power", "Angular impulse", "Conservation of H", "Impact (pinned)", "Impact (free body)", "Kerb"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Energy"):
    import pandas as pd
    st.markdown("List each body with its speed expressed as a multiple of one speed v (from the kinematics), and the height its G falls.")
    df = st.data_editor(pd.DataFrame({"body": ["weight", "reel", ""], "m (kg)": [50.0, 200.0, 0.0], "Ī (kg·m²)": [0.0, 25.0, 0.0],
                                      "v̄ / v": [2.0, 1.0, 0.0], "ω / v (1/m)": [0.0, 2.0, 0.0], "drop (m)": [1.0, 0.0, 0.0]}), num_rows="fixed", width="stretch")
    coef = float((0.5*df["m (kg)"]*df["v̄ / v"]**2 + 0.5*df["Ī (kg·m²)"]*df["ω / v (1/m)"]**2).sum()); U = float((df["m (kg)"]*G*df["drop (m)"]).sum())
    extra = st.number_input("other work U (J), e.g. −brake torque × angle", value=0.0)
    st.latex(rf"T = {coef:.3f}\,v^2;\quad U = {U + extra:.2f}\ \mathrm J")
    if coef > 0 and U + extra >= 0: st.latex(rf"v = \sqrt{{{U + extra:.2f}/{coef:.3f}}} = {np.sqrt((U + extra)/coef):.4f}\ \mathrm{{m/s}}")
    else: st.warning("No real speed: check the work terms.")

elif tool.startswith("Power"):
    c = st.columns(4); m = c[0].number_input("load (kg)", value=250.0, min_value=0.0); r = c[1].number_input("drum r (m)", value=0.3, min_value=0.01)
    Mf = c[2].number_input("friction torque (N·m)", value=40.0, min_value=0.0); v = c[3].number_input("lifting speed (m/s)", value=1.5, min_value=0.0)
    M = m*G*r + Mf
    st.latex(rf"\omega = {v/r:.3f};\quad M = mgr + M_f = {M:.2f}\ \mathrm{{N\,m}};\quad P = M\omega = {M*v/r:.1f}\ \mathrm W")

elif tool.startswith("Angular"):
    c = st.columns(4); I = c[0].number_input("I_O (kg·m²)", value=800.0, min_value=0.001); w1 = c[1].number_input("ω₁ (rad/s)", value=0.0)
    M = c[2].number_input("net moment ΣM_O (N·m)", value=2000.0); t = c[3].number_input("t (s)", value=5.0, min_value=0.0)
    st.latex(rf"\omega_2 = \omega_1 + \frac{{\Sigma M_O\,t}}{{I_O}} = {w1:g} + \frac{{{M:g}({t:g})}}{{{I:g}}} = {w1 + M*t/I:.4f}\ \mathrm{{rad/s}} = {(w1 + M*t/I)*60/(2*np.pi):.2f}\ \mathrm{{rpm}}")

elif tool.startswith("Conservation"):
    c = st.columns(3); I1 = c[0].number_input("I₁", value=4.0, min_value=0.001); w1 = c[1].number_input("ω₁ (rad/s)", value=157.08); I2 = c[2].number_input("I₂", value=16.0, min_value=0.001)
    S = spin_change(I1, w1, I2)
    st.latex(rf"\omega_2 = \frac{{I_1\omega_1}}{{I_2}} = {S['omega2']:.4f};\quad T_1 = {S['T1']:.1f},\ T_2 = {S['T2']:.1f}\ \mathrm J;\ \Delta T = {S['dT']:.1f}\ \mathrm J")

elif tool.startswith("Impact (pinned"):
    c = st.columns(6); IO = c[0].number_input("I_O", value=4.8, min_value=0.001); m = c[1].number_input("particle m", value=5.0, min_value=0.001); d = c[2].number_input("d (m)", value=1.2)
    w1 = c[3].number_input("ω₁", value=4.952); v1 = c[4].number_input("v₁", value=0.0); e = c[5].number_input("e", value=0.5, min_value=0.0, max_value=1.0)
    R = pinned_impact(IO, m, d, w1, v1, e)
    st.markdown("**Step 1 — H about the pin**"); st.latex(rf"{IO:g}({w1:g}) + {m:g}({v1:g})({d:g}) = {IO:g}\,\omega_2 + {m:g}({d:g})\,v_2")
    st.markdown("**Step 2 — restitution**"); st.latex(rf"v_2 - {d:g}\,\omega_2 = -{e:g}\,({v1:g} - {d:g}({w1:g}))")
    st.markdown("**Step 3 — solve**"); st.latex(rf"\omega_2 = {R['omega2']:.4f};\ v_2 = {R['v2']:.4f};\ \Delta T = {R['T_loss']:.3f}\ \mathrm J")

elif tool.startswith("Impact (free"):
    st.markdown("A particle m (speed v₀) strikes a free slender bar (mass M, length L, at rest on a smooth surface) perpendicularly, at distance d from its centre.")
    c = st.columns(6); m = c[0].number_input("m", value=2.0, min_value=0.001); v0 = c[1].number_input("v₀", value=5.0); M = c[2].number_input("M", value=40.0, min_value=0.001)
    L = c[3].number_input("L", value=4.0, min_value=0.01); d = c[4].number_input("d", value=2.0); e = c[5].number_input("e ", value=0.0, min_value=0.0, max_value=1.0)
    I = M*L**2/12; A = np.array([[m, M, 0], [m*d, 0, I], [1, -1, -d]]); b = np.array([m*v0, m*v0*d, -e*v0])
    vp, vb, w = np.linalg.solve(A, b)
    st.latex(r"m v_0 = m v' + M\bar v;\quad m v_0 d = m v' d + \bar I\omega;\quad (\bar v + \omega d) - v' = e\,v_0")
    st.latex(rf"v' = {vp:.4f};\ \bar v = {vb:.4f}\ \mathrm{{m/s}};\ \omega = {w:.4f}\ \mathrm{{rad/s}};\ \Delta T = {0.5*m*v0**2 - 0.5*m*vp**2 - 0.5*M*vb**2 - 0.5*I*w**2:.3f}\ \mathrm J")

else:
    c = st.columns(5); m = c[0].number_input("m (kg)", value=100.0, min_value=0.001); r = c[1].number_input("r (m)", value=0.5, min_value=0.001)
    I = c[2].number_input("Ī (kg·m²)", value=12.5, min_value=0.0); h = c[3].number_input("h (m)", value=0.1, min_value=0.0); v1 = c[4].number_input("v₁ (m/s)", value=1.5, min_value=0.0)
    try:
        K = kerb_climb(m, r, I, h, v1)
    except ValueError as e_:
        st.error(str(e_)); st.stop()
    st.markdown("**Step 1 — H about the corner**"); st.latex(rf"m v_1(r - h) + \bar I v_1/r = (\bar I + mr^2)\,\omega_2 \Rightarrow \omega_2 = {K['omega2']:.4f}\ \mathrm{{rad/s}}")
    st.markdown("**Step 2 — climb?**"); st.latex(rf"v_{{min}} = {K['v_min']:.4f}\ \mathrm{{m/s}};\ \text{{energy lost in impact}} = {K['T_loss']:.2f}\ \mathrm J")
    (st.success if K["climbs"] else st.warning)("It climbs the kerb." if K["climbs"] else "It does not climb: it rolls back.")
