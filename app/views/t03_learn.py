import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import projectile, nt_components, polar_components

setup()
st.title("T03 · Curvilinear Motion of Particles — Learn")
st.caption("Beer, Johnston & Cornwell §11.4–11.5 · Session 3, Mon 11 Jan 2027")
G = 9.81

sec = st.radio("Section", ["1 Vectors & rectangular", "2 Projectiles", "3 Relative motion", "4 Tangential–normal", "5 Radial–transverse", "6 Choosing coordinates", "7 Worked examples"],
               horizontal=True, label_visibility="collapsed")


def arrow(fig, x0, y0, dx, dy, color, name, row=None, col=None):
    kw = dict(row=row, col=col) if row else {}
    fig.add_annotation(x=x0 + dx, y=y0 + dy, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", showarrow=True,
                       arrowhead=3, arrowsize=1.2, arrowwidth=2.5, arrowcolor=color, text="", **kw)
    fig.add_annotation(x=x0 + dx, y=y0 + dy, text=f"<b>{name}</b>", showarrow=False, font=dict(color=color), xshift=12, yshift=10, **kw)


if sec.startswith("1"):
    st.markdown("The position vector **r** runs from a fixed origin to the particle. Its derivatives give velocity and acceleration:")
    eq(r"\mathbf v = \frac{d\mathbf r}{dt}", "3–1"); eq(r"\mathbf a = \frac{d\mathbf v}{dt}", "3–2")
    st.markdown("**v is always tangent to the path.** **a is generally not** — it points towards the inside of the curve.")
    st.markdown("In rectangular components each direction is a separate **rectilinear** problem (Topic 02):")
    eq(r"v_x = \dot x,\quad v_y = \dot y,\quad v_z = \dot z", "3–3"); eq(r"a_x = \ddot x,\quad a_y = \ddot y,\quad a_z = \ddot z", "3–4")
    st.markdown("#### Try it: the drone of Illustrative Problem 3.1  (x = 4t, y = 0.5t² − 2t + 10)")
    tt = st.slider("t (s)", 0.0, 6.0, 3.0, 0.1)
    T = np.linspace(0, 6, 300); x, y = 4*T, 0.5*T**2 - 2*T + 10
    x0, y0, vx, vy, ax_, ay = 4*tt, 0.5*tt**2 - 2*tt + 10, 4.0, tt - 2, 0.0, 1.0
    v = np.hypot(vx, vy); at = (ax_*vx + ay*vy)/v; an = np.sqrt(max(1 - at**2, 0))
    fig = go.Figure(go.Scatter(x=x, y=y, line=dict(color=GREY, width=3), showlegend=False))
    fig.add_trace(go.Scatter(x=[x0], y=[y0], mode="markers", marker=dict(size=12, color=NAVY), showlegend=False))
    arrow(fig, x0, y0, vx, vy, BLUE, "v"); arrow(fig, x0, y0, 4*ax_, 4*ay, RED, "a (×4)")
    fig.update_layout(height=360, xaxis_title="x (m)", yaxis_title="y (m)", yaxis_scaleanchor="x", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(4); k[0].metric("speed v", f"{v:.3f} m/s"); k[1].metric("a_t (along path)", f"{at:.3f} m/s²"); k[2].metric("a_n (across path)", f"{an:.3f} m/s²")
    k[3].metric("radius of curvature ρ = v²/a_n", f"{v**2/an:.2f} m" if an > 1e-9 else "∞")
    st.caption("At t = 2 s the drone flies level, so all of a is normal: ρ is smallest there.")

elif sec.startswith("2"):
    st.markdown("With air resistance neglected, **a_x = 0** and **a_y = −g**: two independent motions sharing one clock.")
    eq(r"a_x = 0,\qquad a_y = -g", "3–5")
    eq(r"x = x_0 + (v_0\cos\theta)\,t", "3–6")
    eq(r"y = y_0 + (v_0\sin\theta)\,t - \tfrac12 g t^2", "3–7")
    eq(r"v_y = v_0\sin\theta - g t", "3–8")
    eq(r"y = x\tan\theta - \frac{g x^2}{2v_0^2\cos^2\theta}\quad(\text{launch at the origin})", "3–9")
    st.markdown('<div class="warn"><b>R = v₀² sin 2θ / g only when launch and landing are at the same height.</b> From a deck, wall or nozzle above the ground, solve Eq. (3–7) for t.</div>', unsafe_allow_html=True)
    st.markdown("#### Try it: water monitor (Illustrative Problem 3.2)")
    c = st.columns(3); v0 = c[0].slider("v₀ (m/s)", 5.0, 60.0, 30.0, 1.0); th = c[1].slider("θ (deg)", 0.0, 89.0, 40.0, 1.0); h0 = c[2].slider("h₀ (m)", 0.0, 50.0, 4.0, 0.5)
    r = projectile(v0, th, h0=h0); t = np.linspace(0, r["t_flight"], 200); vx, vy = v0*np.cos(np.radians(th)), v0*np.sin(np.radians(th))
    fig = go.Figure([go.Scatter(x=vx*t, y=h0 + vy*t - 0.5*G*t**2, line=dict(color=BLUE, width=3), name=f"h₀ = {h0:g} m")])
    if h0 > 0:
        tl = 2*vy/G; t2 = np.linspace(0, tl, 150); fig.add_trace(go.Scatter(x=vx*t2, y=vy*t2 - 0.5*G*t2**2, line=dict(color=GREY, dash="dash"), name="level-ground formula"))
    fig.update_layout(height=340, xaxis_title="x (m)", yaxis_title="y (m)", margin=dict(l=10, r=10, t=10, b=10), legend=dict(x=0.7, y=1))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(4); k[0].metric("h_max", f"{r['h_max']:.2f} m"); k[1].metric("time of flight", f"{r['t_flight']:.3f} s"); k[2].metric("range", f"{r['range']:.2f} m")
    k[3].metric("impact", f"{r['v_impact']:.2f} m/s", f"{abs(r['angle_impact_deg']):.1f}° below horizontal", delta_color="off")

elif sec.startswith("3"):
    st.markdown("For two particles A and B measured from the same fixed origin:")
    eq(r"\mathbf r_B = \mathbf r_A + \mathbf r_{B/A}", "3–10"); eq(r"\mathbf v_B = \mathbf v_A + \mathbf v_{B/A},\qquad \mathbf a_B = \mathbf a_A + \mathbf a_{B/A}", "3–11")
    st.markdown("v_B/A is what an observer on A (a **translating** frame) sees. Solve with a vector triangle or with components.")
    st.markdown("#### Try it: a pilot boat crossing a current")
    c = st.columns(3); vw = c[0].slider("current (m/s, east)", 0.0, 3.0, 1.5, 0.1); vb = c[1].slider("boat speed in water (m/s)", 1.0, 10.0, 6.0, 0.5)
    hd = c[2].slider("heading (deg west of north)", -45.0, 45.0, 14.5, 0.5)
    vbw = vb*np.array([-np.sin(np.radians(hd)), np.cos(np.radians(hd))]); vg = vbw + np.array([vw, 0])
    fig = go.Figure(); fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=1), showlegend=False))
    arrow(fig, 0, 0, vbw[0], vbw[1], BLUE, "v_boat/water"); arrow(fig, vbw[0], vbw[1], vw, 0, GREEN, "v_water"); arrow(fig, 0, 0, vg[0], vg[1], RED, "v_boat")
    L = vb + vw; fig.update_layout(height=360, xaxis=dict(range=[-L, L], title="east (m/s)"), yaxis=dict(range=[-0.5, L], title="north (m/s)", scaleanchor="x"), margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("ground speed", f"{np.linalg.norm(vg):.2f} m/s"); k[1].metric("track", f"{np.degrees(np.arctan2(vg[0], vg[1])):+.1f}° from north (+ = east)")
    k[2].metric("heading for due north", f"{np.degrees(np.arcsin(min(vw/vb, 1))):.1f}° W of N" if vw <= vb else "impossible")

elif sec.startswith("4"):
    st.markdown("Unit vectors **e_t** (along the path, direction of motion) and **e_n** (towards the centre of curvature):")
    eq(r"\mathbf v = v\,\mathbf e_t,\qquad \mathbf a = \frac{dv}{dt}\mathbf e_t + \frac{v^2}{\rho}\mathbf e_n", "3–12")
    eq(r"\rho = \frac{\left[1 + (dy/dx)^2\right]^{3/2}}{\left|d^2y/dx^2\right|}", "3–13")
    st.markdown("**a_t** changes the **speed**; **a_n** changes the **direction**. On a curve a_n ≠ 0 even at constant speed.")
    st.markdown("#### Try it: truck on a bend (Illustrative Problem 3.6)")
    c = st.columns(3); vk = c[0].slider("speed (km/h)", 10, 140, 54, 2); at = c[1].slider("dv/dt (m/s²)", -6.0, 4.0, -2.0, 0.1); rho = c[2].slider("ρ (m)", 10, 500, 50, 5)
    r = nt_components(vk/3.6, at, rho)
    fig = go.Figure(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=10, color=NAVY), showlegend=False))
    arrow(fig, 0, 0, at, 0, GREEN, "a_t"); arrow(fig, 0, 0, 0, r["a_n"], RED, "a_n"); arrow(fig, 0, 0, at, r["a_n"], NAVY, "a")
    L = max(abs(at), r["a_n"], 1)*1.3
    fig.update_layout(height=320, xaxis=dict(range=[-L, L], title="e_t direction (m/s²)"), yaxis=dict(range=[-0.2*L, L], title="e_n (to centre)", scaleanchor="x"), margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("a_n = v²/ρ", f"{r['a_n']:.3f} m/s²"); k[1].metric("|a|", f"{r['a']:.3f} m/s²"); k[2].metric("angle from e_t", f"{r['angle_deg']:.1f}°")

elif sec.startswith("5"):
    st.markdown("Polar coordinates for motion described **from a pivot**: radars, cranes, robot arms, rotating rods.")
    eq(r"v_r = \dot r,\qquad v_\theta = r\dot\theta", "3–14")
    eq(r"a_r = \ddot r - r\dot\theta^2,\qquad a_\theta = r\ddot\theta + 2\dot r\dot\theta", "3–15")
    st.markdown("**−rθ̇²** is the centripetal term; **2ṙθ̇** is the **Coriolis** term, present whenever r and θ change together.")
    st.markdown("#### Try it: slewing-crane trolley (Illustrative Problem 3.8)  r = 10 + c t², θ̇ constant")
    c = st.columns(3); w = c[0].slider("θ̇ (rad/s)", 0.0, 0.6, 0.15, 0.01); cc = c[1].slider("c (m/s²)", 0.0, 4.0, 2.0, 0.1); T = c[2].slider("t (s)", 0.0, 4.0, 2.0, 0.1)
    t = sp.Symbol("t", real=True); res = polar_components(10 + sp.nsimplify(cc)*t**2, sp.nsimplify(w)*t, at=T, t=t)
    tt = np.linspace(0, 4, 200); r_ = 10 + cc*tt**2
    fig = go.Figure([go.Scatter(x=tt, y=2*cc + 0*tt, name="r̈", line=dict(color=NAVY)), go.Scatter(x=tt, y=-r_*w**2, name="−rθ̇²", line=dict(color=BLUE)),
                     go.Scatter(x=tt, y=2*(2*cc*tt)*w, name="2ṙθ̇ (Coriolis)", line=dict(color=RED))])
    fig.add_vline(x=T, line=dict(color=GREEN, dash="dot")); fig.update_layout(height=300, xaxis_title="t (s)", yaxis_title="m/s²", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(6)
    for col, key, lab, u in zip(k, ["v_r", "v_theta", "v", "a_r", "a_theta", "a"], ["v_r", "v_θ", "|v|", "a_r", "a_θ", "|a|"], ["m/s"]*3 + ["m/s²"]*3):
        col.metric(lab, f"{res[key]:.3f} {u}")

elif sec.startswith("6"):
    st.markdown("""
| The problem gives you… | Use | Why |
|---|---|---|
| x(t), y(t), or gravity only | **Rectangular** | components are independent |
| speed along a path and a radius or curve y = f(x) | **Tangential–normal** | a_t and a_n come straight from v, dv/dt, ρ |
| distance and angle from a pivot (radar, crane, rod) | **Radial–transverse** | r and θ are what is measured |
| motion seen from a moving vehicle | **Relative motion** | v_B = v_A + v_B/A |
""")
    st.markdown("#### Common mistakes")
    for m in ["Using R = v₀² sin 2θ/g when launch and landing heights differ.",
              "Forgetting that a_n ≠ 0 at constant speed on a curve.",
              "Mixing degrees and radians in θ̇ (θ̇ must be in rad/s).",
              "Dropping the Coriolis term 2ṙθ̇ when the trolley moves and the arm turns.",
              "Taking v_B/A = v_A − v_B (the order matters).",
              "Using the curvature formula with dy/dx in degrees or the wrong second derivative sign."]:
        st.markdown(f"- {m}")

else:
    ex = st.selectbox("Illustrative Problem", ["3.1 Drone on a curved path", "3.2 Water monitor from a fireboat", "3.3 Aiming at a target", "3.5 Two ships", "3.6 Truck on a bend; curvature of the jet", "3.8 Slewing-crane trolley"])
    if ex.startswith("3.1"):
        st.latex(r"x = 4t,\ y = 0.5t^2 - 2t + 10;\quad t = 3\ \mathrm{s}:\ \mathbf v = (4, 1),\ v = 4.12\ \mathrm{m/s};\ \mathbf a = (0, 1)")
        st.latex(r"a_t = \frac{\mathbf a\cdot\mathbf v}{v} = 0.243,\quad a_n = 0.970\ \mathrm{m/s^2},\quad \rho = \frac{v^2}{a_n} = 17.5\ \mathrm{m}")
    elif ex.startswith("3.2"):
        r = projectile(30, 40, h0=4)
        st.latex(r"v_0 = 30\ \mathrm{m/s},\ \theta = 40^\circ,\ h_0 = 4\ \mathrm{m}:\quad h_{max} = 23.0\ \mathrm{m},\ t = 4.13\ \mathrm{s},\ R = 94.9\ \mathrm{m},\ v = 31.3\ \mathrm{m/s}\ (42.7^\circ\ \text{below})")
        st.caption(f"Library check: projectile(30, 40, h0=4) → range {r['range']:.2f} m ✓ (the level-ground formula would give 90.4 m)")
    elif ex.startswith("3.3"):
        st.latex(r"v_0 = 50,\ x = 120,\ y = 5:\quad 28.25\tan^2\theta - 120\tan\theta + 33.25 = 0 \Rightarrow \theta = 75.8^\circ\ (t = 9.78\ \mathrm{s})\ \text{or}\ 16.6^\circ\ (t = 2.50\ \mathrm{s})")
    elif ex.startswith("3.5"):
        st.latex(r"\mathbf v_{B/A} = \mathbf v_B - \mathbf v_A = (8, -10)\ \mathrm{m/s} \Rightarrow 12.8\ \mathrm{m/s}\ \text{at}\ 51.3^\circ\ \text{S of E};\quad \text{closest } 2340\ \mathrm{m at } t = 146\ \mathrm{s}")
    elif ex.startswith("3.6"):
        st.latex(r"v = 15,\ \dot v = -2,\ \rho = 50:\ a_n = 4.50,\ a = 4.92\ \mathrm{m/s^2};\qquad \text{jet: } \rho_{top} = \frac{(v_0\cos\theta)^2}{g} = 53.8\ \mathrm{m},\ \rho_{nozzle} = \frac{v_0^2}{g\cos\theta} = 120\ \mathrm{m}")
    else:
        st.latex(r"r = 10 + 2t^2,\ \dot\theta = 0.15;\ t = 2\ \mathrm{s}:\ v_r = 8,\ v_\theta = 2.7,\ v = 8.44\ \mathrm{m/s};\ a_r = 3.60,\ a_\theta = 2.40,\ a = 4.32\ \mathrm{m/s^2}")
