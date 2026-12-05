import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np, sympy as sp
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from mec310dyn import t as T, kinematics_from_x, reversal_times

setup("T01 Simulate", "🎬")
st.title("T01 · Simulate")
st.caption("Press ▶ and watch the particle move while its x–t, v–t and a–t curves draw themselves. Reversals are marked in green.")

sim = st.radio("Simulation", ["Particle on a line, x(t)", "Crane lowering a load"], horizontal=True, label_visibility="collapsed")

if sim.startswith("Particle"):
    c = st.columns(5)
    c3 = c[0].number_input("c₃", value=2.0); c2 = c[1].number_input("c₂", value=-15.0); c1 = c[2].number_input("c₁", value=24.0); c0 = c[3].number_input("c₀", value=4.0); tf = c[4].number_input("t_end (s)", value=5.0, min_value=0.5)
    x = c3*T**3 + c2*T**2 + c1*T + c0; v, a = kinematics_from_x(x); roots = reversal_times(x, 0, tf)
    fx, fv, fa = (sp.lambdify(T, e, "numpy") for e in (x, v, a))
    N = 80; tt = np.linspace(0, tf, N); xs, vs, as_ = (np.broadcast_to(f(tt), tt.shape).astype(float) for f in (fx, fv, fa))
    xr = [xs.min() - 0.1*np.ptp(xs) - 1, xs.max() + 0.1*np.ptp(xs) + 1]
    fig = make_subplots(rows=4, cols=1, row_heights=[0.16, 0.28, 0.28, 0.28], shared_xaxes=False, vertical_spacing=0.07,
                        subplot_titles=("particle on the x-axis", "x–t", "v–t", "a–t"))
    fig.add_trace(go.Scatter(x=xr, y=[0, 0], mode="lines", line=dict(color="black", width=2), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[xs[0]], y=[0], mode="markers", marker=dict(size=18, color=BLUE), showlegend=False), 1, 1)
    for r, (ys, col) in enumerate(zip([xs, vs, as_], [NAVY, BLUE, RED]), start=2):
        fig.add_trace(go.Scatter(x=tt, y=ys, mode="lines", line=dict(color="#CCCCCC", width=1), showlegend=False), r, 1)
        fig.add_trace(go.Scatter(x=[tt[0]], y=[ys[0]], mode="lines", line=dict(color=col, width=3), showlegend=False), r, 1)
        fig.add_trace(go.Scatter(x=[tt[0]], y=[ys[0]], mode="markers", marker=dict(size=9, color=col), showlegend=False), r, 1)
        for rt in roots: fig.add_vline(x=rt, line=dict(color=GREEN, dash="dash", width=1), row=r, col=1)
    frames = []
    for i in range(N):
        frames.append(go.Frame(name=str(i), data=[
            go.Scatter(x=xr, y=[0, 0]), go.Scatter(x=[xs[i]], y=[0]),
            go.Scatter(x=tt, y=xs), go.Scatter(x=tt[:i+1], y=xs[:i+1]), go.Scatter(x=[tt[i]], y=[xs[i]]),
            go.Scatter(x=tt, y=vs), go.Scatter(x=tt[:i+1], y=vs[:i+1]), go.Scatter(x=[tt[i]], y=[vs[i]]),
            go.Scatter(x=tt, y=as_), go.Scatter(x=tt[:i+1], y=as_[:i+1]), go.Scatter(x=[tt[i]], y=[as_[i]])],
            layout=go.Layout(title_text=f"t = {tt[i]:.2f} s   x = {xs[i]:.2f} m   v = {vs[i]:.2f} m/s   a = {as_[i]:.2f} m/s²")))
    fig.frames = frames
    fig.update_layout(height=820, margin=dict(l=20, r=20, t=60, b=20), title_text=f"t = 0.00 s",
        updatemenus=[dict(type="buttons", x=0, y=1.08, xanchor="left", buttons=[
            dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=60, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
            dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])],
        sliders=[dict(steps=[dict(method="animate", args=[[str(i)], dict(mode="immediate", frame=dict(duration=0, redraw=True))], label=f"{tt[i]:.1f}") for i in range(0, N, 4)], x=0.1, len=0.9, currentvalue=dict(prefix="t = ", suffix=" s"))])
    fig.update_xaxes(range=xr, title="x (m)", row=1, col=1); fig.update_yaxes(visible=False, range=[-1, 1], row=1, col=1)
    for r, lab in zip([2, 3, 4], ["x (m)", "v (m/s)", "a (m/s²)"]):
        fig.update_xaxes(range=[0, tf], row=r, col=1); fig.update_yaxes(title=lab, row=r, col=1)
    fig.update_xaxes(title="t (s)", row=4, col=1)
    st.plotly_chart(fig, width="stretch")
    st.caption(f"Reversals at t = {', '.join(f'{r:.2f}' for r in roots) or 'none'} s. Watch: the blue dot stops and turns exactly where the x–t slope is zero.")

