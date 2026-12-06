import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import spring_stop

setup()
st.title("T05 · Simulate")
st.caption("Press ▶ to animate. The bars on the right are the energy account at each instant.")
G = 9.81

sim = st.radio("Simulation", ["Trolley into a buffer", "Ball round a vertical loop", "Collar on a rod with a spring"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=60):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


def spring_xy(x0, x1, y, n=10, w=0.08):
    xs = np.linspace(x0, x1, 2*n + 1); ys = y + np.array([0] + [w*(-1)**i for i in range(2*n - 1)] + [0]); return xs, ys


if sim.startswith("Trolley"):
    c = st.columns(4); m = c[0].number_input("m (kg)", value=2000.0, min_value=10.0); v0 = c[1].number_input("impact speed (m/s)", value=1.5, min_value=0.1)
    k = c[2].number_input("k (N/m)", value=50000.0, min_value=100.0); F = c[3].number_input("resistance (N)", value=500.0, min_value=0.0)
    r = spring_stop(m, v0, k, F); xm = r["x_max"]; w = np.sqrt(k/m)
    # compression phase: m x'' = -k x - F  →  x(t) = A sin(wt) + (F/k)(cos wt - 1)
    tc = np.linspace(0, np.pi/w, 400); xc = (v0/w)*np.sin(w*tc) + (F/k)*(np.cos(w*tc) - 1); vc = v0*np.cos(w*tc) - (F/k)*w*np.sin(w*tc)
    i_stop = int(np.argmax(xc)); t1 = tc[:i_stop + 1]; x1 = xc[:i_stop + 1]; u1 = vc[:i_stop + 1]
    # rebound: m x'' = -k x + F from x = xm at rest, until x = 0 (if the spring can overcome F)
    if k*xm > F:
        tr = np.linspace(0, np.pi/w, 400); xr = (xm - F/k)*np.cos(w*tr) + F/k; vr = -(xm - F/k)*w*np.sin(w*tr); j = int(np.argmax(xr <= 0)) if np.any(xr <= 0) else len(xr) - 1
        t2 = t1[-1] + tr[1:j + 1]; x2 = xr[1:j + 1]; u2 = vr[1:j + 1]
    else:
        t2 = np.array([]); x2 = np.array([]); u2 = np.array([])
    t = np.concatenate([t1, t2]); x = np.concatenate([x1, x2]); v = np.concatenate([u1, u2]); idx = np.unique(np.linspace(0, len(t) - 1, 60).astype(int)); t, x, v = t[idx], x[idx], v[idx]
    E0 = 0.5*m*v0**2; Es = 0.5*k*x**2; T = 0.5*m*v**2; Ef = np.clip(E0 - Es - T, 0, None)
    L0 = 1.5*max(xm, 0.05)*3; wall = L0
    fig = make_subplots(rows=1, cols=2, column_widths=[0.65, 0.35], subplot_titles=("trolley and buffer", "energy (kJ)"))
    def data(i):
        xb = wall - L0 + x[i]; sx, sy = spring_xy(xb, wall, 0.5)
        return [go.Scatter(x=[xb - 0.6*L0, xb, xb, xb - 0.6*L0, xb - 0.6*L0], y=[0.2, 0.2, 0.8, 0.8, 0.2]), go.Scatter(x=sx, y=sy),
                go.Bar(x=["T", "spring", "resistance"], y=[T[i]/1000, Es[i]/1000, Ef[i]/1000])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], fill="toself", fillcolor="#F1C40F", line=dict(color="black"), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[1], line=dict(color="black"), showlegend=False), 1, 1)
    fig.add_trace(go.Bar(d0[2], marker_color=[BLUE, RED, GREY], showlegend=False), 1, 2)
    fig.add_shape(type="rect", x0=wall, x1=wall + 0.1*L0, y0=0, y1=1, fillcolor="#999", row=1, col=1)
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2], layout=go.Layout(title_text=f"t = {t[i]:.3f} s   compression {x[i]*1000:.0f} mm   force {k*x[i]/1000:.2f} kN")) for i in range(len(t))]
    fig.update_xaxes(range=[wall - 1.7*L0, wall + 0.2*L0], showticklabels=False, row=1, col=1); fig.update_yaxes(range=[-0.2, 1.4], showticklabels=False, row=1, col=1)
    fig.update_yaxes(range=[0, E0/1000*1.1], row=1, col=2)
    fig.update_layout(height=430, title_text="press ▶", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    k1 = st.columns(4); k1[0].metric("x_max", f"{xm*1000:.1f} mm"); k1[1].metric("peak force", f"{r['F_peak']/1000:.2f} kN"); k1[2].metric("peak deceleration", f"{r['a_peak']:.2f} m/s²")
    k1[3].metric("rebound speed", f"{np.sqrt(max(r['E_spring'] - F*xm, 0)*2/m):.3f} m/s" if k*xm > F else "stays in contact")

elif sim.startswith("Ball"):
    c = st.columns(3); R = c[0].number_input("loop radius R (m)", value=0.4, min_value=0.1); h = c[1].number_input("release height h (m)", value=1.1, min_value=0.05)
    m = c[2].number_input("m (kg)", value=0.2, min_value=0.01)
    phi = np.linspace(0, 2*np.pi, 721); z = R*(1 - np.cos(phi)); v2 = 2*G*(h - z); N = m*(v2/R + G*np.cos(phi))
    bad = np.where((N < 0) | (v2 < 0))[0]; end = bad[0] if len(bad) else len(phi) - 1
    P_ = phi[:end + 1]; X, Y = R*np.sin(P_), R - R*np.cos(P_); idx = np.linspace(0, len(P_) - 1, 70).astype(int)
    leaves = len(bad) and v2[bad[0]] > 0
    if leaves:          # projectile after leaving the track
        p0 = phi[end]; vv = np.sqrt(v2[end]); vx, vy = vv*np.cos(p0), vv*np.sin(p0); tt = np.linspace(0, 2*vv/G + 0.3, 40)
        Xp = R*np.sin(p0) + vx*tt; Yp = R - R*np.cos(p0) + vy*tt - 0.5*G*tt**2; keep = Yp >= 0; Xp, Yp = Xp[keep], Yp[keep]
    else:
        Xp, Yp = np.array([]), np.array([])
    XX = np.concatenate([X[idx], Xp]); YY = np.concatenate([Y[idx], Yp]); NN = np.concatenate([N[:end + 1][idx], np.zeros(len(Xp))])
    fig = make_subplots(rows=1, cols=2, column_widths=[0.55, 0.45], subplot_titles=("loop", "normal force N"))
    fig.add_trace(go.Scatter(x=R*np.sin(phi), y=R - R*np.cos(phi), line=dict(color="black", width=3), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[XX[0]], y=[YY[0]], mode="markers", marker=dict(size=16, color=NAVY), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[0], y=[NN[0]], mode="markers", marker=dict(size=12, color=RED), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=np.degrees(phi), y=N, line=dict(color=GREY), showlegend=False), 1, 2)
    fig.add_hline(y=0, line=dict(color=RED, dash="dash"), row=1, col=2)
    ang = np.concatenate([np.degrees(P_[idx]), np.full(len(Xp), np.degrees(phi[end]))])
    fig.frames = [go.Frame(name=str(i), data=[go.Scatter(x=[XX[i]], y=[YY[i]]), go.Scatter(x=[ang[i]], y=[NN[i]])], traces=[1, 2],
                           layout=go.Layout(title_text=("off the track — projectile" if i >= len(idx) else f"angle {ang[i]:.0f}°   N = {NN[i]:.2f} N"))) for i in range(len(XX))]
    fig.update_xaxes(range=[-1.6*R, 1.6*R], row=1, col=1); fig.update_yaxes(range=[-0.1*R, 2.4*R], scaleanchor="x", row=1, col=1)
    fig.update_xaxes(title="angle from the bottom (deg)", row=1, col=2); fig.update_yaxes(title="N (N)", row=1, col=2)
    fig.update_layout(height=450, title_text=f"released from h = {h:g} m (needs h ≥ 2.5R = {2.5*R:.2f} m)", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    if not len(bad):
        st.success(f"Stays on the track. N at the top = {N[360]:.3f} N.")
    elif leaves:
        st.error(f"N reaches zero at {np.degrees(phi[end]):.0f}°: the ball leaves the track and falls as a projectile.")
    else:
        st.info(f"The ball stops at {np.degrees(phi[end]):.0f}° (below the side of the loop) and slides back.")

else:
    c = st.columns(3); k = c[0].number_input("k (N/m)", value=300.0, min_value=0.0); m = c[1].number_input("m (kg)", value=2.0, min_value=0.1)
    d = c[2].number_input("anchor distance = free length (m)", value=0.4, min_value=0.1)
    # y downward from A; m y'' = mg - k(L - d) y/L ; integrate one oscillation
    from scipy.integrate import solve_ivp
    def rhs(t, s):
        y, v = s; L = np.hypot(d, y); return [v, G - k*(L - d)*y/(L*m)]
    sol = solve_ivp(rhs, (0, 4), [0, 0], t_eval=np.linspace(0, 4, 400), rtol=1e-9)
    y, v = sol.y; turn = np.where((np.diff(np.sign(v)) < 0))[0]; end = turn[0] + 1 if len(turn) else len(y) - 1
    y, v, t = y[:end + 1], v[:end + 1], sol.t[:end + 1]; idx = np.linspace(0, len(t) - 1, 60).astype(int)
    Vg = -m*G*y; Ve = 0.5*k*(np.hypot(d, y) - d)**2; T = 0.5*m*v**2; ymax = y.max()
    fig = make_subplots(rows=1, cols=2, column_widths=[0.45, 0.55], subplot_titles=("collar", "energy (J), datum at A"))
    def data(i):
        yy = y[idx[i]]; return [go.Scatter(x=[-d, 0], y=[0, -yy]), go.Scatter(x=[0], y=[-yy]), go.Bar(x=["T", "V_g", "V_e", "total"], y=[T[idx[i]], Vg[idx[i]], Ve[idx[i]], T[idx[i]] + Vg[idx[i]] + Ve[idx[i]]])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], line=dict(color=RED, width=2, dash="dot"), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(d0[1], mode="markers", marker=dict(size=18, symbol="square", color=NAVY), showlegend=False), 1, 1)
    fig.add_trace(go.Bar(d0[2], marker_color=[BLUE, GREEN, RED, GREY], showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=[0, 0], y=[0.1, -ymax - 0.1], line=dict(color="#999", width=6), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[-d], y=[0], mode="markers", marker=dict(size=10, color="black"), showlegend=False), 1, 1)
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2], layout=go.Layout(title_text=f"t = {t[idx[i]]:.3f} s   fallen {y[idx[i]]:.3f} m   v = {v[idx[i]]:.3f} m/s")) for i in range(len(idx))]
    lim = max(d, ymax) + 0.15
    fig.update_xaxes(range=[-d - 0.1, 0.3], row=1, col=1); fig.update_yaxes(range=[-lim, 0.2], scaleanchor="x", row=1, col=1)
    E = max(abs(Vg).max(), Ve.max(), T.max()); fig.update_yaxes(range=[-1.1*E, 1.1*E], row=1, col=2)
    fig.update_layout(height=470, title_text="released from rest at A, level with the anchor", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    st.caption(f"The collar falls {ymax:.3f} m before it stops and turns back. The grey 'total' bar stays at zero: energy is conserved.")
