import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import incline_block, banked_curve, simulate_force

setup()
st.title("T04 · Step-by-step solvers")
st.caption("Draw your FBD first, then check each step here. The working follows the lecture notes.")
G = 9.81

tool = st.radio("Solver", ["Block on an incline", "Two connected blocks", "Banked or flat curve", "Vertical circle / pendulum", "Angular momentum", "Any force F(t, x, v)"],
                horizontal=True, label_visibility="collapsed")

if tool.startswith("Block"):
    c = st.columns(6)
    m = c[0].number_input("m (kg)", value=120.0, min_value=0.01); th = c[1].number_input("θ (deg)", value=20.0, min_value=0.0, max_value=89.0)
    mus = c[2].number_input("μs", value=0.30, min_value=0.0); muk = c[3].number_input("μk", value=0.25, min_value=0.0)
    P = c[4].number_input("P (N), up the slope", value=0.0); al = c[5].number_input("P angle above slope (deg)", value=0.0, min_value=-89.0, max_value=89.0)
    try:
        r = incline_block(m, th, mus, muk, P=P, P_angle_deg=al)
    except ValueError as e:
        st.error(str(e)[:1].upper() + str(e)[1:] + "."); st.stop()
    W = m*G; s, c_ = np.sin(np.radians(th)), np.cos(np.radians(th))
    st.markdown("**Step 1 — ΣF_y = 0 (normal to the slope)**")
    st.latex(rf"N = mg\cos\theta - P\sin\alpha = {W:.2f}({c_:.4f}) - {P:g}\sin{al:g}^\circ = {r['N']:.2f}\ \mathrm N")
    st.markdown("**Step 2 — friction needed to hold the block (x up the slope)**")
    st.latex(rf"F_{{needed}} = mg\sin\theta - P\cos\alpha = {r['F_needed']:.2f}\ \mathrm N,\qquad \mu_s N = {mus*r['N']:.2f}\ \mathrm N")
    if not r["slides"]:
        st.success(f"|F_needed| ≤ μs N, so the block **does not move**: friction = {r['friction']:.2f} N, a = 0.")
    else:
        d = "up" if r["a"] > 0 else "down"
        st.markdown(f"**Step 3 — it slides {d}; kinetic friction acts {'down' if d == 'up' else 'up'} the slope**")
        st.latex(rf"m a = P\cos\alpha - mg\sin\theta + F = {-r['F_needed']:.2f} + ({r['friction']:.2f}) \;\Rightarrow\; a = {r['a']:+.4f}\ \mathrm{{m/s^2}}")
        if muk > mus:
            st.warning("μk is larger than μs here, which does not happen for real surfaces. Check your data.")

elif tool.startswith("Two"):
    st.markdown("Block A on a horizontal surface (kinetic friction μk), connected to a hanging block B. With a **movable pulley** on B, a_A = 2a_B.")
    c = st.columns(5); mA = c[0].number_input("m_A (kg)", value=50.0, min_value=0.01); mB = c[1].number_input("m_B (kg)", value=40.0, min_value=0.01)
    mu = c[2].number_input("μk under A", value=0.20, min_value=0.0); mus = c[3].number_input("μs under A", value=0.20, min_value=0.0)
    k = 2 if c[4].radio("B hangs on", ["a movable pulley", "the cable directly"]).startswith("a movable") else 1
    st.markdown("**Step 1 — constraint**"); st.latex(rf"a_A = {k}\,a_B")
    if mB*G/k <= mus*mA*G:
        st.info(f"At rest the cable pulls A with {mB*G/k:.2f} N, which static friction (up to {mus*mA*G:.2f} N) can hold: **no motion**."); st.stop()
    aB = (mB*G - k*mu*mA*G)/(mB + k*k*mA); aA = k*aB; T = mu*mA*G + mA*aA
    st.markdown("**Step 2 — Newton for each block**")
    st.latex(rf"A:\ T - {mu:g}({mA:g})(9.81) = {mA:g}\,a_A\qquad B:\ {mB:g}(9.81) - {k}T = {mB:g}\,a_B")
    st.markdown("**Step 3 — solve**")
    st.latex(rf"a_B = \frac{{m_Bg - {k}\mu_k m_Ag}}{{m_B + {k*k}m_A}} = {aB:.4f},\quad a_A = {aA:.4f}\ \mathrm{{m/s^2}},\quad T = {T:.2f}\ \mathrm N")

