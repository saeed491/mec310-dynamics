import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import rotation_point, rel_velocity, rel_acceleration, slider_crank

setup()
st.title("T08 · Kinematics of Rigid Bodies — Learn")
st.caption("Beer, Johnston & Cornwell §15.1–15.4 · Session 9, Mon 1 Feb 2027 · A5 issued today · Quiz 2 next session")
st.info("Sign convention: **k** out of the screen, anticlockwise ω and α positive; k × (x i + y j) = −y i + x j.")

sec = st.radio("Section", ["1 Kinds of motion", "2 Fixed-axis rotation", "3 Relative velocity", "4 Instantaneous centre", "5 Relative acceleration", "6 Rolling and gears", "7 Choosing a method", "8 Worked examples"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    st.markdown("""
- **Translation** — every line keeps its direction; all points share one velocity and one acceleration.
- **Rotation about a fixed axis** — points move on circles about the axis (drums, pulleys, propellers, gears).
- **General plane motion** — anything else: a **translation plus a rotation** (connecting rods, rolling wheels, ladders, linkages).

ω and α belong to the **whole body**: every line drawn on it turns at the same rate.""")

elif sec.startswith("2"):
    eq(r"\mathbf v = \omega\,\mathbf k\times\mathbf r,\qquad v = r\omega", "8–1"); eq(r"\mathbf a = \alpha\,\mathbf k\times\mathbf r - \omega^2\mathbf r,\qquad a_t = r\alpha,\ a_n = r\omega^2", "8–2")
    eq(r"\omega = \omega_0 + \alpha t,\quad \theta = \omega_0 t + \tfrac12\alpha t^2,\quad \omega^2 = \omega_0^2 + 2\alpha\Delta\theta", "8–4")
    c = st.columns(4); x = c[0].number_input("x (m)", value=20.0); y = c[1].number_input("y (m)", value=15.0)
    w = c[2].number_input("ω (rad/s)", value=0.2); a = c[3].number_input("α (rad/s²)", value=0.05)
    R = rotation_point((x, y), w, a)
    fig = go.Figure([go.Scatter(x=[0, x], y=[0, y], mode="lines+markers", line=dict(color=NAVY, width=3), marker=dict(size=8)),
                     go.Scatter(x=[x, x + R["v"][0]*2], y=[y, y + R["v"][1]*2], mode="lines", line=dict(color=RED, width=3), name="v (×2)"),
                     go.Scatter(x=[x, x + R["a"][0]*4], y=[y, y + R["a"][1]*4], mode="lines", line=dict(color=GREEN, width=3), name="a (×4)")])
    fig.update_layout(height=320, yaxis_scaleanchor="x", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    st.latex(rf"\mathbf v = ({R['v'][0]:.3f},\ {R['v'][1]:.3f});\quad \mathbf a = ({R['a'][0]:.3f},\ {R['a'][1]:.3f});\quad a_t = {R['a_t']:.3f},\ a_n = {R['a_n']:.3f}")
    st.caption("Ropes, belts and racks that don't slip move with the rim's tangential motion: v = rω, a = rα (never rω²). Always convert rpm → rad/s.")

elif sec.startswith("3"):
    eq(r"\mathbf v_B = \mathbf v_A + \omega\,\mathbf k\times\mathbf r_{B/A}", "8–5")
    st.markdown("Relative to A, B moves on a circle (AB has fixed length). Write what you **know** about v_B (usually its direction), then take i and j components: two equations, two unknowns.")
    c = st.columns(4); r = c[0].number_input("crank r (mm)", value=75.0, min_value=1.0); l = c[1].number_input("rod l (mm)", value=250.0, min_value=1.0)
    n = c[2].number_input("speed (rpm)", value=1500.0); th = c[3].slider("θ (deg)", 0, 360, 60)
    try:
        S = slider_crank(r/1000, l/1000, th, n*2*np.pi/60)
        st.latex(rf"\varphi = {S['phi_deg']:.2f}^\circ;\quad \omega_{{AB}} = {S['omega_AB']:.3f}\ \mathrm{{rad/s}};\quad v_B = {S['v_B']:.3f}\ \mathrm{{m/s}}")
    except ValueError as e:
        st.error(str(e))

elif sec.startswith("4"):
    eq(r"v_P = \omega\,r_{P/I},\qquad \mathbf v_P\perp\mathbf r_{P/I}", "8–7")
    st.markdown("I lies where the **perpendiculars** to two known velocity directions meet. Parallel perpendiculars → I at infinity → ω = 0 (instantaneous translation). "
                "A wheel rolling without slipping has I at the contact point.")
    c = st.columns(2); L = c[0].number_input("ramp length (m)", value=5.0, min_value=0.1); vA = c[1].number_input("v_A, foot pulled out (m/s)", value=0.8)
    th = st.slider("angle with the floor (deg)", 5, 85, 30); t = np.radians(th)
    A = np.array([L*np.cos(t), 0]); B = np.array([0, L*np.sin(t)]); I = np.array([A[0], B[1]]); w = vA/(L*np.sin(t))
    fig = go.Figure([go.Scatter(x=[A[0], B[0]], y=[A[1], B[1]], mode="lines+markers+text", text=["A", "B"], textposition="bottom right", line=dict(color=BLUE, width=6)),
                     go.Scatter(x=[A[0], I[0], B[0]], y=[A[1], I[1], B[1]], mode="lines", line=dict(color="#B8860B", dash="dot")),
                     go.Scatter(x=[I[0]], y=[I[1]], mode="markers+text", text=["I"], textposition="top right", marker=dict(size=14, color="#B8860B"))])
    fig.update_layout(height=320, showlegend=False, yaxis_scaleanchor="x", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    st.latex(rf"\omega = \frac{{v_A}}{{IA}} = \frac{{{vA:g}}}{{{L*np.sin(t):.3f}}} = {w:.4f}\ \mathrm{{rad/s}};\quad v_B = \omega\,IB = {w*L*np.cos(t):.4f}\ \mathrm{{m/s}}\ \downarrow")

elif sec.startswith("5"):
    eq(r"\mathbf a_B = \mathbf a_A + \alpha\,\mathbf k\times\mathbf r_{B/A} - \omega^2\mathbf r_{B/A}", "8–6")
    st.markdown("Solve the **velocities first** (you need every ω for the −ω²r terms). The instantaneous centre is **never** used for accelerations.")
    c = st.columns(4); r = c[0].number_input("crank r (mm) ", value=75.0, min_value=1.0); l = c[1].number_input("rod l (mm) ", value=250.0, min_value=1.0)
    n = c[2].number_input("speed (rpm) ", value=1500.0); th = c[3].slider("θ (deg) ", 0, 360, 60)
    try:
        ths = np.arange(0, 361, 2); w = n*2*np.pi/60; aB = [slider_crank(r/1000, l/1000, t_, w)["a_B"] for t_ in ths]
        fig = go.Figure(go.Scatter(x=ths, y=aB, line=dict(color=RED, width=3))); fig.add_vline(x=th, line_dash="dot")
        fig.update_layout(height=260, xaxis_title="θ (deg)", yaxis_title="a_B (m/s²)", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
        S = slider_crank(r/1000, l/1000, th, w)
        st.latex(rf"\alpha_{{AB}} = {S['alpha_AB']:.1f}\ \mathrm{{rad/s^2}};\quad a_B = {S['a_B']:.2f}\ \mathrm{{m/s^2}}\ ({abs(S['a_B'])/9.81:.1f}\,g)")
    except ValueError as e:
        st.error(str(e))

elif sec.startswith("6"):
    eq(r"v_G = r\omega,\qquad a_G = r\alpha", "8–8")
    st.markdown("The contact point of a rolling wheel has **zero velocity** but acceleration **rω² towards the centre**. A planet gear on a fixed sun gear behaves the same way.")
    c = st.columns(3); R = c[0].number_input("wheel radius (m)", value=0.6, min_value=0.01); vG = c[1].number_input("v_G (m/s)", value=1.2); aG = c[2].number_input("a_G (m/s²)", value=0.5)
    w, al = -vG/R, -aG/R
    rows = {"top": (0, R), "front": (R, 0), "contact": (0, -R), "back": (-R, 0)}
    for k_, rr in rows.items():
        v = rel_velocity((vG, 0), w, rr); a = rel_acceleration((aG, 0), w, al, rr)
        st.latex(rf"\text{{{k_}}}:\ \mathbf v = ({v[0]:.3f},\ {v[1]:.3f});\quad \mathbf a = ({a[0]:.3f},\ {a[1]:.3f})")

elif sec.startswith("7"):
    st.markdown("""
| The question asks for… | Use |
|---|---|
| speeds, accelerations of a drum, pulley, gear | v = rω, a_t = rα, a_n = rω² (8–1, 8–2); constant α (8–4) |
| ω of a link, velocity of a slider | relative velocity (8–5) or the IC (8–7) |
| quick velocities of several points | instantaneous centre |
| α of a link, acceleration of a slider | relative acceleration (8–6), after the velocities |
| rolling wheels, gears, reels | v_G = rω, a_G = rα (8–8) |
""")
    for s in ["Degrees or rpm in the formulas.", "Guessing the sense of ω instead of letting the sign decide.", "Using the IC for accelerations.",
              "Cross products in the wrong order: k × (x, y) = (−y, x).", "Treating a collar sliding on a turning rod as a point of the rod (needs the Coriolis term)."]:
        st.markdown(f"- {s}")

else:
    ex = st.selectbox("Illustrative Problem", ["8.1 Winch drum starting up", "8.2 Slewing crane hook", "8.3 Compressor slider-crank: velocity", "8.4 Gantry crane wheel",
                                               "8.5 Four-bar linkage of a hatch cover", "8.6 Compressor slider-crank: acceleration", "8.7 Gantry crane wheel accelerating", "8.8 Planetary gear in a winch gearbox"])
    lat = {"8.1": r"\alpha = 2.094\ \mathrm{rad/s^2};\ 1.50\ \mathrm{rev};\ v = 2.513\ \mathrm{m/s};\ a_{rim} = 15.81\ \mathrm{m/s^2}",
           "8.2": r"\mathbf v = (-3.0,\ 4.0)\ \mathrm{m/s};\ \mathbf a = (-1.55,\ 0.40)\ \mathrm{m/s^2},\ 1.601\ \mathrm{m/s^2}",
           "8.3": r"\varphi = 15.06^\circ;\ \omega_{AB} = -24.40\ \mathrm{rad/s};\ v_B = -11.79\ \mathrm{m/s}",
           "8.4": r"\omega = 2.0\ \mathrm{rad/s}\ \circlearrowright;\ v_D = 2.4;\ v_B = 1.697\ \searrow;\ v_E = 0.6\ \mathrm{m/s}",
           "8.5": r"I = (314.4,\ 544.6)\ \mathrm{mm};\ \omega_{BC} = 0.756\ \circlearrowright;\ \omega_{CD} = 1.318\ \mathrm{rad/s}\ \circlearrowleft",
           "8.6": r"\alpha_{AB} = 6478\ \mathrm{rad/s^2};\ a_B = -648.2\ \mathrm{m/s^2}",
           "8.7": r"\alpha = 0.833\ \mathrm{rad/s^2};\ \mathbf a_C = (0,\ 2.40);\ \mathbf a_D = (1.00,\ -2.40)\ \mathrm{m/s^2}",
           "8.8": r"\omega_p = 40\ \mathrm{rad/s};\ v_{far} = 8.0\ \mathrm{m/s};\ a_P = 120\ \mathrm{m/s^2}\ \text{towards A}"}
    st.latex(lat[ex.split()[0]])
