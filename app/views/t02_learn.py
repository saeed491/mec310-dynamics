import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import motion_from_a, uniform_accel, dependent_motion

setup()
st.title("T02 · Rectilinear Motion & Motion of Several Particles — Learn")
st.caption("Beer, Johnston & Cornwell §11.1B–11.3 · Session 2, Wed 6 Jan 2027")

sec = st.radio("Section", ["1 Integrating a", "2 Constant acceleration", "3 Relative motion", "4 Dependent motion", "5 Graphical method", "6 Worked examples"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    st.markdown("In engineering the **acceleration is what we usually know** — from a force, a spring, a drag law or a sensor. We **integrate** to get v and x. The method depends on what a depends on:")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**a = f(t)**")
        st.latex(r"dv = f(t)\,dt,\quad dx = v\,dt")
        st.caption("Eq. (2–1): thrust schedules, measured a(t)")
    with c2:
        st.markdown("**a = f(x)** — springs, gravity")
        st.latex(r"v\,dv = f(x)\,dx")
        st.caption("Eq. (2–2): gives v² as a function of x")
    with c3:
        st.markdown("**a = f(v)** — drag, damping")
        st.latex(r"dt = \frac{dv}{f(v)},\quad dx = \frac{v\,dv}{f(v)}")
        st.caption("Eq. (2–3): time or distance form")
    st.markdown('<div class="warn"><b>Use the initial conditions as integration limits</b> and check by differentiating back.</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: see the library integrate for you")
    case = st.selectbox("Pick a case", ["a = −k v  (survey probe, Illustrative Problem 2.2)", "a = −k x  (spring)", "a = A + B t  (time-varying)"])
    if case.startswith("a = −k v"):
        c1, c2 = st.columns(2); k = c1.slider("k (1/s)", 0.1, 2.0, 0.5, 0.05); v0 = c2.slider("v₀ (m/s)", 1.0, 20.0, 10.0, 0.5)
        V = sp.Symbol("v", real=True); tv, xv = motion_from_a(-sp.nsimplify(k)*V, V, v0=sp.nsimplify(v0))
        st.latex(r"t(v) = " + sp.latex(tv) + r",\qquad x(v) = " + sp.latex(xv))
        tt = np.linspace(0, 6/k, 300); fig = make_subplots(rows=1, cols=2, subplot_titles=("v(t)", "x(t)"))
        fig.add_trace(go.Scatter(x=tt, y=v0*np.exp(-k*tt), line=dict(color=BLUE)), 1, 1)
        fig.add_trace(go.Scatter(x=tt, y=v0/k*(1 - np.exp(-k*tt)), line=dict(color=NAVY)), 1, 2)
        fig.add_hline(y=v0/k, line=dict(color=RED, dash="dash"), row=1, col=2)
        fig.update_layout(height=300, showlegend=False, margin=dict(l=10, r=10, t=30, b=10)); fig.update_xaxes(title="t (s)")
        st.plotly_chart(fig, width="stretch")
        st.metric("Maximum distance x_max = v₀/k", f"{v0/k:.2f} m")
    elif case.startswith("a = −k x"):
        c1, c2 = st.columns(2); k = c1.slider("k (1/s²)", 1.0, 50.0, 16.0, 1.0); x0 = c2.slider("released from rest at x₀ (m)", 0.05, 1.0, 0.25, 0.05)
        X = sp.Symbol("x", real=True); v2 = motion_from_a(-sp.nsimplify(k)*X, X, v0=0, x0=sp.nsimplify(x0))
        st.latex(r"v^2(x) = " + sp.latex(v2))
        xs = np.linspace(-x0, x0, 300); vv = np.sqrt(np.clip(k*(x0**2 - xs**2), 0, None))
        fig = go.Figure([go.Scatter(x=xs, y=vv, line=dict(color=BLUE), name="moving +x"), go.Scatter(x=xs, y=-vv, line=dict(color=BLUE, dash="dash"), name="moving −x")])
        fig.update_layout(height=300, xaxis_title="x (m)", yaxis_title="v (m/s)", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
        st.metric("Maximum speed (at x = 0)", f"{np.sqrt(k)*x0:.3f} m/s")
    else:
        c1, c2, c3 = st.columns(3); A = c1.slider("A (m/s²)", -5.0, 5.0, 0.0, 0.5); B = c2.slider("B (m/s³)", -5.0, 5.0, 6.0, 0.5); v0 = c3.slider("v₀ (m/s)", -10.0, 10.0, 2.0, 0.5)
        T = sp.Symbol("t", real=True); v, x = motion_from_a(sp.nsimplify(A) + sp.nsimplify(B)*T, T, v0=sp.nsimplify(v0))
        st.latex(r"v(t) = " + sp.latex(sp.expand(v)) + r",\qquad x(t) = " + sp.latex(sp.expand(x)))

elif sec.startswith("2"):
    st.markdown("**Uniform motion** (a = 0) and **uniformly accelerated motion** (a constant) are special cases of Eqs. (2–1) and (2–2):")
    eq(r"x = x_0 + v\,t", "2–4")
    eq(r"v = v_0 + a\,t", "2–5")
    eq(r"x = x_0 + v_0 t + \tfrac12 a t^2", "2–6")
    eq(r"v^2 = v_0^2 + 2a(x - x_0)", "2–7")
    st.markdown('<div class="warn"><b>Only when a is constant.</b> Springs, drag and gravity far from the Earth all have varying a — go back to Eqs. (2–1) to (2–3).</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: stopping distance on the road to the port")
    c1, c2, c3 = st.columns(3)
    sp_kmh = c1.slider("Speed (km/h)", 20, 140, 72, 2); tr = c2.slider("Reaction time (s)", 0.3, 2.0, 0.75, 0.05); dec = c3.slider("Braking deceleration (m/s²)", 2.0, 9.0, 6.0, 0.5)
    v0 = sp_kmh/3.6; dr = v0*tr; db = v0**2/(2*dec)
    fig = go.Figure(go.Bar(x=[dr, db], y=["Stopping", "Stopping"], orientation="h", marker_color=[GREY, RED], text=[f"reaction {dr:.1f} m", f"braking {db:.1f} m"], textposition="inside"))
    fig.update_layout(barmode="stack", height=160, xaxis_title="distance (m)", showlegend=False, margin=dict(l=10, r=10, t=10, b=10), yaxis_visible=False)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3); k1.metric("Reaction distance v₀t_r", f"{dr:.1f} m"); k2.metric("Braking distance v₀²/2a", f"{db:.1f} m"); k3.metric("Total", f"{dr + db:.1f} m")
    st.caption("Braking distance grows with the **square** of speed: double the speed, four times the braking distance.")

elif sec.startswith("3"):
    st.markdown("Measure both particles from the **same origin and direction**. Then")
    eq(r"x_{B/A} = x_B - x_A", "2–8"); eq(r"v_{B/A} = v_B - v_A", "2–9"); eq(r"a_{B/A} = a_B - a_A", "2–10")
    st.markdown("v_B/A is what an observer riding with A sees. The gap is largest or smallest when **v_B/A = 0**; the particles meet when **x_B/A = 0**.")
    st.markdown("#### Try it: drag the time")
    c1, c2, c3 = st.columns(3); aA = c1.slider("a_A (m/s²)", 0.2, 3.0, 1.2, 0.1); vB = c2.slider("v_B (m/s)", 0.0, 20.0, 8.0, 0.5); d = c3.slider("B starts ahead by (m)", 0, 200, 60, 5)
    tc = (vB + np.sqrt(vB**2 + 2*aA*d))/aA
    tnow = st.slider("t (s)", 0.0, float(round(1.2*tc, 1)), float(round(min(6.67, tc), 1)), 0.1)
    xa, xb = 0.5*aA*tnow**2, d + vB*tnow
    fig = go.Figure()
    fig.add_shape(type="line", x0=0, x1=1.25*(d + vB*tc), y0=0, y1=0, line=dict(color="black"))
    fig.add_trace(go.Scatter(x=[xa], y=[0.15], mode="markers+text", marker=dict(size=26, color=BLUE, symbol="square"), text=["A"], textfont=dict(color="white")))
    fig.add_trace(go.Scatter(x=[xb], y=[-0.15], mode="markers+text", marker=dict(size=26, color=RED, symbol="square"), text=["B"], textfont=dict(color="white")))
    fig.update_layout(height=170, showlegend=False, yaxis=dict(visible=False, range=[-0.6, 0.6]), xaxis_title="x (m)", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3); k1.metric("x_B/A (gap)", f"{xb - xa:.1f} m"); k2.metric("v_B/A", f"{vB - aA*tnow:.2f} m/s"); k3.metric("A overtakes at", f"{tc:.2f} s")

elif sec.startswith("4"):
    st.markdown("For each cable, add its **straight segments measured from fixed points**; the lengths around pulleys are constant and drop out:")
    eq(r"\sum_i c_i x_i = \text{const} \;\Rightarrow\; \sum_i c_i v_i = 0,\quad \sum_i c_i a_i = 0", "2–11")
    st.markdown("**Degrees of freedom** = coordinates − cables. One cable, two blocks → 1 DOF; one cable, three blocks → 2 DOF.")
    st.markdown("#### Try it: n-part crane hoist")
    c1, c2 = st.columns(2); n = c1.slider("Rope parts supporting the hook block, n", 1, 6, 2); sdot = c2.slider("Rope reeled in at ṡ (m/s)", 0.1, 3.0, 2.4, 0.1)
    r = dependent_motion({"B": n, "s": 1}, {"s": sdot})
    st.latex(rf"{n}\,y_B + s = \text{{const}} \;\Rightarrow\; v_B = -\frac{{\dot s}}{{{n}}} = {r['B']:.3f}\ \mathrm{{m/s}}\ \ (\text{{up}})")
    st.caption(f"More rope parts → the load rises {n}× slower than the rope, and the winch rope carries 1/{n} of the load.")
    st.markdown("#### Try it: 2-DOF system  2y_A + 2y_B + y_C = const")
    c1, c2 = st.columns(2); vA = c1.number_input("v_A (m/s, down +)", value=0.3, step=0.1); vC = c2.number_input("v_C (m/s, down +)", value=-0.2, step=0.1)
    r2 = dependent_motion({"A": 2, "B": 2, "C": 1}, {"A": vA, "C": vC})
    st.metric("v_B", f"{r2['B']:.3f} m/s", "down" if r2["B"] > 0 else ("up" if r2["B"] < 0 else "at rest"))

elif sec.startswith("5"):
    st.markdown("An integral is an **area**. Measured accelerations are rarely formulas, but areas always work:")
    eq(r"v_2 - v_1 = \int_{t_1}^{t_2} a\,dt = \text{area under } a\text{–}t,\qquad x_2 - x_1 = \int_{t_1}^{t_2} v\,dt = \text{area under } v\text{–}t", "2–12")
    st.markdown("#### Try it: the port-tower lift (Illustrative Problem 2.8)")
    c = st.columns(6)
    a1 = c[0].number_input("a₁", value=1.2, step=0.1); d1 = c[1].number_input("for (s)", value=2.0, min_value=0.1, key="d1")
    a2 = c[2].number_input("a₂", value=0.0, step=0.1); d2 = c[3].number_input("for (s)", value=6.0, min_value=0.0, key="d2")
    a3 = c[4].number_input("a₃", value=-0.8, step=0.1); d3 = c[5].number_input("for (s)", value=3.0, min_value=0.1, key="d3")
    T = d1 + d2 + d3; tt = np.linspace(0, T, 1200)
    aa = np.where(tt < d1, a1, np.where(tt < d1 + d2, a2, a3))
    vv = np.concatenate([[0], np.cumsum((aa[1:] + aa[:-1])/2*np.diff(tt))]); xx = np.concatenate([[0], np.cumsum((vv[1:] + vv[:-1])/2*np.diff(tt))])
    fig = make_subplots(rows=3, cols=1, shared_xaxes=True, subplot_titles=("a–t", "v–t (area = displacement)", "x–t"))
    fig.add_trace(go.Scatter(x=tt, y=aa, line=dict(color=RED), fill="tozeroy", fillcolor="rgba(192,0,0,0.12)"), 1, 1)
    fig.add_trace(go.Scatter(x=tt, y=vv, line=dict(color=BLUE), fill="tozeroy", fillcolor="rgba(46,117,182,0.15)"), 2, 1)
    fig.add_trace(go.Scatter(x=tt, y=xx, line=dict(color=NAVY)), 3, 1)
    fig.update_layout(height=520, showlegend=False, margin=dict(l=10, r=10, t=30, b=10)); fig.update_xaxes(title="t (s)", row=3)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3); k1.metric("v_max", f"{vv.max():.2f} m/s"); k2.metric("v at end", f"{vv[-1]:.2f} m/s"); k3.metric("Height (area under v–t)", f"{xx[-1]:.2f} m")

else:
    ex = st.selectbox("Illustrative Problem", ["2.2 Survey probe, a = −0.5v", "2.3 Launched probe and escape velocity", "2.4 Stone from a quay wall",
                                  "2.6 Container truck overtaking", "2.7 Quay crane two-part line", "2.8 Lift in a port tower"])
    if ex.startswith("2.2"):
        st.markdown("v₀ = 10 m/s, a = −0.5v. Find v(t), x(t), v(x); time and distance to slow to 1 m/s; maximum distance.")
        st.latex(r"\int_{10}^{v}\frac{dv}{v} = -0.5\int_0^t dt \Rightarrow v = 10e^{-0.5t};\qquad x = 20(1 - e^{-0.5t});\qquad v = 10 - 0.5x")
        st.latex(r"v = 1:\ t = 2\ln 10 = 4.61\ \mathrm{s},\ x = 18.0\ \mathrm{m};\qquad x_{max} = 20.0\ \mathrm{m}")
    elif ex.startswith("2.3"):
        st.markdown("a = −gR²/r², v₀ = 8.0 km/s from r = R = 6370 km.")
        st.latex(r"v^2 = v_0^2 - 2gR + \frac{2gR^2}{r};\quad r_{max} = \frac{2gR^2}{2gR - v_0^2} = 13.06\times10^6\ \mathrm{m}\ (\text{altitude } 6690\ \mathrm{km})")
        st.latex(r"v_{esc} = \sqrt{2gR} = 11.18\ \mathrm{km/s}")
        st.caption("A constant-g estimate (v₀²/2g = 3260 km) is wrong by a factor of two.")
    elif ex.startswith("2.4"):
        st.markdown("Thrown up at 15 m/s from 10 m above the water.")
        st.latex(r"y_{max} = 10 + \frac{15^2}{2(9.81)} = 21.5\ \mathrm{m};\quad 4.905t^2 - 15t - 10 = 0 \Rightarrow t = 3.62\ \mathrm{s};\quad v = -20.5\ \mathrm{m/s}")
        x_hit = uniform_accel(10, 15, -9.81, x=0)[0]
        st.caption(f"Library check: uniform_accel(10, 15, −9.81, x=0) → t = {x_hit[0]:.3f} s, v = {x_hit[1]:.2f} m/s ✓")
    elif ex.startswith("2.6"):
        st.markdown("A from rest at 1.2 m/s²; B 60 m ahead at 8 m/s.")
        st.latex(r"0.6t^2 = 60 + 8t \Rightarrow t = 18.7\ \mathrm{s},\ x = 209\ \mathrm{m};\quad v_{A/B} = 14.4\ \mathrm{m/s};\quad \text{largest gap } 86.7\ \mathrm{m at } t = 6.67\ \mathrm{s}")
    elif ex.startswith("2.7"):
        st.markdown("Two-part line; winch reels in with s̈ = 0.6 m/s² from rest.")
        st.latex(r"2y_B + s = \text{const} \Rightarrow a_B = -0.30\ \mathrm{m/s^2};\quad t = 4\ \mathrm{s}:\ v_B = 1.20\ \mathrm{m/s}\ \text{up},\ \text{rise } 2.40\ \mathrm{m}")
    else:
        st.markdown("a = 1.2 m/s² for 2 s, 0 for 6 s, −0.8 m/s² for 3 s.")
        st.latex(r"v_{max} = 2.4\ \mathrm{m/s};\quad h = \tfrac12(2)(2.4) + 6(2.4) + \tfrac12(3)(2.4) = 20.4\ \mathrm{m}")
