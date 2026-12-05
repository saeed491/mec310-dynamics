import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

setup()
st.title("T02 · Simulate")
st.caption("Press ▶ to animate. Every number on screen comes from the same equations as the lecture notes.")

sim = st.radio("Simulation", ["Truck overtaking (relative motion)", "Crane hoist (dependent motion)", "Stone from a quay wall (free fall)"],
               horizontal=True, label_visibility="collapsed")


def play_buttons(y=1.12, dur=60):
    return [dict(type="buttons", x=0, y=y, xanchor="left", buttons=[
        dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=dur, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
        dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])]


if sim.startswith("Truck"):
    c = st.columns(3)
    aA = c[0].number_input("a_A (m/s²)", value=1.2, min_value=0.1, step=0.1); vB = c[1].number_input("v_B (m/s)", value=8.0, min_value=0.0, step=0.5)
    d = c[2].number_input("B starts ahead by (m)", value=60.0, min_value=0.0, step=5.0)
    tc = (vB + np.sqrt(vB**2 + 2*aA*d))/aA; T = 1.15*tc; N = 90; t = np.linspace(0, T, N)
    xA = 0.5*aA*t**2; xB = d + vB*t; X = max(xA.max(), xB.max())*1.05
    fig = make_subplots(rows=2, cols=1, row_heights=[0.35, 0.65], vertical_spacing=0.12, subplot_titles=("road", "gap x_B/A = x_B − x_A"))
    fig.add_trace(go.Scatter(x=[0, X], y=[0, 0], mode="lines", line=dict(color="black"), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[xA[0]], y=[0.2], mode="markers+text", text=["A"], textfont=dict(color="white"), marker=dict(size=28, symbol="square", color=BLUE), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[xB[0]], y=[-0.2], mode="markers+text", text=["B"], textfont=dict(color="white"), marker=dict(size=28, symbol="square", color=RED), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=t, y=xB - xA, line=dict(color="#CCCCCC"), showlegend=False), 2, 1)
    fig.add_trace(go.Scatter(x=[t[0]], y=[(xB - xA)[0]], line=dict(color=NAVY, width=3), showlegend=False), 2, 1)
    fig.add_hline(y=0, line=dict(color=GREY), row=2, col=1)
    fig.frames = [go.Frame(name=str(i), data=[go.Scatter(x=[0, X], y=[0, 0]), go.Scatter(x=[xA[i]], y=[0.2]), go.Scatter(x=[xB[i]], y=[-0.2]),
                                              go.Scatter(x=t, y=xB - xA), go.Scatter(x=t[:i+1], y=(xB - xA)[:i+1])],
                           layout=go.Layout(title_text=f"t = {t[i]:.1f} s   gap = {xB[i]-xA[i]:.1f} m   v_B/A = {vB - aA*t[i]:.2f} m/s")) for i in range(N)]
    fig.update_layout(height=520, title_text="t = 0.0 s", updatemenus=play_buttons(), margin=dict(l=20, r=20, t=70, b=20))
    fig.update_yaxes(visible=False, range=[-0.7, 0.7], row=1, col=1); fig.update_xaxes(range=[0, X], title="x (m)", row=1, col=1)
    fig.update_xaxes(title="t (s)", range=[0, T], row=2, col=1); fig.update_yaxes(title="m", row=2, col=1)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3); k1.metric("A overtakes at", f"{tc:.2f} s"); k2.metric("where", f"{0.5*aA*tc**2:.1f} m"); k3.metric("largest gap", f"{d + vB**2/(2*aA):.1f} m", f"at {vB/aA:.2f} s")

