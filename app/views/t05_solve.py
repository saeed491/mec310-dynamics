import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import work_of_force, speed_after, spring_stop

setup()
st.title("T05 · Step-by-step solvers")
st.caption("Sketch positions 1 and 2 and list the forces that do work. Then check each step here.")
G = 9.81

tool = st.radio("Solver", ["Work–energy with friction", "Energy with a spring", "Buffer / spring stop", "Power", "Satellite energy"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Work"):
    st.markdown("A body moves a distance s along a straight incline (θ = 0 for level ground), with kinetic friction and an optional force P along the motion.")
    c = st.columns(6)
    m = c[0].number_input("m (kg)", value=50.0, min_value=0.001); v1 = c[1].number_input("v₁ (m/s)", value=1.0, min_value=0.0)
    s = c[2].number_input("distance s (m)", value=6.0, min_value=0.0); th = c[3].number_input("slope θ (deg, + = downhill)", value=30.0, min_value=-89.0, max_value=89.0)
    mu = c[4].number_input("μk", value=0.20, min_value=0.0); P = c[5].number_input("P along the motion (N)", value=0.0)
    t = np.radians(th); N = m*G*np.cos(t); UW = m*G*np.sin(t)*s; UF = -mu*N*s; UP = P*s
    st.markdown("**Step 1 — normal force (no acceleration across the slope)**"); st.latex(rf"N = mg\cos\theta = {N:.2f}\ \mathrm N")
    st.markdown("**Step 2 — work of each force**")
    st.latex(rf"U_W = mg\,s\sin\theta = {UW:.2f},\quad U_F = -\mu_k N s = {UF:.2f},\quad U_P = Ps = {UP:.2f}\ \mathrm J")
    st.markdown("**Step 3 — T₁ + ΣU = T₂**")
    T1 = 0.5*m*v1**2
    try:
        v2 = speed_after(m, v1, [UW, UF, UP])
        st.latex(rf"{T1:.2f} + ({UW + UF + UP:.2f}) = \tfrac12({m:g})v_2^2 \;\Rightarrow\; v_2 = {v2:.4f}\ \mathrm{{m/s}}")
    except ValueError:
        net = (UW + UF + UP)/s if s > 0 else 0
        st.error(f"T₂ would be negative: the body stops after {T1/(-net):.3f} m." if net < 0 else "The body does not reach position 2.")

elif tool.startswith("Energy"):
    st.markdown("Conservation of energy with gravity and one spring: T₁ + V_g1 + V_e1 + U_nc = T₂ + V_g2 + V_e2. Deflections are measured **from the spring's free length**.")
    c = st.columns(4); m = c[0].number_input("m (kg)", value=2.0, min_value=0.001); v1 = c[1].number_input("v₁ (m/s)", value=0.0, min_value=0.0)
    y1 = c[2].number_input("height y₁ (m)", value=0.3); y2 = c[3].number_input("height y₂ (m)", value=0.0)
    c = st.columns(4); k = c[0].number_input("k (N/m)", value=300.0, min_value=0.0); x1 = c[1].number_input("deflection x₁ (m)", value=0.0); x2 = c[2].number_input("deflection x₂ (m)", value=0.1)
    Unc = c[3].number_input("other work U_nc (J)", value=0.0)
    T1 = 0.5*m*v1**2; Vg1, Vg2 = m*G*y1, m*G*y2; Ve1, Ve2 = 0.5*k*x1**2, 0.5*k*x2**2; T2 = T1 + Vg1 + Ve1 + Unc - Vg2 - Ve2
    st.markdown("**Step 1 — energies at 1 and 2**")
    st.latex(rf"T_1 = {T1:.3f},\ V_{{g1}} = {Vg1:.3f},\ V_{{e1}} = {Ve1:.3f};\qquad V_{{g2}} = {Vg2:.3f},\ V_{{e2}} = {Ve2:.3f}\ \mathrm J")
    st.markdown("**Step 2 — solve for T₂**"); st.latex(rf"T_2 = {T1:.3f} + {Vg1:.3f} + {Ve1:.3f} + ({Unc:g}) - {Vg2:.3f} - {Ve2:.3f} = {T2:.4f}\ \mathrm J")
    if T2 < 0:
        st.error("T₂ < 0: the body cannot reach position 2.")
    else:
        st.success(f"v₂ = √(2T₂/m) = {np.sqrt(2*T2/m):.4f} m/s")

elif tool.startswith("Buffer"):
    c = st.columns(4); m = c[0].number_input("m (kg)", value=2000.0, min_value=0.001); v0 = c[1].number_input("impact speed (m/s)", value=1.5, min_value=0.0)
    k = c[2].number_input("k (N/m)", value=50000.0, min_value=0.001); F = c[3].number_input("constant resistance (N)", value=0.0, min_value=0.0)
    r = spring_stop(m, v0, k, F)
    st.markdown("**Step 1 — energy equation to maximum compression**"); st.latex(rf"\tfrac12({m:g})({v0:g})^2 = \tfrac12({k:g})x^2 + {F:g}x")
    st.markdown("**Step 2 — positive root**"); st.latex(rf"x_{{max}} = \frac{{-F + \sqrt{{F^2 + kmv_0^2}}}}{{k}} = {r['x_max']:.5f}\ \mathrm m")
    st.markdown("**Step 3 — peak force and deceleration**"); st.latex(rf"F_{{peak}} = kx_{{max}} = {r['F_peak']:.2f}\ \mathrm N,\qquad a = \frac{{kx + F}}{{m}} = {r['a_peak']:.4f}\ \mathrm{{m/s^2}}")
    st.caption(f"Energy split: spring {r['E_spring']:.1f} J, resistance {r['E_resist']:.1f} J.")
    with st.expander("Design: stiffness for a given maximum compression"):
        xa = st.number_input("allowed compression (m)", value=0.25, min_value=0.001)
        kreq = (m*v0**2 - 2*F*xa)/xa**2
        if kreq > 0:
            st.latex(rf"k = \frac{{mv_0^2 - 2Fx}}{{x^2}} = {kreq:.1f}\ \mathrm{{N/m}}")
        else:
            st.info("The resistance alone stops the body within that distance; no spring is needed.")

elif tool.startswith("Power"):
    st.markdown("Steady motion up a slope (θ = 90° for a vertical hoist), with a resistance coefficient on the normal force, at speed v.")
    c = st.columns(6); m = c[0].number_input("m (kg)", value=30000.0, min_value=0.001); th = c[1].number_input("θ (deg)", value=90.0, min_value=0.0, max_value=90.0)
    mu = c[2].number_input("resistance coeff.", value=0.0, min_value=0.0); R = c[3].number_input("extra resistance (N)", value=0.0, min_value=0.0)
    v = c[4].number_input("v (m/s)", value=1.2, min_value=0.0); eta = c[5].number_input("efficiency η", value=0.85, min_value=0.01, max_value=1.0)
    a = st.number_input("acceleration along the motion (m/s², 0 for steady)", value=0.0)
    t = np.radians(th); F = m*G*np.sin(t) + mu*m*G*np.cos(t) + R + m*a; P = F*v
    st.markdown("**Step 1 — driving force from ΣF = ma along the motion**"); st.latex(rf"F = mg\sin\theta + \mu mg\cos\theta + R + ma = {F:.2f}\ \mathrm N")
    st.markdown("**Step 2 — power**"); st.latex(rf"P = Fv = {P/1000:.4f}\ \mathrm{{kW}},\qquad P_{{in}} = P/\eta = {P/eta/1000:.4f}\ \mathrm{{kW}}")

else:
    st.markdown("Gravity is conservative: ½v₁² − GM/r₁ = ½v₂² − GM/r₂. At perigee and apogee, angular momentum r v is also conserved.")
    c = st.columns(3); r1 = c[0].number_input("r₁ (km, from Earth's centre)", value=6970.0, min_value=6370.0); v1 = c[1].number_input("v₁ (km/s)", value=8.0, min_value=0.0)
    r2 = c[2].number_input("r₂ (km)", value=8855.0, min_value=6370.0)
    GM = 398600.0; v22 = v1**2 + 2*GM*(1/r2 - 1/r1)
    st.markdown("**Step 1 — energy per unit mass**"); st.latex(rf"v_2^2 = v_1^2 + 2GM\left(\frac1{{r_2}} - \frac1{{r_1}}\right) = {v22:.4f}\ \mathrm{{km^2/s^2}}")
    if v22 < 0:
        st.error("v₂² < 0: the satellite never reaches r₂.")
    else:
        st.success(f"v₂ = {np.sqrt(v22):.4f} km/s   (angular momentum would give r₁v₁/r₂ = {r1*v1/r2:.4f} km/s if both are apsides)")
    st.markdown("**Escape speed at r₁**"); st.latex(rf"v_{{esc}} = \sqrt{{2GM/r_1}} = {np.sqrt(2*GM/r1):.4f}\ \mathrm{{km/s}}" + (r"\ \ (\text{escapes})" if v1 >= np.sqrt(2*GM/r1) else ""))
