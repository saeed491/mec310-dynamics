import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from scipy.integrate import solve_ivp
from mec310dyn import incline_block, simulate_force

setup()
st.title("T04 · Simulate")
st.caption("Press ▶ to animate. Forces are drawn to scale on each frame.")
G = 9.81

sim = st.radio("Simulation", ["Crate on a ramp", "Swinging crane load", "Collar on a rotating rod", "ROV descending with drag"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=60):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


def seg(x0, y0, dx, dy):
    L = np.hypot(dx, dy)
    if L < 1e-9:
        return [x0], [y0]
    ux, uy = dx/L, dy/L; h = min(0.3*L, 0.12*max(L, 0.5)); hx, hy = x0 + dx, y0 + dy
    return ([x0, hx, None, hx, hx - h*(ux*0.9 - uy*0.5), None, hx, hx - h*(ux*0.9 + uy*0.5)],
            [y0, hy, None, hy, hy - h*(uy*0.9 + ux*0.5), None, hy, hy - h*(uy*0.9 - ux*0.5)])


if sim.startswith("Crate"):
    c = st.columns(5); m = c[0].number_input("m (kg)", value=120.0, min_value=1.0); th = c[1].number_input("θ (deg)", value=20.0, min_value=1.0, max_value=60.0)
    mus = c[2].number_input("μs", value=0.30, min_value=0.0); muk = c[3].number_input("μk", value=0.25, min_value=0.0); P = c[4].number_input("P up the ramp (N)", value=0.0)
    r = incline_block(m, th, mus, min(muk, mus), P=P); a = r["a"]; Lr = 10.0; s0 = Lr/2
    T = np.sqrt(2*(Lr/2 - 0.6)/abs(a)) if r["slides"] else 3.0; N_ = 50; t = np.linspace(0, T, N_); s = s0 + 0.5*a*t**2
    u = np.array([np.cos(np.radians(th)), np.sin(np.radians(th))]); n = np.array([-u[1], u[0]]); sc = 2.5/max(m*G, P, 1)
    def data(i):
        c0 = s[i]*u; box = np.array([c0 - 0.6*u, c0 + 0.6*u, c0 + 0.6*u + 0.8*n, c0 - 0.6*u + 0.8*n, c0 - 0.6*u]); G0 = c0 + 0.4*n
        W = seg(*G0, 0, -sc*m*G); N = seg(*G0, *(sc*r["N"]*n)); F = seg(*(c0 + 0.02*n), *(sc*r["friction"]*u)); Pp = seg(*(c0 - 0.6*u + 0.4*n - 1.2*sc*P*u), *(1.2*sc*P*u))
        return [go.Scatter(x=box[:, 0], y=box[:, 1]), go.Scatter(x=W[0], y=W[1]), go.Scatter(x=N[0], y=N[1]), go.Scatter(x=F[0], y=F[1]), go.Scatter(x=Pp[0], y=Pp[1])]
    d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], fill="toself", fillcolor="#C8A165", line=dict(color="black"), showlegend=False),
                     go.Scatter(d0[1], mode="lines", line=dict(color=NAVY, width=3), name="W"), go.Scatter(d0[2], mode="lines", line=dict(color=GREEN, width=3), name="N"),
                     go.Scatter(d0[3], mode="lines", line=dict(color=RED, width=3), name="friction"), go.Scatter(d0[4], mode="lines", line=dict(color="#6C3483", width=3), name="P")])
    fig.add_trace(go.Scatter(x=[0, Lr*u[0], Lr*u[0], 0], y=[0, Lr*u[1], 0, 0], fill="toself", fillcolor="#E5E5E5", line=dict(color="black"), showlegend=False))
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3, 4], layout=go.Layout(title_text=f"t = {t[i]:.2f} s   v = {a*t[i]:+.2f} m/s   (+ up the ramp)")) for i in range(N_)]
    fig.update_layout(height=470, title_text=("slides " + ("up" if a > 0 else "down") + f" at {abs(a):.3f} m/s²") if r["slides"] else "static friction holds the crate",
                      updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20), xaxis=dict(range=[-1, Lr*u[0] + 1]), yaxis=dict(range=[-3, Lr*u[1] + 3], scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    st.caption(f"N = {r['N']:.1f} N · friction = {r['friction']:+.1f} N (limit μs N = {mus*r['N']:.1f} N)")

elif sim.startswith("Swinging"):
    c = st.columns(3); L = c[0].number_input("cable L (m)", value=12.0, min_value=1.0); th0 = c[1].number_input("release angle (deg)", value=25.0, min_value=1.0, max_value=80.0)
    m = c[2].number_input("mass (t)", value=20.0, min_value=0.1)*1000
    Tp = 2*np.pi*np.sqrt(L/G)*(1 + np.radians(th0)**2/16); N_ = 80; tt = np.linspace(0, Tp, N_)
    sol = solve_ivp(lambda t, y: [y[1], -G/L*np.sin(y[0])], (0, Tp), [np.radians(th0), 0], t_eval=tt, rtol=1e-9); th, w = sol.y
    T = m*(G*np.cos(th) + L*w**2); X, Y = L*np.sin(th), -L*np.cos(th); sc = 0.35*L/(m*G)
    fig = make_subplots(rows=1, cols=2, column_widths=[0.55, 0.45], subplot_titles=("crane load", "cable tension"))
    def data(i):
        Tv = seg(X[i], Y[i], *(-sc*T[i]*np.array([X[i], Y[i]])/L)); Wv = seg(X[i], Y[i], 0, -sc*m*G)
        return [go.Scatter(x=[0, X[i]], y=[0, Y[i]]), go.Scatter(x=[X[i]], y=[Y[i]]), go.Scatter(x=Tv[0], y=Tv[1]), go.Scatter(x=Wv[0], y=Wv[1]), go.Scatter(x=[tt[i]], y=[T[i]/1000])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], mode="lines", line=dict(color="black", width=2), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[1], mode="markers", marker=dict(size=26, symbol="square", color=RED), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[2], mode="lines", line=dict(color=GREEN, width=3), name="T"), 1, 1)
    fig.add_trace(go.Scatter(d0[3], mode="lines", line=dict(color=NAVY, width=3), name="W"), 1, 1)
    fig.add_trace(go.Scatter(d0[4], mode="markers", marker=dict(size=12, color=RED), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=tt, y=T/1000, line=dict(color=GREY), showlegend=False), 1, 2)
    fig.add_hline(y=m*G/1000, line=dict(color=NAVY, dash="dot"), row=1, col=2)
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3, 4], layout=go.Layout(title_text=f"θ = {np.degrees(th[i]):+.1f}°   v = {L*abs(w[i]):.2f} m/s   T = {T[i]/1000:.1f} kN = {T[i]/(m*G):.3f} mg")) for i in range(N_)]
    R_ = 1.1*L
    fig.update_xaxes(range=[-R_, R_], row=1, col=1); fig.update_yaxes(range=[-R_ - 0.2*L, 0.5], scaleanchor="x", row=1, col=1)
    fig.update_xaxes(title="t (s)", row=1, col=2); fig.update_yaxes(title="kN", row=1, col=2)
    fig.update_layout(height=480, title_text="release from rest", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Peak tension {T.max()/1000:.1f} kN = {T.max()/(m*G):.3f} × weight, at the bottom of each swing; lowest {T.min()/1000:.1f} kN at the ends.")

elif sim.startswith("Collar"):
    c = st.columns(3); w = c[0].number_input("θ̇ (rad/s)", value=4.0, min_value=0.1); r0 = c[1].number_input("r₀ (m)", value=0.2, min_value=0.01); m = c[2].number_input("m (kg)", value=0.5, min_value=0.01)
    Lrod = max(0.6, 1.5*r0); tend = np.arccosh(Lrod/r0)/w; N_ = 60; t = np.linspace(0, tend, N_); r = r0*np.cosh(w*t); rd = r0*w*np.sinh(w*t); th = w*t
    F = 2*m*rd*w; sc = 0.3*Lrod/max(F.max(), 1e-9)
    def data(i):
        er = np.array([np.cos(th[i]), np.sin(th[i])]); et = np.array([-er[1], er[0]]); P = r[i]*er; Fv = seg(*P, *(sc*F[i]*et))
        return [go.Scatter(x=[0, 1.05*Lrod*er[0]], y=[0, 1.05*Lrod*er[1]]), go.Scatter(x=r[:i+1]*np.cos(th[:i+1]), y=r[:i+1]*np.sin(th[:i+1])), go.Scatter(x=[P[0]], y=[P[1]]), go.Scatter(x=Fv[0], y=Fv[1])]
    d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], mode="lines", line=dict(color="#999", width=8), showlegend=False), go.Scatter(d0[1], line=dict(color=GREY, dash="dot"), showlegend=False),
                     go.Scatter(d0[2], mode="markers", marker=dict(size=16, symbol="square", color=NAVY), showlegend=False), go.Scatter(d0[3], mode="lines", line=dict(color=RED, width=3), name="F_θ from the rod")])
    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=12, color="black"), showlegend=False))
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3], layout=go.Layout(title_text=f"t = {t[i]:.3f} s   r = {r[i]:.3f} m   ṙ = {rd[i]:.2f} m/s   F_θ = {F[i]:.2f} N")) for i in range(N_)]
    R_ = 1.15*Lrod
    fig.update_layout(height=520, title_text="smooth rod: no radial force, so r̈ = rθ̇²", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20),
                      xaxis=dict(range=[-R_, R_]), yaxis=dict(range=[-R_, R_], scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    st.latex(r"F_r = 0 \Rightarrow r = r_0\cosh(\dot\theta t);\qquad F_\theta = 2m\dot r\dot\theta\ \ (\text{Coriolis})")

else:
    c = st.columns(3); m = c[0].number_input("m (kg)", value=200.0, min_value=1.0); W = c[1].number_input("W − buoyancy (N)", value=500.0, min_value=1.0)
    cc = c[2].number_input("c (N·s²/m²)", value=20.0, min_value=0.1)
    vt = np.sqrt(W/cc); kk = np.sqrt(W*cc)/m; tend = 4/kk; N_ = 60
    t, x, v = simulate_force(m, lambda a, b, vv: W - cc*vv*abs(vv), t_end=tend, n=N_); D = cc*v**2; sc = 3.0/W
    fig = make_subplots(rows=1, cols=2, column_widths=[0.35, 0.65], subplot_titles=("ROV", "speed"))
    def data(i):
        y = -x[i]; Wv = seg(0, y, 0, -sc*W); Dv = seg(0.4, y, 0, sc*D[i])
        return [go.Scatter(x=[0], y=[y]), go.Scatter(x=Wv[0], y=Wv[1]), go.Scatter(x=Dv[0], y=Dv[1]), go.Scatter(x=[t[i]], y=[v[i]])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], mode="markers", marker=dict(size=28, symbol="square", color="#F1C40F", line=dict(color="black", width=1)), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[1], mode="lines", line=dict(color=NAVY, width=3), name="W − B"), 1, 1)
    fig.add_trace(go.Scatter(d0[2], mode="lines", line=dict(color=RED, width=3), name="drag"), 1, 1)
    fig.add_trace(go.Scatter(d0[3], mode="markers", marker=dict(size=12, color=RED), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=t, y=v, line=dict(color=BLUE), showlegend=False), 1, 2)
    fig.add_hline(y=vt, line=dict(color=GREY, dash="dot"), row=1, col=2)
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3], layout=go.Layout(title_text=f"t = {t[i]:.2f} s   depth {x[i]:.2f} m   v = {v[i]:.3f} m/s   drag {D[i]:.0f} N")) for i in range(N_)]
    fig.update_xaxes(range=[-2, 2], showticklabels=False, row=1, col=1); fig.update_yaxes(range=[-x[-1] - 4, 2], title="depth (m)", row=1, col=1)
    fig.update_xaxes(title="t (s)", row=1, col=2); fig.update_yaxes(title="v (m/s)", row=1, col=2)
    fig.update_layout(height=500, title_text="released from rest", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Drag grows until it balances W − B: terminal velocity √(W/c) = {vt:.3f} m/s.")
