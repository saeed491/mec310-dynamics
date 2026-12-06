import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import direct_impact, oblique_impact

setup()
st.title("T06 · Simulate")
st.caption("Press ▶ to animate. Watch the momentum bar stay constant while the kinetic-energy bar drops at the impact.")
G = 9.81

sim = st.radio("Simulation", ["Two wagons colliding", "Oblique impact of two discs", "Bouncing ball"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=50):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim.startswith("Two"):
    c = st.columns(5); mA = c[0].number_input("m_A (t)", value=20.0, min_value=0.1); vA = c[1].number_input("v_A (m/s)", value=2.0)
    mB = c[2].number_input("m_B (t)", value=15.0, min_value=0.1); vB = c[3].number_input("v_B (m/s)", value=0.0); e = c[4].number_input("e", value=0.4, min_value=0.0, max_value=1.0)
    if vA <= vB:
        st.info("A must be faster than B (v_A > v_B) for them to collide."); st.stop()
    r = direct_impact(mA*1000, vA, mB*1000, vB, e); L = 6.0; gap0 = 4.0
    t_hit = gap0/(vA - vB); T = 2*t_hit + 2; t = np.linspace(0, T, 80)
    xA = np.where(t < t_hit, vA*t, vA*t_hit + r["vA2"]*(t - t_hit)); xB = np.where(t < t_hit, L + gap0 + vB*t, L + gap0 + vB*t_hit + r["vB2"]*(t - t_hit))
    VA = np.where(t < t_hit, vA, r["vA2"]); VB = np.where(t < t_hit, vB, r["vB2"])
    P = mA*VA + mB*VB; K = 0.5*mA*VA**2 + 0.5*mB*VB**2
    fig = make_subplots(rows=2, cols=1, row_heights=[0.55, 0.45], vertical_spacing=0.12, subplot_titles=("track", "momentum (t·m/s) and kinetic energy (kJ)"))
    def data(i):
        return [go.Scatter(x=[xA[i], xA[i] + L, xA[i] + L, xA[i], xA[i]], y=[0.2, 0.2, 1.2, 1.2, 0.2]), go.Scatter(x=[xB[i], xB[i] + L, xB[i] + L, xB[i], xB[i]], y=[0.2, 0.2, 1.2, 1.2, 0.2]),
                go.Bar(x=["momentum", "kinetic energy"], y=[P[i], K[i]])]
    d0 = data(0)
    fig.add_trace(go.Scatter(d0[0], fill="toself", fillcolor=BLUE, line=dict(color="black"), name="A"), 1, 1)
    fig.add_trace(go.Scatter(d0[1], fill="toself", fillcolor="#B8860B", line=dict(color="black"), name="B"), 1, 1)
    fig.add_trace(go.Bar(d0[2], marker_color=[NAVY, RED], showlegend=False), 2, 1)
    xmax = max(xA.max(), xB.max()) + L + 1; xmin = min(xA.min(), 0) - 1
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2], layout=go.Layout(title_text=f"t = {t[i]:.2f} s   v_A = {VA[i]:+.2f}   v_B = {VB[i]:+.2f} m/s")) for i in range(len(t))]
    fig.update_xaxes(range=[xmin, xmax], row=1, col=1); fig.update_yaxes(range=[0, 1.6], showticklabels=False, row=1, col=1); fig.update_yaxes(range=[0, max(P.max(), K.max())*1.15], row=2, col=1)
    fig.update_layout(height=520, title_text="press ▶", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(4); k[0].metric("v_A'", f"{r['vA2']:+.3f} m/s"); k[1].metric("v_B'", f"{r['vB2']:+.3f} m/s"); k[2].metric("energy lost", f"{r['T_loss']/1000:.2f} kJ"); k[3].metric("impulse on B", f"{r['impulse_on_B']/1000:.2f} kN·s")

elif sim.startswith("Oblique"):
    c = st.columns(4); b = c[0].number_input("offset of A's path (0–0.99 × diameter)", value=0.5, min_value=0.0, max_value=0.99); v = c[1].number_input("v_A (m/s)", value=4.0, min_value=0.1)
    ratio = c[2].number_input("m_B / m_A", value=1.0, min_value=0.1); e = c[3].number_input("e", value=0.8, min_value=0.0, max_value=1.0)
    R = 0.5; D = 2*R; phi = np.arcsin(b)                     # angle between v_A and the line of impact
    B0 = np.array([0.0, 0.0]); y0 = b*D; A_hit = np.array([-np.sqrt(D**2 - y0**2), y0]); nAB = (B0 - A_hit)/D
    vvec = np.array([v, 0.0]); An = vvec @ nAB; tpart = vvec - An*nAB
    d = direct_impact(1.0, An, ratio, 0.0, e); vA2 = d["vA2"]*nAB + tpart; vB2 = d["vB2"]*nAB
    r = {"vA2": float(np.linalg.norm(vA2)), "vB2": float(np.linalg.norm(vB2)),
         "between": float(np.degrees(np.arccos(np.clip(vA2 @ vB2/(np.linalg.norm(vA2)*np.linalg.norm(vB2) + 1e-12), -1, 1)))) if np.linalg.norm(vA2) > 1e-9 else 0.0}
    t_hit = 1.5/v; T = t_hit + 2.0/max(v, 0.5); t = np.linspace(0, T, 70)
    A_start = A_hit - np.array([v*t_hit, 0])
    PA = np.array([A_start + np.array([v*tt, 0]) if tt < t_hit else A_hit + vA2*(tt - t_hit) for tt in t]); PB = np.array([B0 if tt < t_hit else B0 + vB2*(tt - t_hit) for tt in t])
    th = np.linspace(0, 2*np.pi, 40)
    def data(i):
        return [go.Scatter(x=PA[i, 0] + R*np.cos(th), y=PA[i, 1] + R*np.sin(th)), go.Scatter(x=PB[i, 0] + R*np.cos(th), y=PB[i, 1] + R*np.sin(th)),
                go.Scatter(x=PA[:i + 1, 0], y=PA[:i + 1, 1]), go.Scatter(x=PB[:i + 1, 0], y=PB[:i + 1, 1])]
    d0 = data(0)
    fig = go.Figure([go.Scatter(d0[0], fill="toself", fillcolor=BLUE, line=dict(color="black"), name="A"), go.Scatter(d0[1], fill="toself", fillcolor="#B8860B", line=dict(color="black"), name="B"),
                     go.Scatter(d0[2], line=dict(color=BLUE, dash="dot"), showlegend=False), go.Scatter(d0[3], line=dict(color="#B8860B", dash="dot"), showlegend=False)])
    fig.frames = [go.Frame(name=str(i), data=data(i), traces=[0, 1, 2, 3]) for i in range(len(t))]
    allx = np.concatenate([PA[:, 0], PB[:, 0]]); ally = np.concatenate([PA[:, 1], PB[:, 1]])
    fig.update_layout(height=480, title_text=f"line of impact at {np.degrees(phi):.1f}° to v_A", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=80, b=20),
                      xaxis=dict(range=[allx.min() - 1, allx.max() + 1]), yaxis=dict(range=[ally.min() - 1, ally.max() + 1], scaleanchor="x"))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("v_A'", f"{r['vA2']:.3f} m/s"); k[1].metric("v_B' (along n)", f"{r['vB2']:.3f} m/s"); k[2].metric("angle between paths", f"{r['between']:.1f}°")
    st.caption("Equal masses and e = 1: the paths after impact are always at 90°.")

