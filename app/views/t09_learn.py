import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import inertia, parallel_axis, pin_reaction, rolling_incline

setup()
st.title("T09 · Rigid Bodies: Forces and Accelerations — Learn")
st.caption("Beer, Johnston & Cornwell §16.1–16.2, Appendix B · Session 10, Wed 3 Feb 2027 · Quiz 2 today · Project progress check 2")
G = 9.81

sec = st.radio("Section", ["1 Moment of inertia", "2 Equations of motion", "3 Translation", "4 Fixed axis", "5 Rolling", "6 Connected bodies", "7 Choosing a method", "8 Worked examples"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    eq(r"\bar I = \int r^2\,dm = mk^2", "9–1"); eq(r"I = \bar I + md^2", "9–2")
    c = st.columns(4); shape = c[0].selectbox("shape", ["rod", "disk", "ring", "plate", "sphere"]); m = c[1].number_input("m (kg)", value=100.0, min_value=0.001)
    if shape == "rod":
        dims = {"L": c[2].number_input("L (m)", value=2.0, min_value=0.001)}
    elif shape == "plate":
        dims = {"a": c[2].number_input("a (m)", value=1.0, min_value=0.0), "b": c[3].number_input("b (m)", value=0.5, min_value=0.0)}
    else:
        dims = {"r": c[2].number_input("r (m)", value=0.5, min_value=0.001)}
    I = inertia(shape, m, **dims); d = st.slider("axis offset d from G (m)", 0.0, 5.0, 0.0, 0.05)
    st.latex(rf"\bar I = {I:.4f}\ \mathrm{{kg\,m^2}};\quad k = {np.sqrt(I/m):.4f}\ \mathrm m;\quad I = {parallel_axis(I, m, d):.4f}\ \mathrm{{kg\,m^2}}")
    st.caption("Mass far from the axis counts as r²: a hollow drum has more inertia than a solid one of the same mass and radius.")

elif sec.startswith("2"):
    eq(r"\sum F_x = m\bar a_x,\quad \sum F_y = m\bar a_y", "9–3"); eq(r"\sum M_G = \bar I\alpha", "9–4")
    eq(r"\sum M_P = \bar I\alpha + (\bar{\mathbf r}_{G/P}\times m\bar{\mathbf a})\cdot\mathbf k", "9–6")
    st.markdown("Draw two diagrams side by side: the **free-body diagram** (external forces) and the **kinetic diagram** (mā at G plus the couple Īα). "
                "They are equivalent, so you may take moments about any point P — including the moment of mā.")
    st.info("ΣM_P = I_P α is only true about G, a fixed pin, or the contact point of a balanced wheel rolling without slipping.")

elif sec.startswith("3"):
    st.markdown("In translation α = 0, so ΣM_G = 0. **Sliding or tipping** of a crate on an accelerating trailer:")
    c = st.columns(3); b = c[0].number_input("length b (m)", value=1.2, min_value=0.01); h = c[1].number_input("height h (m)", value=2.0, min_value=0.01); mu = c[2].number_input("μ_s", value=0.5, min_value=0.0)
    a_s, a_t = mu*G, G*b/h
    st.latex(rf"a_{{slide}} = \mu_s g = {a_s:.3f};\quad a_{{tip}} = g\frac{{b}}{{h}} = {a_t:.3f}\ \mathrm{{m/s^2}}")
    (st.success if a_s < a_t else st.warning)(f"It {'slides' if a_s < a_t else 'tips'} first, at {min(a_s, a_t):.3f} m/s².")

elif sec.startswith("4"):
    eq(r"\sum M_O = I_O\alpha,\qquad \bar a_t = \bar r\alpha,\ \bar a_n = \bar r\omega^2", "9–7")
    st.markdown("Hinged hatch cover (slender bar pinned at one end), released from horizontal. Pick an angle below the horizontal: ω comes from ω dω = α dθ.")
    c = st.columns(3); m = c[0].number_input("mass (kg)", value=900.0, min_value=0.1); b = c[1].number_input("width b (m)", value=3.0, min_value=0.01); th = c[2].slider("θ below horizontal (deg)", 0, 90, 0)
    w = np.sqrt(3*G/b*np.sin(np.radians(th))); R = pin_reaction(m, inertia("rod", m, L=b), b/2, -th, w)
    st.latex(rf"I_O = {R['I_O']:.1f};\ \alpha = {R['alpha']:.3f}\ \mathrm{{rad/s^2}};\ \omega = {w:.3f}\ \mathrm{{rad/s}};\ |\mathbf R| = {np.linalg.norm(R['R']):.0f}\ \mathrm N = {np.linalg.norm(R['R'])/(m*G):.2f}\,mg")

elif sec.startswith("5"):
    eq(r"\bar a = r\alpha,\quad F \le \mu_s N", "9–8"); eq(r"\sum M_C = I_C\,\alpha", "9–9"); eq(r"F = \mu_k N\ \ (\text{slipping})", "9–10")
    c = st.columns(4); shape = c[0].selectbox("shape", ["solid cylinder", "thin pipe", "solid sphere"]); th = c[1].slider("slope (deg)", 1, 60, 10)
    ms = c[2].number_input("μ_s", value=0.15, min_value=0.0); mk = c[3].number_input("μ_k", value=0.12, min_value=0.0)
    f = {"solid cylinder": 0.5, "thin pipe": 1.0, "solid sphere": 0.4}[shape]
    R = rolling_incline(1.0, 1.0, f, th, ms, mk)
    st.latex(rf"\mu_{{needed}} = {R['mu_needed']:.4f};\quad \bar a = {R['a_G']:.4f}\ \mathrm{{m/s^2}};\quad \alpha r = {R['alpha']:.4f}\ \mathrm{{m/s^2}}")
    (st.success if R["rolls"] else st.warning)("Rolls without slipping." if R["rolls"] else "Slips: F = μ_k N, and ā ≠ rα.")
    st.caption("Mass and radius cancel on a slope: only the shape factor Ī/(mr²) matters.")

elif sec.startswith("6"):
    st.markdown("One free-body diagram per body, one equation set per body, one kinematic link per rope (a = rα). Hoist drum lifting a load:")
    c = st.columns(4); I = c[0].number_input("drum Ī (kg·m²)", value=24.0, min_value=0.0); r = c[1].number_input("drum r (m)", value=0.4, min_value=0.01)
    m = c[2].number_input("load (kg)", value=200.0, min_value=0.0); M = c[3].number_input("motor torque (N·m)", value=1000.0)
    a = r*(M - m*G*r)/(I + m*r**2)
    st.latex(rf"\alpha = \frac{{M - mgr}}{{\bar I + mr^2}} = {a/r:.4f};\quad a = {a:.4f}\ \mathrm{{m/s^2}};\quad T = m(g + a) = {m*(G + a):.1f}\ \mathrm N")

elif sec.startswith("7"):
    st.markdown("""
| Motion | Equations | Watch out for |
|---|---|---|
| translation | ΣF = mā, ΣM_G = 0 | moments about other points are not zero |
| rotation about G | ΣM_G = Īα | cable tension ≠ weight while accelerating |
| fixed pin O | ΣM_O = I_O α, then ΣF_n, ΣF_t | I_O = Ī + m r̄²; m r̄ω² loads the pin |
| rolling, no slip | ā = rα, ΣM_C = I_C α | check F ≤ μ_s N |
| rolling and slipping | F = μ_k N | ā and α are independent |
""")

else:
    ex = st.selectbox("Illustrative Problem", ["9.1 Crane boom and hook block", "9.2 Crate on an accelerating trailer", "9.3 Hoist drum lifting a load", "9.4 Pipe when one sling breaks",
                                               "9.5 Hatch cover falling open", "9.6 Steel coil rolling down a ramp", "9.7 Cylinder that rolls and slips", "9.8 Lift cage with counterweight"])
    lat = {"9.1": r"\bar I = 133\,333;\ I_O = 533\,333;\ \text{with hook } 933\,333\ \mathrm{kg\,m^2},\ k_O = 13.66\ \mathrm m",
           "9.2": r"a_{slide} = 4.905;\ a_{tip} = 5.886\ \mathrm{m/s^2}\ \Rightarrow\ \text{slides first}",
           "9.3": r"\alpha = 3.843\ \mathrm{rad/s^2};\ a = 1.537\ \mathrm{m/s^2};\ T = 2269\ \mathrm N",
           "9.4": r"\alpha = 2.4525\ \mathrm{rad/s^2};\ \bar a = \tfrac34 g = 7.357\ \mathrm{m/s^2};\ T_A = \tfrac14 mg = 735.8\ \mathrm N",
           "9.5": r"\alpha_0 = 4.905;\ R_0 = 2207\ \mathrm N;\ \omega_{90} = 3.132\ \mathrm{rad/s};\ R_{90} = 22\,073\ \mathrm N",
           "9.6": r"\bar a = 1.1357\ \mathrm{m/s^2};\ F = 1136\ \mathrm N;\ \mu_s \ge 0.0588;\ \text{pipe } 0.8517\ \mathrm{m/s^2}",
           "9.7": r"\mu_{needed} = 0.1925 > 0.15\Rightarrow\text{slips};\ \bar a = 3.886;\ \alpha = 5.097\ \mathrm{rad/s^2}",
           "9.8": r"a = 0.865\ \mathrm{m/s^2};\ T_1 = 6405\ \mathrm N;\ T_2 = 3578\ \mathrm N"}
    st.latex(lat[ex.split()[0]])