elif tool.startswith("Banked"):
    c = st.columns(4); R = c[0].number_input("R (m)", value=80.0, min_value=0.1); th = c[1].number_input("bank angle (deg)", value=15.0, min_value=0.0, max_value=89.0)
    mu = c[2].number_input("μs", value=0.25, min_value=0.0); v = c[3].number_input("check a speed (km/h)", value=60.0, min_value=0.0)
    r = banked_curve(R, th, mu)
    st.markdown("**Step 1 — design speed (no friction)**"); st.latex(rf"v = \sqrt{{gR\tan\theta}} = {r['v_design']:.3f}\ \mathrm{{m/s}} = {r['v_design']*3.6:.1f}\ \mathrm{{km/h}}")
    st.markdown("**Step 2 — limits, with F = μsN down (v_max) or up (v_min) the slope**")
    vmax = "∞ (it cannot slide out)" if np.isinf(r["v_max"]) else f"{r['v_max']:.3f} m/s = {r['v_max']*3.6:.1f} km/h"
    st.latex(r"v_{max}^2 = gR\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta},\qquad v_{min}^2 = gR\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}")
    st.markdown(f"v_max = **{vmax}**; v_min = **{r['v_min']:.3f} m/s = {r['v_min']*3.6:.1f} km/h**" + (" (it never slides down)" if r["v_min"] == 0 else ""))
    vs = v/3.6
    st.markdown("**Step 3 — your speed**")
    if r["v_min"] <= vs <= r["v_max"]:
        s, c_ = np.sin(np.radians(th)), np.cos(np.radians(th)); F = (vs**2/R*c_ - G*s)  # friction per unit mass, + down the slope
        st.success(f"{v:g} km/h is safe. Friction needed: {abs(F):.3f} m/s² × m, acting {'down' if F > 0 else 'up'} the slope.")
    else:
        st.error(f"{v:g} km/h is outside the window: the vehicle slides {'out' if vs > r['v_max'] else 'down'}.")

elif tool.startswith("Vertical"):
    c = st.columns(4); m = c[0].number_input("m (kg)", value=20000.0, min_value=0.001); L = c[1].number_input("radius / cable length L (m)", value=12.0, min_value=0.01)
    th = c[2].number_input("angle from the bottom θ (deg)", value=20.0, min_value=0.0, max_value=180.0); v = c[3].number_input("speed (m/s)", value=1.2, min_value=0.0)
    T = m*(G*np.cos(np.radians(th)) + v**2/L)
    st.markdown("**Step 1 — ΣF_n = m v²/L (towards the centre)**"); st.latex(rf"T - mg\cos\theta = m\frac{{v^2}}{{L}} \;\Rightarrow\; T = {m:g}\left(9.81\cos{th:g}^\circ + \frac{{{v:g}^2}}{{{L:g}}}\right) = {T:.2f}\ \mathrm N")
    st.markdown("**Step 2 — ΣF_t = m a_t**"); st.latex(rf"a_t = -g\sin\theta = {-G*np.sin(np.radians(th)):.4f}\ \mathrm{{m/s^2}}")
    if T < 0:
        st.error("T < 0: a string or cable would go slack here — the particle leaves the circle.")
    st.caption(f"At the top (θ = 180°) the string stays taut only if v ≥ √(gL) = {np.sqrt(G*L):.3f} m/s.")

