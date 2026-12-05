import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np, sympy as sp
from mec310dyn import t as T, weight, cable_tension, kinematics_from_x, total_distance, reversal_times

setup("T01 Solve", "🧮")
st.title("T01 · Step-by-step solvers")
st.caption("Type your numbers; the working appears in the same steps as the lecture notes. Use these to *check* hand solutions, not replace them.")

tool = st.radio("Solver", ["Weight & cable tension", "Motion from x(t)", "Integrate a(t) = A + Bt", "a = f(v) or f(x) (preview of Session 2)"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Weight"):
    c1, c2, c3 = st.columns(3)
    m = c1.number_input("Mass m (kg)", 1.0, 500000.0, 24000.0, 100.0)
    a = c2.number_input("Acceleration, up positive (m/s²)", -20.0, 20.0, 0.5, 0.05)
    g = c3.selectbox("g (m/s²)", [9.81, 1.62, 3.71, 32.2], format_func=lambda v: {9.81: "9.81 Earth", 1.62: "1.62 Moon", 3.71: "3.71 Mars", 32.2: "32.2 ft/s² (US)"}[v])
    W, Tn = weight(m, g), cable_tension(m, a, g)
    st.markdown("**Step 1 — Weight (Eq. 1–3)**"); st.latex(rf"W = mg = ({m:g})({g}) = {W:,.0f}\ \mathrm{{N}} = {W/1e3:,.2f}\ \mathrm{{kN}} = {W/4.448:,.0f}\ \mathrm{{lb}}")
    st.markdown("**Step 2 — FBD: T up, W down; take up as positive. Newton's second law (Eq. 1–1)**")
    st.latex(rf"+\uparrow \sum F_y = ma_y:\quad T - mg = m a \;\Rightarrow\; T = m(g + a) = ({m:g})({g} {a:+g}) = {Tn:,.0f}\ \mathrm{{N}}")
    k1, k2, k3 = st.columns(3); k1.metric("W", f"{W/1e3:,.2f} kN"); k2.metric("T", f"{Tn/1e3:,.2f} kN"); k3.metric("T / W", f"{Tn/W:.3f}")
    if Tn < 0: st.error("T < 0: a cable cannot push. The load is in free fall (a ≤ −g).")
    elif a > 0: st.markdown(f'<div class="ok">Reflect: T &gt; W because the load accelerates upward (or decelerates while moving down). Dynamic factor {Tn/W:.3f}.</div>', unsafe_allow_html=True)
    elif a < 0: st.markdown(f'<div class="ok">Reflect: T &lt; W because the load accelerates downward (or decelerates while moving up).</div>', unsafe_allow_html=True)

elif tool.startswith("Motion"):
    st.markdown("x(t) = c₃t³ + c₂t² + c₁t + c₀")
    c = st.columns(6)
    c3 = c[0].number_input("c₃", value=2.0); c2 = c[1].number_input("c₂", value=-15.0); c1 = c[2].number_input("c₁", value=24.0); c0 = c[3].number_input("c₀", value=4.0)
    t0 = c[4].number_input("from t₀ (s)", value=0.0); t1 = c[5].number_input("to t₁ (s)", value=5.0)
    if t1 <= t0: st.error("t₁ must be greater than t₀"); st.stop()
    x = sp.nsimplify(c3)*T**3 + sp.nsimplify(c2)*T**2 + sp.nsimplify(c1)*T + sp.nsimplify(c0)
    v, a = kinematics_from_x(x); roots = reversal_times(x, t0, t1)
    fx = sp.lambdify(T, x)
    st.markdown("**Step 1 — Differentiate (Eqs. 1–4, 1–5)**")
    st.latex(rf"x(t) = {sp.latex(x)}"); st.latex(rf"v(t) = \frac{{dx}}{{dt}} = {sp.latex(v)} = {sp.latex(sp.factor(v))}"); st.latex(rf"a(t) = \frac{{dv}}{{dt}} = {sp.latex(a)}")
    st.markdown("**Step 2 — Reversal points: solve v = 0 in the interval**")
    if roots:
        st.latex(r"v = 0 \;\Rightarrow\; t = " + ",\\ ".join(f"{r:.4g}\\ \\mathrm{{s}}" for r in roots))
        rows = [{"t (s)": f"{r:.4g}", "x (m)": f"{float(fx(r)):.4g}", "a (m/s²)": f"{float(a.subs(T, r)):.4g}"} for r in roots]
        st.table(rows)
    else:
        st.write("No reversal in the interval — the particle moves one way throughout.")
    st.markdown("**Step 3 — Displacement and total distance**")
    pts = [t0] + roots + [t1]
    legs = [abs(fx(b) - fx(a_)) for a_, b in zip(pts[:-1], pts[1:])]
    st.latex(rf"\Delta x = x({t1:g}) - x({t0:g}) = {float(fx(t1)):.4g} - ({float(fx(t0)):.4g}) = {float(fx(t1)-fx(t0)):.4g}\ \mathrm{{m}}")
    st.latex(r"d = " + " + ".join(f"|{float(fx(b)):.4g} - ({float(fx(a_)):.4g})|" for a_, b in zip(pts[:-1], pts[1:])) + rf" = {sum(legs):.4g}\ \mathrm{{m}}")
    st.markdown("**Step 4 — Speeding up or slowing down (signs of v and a)**")
    aroots = sorted(float(r) for r in sp.solve(sp.Eq(a, 0), T) if r.is_real and t0 < float(r) < t1)
    edges = sorted(set([t0, t1] + roots + aroots)); rows = []
    for a_, b in zip(edges[:-1], edges[1:]):
        tm = (a_ + b) / 2; sv, sa = np.sign(float(v.subs(T, tm))), np.sign(float(a.subs(T, tm)))
        rows.append({"Interval": f"{a_:.4g} < t < {b:.4g} s", "v": "+" if sv > 0 else "−", "a": "+" if sa > 0 else ("−" if sa < 0 else "0"), "Motion": "speeding up" if sv*sa > 0 else ("slowing down" if sv*sa < 0 else "a = 0")})
    st.table(rows)
    k1, k2, k3 = st.columns(3); k1.metric("Displacement", f"{float(fx(t1)-fx(t0)):.4g} m"); k2.metric("Total distance", f"{sum(legs):.4g} m"); k3.metric("Average speed", f"{sum(legs)/(t1-t0):.4g} m/s")

elif tool.startswith("Integrate"):
    c = st.columns(5)
    A = c[0].number_input("A (m/s²)", value=0.0); B = c[1].number_input("B (m/s³)", value=6.0); v0 = c[2].number_input("v₀ (m/s)", value=2.0); x0 = c[3].number_input("x₀ (m)", value=0.0); tf = c[4].number_input("t (s)", value=3.0, min_value=0.0)
    a = sp.nsimplify(A) + sp.nsimplify(B)*T
    v = v0 + sp.integrate(a, (T, 0, T)); x = x0 + sp.integrate(v, (T, 0, T))
    st.markdown("**Step 1 — v from a = dv/dt, initial conditions as limits**")
    st.latex(rf"\int_{{{v0:g}}}^{{v}} dv = \int_0^t ({sp.latex(a)})\,dt \;\Rightarrow\; v = {sp.latex(sp.expand(v))}")
    st.markdown("**Step 2 — x from v = dx/dt**")
    st.latex(rf"\int_{{{x0:g}}}^{{x}} dx = \int_0^t v\,dt \;\Rightarrow\; x = {sp.latex(sp.expand(x))}")
    st.markdown(f"**Step 3 — Evaluate at t = {tf:g} s**")
    vf, xf = float(v.subs(T, tf)), float(x.subs(T, tf))
    st.latex(rf"v({tf:g}) = {vf:.4g}\ \mathrm{{m/s}}, \qquad x({tf:g}) = {xf:.4g}\ \mathrm{{m}}")
    st.markdown("**Step 4 — Check by differentiating back**"); st.latex(rf"\frac{{dx}}{{dt}} = {sp.latex(sp.expand(sp.diff(x, T)))} = v\ \checkmark \qquad \frac{{dv}}{{dt}} = {sp.latex(sp.diff(v, T))} = a\ \checkmark")
    d = total_distance(x, 0, tf) if tf > 0 else 0
    k1, k2, k3 = st.columns(3); k1.metric("v", f"{vf:.4g} m/s"); k2.metric("x", f"{xf:.4g} m"); k3.metric("Distance travelled", f"{d:.4g} m")

else:
    st.info("Session 2 covers these in full; here is a preview you can play with.")
    kind = st.selectbox("Form", ["a = −k v²  (water resistance)", "a = −k x  (spring)"])
    if kind.startswith("a = −k v"):
        c1, c2, c3 = st.columns(3); k = c1.number_input("k (1/m)", value=0.02, format="%.3f"); v0 = c2.number_input("v₀ (m/s)", value=8.0); X = c3.number_input("distance x (m)", value=50.0)
        st.latex(r"v\frac{dv}{dx} = -kv^2 \Rightarrow \frac{dv}{v} = -k\,dx \Rightarrow v = v_0 e^{-kx}"); st.latex(rf"v({X:g}) = {v0:g}e^{{-{k:g}\cdot{X:g}}} = {v0*np.exp(-k*X):.4g}\ \mathrm{{m/s}}")
        st.latex(r"\frac{dv}{dt} = -kv^2 \Rightarrow \frac{1}{v} - \frac{1}{v_0} = kt \Rightarrow v(t) = \frac{v_0}{1 + k v_0 t}")
        st.caption("Note: this model never brings the body to rest — at low speed linear drag takes over.")
    else:
        c1, c2 = st.columns(2); k = c1.number_input("k (1/s²)", value=4.0); x0 = c2.number_input("released from rest at x₀ (m)", value=0.5)
        st.latex(r"v\,dv = -kx\,dx \Rightarrow \tfrac12 v^2 = \tfrac12 k (x_0^2 - x^2) \Rightarrow v = \sqrt{k(x_0^2 - x^2)}"); st.latex(rf"v(0) = \sqrt{{{k:g}}}\,({x0:g}) = {np.sqrt(k)*x0:.4g}\ \mathrm{{m/s}}")
