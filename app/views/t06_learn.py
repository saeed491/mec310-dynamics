import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import impulse_of_force, direct_impact, oblique_impact

setup()
st.title("T06 · Impulse, Momentum and Impact — Learn")
st.caption("Beer, Johnston & Cornwell §13.3–13.4 · Session 6, Wed 20 Jan 2027 · Midterm review in the last 30 minutes")
G = 9.81

sec = st.radio("Section", ["1 Impulse & momentum", "2 Conservation of momentum", "3 Direct impact", "4 Oblique impact", "5 Several principles", "6 Choosing a method", "7 Worked examples", "8 Midterm review"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    eq(r"\mathbf{Imp}_{1\to2} = \int_{t_1}^{t_2}\mathbf F\,dt", "6–1"); eq(r"m\mathbf v_1 + \sum\mathbf{Imp}_{1\to2} = m\mathbf v_2", "6–2")
    st.markdown("Impulse is the **area under the F–t curve**. The same impulse delivered over a shorter time needs a larger peak force — the reason for fenders, buffers and crumple zones.")
    st.markdown("#### Try it: type any force F(t)")
    c = st.columns([3, 1, 1, 1, 1]); text = c[0].text_input("F(t) in N", value="60*sin(pi*t/0.05)")
    t1 = c[1].number_input("t₁ (s)", value=0.0); t2 = c[2].number_input("t₂ (s)", value=0.05); m = c[3].number_input("m (kg)", value=0.2, min_value=0.001); v1 = c[4].number_input("v₁ (m/s)", value=-3.0)
    try:
        F, T = safe_expr(text, "t"); Imp = impulse_of_force(F, t1, t2, t=T)
    except Exception as e:
        st.error(f"Could not use the formula: {e}"); st.stop()
    f = sp.lambdify(T, F, "numpy"); ts = np.linspace(min(t1, t2), max(t1, t2), 300); Fs = np.broadcast_to(f(ts), ts.shape).astype(float)
    fig = go.Figure(go.Scatter(x=ts, y=Fs, fill="tozeroy", line=dict(color=NAVY, width=3), fillcolor="rgba(46,117,182,0.3)"))
    fig.update_layout(height=300, xaxis_title="t (s)", yaxis_title="F (N)", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    st.latex(rf"\mathrm{{Imp}} = {Imp:.4f}\ \mathrm{{N\,s}};\qquad v_2 = \frac{{m v_1 + \mathrm{{Imp}}}}{{m}} = {(m*v1 + Imp)/m:.4f}\ \mathrm{{m/s}};\qquad F_{{avg}} = {Imp/(t2 - t1) if t2 != t1 else 0:.2f}\ \mathrm N")

elif sec.startswith("2"):
    eq(r"\sum m\mathbf v_1 = \sum m\mathbf v_2\qquad(\text{no external impulse})", "6–4")
    st.markdown('<div class="warn"><b>Momentum is conserved; kinetic energy usually is not.</b> Never use conservation of energy across an impact unless e = 1.</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: pallet dropped onto a moving wagon (Illustrative Problem 6.4)")
    c = st.columns(3); W = c[0].slider("wagon (t)", 1, 40, 6); Pm = c[1].slider("pallet (t)", 0.5, 40.0, 2.0, 0.5); v = c[2].slider("wagon speed (m/s)", 0.2, 4.0, 1.5, 0.1)
    v2 = W*v/(W + Pm); T1 = 0.5*W*1000*v**2; T2 = 0.5*(W + Pm)*1000*v2**2
    fig = go.Figure([go.Bar(name="before", x=["momentum (t·m/s)", "kinetic energy (kJ)"], y=[W*v, T1/1000], marker_color=NAVY),
                     go.Bar(name="after", x=["momentum (t·m/s)", "kinetic energy (kJ)"], y=[(W + Pm)*v2, T2/1000], marker_color=RED)])
    fig.update_layout(barmode="group", height=300, margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    k = st.columns(2); k[0].metric("final speed", f"{v2:.4f} m/s"); k[1].metric("energy lost", f"{(T1 - T2)/1000:.3f} kJ", f"{100*(T1 - T2)/T1:.1f}%", delta_color="off")

elif sec.startswith("3"):
    eq(r"m_Av_A + m_Bv_B = m_Av_A' + m_Bv_B'", "6–5"); eq(r"e = \frac{v_B' - v_A'}{v_A - v_B}", "6–6"); eq(r"e = \sqrt{h_2/h_1}\ \ (\text{drop test})", "6–7")
    st.markdown("#### Try it: head-on impact (Illustrative Problem 6.5)")
    c = st.columns(5); mA = c[0].slider("m_A (kg)", 0.1, 10.0, 2.0, 0.1); vA = c[1].slider("v_A (m/s)", -10.0, 10.0, 6.0, 0.5)
    mB = c[2].slider("m_B (kg)", 0.1, 10.0, 3.0, 0.1); vB = c[3].slider("v_B (m/s)", -10.0, 10.0, -2.0, 0.5); e = c[4].slider("e", 0.0, 1.0, 0.6, 0.05)
    if vA <= vB:
        st.info("A is not approaching B (v_A ≤ v_B), so there is no impact. Make v_A larger than v_B.")
    else:
        r = direct_impact(mA, vA, mB, vB, e); E = np.linspace(0, 1, 101)
        VA = [(direct_impact(mA, vA, mB, vB, q)["vA2"]) for q in E]; VB = [(direct_impact(mA, vA, mB, vB, q)["vB2"]) for q in E]
        fig = go.Figure([go.Scatter(x=E, y=VA, name="v_A'", line=dict(color=BLUE, width=3)), go.Scatter(x=E, y=VB, name="v_B'", line=dict(color="#B8860B", width=3))])
        fig.add_vline(x=e, line=dict(color=RED, dash="dot")); fig.update_layout(height=280, xaxis_title="e", yaxis_title="m/s", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
        k = st.columns(4); k[0].metric("v_A'", f"{r['vA2']:+.3f} m/s"); k[1].metric("v_B'", f"{r['vB2']:+.3f} m/s"); k[2].metric("energy lost", f"{r['T_loss']:.3f} J"); k[3].metric("impulse on B", f"{r['impulse_on_B']:.3f} N·s")

elif sec.startswith("4"):
    eq(r"(v_A')_t = (v_A)_t,\quad (v_B')_t = (v_B)_t;\qquad n:\ \text{momentum and } e", "6–8")
    st.markdown("Smooth bodies exchange impulse only along the **line of impact n**, so tangential components do not change. A bounce off a fixed floor is the limit m_B → ∞.")
    st.markdown("#### Try it: two spheres (Illustrative Problem 6.6)")
    c = st.columns(3); ang = c[0].slider("angle of v_A to n (deg)", 0, 80, 30); e = c[1].slider("e", 0.0, 1.0, 0.8, 0.05); ratio = c[2].slider("m_B / m_A", 0.2, 5.0, 1.0, 0.1)
    r = oblique_impact(0.2, 4.0, ang, 0.2*ratio, 0.0, 0.0, e); a = np.radians(ang); aA2 = np.radians(r["angA2_deg"])
    fig = go.Figure()
    for x0, col in [(0, BLUE), (1, "#B8860B")]:
        th = np.linspace(0, 2*np.pi, 60); fig.add_trace(go.Scatter(x=x0 + 0.5*np.cos(th), y=0.5*np.sin(th), fill="toself", line=dict(color=col), showlegend=False))
    for (x0, y0, dx, dy, col, nm) in [(-2*np.cos(a), -2*np.sin(a), 2*np.cos(a), 2*np.sin(a), RED, "v_A before"), (0, 0, 0.5*r["vA2"]*np.cos(aA2), 0.5*r["vA2"]*np.sin(aA2), "#6C3483", "v_A' after"), (1.5, 0, 0.5*r["vB2"], 0, GREEN, "v_B' after")]:
        fig.add_trace(go.Scatter(x=[x0, x0 + dx], y=[y0, y0 + dy], mode="lines+markers", marker=dict(symbol="arrow", angleref="previous", size=[1, 14]), line=dict(color=col, width=3), name=nm))
    fig.add_hline(y=0, line=dict(color=GREY, dash="dash")); fig.update_layout(height=360, xaxis=dict(range=[-2.6, 3.2]), yaxis=dict(range=[-1.6, 2.2], scaleanchor="x"), margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("v_A'", f"{r['vA2']:.3f} m/s at {r['angA2_deg']:.1f}° to n"); k[1].metric("v_B'", f"{r['vB2']:.3f} m/s along n"); k[2].metric("energy lost", f"{r['T_loss']:.4f} J")

elif sec.startswith("5"):
    st.markdown("Split the problem into stages and use **one principle per stage**: energy where only conservative forces work, **momentum across every impact**, work–energy where friction or resistance acts.")
    st.markdown("#### Try it: pile driver (Illustrative Problem 6.8)")
    c = st.columns(4); h = c[0].slider("drop (m)", 0.2, 5.0, 2.0, 0.1); mH = c[1].slider("hammer (kg)", 100, 3000, 500, 50); mP = c[2].slider("pile (kg)", 20, 2000, 100, 10); R = c[3].slider("resistance (kN)", 20, 1000, 150, 10)
    e = st.slider("e (hammer–pile)", 0.0, 0.5, 0.0, 0.05)
    vH = np.sqrt(2*G*h); r = direct_impact(mH, vH, mP, 0, e)
    st.latex(rf"1.\ v_H = \sqrt{{2gh}} = {vH:.3f}\ \mathrm{{m/s}}\qquad 2.\ v_H' = {r['vA2']:.3f},\ v_P' = {r['vB2']:.3f}\ \mathrm{{m/s}}\ (\text{{lost }} {r['T_loss']/1000:.2f}\ \mathrm{{kJ}})")
    net = R*1000 - mP*G
    if e == 0:
        net = R*1000 - (mH + mP)*G; d = 0.5*(mH + mP)*r["vB2"]**2/net if net > 0 else np.inf
    else:
        d = 0.5*mP*r["vB2"]**2/net if net > 0 else np.inf          # pile alone after a rebounding blow
    st.latex(rf"3.\ \text{{penetration}}\ d = {d*1000:.1f}\ \mathrm{{mm}}" if np.isfinite(d) else r"3.\ \text{the resistance cannot hold the weight: the pile keeps sinking}")
    st.caption("With e > 0 the hammer bounces and the pile moves on its own (a simplification: a second blow is ignored).")

elif sec.startswith("6"):
    st.markdown("""
| Given / asked | Principle | Notes |
|---|---|---|
| force and acceleration at an instant | **ΣF = ma** (Topic 04) | vector |
| speed after a distance | **Work–energy** (Topic 05) | scalar, no time |
| speed after a time, or a time | **Impulse–momentum** (6–2) | vector, components |
| collision, explosion, coupling | **Conservation of momentum** (6–4) + **e** (6–6) | energy lost unless e = 1 |
| several stages | **one principle per stage** | momentum across every impact |
""")
    st.markdown("#### Common mistakes")
    for s in ["Dropping the signs: momentum and impulse are vectors.", "Conserving kinetic energy across an impact.", "Writing e with the velocities in the wrong order.",
              "Applying e to tangential components in an oblique impact.", "Integrating a force over time before the body starts moving."]:
        st.markdown(f"- {s}")

elif sec.startswith("7"):
    ex = st.selectbox("Illustrative Problem", ["6.1 Tug stopping a ship", "6.2 Crate pushed by P = 25t", "6.3 Average force in a collision", "M6.1 Sailor jumping from a boat", "6.4 Pallet on a wagon",
                                  "6.5 Head-on impact", "6.6 Two equal spheres", "6.7 Ball off a smooth deck", "6.8 Pile driver"])
    lat = {"6.1": r"4\times10^7(2) - 4\times10^5 t = 0 \Rightarrow t = 200\ \mathrm s;\quad d = 200\ \mathrm m",
           "6.2": r"t_1 = 3.14\ \mathrm s;\quad \int_{3.14}^{6}(25t - 58.86)\,dt = 20v \Rightarrow v = 7.92\ \mathrm{m/s}",
           "6.3": r"F_{avg} = \frac{1500(13.89 + 1.389)}{0.12} = 191\ \mathrm{kN}",
           "M6.1": r"0 = 60(3) + 200v_B \Rightarrow v_B = -0.90\ \mathrm{m/s}",
           "6.4": r"v = \frac{6(1.5)}{8} = 1.125\ \mathrm{m/s};\quad 1.69\ \mathrm{kJ}\ \text{lost}",
           "6.5": r"v_A' = -1.68,\ v_B' = 3.12\ \mathrm{m/s};\ 24.6\ \mathrm J\ \text{lost};\quad e_{drop} = 0.775",
           "6.6": r"v_A' = 2.03\ \mathrm{m/s}\ \text{at } 80.2^\circ;\quad v_B' = 3.12\ \mathrm{m/s}\ \text{along } n",
           "6.7": r"v' = 8.58\ \mathrm{m/s}\ \text{at } 26.7^\circ\ \text{to the deck}",
           "6.8": r"v_H = 6.26 \to v = 5.22\ \mathrm{m/s} \to d = 56.7\ \mathrm{mm}"}
    st.latex(lat[ex.split()[0]])

else:
    st.markdown("One problem from each topic of Chapters 11–13 (notes, Section 7: R1–R5 and Your Turn 6.5). Work them on paper; reveal the answers to check.")
    probs = [("R1 · T02", "A boat switches off its engine at 8 m/s and slows with a = −0.02v². How far and how long until 2 m/s?", "x = 69.3 m; t = 18.8 s"),
             ("R2 · T03", "A ball is thrown horizontally at 25 m/s from a 20 m cliff. Where does it land, and with what speed and angle?", "50.5 m; 31.9 m/s at 38.4° below the horizontal"),
             ("R3 · T03", "Radar: r = 500 m, ṙ = 20 m/s, r̈ = 1 m/s², θ̇ = 0.04 rad/s, θ̈ = 0.002 rad/s². Speed and acceleration?", "v = 28.3 m/s; a = 2.61 m/s²"),
             ("R4 · T04", "80 kg crate, 400 N pull at 20° above horizontal, μk = 0.25. N and a?", "N = 648 N; a = 2.67 m/s²"),
             ("R5 · T05", "0.5 kg block, spring k = 500 N/m compressed 0.2 m, μk = 0.30. Speed leaving the spring; total slide?", "6.23 m/s; 6.80 m"),
             ("R6 · T06", "3 kg ball at 5 m/s hits a 2 kg ball at rest, e = 0.5. Velocities after; energy lost?", "2.00 and 4.50 m/s; 11.3 J")]
    for tag, q, a in probs:
        with st.expander(f"{tag} — {q}"):
            st.success(a)
