import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import projectile

setup()
st.title("T03 · Simulate")
st.caption("Press ▶ to animate. Blue arrow = velocity (always tangent), red arrow = acceleration.")
G = 9.81

sim = st.radio("Simulation", ["Projectile with v and a vectors", "Slewing-crane trolley (r–θ)", "Car on a bend (n–t)", "Two ships (relative motion)"],
               horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=60):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


def seg(x0, y0, dx, dy):
    """A vector as a line with a small arrow head, for use inside animation frames."""
    L = np.hypot(dx, dy)
    if L < 1e-9:
        return [x0], [y0]
    ux, uy = dx/L, dy/L; h = min(0.25*L, 0.08*max(L, 1)); hx, hy = x0 + dx, y0 + dy
    return ([x0, hx, None, hx, hx - h*(ux*0.9 - uy*0.5), None, hx, hx - h*(ux*0.9 + uy*0.5)],
            [y0, hy, None, hy, hy - h*(uy*0.9 + ux*0.5), None, hy, hy - h*(uy*0.9 - ux*0.5)])


if sim.startswith("Projectile"):
    c = st.columns(4); v0 = c[0].number_input("v₀ (m/s)", value=30.0, min_value=1.0); th = c[1].number_input("θ (deg)", value=40.0, min_value=0.0, max_value=89.0)
    h0 = c[2].number_input("h₀ (m)", value=4.0, min_value=0.0); sc = c[3].slider("arrow scale (s)", 0.1, 1.0, 0.3, 0.05)
    r = projectile(v0, th, h0=h0); N = 70; t = np.linspace(0, r["t_flight"], N); vx, vy0 = v0*np.cos(np.radians(th)), v0*np.sin(np.radians(th))
    x = vx*t; y = h0 + vy0*t - 0.5*G*t**2; vy = vy0 - G*t
    def data(i):
        vxs, vys = seg(x[i], y[i], sc*vx, sc*vy[i]); axs, ays = seg(x[i], y[i], 0, -sc*G)
        return [go.Scatter(x=x, y=y), go.Scatter(x=x[:i+1], y=y[:i+1]), go.Scatter(x=[x[i]], y=[y[i]]), go.Scatter(x=vxs, y=vys), go.Scatter(x=axs, y=ays)]
    d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], line=dict(color="#DDDDDD", dash="dot"), showlegend=False), go.Scatter(d0[1], line=dict(color=NAVY, width=3), showlegend=False),
                     go.Scatter(d0[2], mode="markers", marker=dict(size=14, color=NAVY), showlegend=False),
                     go.Scatter(d0[3], mode="lines", line=dict(color=BLUE, width=3), name="v"), go.Scatter(d0[4], mode="lines", line=dict(color=RED, width=3), name="a = g")])
    fig.frames = [go.Frame(name=str(i), data=data(i), layout=go.Layout(title_text=f"t = {t[i]:.2f} s   v_x = {vx:.2f}   v_y = {vy[i]:+.2f} m/s   speed {np.hypot(vx, vy[i]):.2f} m/s")) for i in range(N)]
    pad = sc*v0 + 2
    fig.update_layout(height=470, title_text="t = 0.00 s", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20),
                      xaxis=dict(range=[-pad, r["range"] + pad], title="x (m)"), yaxis=dict(range=[-sc*G - 2, r["h_max"] + pad], title="y (m)", scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(4); k[0].metric("h_max", f"{r['h_max']:.2f} m"); k[1].metric("flight time", f"{r['t_flight']:.3f} s"); k[2].metric("range", f"{r['range']:.2f} m"); k[3].metric("impact speed", f"{r['v_impact']:.2f} m/s")
    st.caption("v_x never changes; only v_y does. At the top v is horizontal and a is still g downward.")

elif sim.startswith("Slewing"):
    c = st.columns(3); w = c[0].number_input("θ̇ (rad/s)", value=0.15, min_value=0.0, step=0.05); cc = c[1].number_input("trolley r = 10 + c t², c (m/s²)", value=2.0, min_value=0.0, step=0.5)
    T = c[2].number_input("duration (s)", value=4.0, min_value=0.5, step=0.5)
    N = 70; t = np.linspace(0, T, N); r = 10 + cc*t**2; th = w*t; rd = 2*cc*t; ar = 2*cc - r*w**2; ath = 2*rd*w
    er = np.stack([np.cos(th), np.sin(th)]); et = np.stack([-np.sin(th), np.cos(th)])
    X, Y = r*er[0], r*er[1]; Rm = r.max()*1.15; sv, sa = 0.12*Rm/max(np.hypot(rd, r*w).max(), 1e-6), 0.12*Rm/max(np.hypot(ar, ath).max(), 1e-6)
    def data(i):
        v = rd[i]*er[:, i] + r[i]*w*et[:, i]; a = ar[i]*er[:, i] + ath[i]*et[:, i]
        vxs, vys = seg(X[i], Y[i], sv*v[0], sv*v[1]); axs, ays = seg(X[i], Y[i], sa*a[0], sa*a[1])
        return [go.Scatter(x=[0, Rm*np.cos(th[i])], y=[0, Rm*np.sin(th[i])]), go.Scatter(x=X[:i+1], y=Y[:i+1]), go.Scatter(x=[X[i]], y=[Y[i]]),
                go.Scatter(x=vxs, y=vys), go.Scatter(x=axs, y=ays)]
    d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], mode="lines", line=dict(color="#999", width=8), showlegend=False), go.Scatter(d0[1], line=dict(color=GREY, dash="dot"), showlegend=False),
                     go.Scatter(d0[2], mode="markers", marker=dict(size=16, symbol="square", color=NAVY), showlegend=False),
                     go.Scatter(d0[3], mode="lines", line=dict(color=BLUE, width=3), name="v"), go.Scatter(d0[4], mode="lines", line=dict(color=RED, width=3), name="a")])
    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=14, color="black", symbol="circle-open"), showlegend=False))
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3, 4], layout=go.Layout(title_text=f"t = {t[i]:.2f} s   r = {r[i]:.2f} m   a_r = {ar[i]:+.2f}   a_θ = {ath[i]:+.2f} m/s²")) for i in range(N)]
    fig.update_layout(height=520, title_text="t = 0.00 s  (top view, jib turns about the mast)", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20),
                      xaxis=dict(range=[-0.2*Rm, Rm], title="m"), yaxis=dict(range=[-0.2*Rm, Rm], scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    st.latex(r"a_r = \ddot r - r\dot\theta^2,\qquad a_\theta = r\ddot\theta + 2\dot r\dot\theta\ \ (\text{Coriolis grows as the trolley speeds up})")

elif sim.startswith("Car"):
    c = st.columns(3); vk0 = c[0].number_input("entry speed (km/h)", value=54.0, min_value=5.0); at = c[1].number_input("dv/dt (m/s²)", value=-2.0, step=0.5)
    R = c[2].number_input("bend radius ρ (m)", value=50.0, min_value=5.0)
    v0 = vk0/3.6; Tstop = -v0/at if at < 0 else np.inf; arc = np.pi/2*R
    if at < 0 and v0**2 + 2*at*arc < 0:
        tend = Tstop                                   # stops on the bend
    else:
        tend = arc/v0 if at == 0 else (-v0 + np.sqrt(v0**2 + 2*at*arc))/at
    N = 60; t = np.linspace(0, tend, N); s = v0*t + 0.5*at*t**2; v = v0 + at*t; phi = s/R
    X, Y = R*np.sin(phi), R*(1 - np.cos(phi)); an = v**2/R; sc = 0.25*R/max(np.hypot(at, an).max(), 1e-6)
    def data(i):
        et = np.array([np.cos(phi[i]), np.sin(phi[i])]); en = np.array([-np.sin(phi[i]), np.cos(phi[i])])
        a1 = seg(X[i], Y[i], *(sc*at*et)); a2 = seg(X[i], Y[i], *(sc*an[i]*en)); a3 = seg(X[i], Y[i], *(sc*(at*et + an[i]*en)))
        return [go.Scatter(x=[X[i]], y=[Y[i]]), go.Scatter(x=a1[0], y=a1[1]), go.Scatter(x=a2[0], y=a2[1]), go.Scatter(x=a3[0], y=a3[1])]
    pp = np.linspace(0, np.pi/2, 100); d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], mode="markers", marker=dict(size=16, symbol="square", color=NAVY), showlegend=False),
                     go.Scatter(d0[1], mode="lines", line=dict(color=GREEN, width=3), name="a_t"), go.Scatter(d0[2], mode="lines", line=dict(color=RED, width=3), name="a_n"),
                     go.Scatter(d0[3], mode="lines", line=dict(color=NAVY, width=3), name="a")])
    fig.add_trace(go.Scatter(x=R*np.sin(pp), y=R*(1 - np.cos(pp)), line=dict(color="#BBB", width=10), showlegend=False))
    fig.add_trace(go.Scatter(x=[0], y=[R], mode="markers", marker=dict(color=GREY, symbol="x"), showlegend=False))
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3], layout=go.Layout(title_text=f"t = {t[i]:.2f} s   v = {v[i]*3.6:.1f} km/h   a_n = {an[i]:.2f}   a = {np.hypot(at, an[i]):.2f} m/s²")) for i in range(N)]
    fig.update_layout(height=520, title_text="t = 0.00 s", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20),
                      xaxis=dict(range=[-0.3*R, 1.3*R], title="m"), yaxis=dict(range=[-0.3*R, 1.3*R], scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    st.caption("Braking shrinks a_n = v²/ρ as the car slows; a_t stays constant. The ✕ marks the centre of curvature.")

else:
    c = st.columns(3); vA = c[0].number_input("A north (m/s)", value=10.0, min_value=0.5); vB = c[1].number_input("B east (m/s)", value=8.0, min_value=0.5)
    d = c[2].number_input("B starts west of A by (m)", value=3000.0, min_value=100.0, step=100.0)
    vr = np.array([vB, -vA]); r0 = np.array([-d, 0.0]); ts = -(r0 @ vr)/(vr @ vr); N = 70; t = np.linspace(0, 2*ts, N)
    Ax, Ay = 0*t, vA*t; Bx, By = -d + vB*t, 0*t; Rx, Ry = Bx - Ax, By - Ay
    fig = make_subplots(rows=1, cols=2, subplot_titles=("seen from the shore", "seen from ship A"))
    def data(i):
        return [go.Scatter(x=[Ax[i]], y=[Ay[i]]), go.Scatter(x=[Bx[i]], y=[By[i]]), go.Scatter(x=[Ax[i], Bx[i]], y=[Ay[i], By[i]]),
                go.Scatter(x=Rx[:i+1], y=Ry[:i+1]), go.Scatter(x=[Rx[i]], y=[Ry[i]])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], mode="markers+text", text=["A"], textposition="top right", marker=dict(size=14, color=BLUE), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[1], mode="markers+text", text=["B"], textposition="top right", marker=dict(size=14, color=RED), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[2], mode="lines", line=dict(color=GREEN, dash="dash"), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[3], line=dict(color=NAVY, width=2), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(d0[4], mode="markers", marker=dict(size=14, color=RED), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers+text", text=["A"], textposition="top right", marker=dict(size=14, color=BLUE, symbol="square"), showlegend=False), 1, 2)
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3, 4], layout=go.Layout(title_text=f"t = {t[i]:.0f} s   distance {np.hypot(Rx[i], Ry[i]):.0f} m")) for i in range(N)]
    L = max(d, vA*2*ts)*1.1
    fig.update_layout(height=480, title_text="t = 0 s", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20))
    fig.update_xaxes(range=[-L, 0.6*L], title="east (m)", row=1, col=1); fig.update_yaxes(range=[-0.3*L, L], row=1, col=1)
    fig.update_xaxes(range=[-L, 0.6*L], title="east (m)", row=1, col=2); fig.update_yaxes(range=[-L, 0.3*L], row=1, col=2)
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("v_B/A", f"{np.linalg.norm(vr):.2f} m/s"); k[1].metric("closest approach", f"{np.linalg.norm(r0 + vr*ts):.0f} m"); k[2].metric("at", f"{ts:.1f} s")
    st.caption("In A's frame B moves in a straight line: the closest point is where r_B/A ⟂ v_B/A.")
