import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import projectile, nt_components, polar_components

setup()
st.title("T03 · Step-by-step solvers")
st.caption("Type your numbers; the working appears in the same steps as the lecture notes. Use these to check hand solutions, not replace them.")
G = 9.81

tool = st.radio("Solver", ["Projectile from a height", "Aiming at a target", "Relative velocity", "Tangential–normal & curvature", "Radial–transverse r(t), θ(t)"],
                horizontal=True, label_visibility="collapsed")

if tool.startswith("Projectile"):
    c = st.columns(4)
    v0 = c[0].number_input("v₀ (m/s)", value=30.0, min_value=0.1); th = c[1].number_input("θ (deg)", value=40.0, min_value=-89.0, max_value=89.0)
    h0 = c[2].number_input("launch height h₀ (m)", value=4.0); yl = c[3].number_input("landing height (m)", value=0.0)
    try:
        r = projectile(v0, th, h0=h0, y_land=yl)
    except ValueError as e:
        st.error(str(e)[:1].upper() + str(e)[1:] + "."); st.stop()
    vx, vy = v0*np.cos(np.radians(th)), v0*np.sin(np.radians(th))
    st.markdown("**Step 1 — components of v₀**")
    st.latex(rf"v_x = {v0:g}\cos{th:g}^\circ = {vx:.3f},\qquad v_{{y0}} = {v0:g}\sin{th:g}^\circ = {vy:.3f}\ \mathrm{{m/s}}")
    st.markdown("**Step 2 — top of the path, v_y = 0 (Eq. 3–8)**")
    st.latex(rf"t_{{top}} = {r['t_apex']:.3f}\ \mathrm{{s}},\qquad h_{{max}} = {h0:g} + \frac{{v_{{y0}}^2}}{{2g}} = {r['h_max']:.3f}\ \mathrm{{m}}" if vy > 0 else r"v_{y0} \le 0:\ \text{the launch point is the highest point}")
    st.markdown("**Step 3 — landing (Eq. 3–7), positive root**")
    st.latex(rf"{yl:g} = {h0:g} + {vy:.3f}\,t - 4.905\,t^2 \;\Rightarrow\; t = {r['t_flight']:.4f}\ \mathrm{{s}},\qquad x = v_x t = {r['range']:.3f}\ \mathrm{{m}}")
    st.markdown("**Step 4 — impact velocity**")
    st.latex(rf"v_y = {vy:.3f} - 9.81({r['t_flight']:.3f}) = {vy - G*r['t_flight']:.3f};\quad v = {r['v_impact']:.3f}\ \mathrm{{m/s}}\ \text{{at}}\ {abs(r['angle_impact_deg']):.1f}^\circ\ {'below' if r['angle_impact_deg'] < 0 else 'above'}")
    st.markdown("**Check:** " + (f"v² = v₀² + 2g(h₀ − y) → {np.sqrt(v0**2 + 2*G*(h0 - yl)):.3f} m/s ✓"))

elif tool.startswith("Aiming"):
    c = st.columns(3); v0 = c[0].number_input("v₀ (m/s)", value=50.0, min_value=0.1); X = c[1].number_input("target x (m)", value=120.0, min_value=0.1); Y = c[2].number_input("target y (m)", value=5.0)
    A = G*X**2/(2*v0**2); disc = X**2 - 4*A*(Y + A)
    st.markdown("**Step 1 — Eq. (3–9) with 1/cos²θ = 1 + tan²θ**")
    st.latex(rf"\frac{{gx^2}}{{2v_0^2}} = {A:.4f} \;\Rightarrow\; {A:.4f}\tan^2\theta - {X:g}\tan\theta + {Y + A:.4f} = 0")
    st.markdown("**Step 2 — discriminant**")
    st.latex(rf"\Delta = x^2 - 4A(y + A) = {disc:.3f}")
    if disc < 0:
        vmin = np.sqrt(G*(Y + np.hypot(X, Y)))
        st.error(f"Out of reach. The smallest launch speed that reaches this target is √(g(y + √(x² + y²))) = {vmin:.2f} m/s.")
    else:
        st.markdown("**Step 3 — both angles and times**")
        for u in sorted([(X + np.sqrt(disc))/(2*A), (X - np.sqrt(disc))/(2*A)], reverse=True):
            a = np.degrees(np.arctan(u)); st.latex(rf"\tan\theta = {u:.4f} \Rightarrow \theta = {a:.2f}^\circ,\quad t = \frac{{x}}{{v_0\cos\theta}} = {X/(v0*np.cos(np.arctan(u))):.3f}\ \mathrm{{s}}")
        st.caption("The lower angle gives the shorter flight; the higher one drops more steeply onto the target.")

