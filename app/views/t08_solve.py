import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import rotation_point, rel_velocity, rel_acceleration, slider_crank

setup()
st.title("T08 · Step-by-step solvers")
st.caption("k out of the screen; anticlockwise positive. Solve velocities before accelerations.")
tool = st.radio("Solver", ["Constant α", "Point on a rotating body", "Relative velocity / acceleration", "Slider-crank", "Rolling wheel"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Constant"):
    st.markdown("Give any three of ω₀, ω, α, t (leave the unknown as 0 and pick it below). Angles in revolutions.")
    unk = st.selectbox("Find", ["α and revolutions (from ω₀, ω, t)", "α and t (from ω₀, ω, revolutions)"])
    c = st.columns(3); n0 = c[0].number_input("ω₀ (rpm)", value=0.0); n1 = c[1].number_input("ω (rpm)", value=60.0)
    w0, w1 = n0*2*np.pi/60, n1*2*np.pi/60
    if unk.startswith("α and rev"):
        t = c[2].number_input("t (s)", value=3.0, min_value=1e-6); al = (w1 - w0)/t; th = w0*t + 0.5*al*t**2
        st.markdown("**Step 1 — convert**"); st.latex(rf"\omega_0 = {w0:.4f},\ \omega = {w1:.4f}\ \mathrm{{rad/s}}")
        st.markdown("**Step 2 — Eq. 8–4**"); st.latex(rf"\alpha = \frac{{{w1:.4f} - {w0:.4f}}}{{{t:g}}} = {al:.4f}\ \mathrm{{rad/s^2}};\quad \theta = {th:.3f}\ \mathrm{{rad}} = {th/(2*np.pi):.3f}\ \mathrm{{rev}}")
    else:
        rev = c[2].number_input("revolutions", value=20.0, min_value=1e-6); th = rev*2*np.pi; al = (w1**2 - w0**2)/(2*th)
        if abs(al) < 1e-12:
            st.warning("ω₀ = ω: no acceleration."); st.stop()
        t = (w1 - w0)/al
        st.markdown("**Step 1 — ω² = ω₀² + 2αΔθ**"); st.latex(rf"\alpha = \frac{{{w1:.4f}^2 - {w0:.4f}^2}}{{2({th:.3f})}} = {al:.5f}\ \mathrm{{rad/s^2}}")
        st.markdown("**Step 2 — time**"); st.latex(rf"t = \frac{{\omega - \omega_0}}{{\alpha}} = {t:.3f}\ \mathrm s")

elif tool.startswith("Point"):
    c = st.columns(4); x = c[0].number_input("x (m)", value=20.0); y = c[1].number_input("y (m)", value=15.0); w = c[2].number_input("ω (rad/s)", value=0.2); a = c[3].number_input("α (rad/s²)", value=0.05)
    R = rotation_point((x, y), w, a)
    st.markdown("**Step 1 — Eq. 8–1**"); st.latex(rf"\mathbf v = {w:g}\,\mathbf k\times({x:g},\ {y:g}) = ({R['v'][0]:.4f},\ {R['v'][1]:.4f}),\ v = {R['speed']:.4f}")
    st.markdown("**Step 2 — Eq. 8–2**"); st.latex(rf"\mathbf a = {a:g}({-y:g},\ {x:g}) - {w:g}^2({x:g},\ {y:g}) = ({R['a'][0]:.4f},\ {R['a'][1]:.4f})")
    st.latex(rf"a_t = {R['a_t']:.4f},\ a_n = {R['a_n']:.4f},\ |\mathbf a| = {np.linalg.norm(R['a']):.4f}")

elif tool.startswith("Relative"):
    st.markdown("Known: motion of A, the body's ω and α, and r_B/A. Finds v_B and a_B.")
    c = st.columns(4); vax = c[0].number_input("v_A,x", value=0.8); vay = c[1].number_input("v_A,y", value=0.0); aax = c[2].number_input("a_A,x", value=0.0); aay = c[3].number_input("a_A,y", value=0.0)
    c = st.columns(4); w = c[0].number_input("ω", value=0.32); al = c[1].number_input("α", value=0.17736, format="%.5f"); rx = c[2].number_input("r_B/A,x", value=-4.330); ry = c[3].number_input("r_B/A,y", value=2.5)
    vB = rel_velocity((vax, vay), w, (rx, ry)); aB = rel_acceleration((aax, aay), w, al, (rx, ry))
    st.markdown("**Step 1 — k × r_B/A**"); st.latex(rf"\mathbf k\times\mathbf r_{{B/A}} = ({-ry:g},\ {rx:g})")
    st.markdown("**Step 2 — Eq. 8–5**"); st.latex(rf"\mathbf v_B = ({vax:g},\ {vay:g}) + {w:g}({-ry:g},\ {rx:g}) = ({vB[0]:.4f},\ {vB[1]:.4f})")
    st.markdown("**Step 3 — Eq. 8–6**"); st.latex(rf"\mathbf a_B = ({aax:g},\ {aay:g}) + {al:g}({-ry:g},\ {rx:g}) - {w:g}^2({rx:g},\ {ry:g}) = ({aB[0]:.4f},\ {aB[1]:.4f})")

elif tool.startswith("Slider"):
    c = st.columns(5); r = c[0].number_input("r (mm)", value=75.0, min_value=0.1); l = c[1].number_input("l (mm)", value=250.0, min_value=0.1)
    n = c[2].number_input("rpm", value=1500.0); al = c[3].number_input("crank α (rad/s²)", value=0.0); th = c[4].number_input("θ (deg)", value=60.0)
    w = n*2*np.pi/60
    try:
        S = slider_crank(r/1000, l/1000, th, w, al)
    except ValueError as e:
        st.error(str(e)); st.stop()
    p = np.radians(S["phi_deg"]); t = np.radians(th); r_, l_ = r/1000, l/1000
    st.markdown("**Step 1 — geometry**"); st.latex(rf"\sin\varphi = \frac{{r\sin\theta}}{{l}} \Rightarrow \varphi = {S['phi_deg']:.3f}^\circ;\quad \mathbf r_{{B/A}} = ({l_*np.cos(p):.4f},\ {-l_*np.sin(p):.4f})")
    st.markdown("**Step 2 — velocity (j, then i)**"); st.latex(rf"\omega_{{AB}} = -\frac{{\omega r\cos\theta}}{{l\cos\varphi}} = {S['omega_AB']:.4f}\ \mathrm{{rad/s}};\quad v_B = {S['v_B']:.4f}\ \mathrm{{m/s}}")
    st.markdown("**Step 3 — acceleration (j, then i)**"); st.latex(rf"\alpha_{{AB}} = {S['alpha_AB']:.2f}\ \mathrm{{rad/s^2}};\quad a_B = {S['a_B']:.3f}\ \mathrm{{m/s^2}}")

else:
    c = st.columns(3); R = c[0].number_input("radius (m)", value=0.5, min_value=0.001); vG = c[1].number_input("v_G (m/s, + right)", value=8.0); aG = c[2].number_input("a_G (m/s²)", value=-3.0)
    ang = st.slider("point angle from the +x axis (deg)", 0, 359, 90); f = st.slider("distance from centre / R", 0.0, 1.5, 1.0, 0.05)
    w, al = -vG/R, -aG/R; rr = f*R*np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
    v = rel_velocity((vG, 0), w, rr); a = rel_acceleration((aG, 0), w, al, rr)
    st.markdown("**Step 1 — rolling (Eq. 8–8)**"); st.latex(rf"\omega = -\frac{{v_G}}{{r}} = {w:.4f};\quad \alpha = -\frac{{a_G}}{{r}} = {al:.4f}")
    st.markdown("**Step 2 — Eqs. 8–5, 8–6 from G**"); st.latex(rf"\mathbf r = ({rr[0]:.4f},\ {rr[1]:.4f});\ \mathbf v = ({v[0]:.4f},\ {v[1]:.4f});\ \mathbf a = ({a[0]:.4f},\ {a[1]:.4f})")
