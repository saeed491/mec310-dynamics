import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go

setup()
st.title("T07 · Simulate")
st.caption("Press ▶ to animate. Watch the gold mass centre: internal forces cannot change its motion.")
G = 9.81
sim = st.radio("Simulation", ["Burst shell", "Walking on a barge"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=50):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim.startswith("Burst"):
    c = st.columns(4); mA = c[0].slider("m_A (kg) of 30", 2, 28, 10); vx = c[1].slider("A: v_x (m/s)", -200, 300, 0, 10); vy = c[2].slider("A: v_y (m/s)", -100, 200, 100, 10)
    H = 400.0; M = 30.0; V = np.array([200.0, 0.0]); vA = np.array([vx, vy], float); mB = M - mA; vB = (M*V - mA*vA)/mB
    def land(v): return (v[1] + np.sqrt(v[1]**2 + 2*G*H))/G
    T = min(land(vA), land(vB)); ts = np.linspace(0, T, 60)
    pos = lambda v, t: (v[0]*t, H + v[1]*t - 0.5*G*t**2)
    frames = []
    for t in ts:
        xa, ya = pos(vA, t); xb, yb = pos(vB, t); xg, yg = (mA*xa + mB*xb)/M, (mA*ya + mB*yb)/M
        frames.append(go.Frame(data=[go.Scatter(x=[xa], y=[ya], mode="markers", marker=dict(size=12, color=BLUE)), go.Scatter(x=[xb], y=[yb], mode="markers", marker=dict(size=14, color=RED)),
                                     go.Scatter(x=[xg], y=[yg], mode="markers", marker=dict(size=16, color="#B8860B", symbol="cross"))]))
    tg = np.linspace(0, land(V), 100); xg_, yg_ = pos(V, tg)
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.add_trace(go.Scatter(x=xg_, y=yg_, mode="lines", line=dict(color="#B8860B", dash="dot"), name="unburst path"))
    allx = [pos(vA, T)[0], pos(vB, T)[0], 0, xg_[-1]]
    fig.update_layout(height=420, showlegend=False, xaxis=dict(range=[min(allx) - 50, max(allx) + 50], title="x (m)"), yaxis=dict(range=[0, max(H + 50, H + max(vA[1], vB[1], 0)**2/(2*G) + 20)], title="y (m)"),
                      updatemenus=play_buttons(), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"\mathbf v_B = ({vB[0]:.1f},\ {vB[1]:.1f})\ \mathrm{{m/s}};\quad \Delta T = {(0.5*mA*vA@vA + 0.5*mB*vB@vB - 0.5*M*V@V)/1000:.1f}\ \mathrm{{kJ}}")

else:
    c = st.columns(3); mp = c[0].slider("person (kg)", 40, 200, 80, 5); mb = c[1].slider("barge (kg)", 50, 2000, 400, 25); s = c[2].slider("walk on the barge (m)", 1.0, 10.0, 6.0, 0.5)
    frames = []
    for k in np.linspace(0, 1, 40):
        w = k*s; xb = -mp*w/(mp + mb); xp = w + xb
        frames.append(go.Frame(data=[go.Scatter(x=[xb, xb + 10, xb + 10.6, xb - 0.6, xb], y=[0, 0, 0.8, 0.8, 0], fill="toself", fillcolor="#7F8C8D", line=dict(color="black"), mode="lines"),
                                     go.Scatter(x=[xp], y=[1.4], mode="markers", marker=dict(size=22, color=RED)),
                                     go.Scatter(x=[(mp*0 + mb*5)/(mp + mb)], y=[0.4], mode="markers", marker=dict(size=16, color="#B8860B", symbol="cross"))]))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=260, showlegend=False, xaxis=dict(range=[-10, 14], title="x relative to the water (m)"), yaxis=dict(range=[-0.5, 2.2], visible=False),
                      updatemenus=play_buttons(dur=80), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"\Delta x_{{barge}} = -\frac{{{mp}({s:g})}}{{{mp + mb}}} = {-mp*s/(mp + mb):.3f}\ \mathrm m;\quad \Delta x_{{person}} = {s - mp*s/(mp + mb):.3f}\ \mathrm m")