elif sim.startswith("Crane"):
    c = st.columns(3)
    n = c[0].slider("Rope parts n", 1, 4, 2); acc = c[1].number_input("Rope acceleration s̈ (m/s²)", value=0.6, min_value=0.05, step=0.05); T = c[2].number_input("Duration (s)", value=6.0, min_value=1.0, step=0.5)
    N = 80; t = np.linspace(0, T, N); s = 0.5*acc*t**2; rise = s/n; H = 12.0
    yb = H - 8 + rise                                    # container top height (m)
    fig = make_subplots(rows=1, cols=2, column_widths=[0.4, 0.6], subplot_titles=("crane", "rope reeled in vs container rise"))
    def scene(i):
        y = yb[i]; xs = np.linspace(-0.6, 0.6, n) if n > 1 else np.array([0.0])
        ropes_x, ropes_y = [], []
        for xx in xs:
            ropes_x += [xx, xx, None]; ropes_y += [H, y + 1.2, None]
        return ropes_x, ropes_y, y
    rx, ry, y0 = scene(0)
    fig.add_trace(go.Scatter(x=[-2, 2], y=[H, H], mode="lines", line=dict(color="#888", width=8), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=rx, y=ry, mode="lines", line=dict(color="black", width=2), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[0], y=[y0 + 0.5], mode="markers", marker=dict(size=46, symbol="square", color="#DCE6F2", line=dict(color=NAVY, width=2)), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=t, y=s, line=dict(color="#CCCCCC"), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=[t[0]], y=[s[0]], line=dict(color=GREEN, width=3), name="rope s"), 1, 2)
    fig.add_trace(go.Scatter(x=[t[0]], y=[rise[0]], line=dict(color=BLUE, width=3), name="container rise"), 1, 2)
    frames = []
    for i in range(N):
        rx, ry, y = scene(i)
        frames.append(go.Frame(name=str(i), data=[go.Scatter(x=[-2, 2], y=[H, H]), go.Scatter(x=rx, y=ry), go.Scatter(x=[0], y=[y + 0.5]),
                                                   go.Scatter(x=t, y=s), go.Scatter(x=t[:i+1], y=s[:i+1]), go.Scatter(x=t[:i+1], y=rise[:i+1])],
                               layout=go.Layout(title_text=f"t = {t[i]:.1f} s   rope speed {acc*t[i]:.2f} m/s   container {acc*t[i]/n:.2f} m/s up")))
    fig.frames = frames
    fig.update_layout(height=460, title_text="t = 0.0 s", updatemenus=play_buttons(1.15), margin=dict(l=20, r=20, t=70, b=20), legend=dict(x=0.45, y=1))
    fig.update_xaxes(visible=False, range=[-3, 3], row=1, col=1); fig.update_yaxes(range=[0, H + 1], title="height (m)", row=1, col=1)
    fig.update_xaxes(title="t (s)", row=1, col=2); fig.update_yaxes(title="m", row=1, col=2)
    st.plotly_chart(fig, width="stretch")
    st.latex(rf"{n}\,y_B + s = \text{{const}} \;\Rightarrow\; v_B = -\dot s/{n},\quad a_B = -\ddot s/{n} = -{acc/n:.3f}\ \mathrm{{m/s^2}}")

else:
    c = st.columns(2); h = c[0].number_input("Wall height h (m)", value=10.0, min_value=0.0); v0 = c[1].number_input("Thrown up at v₀ (m/s)", value=15.0)
    g = 9.81; th = (v0 + np.sqrt(v0**2 + 2*g*h))/g; N = 80; t = np.linspace(0, th, N); y = h + v0*t - 0.5*g*t**2; v = v0 - g*t
    ymax = max(h, h + max(v0, 0)**2/(2*g))
    fig = make_subplots(rows=1, cols=2, column_widths=[0.3, 0.7], subplot_titles=("stone", "y(t) and v(t)"), specs=[[{}, {"secondary_y": True}]])
    fig.add_trace(go.Scatter(x=[-0.5, 0.5], y=[0, 0], mode="lines", line=dict(color=BLUE, width=6), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[0], y=[y[0]], mode="markers", marker=dict(size=16, color=GREY), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=t, y=y, line=dict(color="#CCCCCC"), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=[t[0]], y=[y[0]], line=dict(color=NAVY, width=3), name="y (m)"), 1, 2)
    fig.add_trace(go.Scatter(x=[t[0]], y=[v[0]], line=dict(color=RED, width=2, dash="dot"), name="v (m/s)"), 1, 2, secondary_y=True)
    fig.frames = [go.Frame(name=str(i), data=[go.Scatter(x=[-0.5, 0.5], y=[0, 0]), go.Scatter(x=[0], y=[y[i]]), go.Scatter(x=t, y=y),
                                              go.Scatter(x=t[:i+1], y=y[:i+1]), go.Scatter(x=t[:i+1], y=v[:i+1])],
                           layout=go.Layout(title_text=f"t = {t[i]:.2f} s   y = {y[i]:.2f} m   v = {v[i]:.2f} m/s")) for i in range(N)]
    fig.update_layout(height=440, title_text="t = 0.00 s", updatemenus=play_buttons(1.15, 50), margin=dict(l=20, r=20, t=70, b=20))
    fig.update_xaxes(visible=False, range=[-1, 1], row=1, col=1); fig.update_yaxes(range=[-1, ymax*1.1 + 1], title="y (m)", row=1, col=1)
    fig.update_xaxes(title="t (s)", range=[0, th], row=1, col=2); fig.update_yaxes(range=[-1, ymax*1.1 + 1], row=1, col=2)
    fig.update_yaxes(range=[v.min()*1.1 - 1, max(v0, 0)*1.1 + 1], secondary_y=True, row=1, col=2)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3); k1.metric("Maximum height", f"{ymax:.2f} m"); k2.metric("Hits the water at", f"{th:.3f} s"); k3.metric("Impact speed", f"{abs(v[-1]):.2f} m/s")
