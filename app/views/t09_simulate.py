import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from scipy.integrate import solve_ivp

setup()
st.title("T09 · Simulate")
st.caption("Press ▶ to animate.")
G = 9.81
sim = st.radio("Simulation", ["Race down a ramp", "Falling hatch cover", "Reel and weight"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=50):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim.startswith("Race"):
    th = st.slider("slope (deg)", 2, 40, 15); L = 10.0; t_ = np.radians(th)
    racers = {"frictionless block": 0.0, "solid sphere": 0.4, "solid cylinder": 0.5, "thin pipe": 1.0}; cols = ["#555", "#2D6A1F", NAVY, RED]
    acc = {k: G*np.sin(t_)/(1 + c) for k, c in racers.items()}; T = np.sqrt(2*L/min(acc.values())); ts = np.linspace(0, T, 50)
    frames = []
    for t in ts:
        data = []
        for (k, a), col, j in zip(acc.items(), cols, range(4)):
            s = min(0.5*a*t**2, L); data.append(go.Scatter(x=[s], y=[j], mode="markers+text", text=[k], textposition="top center", marker=dict(size=18, color=col)))
        frames.append(go.Frame(data=data))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=320, showlegend=False, xaxis=dict(range=[-0.5, L + 1], title="distance down the ramp (m)"), yaxis=dict(range=[-0.7, 3.8], visible=False), updatemenus=play_buttons(), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.markdown(" · ".join(f"**{k}**: {a:.3f} m/s², {np.sqrt(2*L/a):.2f} s" for k, a in acc.items()))
    st.caption("Shape alone decides the order (no slipping assumed): mass and radius cancel.")

elif sim.startswith("Falling"):
    c = st.columns(2); b = c[0].slider("width b (m)", 0.5, 8.0, 3.0, 0.1); m = c[1].slider("mass (kg)", 100, 5000, 900, 50)
    IO = m*b**2/3
    def vertical(t, y): return y[0] - np.pi/2
    vertical.terminal = True
    sol = solve_ivp(lambda t, y: [y[1], m*G*(b/2)*np.cos(y[0])/IO], [0, 20], [0, 0], max_step=0.01, events=vertical)
    ths = sol.y[0]; idx = np.linspace(0, len(ths) - 1, 40).astype(int)
    frames = [go.Frame(data=[go.Scatter(x=[0, b*np.cos(ths[i])], y=[0, -b*np.sin(ths[i])], mode="lines+markers", line=dict(color=BLUE, width=8))]) for i in idx]
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=380, showlegend=False, xaxis=dict(range=[-0.5, b + 0.5]), yaxis=dict(range=[-b - 0.5, 0.5], scaleanchor="x"), updatemenus=play_buttons(dur=40), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"t_{{fall}} = {sol.t[-1]:.2f}\ \mathrm s;\quad \omega_{{90^\circ}} = \sqrt{{3g/b}} = {np.sqrt(3*G/b):.3f}\ \mathrm{{rad/s}};\quad R: 0.25\,mg \to 2.5\,mg")

else:
    c = st.columns(3); M = c[0].slider("reel mass (kg)", 20, 1000, 200, 10); mw = c[1].slider("weight (kg)", 1, 300, 50, 1); r = c[2].slider("reel radius (m)", 0.1, 1.0, 0.5, 0.05)
    ab = mw*G/(0.75*M + 2*mw); T = 0.75*M*ab; F = T - 0.5*M*ab
    ts = np.linspace(0, 2.0, 50); frames = []
    for t in ts:
        x = 0.5*ab*t**2; ph = x/r; drop = 2*x
        circ = np.linspace(0, 2*np.pi, 40)
        frames.append(go.Frame(data=[go.Scatter(x=x + r*np.cos(circ), y=r + r*np.sin(circ), mode="lines", line=dict(color="black")),
                                     go.Scatter(x=[x, x + r*np.sin(-ph)], y=[r, r + r*np.cos(-ph)], mode="lines", line=dict(color=RED, width=3)),
                                     go.Scatter(x=[x, 6], y=[2*r, 2*r], mode="lines", line=dict(color="#8B5A2B")),
                                     go.Scatter(x=[6.2, 6.2], y=[2*r, 2*r - 0.8 - drop], mode="lines", line=dict(color="#8B5A2B")),
                                     go.Scatter(x=[6.2], y=[2*r - 0.8 - drop], mode="markers", marker=dict(size=20, color=NAVY, symbol="square"))]))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=360, showlegend=False, xaxis=dict(range=[-1, 7]), yaxis=dict(range=[min(-4*ab - 1, -1), 2*r + 0.5], scaleanchor="x"), updatemenus=play_buttons(), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"\bar a = {ab:.3f};\ a_w = 2\bar a = {2*ab:.3f}\ \mathrm{{m/s^2}};\ T = {T:.1f}\ \mathrm N;\ F = {F:.1f}\ \mathrm N\ \text{{forwards}}")
    st.caption("The rope leaves the top of the reel, which moves at twice the speed of the centre (Topic 08).")
