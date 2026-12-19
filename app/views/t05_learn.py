import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import work_of_force, speed_after, spring_stop

setup()
st.title("T05 · Kinetics of Particles: Work and Energy — Learn")
st.caption("Beer, Johnston & Cornwell §13.1–13.2 · Session 5, Mon 18 Jan 2027 · A2 due, A3 issued")
G = 9.81

sec = st.radio("Section", ["1 Work of a force", "2 Work–energy principle", "3 Systems", "4 Power", "5 Conservation of energy", "6 Choosing a method", "7 Worked examples"],
               horizontal=True, label_visibility="collapsed")


def energy_bars(labels, vals, colors, title, height=300):
    fig = go.Figure(go.Bar(x=labels, y=vals, marker_color=colors, text=[f"{v:.1f}" for v in vals], textposition="outside"))
    fig.add_hline(y=0, line=dict(color="black", width=1)); fig.update_layout(height=height, title=title, yaxis_title="J", margin=dict(l=10, r=10, t=40, b=10))
    return fig


if sec.startswith("1"):
    eq(r"U_{1\to2} = \int_{s_1}^{s_2} F\cos\alpha\,ds", "5–2")
    eq(r"U_W = -W\Delta y,\qquad U_{spring} = -\tfrac12 k(x_2^2 - x_1^2),\qquad U_{friction} = -\mu_k N s", "5–3, 5–4")
    st.markdown("Work is a **scalar**: the area under the force–displacement curve. Forces perpendicular to the motion (normal forces, fixed-pin reactions) do **no work**.")
    st.markdown("#### Try it: type any force F(x)")
    c = st.columns([3, 1, 1]); text = c[0].text_input("F(x) in N (use x, numbers, + − * / ^, sin, cos, exp, sqrt)", value="-300*x")
    x1 = c[1].number_input("x₁ (m)", value=0.1); x2 = c[2].number_input("x₂ (m)", value=0.3)
    try:
        F, X = safe_expr(text, "x")
        U = work_of_force(F, x1, x2, x=X)
    except Exception as e:
        st.error(f"Could not use the formula: {e}"); st.stop()
    f = sp.lambdify(X, F, "numpy"); lo, hi = min(x1, x2, 0), max(x1, x2) * 1.2 + 0.1
    xs = np.linspace(lo, hi, 300); ys = np.broadcast_to(f(xs), xs.shape).astype(float); xa = np.linspace(min(x1, x2), max(x1, x2), 100); ya = np.broadcast_to(f(xa), xa.shape).astype(float)
    fig = go.Figure([go.Scatter(x=xs, y=ys, line=dict(color=NAVY, width=3), name="F(x)"), go.Scatter(x=xa, y=ya, fill="tozeroy", fillcolor="rgba(46,117,182,0.3)", line=dict(width=0), name="work")])
    fig.update_layout(height=320, xaxis_title="x (m)", yaxis_title="F (N)", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    st.latex(rf"U_{{1\to2}} = \int_{{{x1:g}}}^{{{x2:g}}} \left({sp.latex(F)}\right)dx = {U:.4f}\ \mathrm J")

elif sec.startswith("2"):
    eq(r"T = \tfrac12 mv^2", "5–6"); eq(r"T_1 + U_{1\to2} = T_2", "5–7")
    st.markdown("Kinetic energy at 2 = kinetic energy at 1 + the work of **every** force that does work between 1 and 2. No accelerations, no components.")
    st.markdown("#### Try it: parcel on a chute (Illustrative Problem 5.1)")
    c = st.columns(4); m = c[0].slider("m (kg)", 5, 200, 50, 5); L = c[1].slider("chute length (m)", 1.0, 15.0, 6.0, 0.5); th = c[2].slider("angle (deg)", 5, 60, 30)
    mu = c[3].slider("μk", 0.0, 0.8, 0.20, 0.01); vA = st.slider("v_A (m/s)", 0.0, 5.0, 1.0, 0.1)
    TA = 0.5*m*vA**2; UW = m*G*L*np.sin(np.radians(th)); UF = -mu*m*G*np.cos(np.radians(th))*L
    st.plotly_chart(energy_bars(["T_A", "U_weight", "U_friction", "T_B"], [TA, UW, UF, TA + UW + UF], [GREY, GREEN, RED, BLUE], "energy account A → B"), width="stretch")
    try:
        st.metric("v_B", f"{speed_after(m, vA, [UW, UF]):.3f} m/s")
    except ValueError:
        st.warning("T_A + ΣU < 0: the parcel stops on the chute before reaching B.")

elif sec.startswith("3"):
    st.markdown("For bodies joined by an **inextensible cable**, the tension does equal and opposite work at the two ends and drops out. One energy equation for the whole system gives the common speed.")
    eq(r"\sum T_1 + \sum U_{1\to2}^{ext} = \sum T_2")
    st.markdown("#### Try it: block on a ramp pulled by a hanging block (Illustrative Problem 5.4)")
    c = st.columns(4); mA = c[0].slider("m_A (kg)", 5, 100, 20, 5); mB = c[1].slider("m_B (kg)", 5, 100, 30, 5); mu = c[2].slider("μk", 0.0, 0.6, 0.20, 0.01); th = c[3].slider("θ (deg)", 0, 60, 30)
    s = st.slider("distance moved (m)", 0.1, 5.0, 2.0, 0.1)
    t = np.radians(th); UB = mB*G*s; UA = -mA*G*np.sin(t)*s; UF = -mu*mA*G*np.cos(t)*s; U = UB + UA + UF
    st.plotly_chart(energy_bars(["U weight B", "U weight A", "U friction", "ΣU = T_2"], [UB, UA, UF, U], [GREEN, NAVY, RED, BLUE], "work of the external forces"), width="stretch")
    if U > 0:
        st.metric("common speed", f"{np.sqrt(2*U/(mA + mB)):.3f} m/s", f"a = {U/s/(mA + mB):.3f} m/s² (same as ΣF = ma)", delta_color="off")
    else:
        st.warning("ΣU ≤ 0: B cannot pull A up the ramp.")

elif sec.startswith("4"):
    eq(r"P = \frac{dU}{dt} = \mathbf F\cdot\mathbf v,\qquad \eta = \frac{P_{out}}{P_{in}}", "5–8")
    st.markdown("#### Try it: ship-to-shore crane hoist (Illustrative Problem 5.5)")
    c = st.columns(4); mt = c[0].slider("container (t)", 5, 65, 30); v = c[1].slider("hoist speed (m/s)", 0.3, 3.0, 1.2, 0.1); a = c[2].slider("start-up a (m/s²)", 0.05, 1.0, 0.3, 0.05)
    eta = c[3].slider("efficiency η", 0.5, 1.0, 0.85, 0.01)
    m = mt*1000; ta = v/a; tt = np.linspace(0, 2*ta + 10, 400)
    vv = np.where(tt < ta, a*tt, np.where(tt < ta + 10, v, v - a*(tt - ta - 10))); aa = np.where(tt < ta, a, np.where(tt < ta + 10, 0, -a)); P = m*(G + aa)*vv/1000
    fig = go.Figure([go.Scatter(x=tt, y=P, line=dict(color=RED, width=3), name="at the hook"), go.Scatter(x=tt, y=P/eta, line=dict(color=GREY, dash="dash"), name="electrical")])
    fig.update_layout(height=300, xaxis_title="t (s)", yaxis_title="kW", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("steady", f"{m*G*v/1000:.1f} kW"); k[1].metric("peak (end of acceleration)", f"{m*(G + a)*v/1000:.1f} kW"); k[2].metric("peak electrical", f"{m*(G + a)*v/1000/eta:.1f} kW")

elif sec.startswith("5"):
    eq(r"V_g = Wy,\qquad V_g = -\frac{GMm}{r},\qquad V_e = \tfrac12 kx^2", "5–9")
    eq(r"T_1 + V_1 = T_2 + V_2", "5–10"); eq(r"T_1 + V_1 + U^{nc}_{1\to2} = T_2 + V_2", "5–11")
    st.markdown('<div class="warn"><b>Do not count the weight twice.</b> Either write its work U = −WΔy, or include V<sub>g</sub> — not both.</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: collar on a vertical rod with a spring (Illustrative Problem 5.6)")
    c = st.columns(3); k = c[0].slider("k (N/m)", 0, 3000, 300, 50); m = c[1].slider("m (kg)", 0.5, 10.0, 2.0, 0.5); y = c[2].slider("distance below A (m)", 0.0, 0.6, 0.3, 0.01)
    E = m*G*0.6; Vg = m*G*(0.6 - y); Ve = 0.5*k*(np.sqrt(0.16 + y**2) - 0.4)**2; T = E - Vg - Ve
    fig = go.Figure([go.Bar(name="T", x=["energy"], y=[max(T, 0)], marker_color=BLUE), go.Bar(name="V_g (datum 0.6 m below A)", x=["energy"], y=[Vg], marker_color=GREEN),
                     go.Bar(name="V_e", x=["energy"], y=[Ve], marker_color=RED)])
    fig.update_layout(barmode="stack", height=320, yaxis_title="J", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    if T < 0:
        st.warning("T would be negative: the collar never gets this far down (it stops higher up and moves back).")
    else:
        st.metric("speed", f"{np.sqrt(2*T/m):.3f} m/s")

elif sec.startswith("6"):
    st.markdown("""
| You need… | Use | Why |
|---|---|---|
| an acceleration or a force at an instant | **ΣF = ma** (Topic 04) | energy has no accelerations |
| a speed after a distance, or a stopping distance | **Work–energy** (5–7) | scalars only |
| only weights, springs, gravity do work | **Conservation** (5–10) | compare T + V at two points |
| friction or applied forces too | **Eq. (5–11)** | conservative forces as V, the rest as U |
| how fast work is done | **Power** (5–8) | P = Fv |
| a time | kinematics, or impulse–momentum (Topic 06) | energy has no time |
""")
    st.markdown("#### Common mistakes")
    for s in ["Counting the weight as both U = −WΔy and V_g.", "Measuring spring deflection from the datum instead of the free length.", "Writing ½k(x₂ − x₁)² instead of ½k(x₂² − x₁²).",
              "Friction work without the correct N (find N from ΣF normal to the surface).", "Using energy to find a time, or a force that does no work.", "Mixing kW and W, km/h and m/s."]:
        st.markdown(f"- {s}")

else:
    ex = st.selectbox("Illustrative Problem", ["5.1 Parcel on a chute", "5.2 Trolley hitting a buffer", "5.4 Ramp block pulled by a hanging block", "5.5 Container crane hoist",
                                  "5.6 Collar on a vertical rod", "5.7 Swinging container revisited", "5.8 Satellite and escape velocity"])
    if ex.startswith("5.1"):
        st.latex(r"\tfrac12(50)(1)^2 + 1471.5 - 509.7 = \tfrac12(50)v_B^2 \Rightarrow v_B = 6.28\ \mathrm{m/s};\qquad d = \frac{v_B^2}{2\mu_k g} = 8.05\ \mathrm m")
    elif ex.startswith("5.2"):
        r0, r1 = spring_stop(2000, 1.5, 50000), spring_stop(2000, 1.5, 50000, 500)
        st.latex(rf"x_{{max}} = {r0['x_max']:.3f}\ \mathrm m,\ F_{{peak}} = {r0['F_peak']/1000:.1f}\ \mathrm{{kN}},\ a = {r0['a_peak']:.2f}\ \mathrm{{m/s^2}};\quad \text{{with }} 500\ \mathrm N:\ x_{{max}} = {r1['x_max']:.3f}\ \mathrm m")
    elif ex.startswith("5.4"):
        st.latex(r"U = 588.6 - 196.2 - 68.0 = 324.4\ \mathrm J = \tfrac12(50)v^2 \Rightarrow v = 3.60\ \mathrm{m/s}")
    elif ex.startswith("5.5"):
        st.latex(r"P = mgv = 353\ \mathrm{kW},\ P_{in} = 415\ \mathrm{kW};\qquad \text{accelerating at } 0.3: 182\ \mathrm{kW}\ (0.6\ \mathrm{m/s}),\ 364\ \mathrm{kW}\ (1.2\ \mathrm{m/s})")
    elif ex.startswith("5.6"):
        st.latex(r"5.886 = \tfrac12(2)v_B^2 + \tfrac12(300)(0.1)^2 \Rightarrow v_B = 2.09\ \mathrm{m/s}")
    elif ex.startswith("5.7"):
        st.latex(r"v_2 = \sqrt{1.2^2 + 2(9.81)(12)(1 - \cos20^\circ)} = 3.95\ \mathrm{m/s};\qquad \theta_{max} = 21.0^\circ")
    else:
        st.latex(r"v_A = \sqrt{8.00^2 + 2(398\,600)\left(\tfrac{1}{8855} - \tfrac{1}{6970}\right)} = 6.30\ \mathrm{km/s};\qquad v_{esc} = \sqrt{2gR} = 11.2\ \mathrm{km/s}")
