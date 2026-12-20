import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go

setup()
st.title("T10 · Simulate")
st.caption("Press ▶ to animate.")
G = 9.81
sim = st.radio("Simulation", ["Slewing crane", "Pendulum impact"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=50):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim == "Slewing crane":
    c = st.columns(3); I = c[0].slider("crane I (10⁶ kg·m²)", 0.5, 10.0, 2.0, 0.5); m = c[1].slider("load (t)", 1, 60, 20); r2 = c[2].slider("final radius (m)", 3, 30, 15)
    r1, w1 = 30.0, 0.2; H = (I*1e6 + m*1000*r1**2)*w1
    frames = []; ang = 0.0; dt = 0.25
    for k in range(120):
        r = r1 - (r1 - r2)*min(k/60, 1.0); w = H/(I*1e6 + m*1000*r**2); ang += w*dt
        frames.append(go.Frame(data=[go.Scatter(x=[0, 35*np.cos(ang)], y=[0, 35*np.sin(ang)], mode="lines", line=dict(color=NAVY, width=6)),
                                     go.Scatter(x=[r*np.cos(ang)], y=[r*np.sin(ang)], mode="markers", marker=dict(size=16, color=RED, symbol="square"))],
                               layout=go.Layout(title=f"r = {r:.1f} m, ω = {w:.3f} rad/s")))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=430, showlegend=False, xaxis=dict(range=[-38, 38]), yaxis=dict(range=[-38, 38], scaleanchor="x"), updatemenus=play_buttons(dur=60), margin=dict(l=10, r=10, t=50, b=10))
    st.plotly_chart(fig, width="stretch")
    st.caption("Top view. The jib speeds up as the trolley pulls the load in: (I + mr²)ω stays constant.")

else:
    c = st.columns(3); e = c[0].slider("e", 0.0, 1.0, 0.5, 0.05); mk = c[1].slider("block (kg)", 1.0, 30.0, 5.0, 0.5); mb = c[2].slider("bar (kg)", 2.0, 30.0, 10.0, 1.0)
    L = 1.2; IO = mb*L**2/3; w1 = np.sqrt(mb*G*L/IO)
    A = np.array([[IO, mk*L], [-L, 1.0]]); w2, v2 = np.linalg.solve(A, np.array([IO*w1, e*L*w1]))
    frames = []
    th = 0.0; om = 0.0; dt = 0.01                     # θ measured from the vertical, bar starts horizontal (θ = −90°)
    th = -np.pi/2
    while th < 0:                                       # fall
        al = -mb*G*(L/2)*np.sin(th)/IO; om += al*dt; th += om*dt
        frames.append((th, 0.0))
    th = 0.0; om = w2; xb = 0.0
    for k in range(80):                                 # after impact
        al = -mb*G*(L/2)*np.sin(th)/IO; om += al*dt; th += om*dt; xb += v2*dt
        frames.append((th, xb))
    sel = frames[::3]
    fr = [go.Frame(data=[go.Scatter(x=[0, L*np.sin(t)], y=[0, -L*np.cos(t)], mode="lines", line=dict(color=BLUE, width=8)),
                         go.Scatter(x=[0.15 + x], y=[-L + 0.1], mode="markers", marker=dict(size=26, color=RED, symbol="square"))]) for t, x in sel]
    fig = go.Figure(data=fr[0].data, frames=fr)
    fig.update_layout(height=380, showlegend=False, xaxis=dict(range=[-1.4, 3.0]), yaxis=dict(range=[-1.5, 0.3], scaleanchor="x"), updatemenus=play_buttons(dur=30), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"\omega_1 = {w1:.3f}\ \to\ \omega_2 = {w2:.4f}\ \mathrm{{rad/s}};\quad v_2 = {v2:.3f}\ \mathrm{{m/s}}")