elif tool.startswith("Angular"):
    st.markdown("A central force (string through a hole, gravity) keeps **r v_θ** constant. At perigee and apogee, v is perpendicular to r.")
    c = st.columns(4); m = c[0].number_input("m (kg)", value=0.3, min_value=0.0001); r1 = c[1].number_input("r₁", value=0.8, min_value=1e-6); v1 = c[2].number_input("v₁ (transverse)", value=2.0)
    r2 = c[3].number_input("r₂", value=0.4, min_value=1e-6)
    v2 = r1*v1/r2
    st.markdown("**Step 1 — Eq. (4–9)**"); st.latex(rf"r_1v_1 = r_2v_2 \;\Rightarrow\; v_2 = \frac{{{r1:g}({v1:g})}}{{{r2:g}}} = {v2:.4f}")
    st.markdown("**Step 2 — string tension if the path is a circle at each radius (m, SI units)**")
    st.latex(rf"T_1 = \frac{{m v_1^2}}{{r_1}} = {m*v1**2/r1:.4f}\ \mathrm N,\qquad T_2 = \frac{{m v_2^2}}{{r_2}} = {m*v2**2/r2:.4f}\ \mathrm N")
    st.latex(rf"H_O = m r v_\theta = {m*r1*v1:.4f}\ \mathrm{{kg\,m^2/s}}\ \text{{(unchanged)}}")

else:
    st.markdown("Type any force F(t, x, v) in newtons; the solver integrates m dv/dt = F with `simulate_force()` (the function you build in Colab).")
    c = st.columns([3, 1, 1, 1, 1]); text = c[0].text_input("F(t, x, v) in N", value="500 - 20*v^2")
    m = c[1].number_input("m (kg)", value=200.0, min_value=0.001); x0 = c[2].number_input("x₀ (m)", value=0.0); v0 = c[3].number_input("v₀ (m/s)", value=0.0)
    T = c[4].number_input("until t (s)", value=8.0, min_value=0.1, max_value=200.0)
    try:
        F, _ = safe_expr(text, "v", allowed=("t", "x", "v"))
    except Exception as e:
        st.error(f"Could not read the formula: {e}"); st.stop()
    ts, xs, vs = sp.Symbol("t", real=True), sp.Symbol("x", real=True), sp.Symbol("v", real=True)
    f = sp.lambdify((ts, xs, vs), F, "numpy")
    st.latex(rf"{m:g}\,\frac{{dv}}{{dt}} = {sp.latex(F)}")
    def Ff(a, b, c_):
        with np.errstate(all="ignore"):
            val = float(f(a, b, c_))
        if not np.isfinite(val):
            raise FloatingPointError("force is not finite")
        return val
    try:
        t, x, v = simulate_force(m, Ff, x0=x0, v0=v0, t_end=T, n=300)
        if len(t) < 300:
            raise FloatingPointError("integration stopped early")
    except Exception as e:
        st.error(f"The integration failed ({type(e).__name__}). Check that the force stays finite."); st.stop()
    fig = go.Figure([go.Scatter(x=t, y=v, name="v (m/s)", line=dict(color=BLUE, width=3)), go.Scatter(x=t, y=x, name="x (m)", line=dict(color=NAVY, width=3), yaxis="y2")])
    fig.update_layout(height=340, xaxis_title="t (s)", yaxis=dict(title="v (m/s)"), yaxis2=dict(title="x (m)", overlaying="y", side="right"), margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, width="stretch")
    k = st.columns(3); k[0].metric(f"v at t = {t[-1]:g} s", f"{v[-1]:.4f} m/s"); k[1].metric("x", f"{x[-1]:.3f} m"); k[2].metric("a = F/m", f"{float(f(t[-1], x[-1], v[-1]))/m:.4f} m/s²")
    real = []
    if F.free_symbols <= {vs} and sp.degree(sp.Poly(F, vs)) <= 4 if F.is_polynomial(vs) else False:
        real = [float(q) for q in sp.solve(sp.Eq(F, 0), vs) if q.is_real]
    if real:
        st.caption("Velocities where F = 0 (terminal or equilibrium): " + ", ".join(f"{q:.4g} m/s" for q in real))