elif tool.startswith("Relative"):
    st.markdown("Give each velocity as a speed and a **bearing** (degrees clockwise from north).")
    c = st.columns(4)
    sA = c[0].number_input("v_A speed (m/s)", value=10.0, min_value=0.0); bA = c[1].number_input("v_A bearing (°)", value=0.0)
    sB = c[2].number_input("v_B speed (m/s)", value=8.0, min_value=0.0); bB = c[3].number_input("v_B bearing (°)", value=90.0)
    vec = lambda s, b: np.array([s*np.sin(np.radians(b)), s*np.cos(np.radians(b))])
    vA, vB = vec(sA, bA), vec(sB, bB); vr = vB - vA
    st.markdown("**Step 1 — components (x east, y north)**")
    st.latex(rf"\mathbf v_A = ({vA[0]:.3f},\ {vA[1]:.3f}),\qquad \mathbf v_B = ({vB[0]:.3f},\ {vB[1]:.3f})\ \mathrm{{m/s}}")
    st.markdown("**Step 2 — Eq. (3–11): v_B/A = v_B − v_A**")
    br = np.degrees(np.arctan2(vr[0], vr[1])) % 360
    st.latex(rf"\mathbf v_{{B/A}} = ({vr[0]:.3f},\ {vr[1]:.3f}) \Rightarrow {np.linalg.norm(vr):.3f}\ \mathrm{{m/s}},\ \text{{bearing}}\ {br:.1f}^\circ")
    st.markdown("#### Optional: closest approach")
    c = st.columns(2); dx = c[0].number_input("B starts east of A by (m)", value=-3000.0); dy = c[1].number_input("B starts north of A by (m)", value=0.0)
    r0 = np.array([dx, dy]); ts = -(r0 @ vr)/(vr @ vr) if vr @ vr > 0 else 0.0; ts = max(ts, 0.0); rm = r0 + vr*ts
    st.latex(rf"t^* = -\frac{{\mathbf r_0\cdot\mathbf v_{{B/A}}}}{{|\mathbf v_{{B/A}}|^2}} = {ts:.1f}\ \mathrm{{s}},\qquad d_{{min}} = {np.linalg.norm(rm):.1f}\ \mathrm{{m}}")