else:
    c = st.columns(3); h0 = c[0].number_input("drop height (m)", value=2.0, min_value=0.1); e = c[1].number_input("e", value=0.775, min_value=0.05, max_value=0.98)
    vx = c[2].number_input("horizontal speed (m/s)", value=0.8, min_value=0.0)
    ts, ys = [], []; tt0 = 0.0; v = np.sqrt(2*G*h0); tf = np.sqrt(2*h0/G); s = np.linspace(0, tf, 25); ts += list(s); ys += list(h0 - 0.5*G*s**2); tt0 = tf
    for _ in range(10):
        v *= e; T = 2*v/G
        if T < 0.02: break
        s = np.linspace(0, T, max(6, int(40*T))); ts += list(tt0 + s[1:]); ys += list(v*s[1:] - 0.5*G*s[1:]**2); tt0 += T
    ts, ys = np.array(ts), np.array(ys); idx = np.linspace(0, len(ts) - 1, min(120, len(ts))).astype(int); xs = vx*ts
    fig = go.Figure([go.Scatter(x=xs, y=ys, line=dict(color="#DDDDDD"), showlegend=False), go.Scatter(x=[xs[0]], y=[ys[0]], mode="markers", marker=dict(size=18, color=NAVY), showlegend=False)])
    fig.frames = [go.Frame(name=str(i), data=[go.Scatter(x=[xs[j]], y=[ys[j]])], traces=[1], layout=go.Layout(title_text=f"t = {ts[j]:.2f} s")) for i, j in enumerate(idx)]
    fig.add_hline(y=0, line=dict(color="black", width=3))
    fig.update_layout(height=420, title_text="press ▶", updatemenus=play_buttons(dur=40), margin=dict(l=20, r=20, t=80, b=20), xaxis=dict(range=[-0.2, xs.max() + 0.5], title="x (m)"), yaxis=dict(range=[-0.1, h0*1.1], title="height (m)"))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric("first rebound", f"{h0*e**2:.3f} m"); k[1].metric("second rebound", f"{h0*e**4:.3f} m"); k[2].metric("comes to rest at", f"{(1 + e)/(1 - e)*np.sqrt(2*h0/G):.2f} s")
    st.caption("Each rebound height is e² times the previous one: the drop test measures e = √(h₁/h₀).")