else:
    st.markdown("A crane lowers a load: accelerates down for t₁, constant speed until t₂, decelerates to rest at t₃ (Assignment 1, Problem 2). Watch the tension gauge.")
    c = st.columns(5)
    m = c[0].number_input("m (kg)", value=15000.0, step=500.0); a1 = c[1].number_input("a₁ down (m/s²)", value=0.8); t1 = c[2].number_input("t₁ (s)", value=2.0, min_value=0.1); t2 = c[3].number_input("t₂ (s)", value=8.0, min_value=0.2); t3 = c[4].number_input("t₃ (s)", value=10.0, min_value=0.3)
    g = 9.81; N = 100; tt = np.linspace(0, t3, N)
    vmax = a1 * t1; a3 = vmax / max(t3 - t2, 1e-6)
    acc = np.where(tt < t1, -a1, np.where(tt < t2, 0.0, a3))            # up positive
    vel = np.where(tt < t1, -a1*tt, np.where(tt < t2, -vmax, -vmax + a3*(tt - t2)))
    y = np.concatenate([[0], np.cumsum((vel[1:] + vel[:-1]) / 2 * np.diff(tt))])
    Tn = m * (g + acc)
    fig = make_subplots(rows=1, cols=3, column_widths=[0.25, 0.4, 0.35], subplot_titles=("load", "cable tension T (kN)", "v (m/s, up +)"))
    fig.add_trace(go.Scatter(x=[0, 0], y=[0, y[0]], mode="lines", line=dict(color="black", width=2), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=[0], y=[y[0]], mode="markers", marker=dict(size=40, symbol="square", color="#DCE6F2", line=dict(color=NAVY, width=2)), showlegend=False), 1, 1)
    fig.add_trace(go.Scatter(x=tt, y=Tn/1e3, line=dict(color="#CCCCCC"), showlegend=False), 1, 2)
    fig.add_trace(go.Scatter(x=[tt[0]], y=[Tn[0]/1e3], line=dict(color=BLUE, width=3), showlegend=False), 1, 2)
    fig.add_hline(y=m*g/1e3, line=dict(color=RED, dash="dot"), annotation_text="W = mg", row=1, col=2)
    fig.add_trace(go.Scatter(x=tt, y=vel, line=dict(color="#CCCCCC"), showlegend=False), 1, 3)
    fig.add_trace(go.Scatter(x=[tt[0]], y=[vel[0]], line=dict(color=NAVY, width=3), showlegend=False), 1, 3)
    fig.frames = [go.Frame(name=str(i), data=[go.Scatter(x=[0, 0], y=[0, y[i]]), go.Scatter(x=[0], y=[y[i]]), go.Scatter(x=tt, y=Tn/1e3),
                                              go.Scatter(x=tt[:i+1], y=Tn[:i+1]/1e3), go.Scatter(x=tt, y=vel), go.Scatter(x=tt[:i+1], y=vel[:i+1])],
                           layout=go.Layout(title_text=f"t = {tt[i]:.1f} s   T = {Tn[i]/1e3:.1f} kN   v = {vel[i]:.2f} m/s")) for i in range(N)]
    fig.update_layout(height=430, margin=dict(l=20, r=20, t=60, b=20), title_text="t = 0.0 s",
        updatemenus=[dict(type="buttons", x=0, y=1.15, xanchor="left", buttons=[
            dict(label="▶ Play", method="animate", args=[None, dict(frame=dict(duration=50, redraw=True), fromcurrent=True, transition=dict(duration=0))]),
            dict(label="⏸ Pause", method="animate", args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])])])
    fig.update_xaxes(visible=False, range=[-1, 1], row=1, col=1); fig.update_yaxes(title="height (m)", range=[y.min() - 1, 1], row=1, col=1)
    fig.update_xaxes(title="t (s)", row=1, col=2); fig.update_xaxes(title="t (s)", row=1, col=3)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("T while speeding up (down)", f"{m*(g-a1)/1e3:.1f} kN"); k2.metric("T at constant speed", f"{m*g/1e3:.1f} kN"); k3.metric("T while stopping", f"{m*(g+a3)/1e3:.1f} kN"); k4.metric("Total lowered", f"{-y[-1]:.2f} m")
    st.caption("Stopping the load is the critical case: T exceeds the weight. That is why crane cables are rated with a dynamic factor.")
