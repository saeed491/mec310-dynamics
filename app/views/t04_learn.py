import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import incline_block, banked_curve, simulate_force

setup()
st.title("T04 · Kinetics of Particles: Newton's Second Law — Learn")
st.caption("Beer, Johnston & Cornwell §12.1–12.2 · Session 4, Wed 13 Jan 2027 · Quiz 1 in the first 30 minutes")
G = 9.81

sec = st.radio("Section", ["1 Newton's law & FBDs", "2 Connected bodies", "3 Drag", "4 Tangential–normal", "5 Radial–transverse & angular momentum",
                           "6 Choosing components", "7 Worked examples"], horizontal=True, label_visibility="collapsed")


def bars(names, vals, colors, title):
    fig = go.Figure(go.Bar(x=vals, y=names, orientation="h", marker_color=colors, text=[f"{v:.1f}" for v in vals], textposition="auto"))
    fig.add_vline(x=0, line=dict(color="black", width=1))
    fig.update_layout(height=260, title=title, margin=dict(l=10, r=10, t=40, b=10), xaxis_title="N")
    return fig


if sec.startswith("1"):
    st.markdown("The resultant force on a particle equals its mass times its acceleration. In momentum form, it equals the rate of change of momentum:")
    eq(r"\sum\mathbf F = m\mathbf a", "4–1"); eq(r"\mathbf L = m\mathbf v,\qquad \sum\mathbf F = \frac{d\mathbf L}{dt}", "4–2")
    st.markdown("Always draw two pictures: the **free-body diagram** (every external force) and the **kinetic diagram** (ma). Then write")
    eq(r"\sum F_x = m a_x,\qquad \sum F_y = m a_y", "4–3")
    eq(r"F \le \mu_s N\ (\text{no slip}),\qquad F = \mu_k N\ (\text{sliding})", "4–4")
    st.markdown('<div class="warn"><b>Check for sliding first.</b> Static friction is only as large as needed. Find the friction that would hold the body and compare it with μ<sub>s</sub>N.</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: crate on a stern ramp (Illustrative Problem 4.1)")
    c = st.columns(5); m = c[0].slider("m (kg)", 10, 500, 120, 10); th = c[1].slider("θ (deg)", 0, 60, 20); mus = c[2].slider("μs", 0.0, 1.0, 0.30, 0.01)
    muk = c[3].slider("μk", 0.0, 1.0, 0.25, 0.01); P = c[4].slider("P up the ramp (N)", 0, 2000, 0, 10)
    r = incline_block(m, th, mus, min(muk, mus), P=P)
    st.plotly_chart(bars(["mg sin θ", "P", "friction", "μs N (limit)"], [-m*G*np.sin(np.radians(th)), P, r["friction"], mus*r["N"]], [NAVY, BLUE, RED, "#BBBBBB"],
                         "forces along the ramp (+ up)"), width="stretch")
    k = st.columns(3); k[0].metric("N", f"{r['N']:.1f} N"); k[1].metric("state", ("slides " + ("up" if r["a"] > 0 else "down")) if r["slides"] else "holds")
    k[2].metric("a (+ up the ramp)", f"{r['a']:+.3f} m/s²")
    if muk > mus:
        st.caption("μk was capped at μs (kinetic friction is never larger than static).")

elif sec.startswith("2"):
    st.markdown("Write **one equation per body**, then add the **cable constraint** from Topic 02. With a movable pulley the free end moves twice as far as the pulley.")
    eq(r"(x_P - x_A) + 2y_B = \text{const} \;\Rightarrow\; a_A = 2a_B")
    st.markdown("#### Try it: deck block pulled by a hanging load (Illustrative Problem 4.2)")
    c = st.columns(3); mA = c[0].slider("m_A (kg)", 5, 200, 50, 5); mB = c[1].slider("m_B (kg)", 5, 200, 40, 5); mu = c[2].slider("μ (A on deck)", 0.0, 0.8, 0.20, 0.01)
    if mB*G/2 <= mu*mA*G:
        st.info(f"No motion: at rest the cable pulls A with m_B g/2 = {mB*G/2:.1f} N, which friction (up to {mu*mA*G:.1f} N) can hold.")
    else:
        aB = (mB*G - 2*mu*mA*G)/(mB + 4*mA); aA = 2*aB; T = mu*mA*G + mA*aA
        st.latex(rf"A:\ T - {mu:g}({mA})(9.81) = {mA}a_A\qquad B:\ {mB}(9.81) - 2T = {mB}a_B\qquad a_A = 2a_B")
        k = st.columns(3); k[0].metric("a_A", f"{aA:.3f} m/s²"); k[1].metric("a_B", f"{aB:.3f} m/s²"); k[2].metric("T", f"{T:.1f} N", f"{T/(mB*G/2)*100 - 100:+.0f}% vs m_B g/2", delta_color="off")

elif sec.startswith("3"):
    st.markdown("Drag opposes the velocity and grows with speed, so a = F(v)/m: the **a = f(v)** case of Topic 02. The **terminal velocity** is where ΣF = 0.")
    eq(r"m\frac{dv}{dt} = W_{net} - c v^2,\qquad v_t = \sqrt{W_{net}/c},\qquad v = v_t\tanh\!\left(\frac{\sqrt{W_{net}c}}{m}t\right)")
    st.markdown("#### Try it: ROV descending (Illustrative Problem 4.4)")
    c = st.columns(3); m = c[0].slider("m (kg)", 20, 1000, 200, 10); W = c[1].slider("W − buoyancy (N)", 50, 3000, 500, 50); cc = c[2].slider("c (N·s²/m²)", 1, 100, 20)
    vt = np.sqrt(W/cc); kk = np.sqrt(W*cc)/m; tend = 4/kk
    t, x, v = simulate_force(m, lambda tt, xx, vv: W - cc*vv*abs(vv), t_end=tend, n=200)
    fig = go.Figure([go.Scatter(x=t, y=v, name="simulate_force", line=dict(color=BLUE, width=4)), go.Scatter(x=t, y=vt*np.tanh(kk*t), name="exact", line=dict(color=RED, dash="dash"))])
    fig.add_hline(y=vt, line=dict(color=GREY, dash="dot")); fig.update_layout(height=320, xaxis_title="t (s)", yaxis_title="v (m/s)", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("terminal velocity", f"{vt:.3f} m/s"); k[1].metric("95% reached at", f"{np.arctanh(0.95)/kk:.2f} s"); k[2].metric("depth then", f"{m/cc*np.log(np.cosh(np.arctanh(0.95))):.2f} m")

elif sec.startswith("4"):
    eq(r"\sum F_t = m\frac{dv}{dt},\qquad \sum F_n = m\frac{v^2}{\rho}", "4–5")
    st.markdown('<div class="warn"><b>No "centrifugal force" on the FBD.</b> mv²/ρ goes on the kinetic diagram, pointing to the centre.</div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Swinging crane load (Ex. 3.1)", "Banked curve (Ex. 3.2)"])
    with tab1:
        c = st.columns(3); L = c[0].slider("cable L (m)", 3.0, 40.0, 12.0, 1.0); th = c[1].slider("angle θ (deg)", 0, 60, 20); v = c[2].slider("speed (m/s)", 0.0, 6.0, 1.2, 0.05)
        m = 20000; T = m*(G*np.cos(np.radians(th)) + v**2/L)
        st.latex(rf"T = m\left(g\cos\theta + \frac{{v^2}}{{L}}\right) = 20\,000\left(9.81\cos{th}^\circ + \frac{{{v:g}^2}}{{{L:g}}}\right) = {T/1000:.1f}\ \mathrm{{kN}}")
        k = st.columns(3); k[0].metric("T", f"{T/1000:.1f} kN"); k[1].metric("T / weight", f"{T/(m*G):.3f}"); k[2].metric("a_t = −g sin θ", f"{-G*np.sin(np.radians(th)):.3f} m/s²")
    with tab2:
        c = st.columns(3); R = c[0].slider("R (m)", 20, 400, 80, 10); b = c[1].slider("bank (deg)", 0, 40, 15); mu = c[2].slider("μs", 0.0, 0.9, 0.25, 0.01)
        r = banked_curve(R, b, mu)
        eq(r"v_{max}^2 = gR\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta},\qquad v_{min}^2 = gR\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}")
        k = st.columns(3); k[0].metric("v_min", f"{r['v_min']*3.6:.1f} km/h"); k[1].metric("design (no friction)", f"{r['v_design']*3.6:.1f} km/h")
        k[2].metric("v_max", "no limit" if np.isinf(r["v_max"]) else f"{r['v_max']*3.6:.1f} km/h")

elif sec.startswith("5"):
    eq(r"\sum F_r = m(\ddot r - r\dot\theta^2),\qquad \sum F_\theta = m(r\ddot\theta + 2\dot r\dot\theta)", "4–6")
    eq(r"H_O = m r v_\theta = m r^2\dot\theta,\qquad \sum M_O = \dot H_O", "4–7, 4–8")
    eq(r"\text{central force}: \quad r^2\dot\theta = \text{const},\qquad r_1 v_1 = r_2 v_2", "4–9")
    eq(r"F = \frac{GMm}{r^2},\qquad GM = gR^2", "4–10")
    st.markdown("#### Try it: puck on a string pulled through a hole (Illustrative Problem 4.8)")
    c = st.columns(4); m = c[0].slider("m (kg)", 0.1, 2.0, 0.3, 0.1); r1 = c[1].slider("r₁ (m)", 0.2, 2.0, 0.8, 0.1); v1 = c[2].slider("v₁ (m/s)", 0.5, 5.0, 2.0, 0.1)
    r2 = c[3].slider("r₂ (m)", 0.05, 2.0, 0.4, 0.05)
    v2 = r1*v1/r2; rr = np.linspace(min(r1, r2), max(r1, r2), 100)
    fig = go.Figure([go.Scatter(x=rr, y=m*(r1*v1/rr)**2/rr, name="T (N)", line=dict(color=RED, width=3)), go.Scatter(x=rr, y=r1*v1/rr, name="v (m/s)", line=dict(color=BLUE, width=3), yaxis="y2")])
    fig.update_layout(height=300, xaxis=dict(title="r (m)", autorange="reversed"), yaxis=dict(title="T (N)"), yaxis2=dict(title="v (m/s)", overlaying="y", side="right"), margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("v₂", f"{v2:.3f} m/s"); k[1].metric("T₁", f"{m*v1**2/r1:.2f} N"); k[2].metric("T₂", f"{m*v2**2/r2:.2f} N", f"× {(r1/r2)**3:.2f}", delta_color="off")

elif sec.startswith("6"):
    st.markdown("""
| The problem involves… | Use | Equations |
|---|---|---|
| straight-line motion, inclines, blocks and cables | **Rectangular**, one axis along a | (4–3), (4–4) |
| a curved path with a known radius: pendulums, crane loads, curves | **Tangential–normal** | (4–5) |
| rotating arms, rods, strings through a hole | **Radial–transverse** | (4–6) |
| all forces through one point: strings through a hole, orbits | **Conservation of angular momentum** | (4–9), (4–10) |
| force depends on v, x or t (drag, springs) | integrate a = F/m or **simulate** | (4–1) |
""")
    st.markdown("#### Common mistakes")
    for s in ["Using F = μsN automatically instead of checking for sliding.", "Taking N = mg on an incline or when a force pulls at an angle.",
              "Putting ma or a 'centrifugal force' on the FBD.", "Forgetting the cable constraint between connected bodies.",
              "Using mass (kg) where a force (N) is needed: weight is mg.", "Conserving angular momentum about a point the force does not pass through."]:
        st.markdown(f"- {s}")

else:
    ex = st.selectbox("Illustrative Problem", ["4.1 Crate on a stern ramp", "4.2 Deck block and movable pulley", "4.4 ROV with drag", "4.5 Swinging crane load", "4.6 Banked port road",
                                  "4.7 Collar on a rotating rod", "4.8 Angular momentum: puck and satellite"])
    if ex.startswith("4.1"):
        st.latex(r"N = 1106\ \mathrm N;\ \ mg\sin20^\circ = 402.6 > \mu_sN = 331.9 \Rightarrow \text{slides};\ \ a = 1.05\ \mathrm{m/s^2}\ \text{down}")
        st.latex(r"\text{up at } 0.5\ \mathrm{m/s^2}: P = 739\ \mathrm N;\qquad \text{hold}: P_{min} = 70.8\ \mathrm N")
    elif ex.startswith("4.2"):
        st.latex(r"a_A = 2a_B;\ \ T - 98.1 = 50a_A;\ \ 392.4 - 2T = 40a_B \Rightarrow a_B = 0.818,\ a_A = 1.64\ \mathrm{m/s^2},\ T = 180\ \mathrm N")
    elif ex.startswith("4.4"):
        st.latex(r"200\dot v = 500 - 20v^2:\ v_t = 5.00\ \mathrm{m/s},\ v = 5\tanh(0.5t),\ 95\%\ \text{at}\ 3.66\ \mathrm s,\ x = 11.6\ \mathrm m")
    elif ex.startswith("4.5"):
        st.latex(r"T = m\left(g\cos\theta + \frac{v^2}{L}\right) = 187\ \mathrm{kN}\ (20^\circ,\ 1.2\ \mathrm{m/s});\ \ a_t = -3.36\ \mathrm{m/s^2};\ \ T_{bottom} = 222\ \mathrm{kN} = 1.13\,mg")
    elif ex.startswith("4.6"):
        r = banked_curve(80, 15, 0.25)
        st.latex(rf"v_{{design}} = {r['v_design']:.1f},\quad v_{{max}} = {r['v_max']:.1f},\quad v_{{min}} = {r['v_min']:.2f}\ \mathrm{{m/s}}")
    elif ex.startswith("4.7"):
        st.latex(r"\ddot r = 16r;\ \ \dot r = 4\sqrt{r^2 - 0.04} = 2.26\ \mathrm{m/s};\ \ F_\theta = 2m\dot r\dot\theta = 9.05\ \mathrm N;\ \ t = 0.441\ \mathrm s")
    else:
        st.latex(r"v_2 = \frac{0.8(2)}{0.4} = 4.00\ \mathrm{m/s},\ T: 1.50 \to 12.0\ \mathrm N;\qquad v_A = \frac{6970(8.00)}{8855} = 6.30\ \mathrm{km/s}")
