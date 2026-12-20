import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go

setup()
st.title("T08 · Simulate")
st.caption("Press ▶ to animate. Red arrows are velocities; the gold point is the instantaneous centre.")
sim = st.radio("Simulation", ["Slider-crank", "Rolling wheel", "Planetary gear"], horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=50):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim == "Slider-crank":
    c = st.columns(2); r = c[0].slider("crank r (mm)", 20, 200, 75, 5); l = c[1].slider("rod l (mm)", 100, 800, 250, 10)
    if l <= r:
        st.warning("The rod must be longer than the crank."); st.stop()
    frames = []
    for th in np.radians(np.arange(0, 360, 6)):
        A = np.array([r*np.cos(th), r*np.sin(th)]); xb = A[0] + np.sqrt(l**2 - A[1]**2)
        I = np.array([xb, xb*np.tan(th)]) if abs(np.cos(th)) > 0.05 else None
        data = [go.Scatter(x=[0, A[0], xb], y=[0, A[1], 0], mode="lines+markers", line=dict(color=NAVY, width=5)),
                go.Scatter(x=[xb - 0.15*l, xb + 0.15*l, xb + 0.15*l, xb - 0.15*l, xb - 0.15*l], y=[-0.06*l, -0.06*l, 0.06*l, 0.06*l, -0.06*l], fill="toself", fillcolor="#999", line=dict(color="black"), mode="lines")]
        data.append(go.Scatter(x=[I[0]] if I is not None and abs(I[1]) < 3*l else [None], y=[I[1]] if I is not None and abs(I[1]) < 3*l else [None], mode="markers", marker=dict(size=12, color="#B8860B")))
        frames.append(go.Frame(data=data))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=380, showlegend=False, xaxis=dict(range=[-1.3*r, r + 1.3*l]), yaxis=dict(range=[-1.5*l, 1.5*l], scaleanchor="x"), updatemenus=play_buttons(), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.caption("The IC of the rod (gold) is where line OA meets the vertical through B. At θ = 90° and 270° it runs off to infinity: the rod translates and ω_AB = 0.")

elif sim == "Rolling wheel":
    c = st.columns(2); R = c[0].slider("radius (m)", 0.2, 1.5, 0.6, 0.05); f = c[1].slider("tracked point at r/R", 0.0, 1.4, 1.0, 0.05)
    frames = []; trail_x, trail_y = [], []
    for ph in np.linspace(0, 4*np.pi, 80):
        xg = R*ph; P = np.array([xg - f*R*np.sin(ph), R - f*R*np.cos(ph)]); trail_x.append(P[0]); trail_y.append(P[1])
        circ = np.linspace(0, 2*np.pi, 60)
        frames.append(go.Frame(data=[go.Scatter(x=xg + R*np.cos(circ), y=R + R*np.sin(circ), mode="lines", line=dict(color="black")),
                                     go.Scatter(x=list(trail_x), y=list(trail_y), mode="lines", line=dict(color=NAVY, width=2)),
                                     go.Scatter(x=[P[0]], y=[P[1]], mode="markers", marker=dict(size=12, color=RED)),
                                     go.Scatter(x=[xg], y=[0], mode="markers", marker=dict(size=10, color="#B8860B"))]))
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=300, showlegend=False, xaxis=dict(range=[-1.5*R, 4*np.pi*R + 1.5*R]), yaxis=dict(range=[-0.3*R, 2.6*R], scaleanchor="x"), updatemenus=play_buttons(), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.caption("f = 1: a cycloid with cusps where the point touches the ground (v = 0 there). f < 1: a smooth curve; f > 1 (a flanged railway wheel): loops, moving backwards at the bottom.")

else:
    c = st.columns(2); Rs = c[0].slider("sun radius (mm)", 50, 600, 300, 10); rp = c[1].slider("planet radius (mm)", 20, 300, 100, 5)
    frames = []; circ = np.linspace(0, 2*np.pi, 60)
    for ph in np.linspace(0, 2*np.pi, 72):
        Ac = (Rs + rp)*np.array([np.cos(ph), np.sin(ph)]); spin = ph*(Rs + rp)/rp
        mark = Ac + rp*np.array([np.cos(spin + np.pi + ph*0), np.sin(spin + np.pi)])
        Pc = Rs*np.array([np.cos(ph), np.sin(ph)])
        frames.append(go.Frame(data=[go.Scatter(x=Rs*np.cos(circ), y=Rs*np.sin(circ), fill="toself", fillcolor="#CCC", line=dict(color="black"), mode="lines"),
                                     go.Scatter(x=Ac[0] + rp*np.cos(circ), y=Ac[1] + rp*np.sin(circ), fill="toself", fillcolor="#DDE6F0", line=dict(color="black"), mode="lines"),
                                     go.Scatter(x=[0, Ac[0], mark[0]], y=[0, Ac[1], mark[1]], mode="lines+markers", line=dict(color=NAVY, width=3)),
                                     go.Scatter(x=[Pc[0]], y=[Pc[1]], mode="markers", marker=dict(size=10, color="#B8860B"))]))
    lim = Rs + 2.3*rp
    fig = go.Figure(data=frames[0].data, frames=frames)
    fig.update_layout(height=420, showlegend=False, xaxis=dict(range=[-lim, lim]), yaxis=dict(range=[-lim, lim], scaleanchor="x"), updatemenus=play_buttons(dur=60), margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"\omega_{{planet}} = \omega_{{arm}}\frac{{R + r}}{{r}} = {(Rs + rp)/rp:.2f}\,\omega_{{arm}};\quad \text{{relative to the arm: }} {Rs/rp:.2f}\,\omega_{{arm}}")
    st.caption("Count the planet's turns per trip round the sun: (R + r)/r, not R/r — the classic coin-rotation paradox.")