elif tool.startswith("Tangential"):
    mode = st.radio("Given", ["v, dv/dt and ρ", "a road or path y = f(x)"], horizontal=True)
    if mode.startswith("v"):
        c = st.columns(3); v = c[0].number_input("v (m/s)", value=15.0, min_value=0.0); at = c[1].number_input("dv/dt (m/s²)", value=-2.0); rho = c[2].number_input("ρ (m)", value=50.0, min_value=0.01)
        r = nt_components(v, at, rho)
        st.markdown("**Eq. (3–12)**")
        st.latex(rf"a_t = {at:g},\quad a_n = \frac{{v^2}}{{\rho}} = \frac{{{v:g}^2}}{{{rho:g}}} = {r['a_n']:.4f},\quad a = \sqrt{{a_t^2 + a_n^2}} = {r['a']:.4f}\ \mathrm{{m/s^2}}")
        st.caption(f"a makes {r['angle_deg']:.1f}° with the direction of motion e_t.")
    else:
        c = st.columns([3, 1, 1, 1]); text = c[0].text_input("y = f(x)  (use x, numbers, + − * / ^, sin, cos, exp, sqrt)", value="x^2/500")
        xq = c[1].number_input("at x (m)", value=100.0); v = c[2].number_input("v (m/s)", value=22.0, min_value=0.0); at = c[3].number_input("dv/dt (m/s²)", value=0.0)
        try:
            f, X = safe_expr(text, "x")
        except Exception as e:
            st.error(f"Could not read the formula: {e}"); st.stop()
        d1, d2 = sp.diff(f, X), sp.diff(f, X, 2); y1, y2 = float(d1.subs(X, xq)), float(d2.subs(X, xq))
        st.markdown("**Step 1 — derivatives**")
        st.latex(rf"\frac{{dy}}{{dx}} = {sp.latex(sp.simplify(d1))} = {y1:.4f},\qquad \frac{{d^2y}}{{dx^2}} = {sp.latex(sp.simplify(d2))} = {y2:.5f}")
        if abs(y2) < 1e-12:
            st.info("d²y/dx² = 0: the path is straight here (ρ → ∞), so a_n = 0."); st.stop()
        rho = (1 + y1**2)**1.5/abs(y2); r = nt_components(v, at, rho)
        st.markdown("**Step 2 — Eq. (3–13)**"); st.latex(rf"\rho = \frac{{(1 + {y1:.4f}^2)^{{3/2}}}}{{|{y2:.5f}|}} = {rho:.3f}\ \mathrm{{m}}")
        st.markdown("**Step 3 — Eq. (3–12)**"); st.latex(rf"a_n = {r['a_n']:.4f},\quad a = {r['a']:.4f}\ \mathrm{{m/s^2}}")

else:
    c = st.columns([2, 2, 1]); rt = c[0].text_input("r(t) in m", value="10 + 2*t^2"); tht = c[1].text_input("θ(t) in rad", value="0.15*t"); T = c[2].number_input("at t (s)", value=2.0, min_value=0.0)
    try:
        r_e, t = safe_expr(rt, "t"); th_e, _ = safe_expr(tht, "t")
    except Exception as e:
        st.error(f"Could not read the formula: {e}"); st.stop()
    rd, rdd, thd, thdd = (sp.diff(r_e, t), sp.diff(r_e, t, 2), sp.diff(th_e, t), sp.diff(th_e, t, 2))
    num = lambda e: float(e.subs(t, T))
    st.markdown("**Step 1 — derivatives**")
    st.latex(rf"r = {num(r_e):.4g},\ \dot r = {num(rd):.4g},\ \ddot r = {num(rdd):.4g};\qquad \dot\theta = {num(thd):.4g},\ \ddot\theta = {num(thdd):.4g}")
    res = polar_components(r_e, th_e, at=T, t=t)
    st.markdown("**Step 2 — Eq. (3–14)**"); st.latex(rf"v_r = {res['v_r']:.4f},\quad v_\theta = r\dot\theta = {res['v_theta']:.4f},\quad v = {res['v']:.4f}\ \mathrm{{m/s}}")
    st.markdown("**Step 3 — Eq. (3–15)**")
    st.latex(rf"a_r = \ddot r - r\dot\theta^2 = {res['a_r']:.4f},\quad a_\theta = r\ddot\theta + 2\dot r\dot\theta = {res['a_theta']:.4f},\quad a = {res['a']:.4f}\ \mathrm{{m/s^2}}")
    sym = polar_components(r_e, th_e, t=t)
    with st.expander("Symbolic expressions"):
        for k, e in sym.items():
            name = k.replace("theta", "\\theta")
            st.latex(f"{name} = {sp.latex(sp.simplify(e))}")
