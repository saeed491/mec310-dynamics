import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import mass_centre, system_momentum, stream_force, rocket_velocity

setup()
st.title("T07 · Step-by-step solvers")
st.caption("Draw the system boundary first: only forces that cross it count.")
G = 9.81
tool = st.radio("Solver", ["System of particles", "Burst or internal event", "Steady stream", "Conveyor", "Rocket"], horizontal=True, label_visibility="collapsed")

if tool.startswith("System"):
    st.markdown("Enter up to five particles (mass, position, velocity). Rows with zero mass are ignored.")
    import pandas as pd
    df = st.data_editor(pd.DataFrame({"m (kg)": [2.0, 3.0, 5.0, 0.0, 0.0], "x (m)": [1.0, 0.0, 2.0, 0.0, 0.0], "y (m)": [0.0, 2.0, 1.0, 0.0, 0.0],
                                      "vx (m/s)": [3.0, 0.0, 1.0, 0.0, 0.0], "vy (m/s)": [0.0, -2.0, 1.0, 0.0, 0.0]}), num_rows="fixed", width="stretch")
    df = df[df["m (kg)"] > 0]
    if len(df) == 0:
        st.warning("Enter at least one positive mass."); st.stop()
    ms = df["m (kg)"].tolist(); rs = list(zip(df["x (m)"], df["y (m)"])); vs = list(zip(df["vx (m/s)"], df["vy (m/s)"]))
    G_ = mass_centre(ms, rs); S = system_momentum(ms, vs, rs)
    T = sum(0.5*m*(v[0]**2 + v[1]**2) for m, v in zip(ms, vs)); TG = 0.5*S["m_total"]*float(S["v_G"] @ S["v_G"])
    st.markdown("**Step 1 — mass centre (Eq. 7–3)**"); st.latex(rf"\bar{{\mathbf r}} = ({G_[0]:.4f},\ {G_[1]:.4f})\ \mathrm m")
    st.markdown("**Step 2 — momentum (Eqs. 7–4, 7–6)**"); st.latex(rf"\mathbf L = ({S['L'][0]:.3f},\ {S['L'][1]:.3f});\quad \bar{{\mathbf v}} = ({S['v_G'][0]:.4f},\ {S['v_G'][1]:.4f});\quad H_O = {S['H_O']:.3f}")
    st.markdown("**Step 3 — kinetic energy (Eq. 7–9)**"); st.latex(rf"T = {T:.3f}\ \mathrm J = {TG:.3f} + {T - TG:.3f}\ \mathrm J")

elif tool.startswith("Burst"):
    st.markdown("A body of mass M moving at V splits into A and B (internal forces only). Give A's mass and velocity; find B's.")
    c = st.columns(6); M = c[0].number_input("M (kg)", value=30.0, min_value=0.01); Vx = c[1].number_input("Vx (m/s)", value=200.0); Vy = c[2].number_input("Vy (m/s)", value=0.0)
    mA = c[3].number_input("m_A (kg)", value=10.0, min_value=0.0); ax_ = c[4].number_input("v_Ax (m/s)", value=0.0); ay_ = c[5].number_input("v_Ay (m/s)", value=100.0)
    if mA >= M:
        st.warning("m_A must be smaller than M."); st.stop()
    mB = M - mA; vB = (M*np.array([Vx, Vy]) - mA*np.array([ax_, ay_]))/mB
    st.markdown("**Step 1 — momentum before = after**"); st.latex(rf"{M:g}({Vx:g},\ {Vy:g}) = {mA:g}({ax_:g},\ {ay_:g}) + {mB:g}\,\mathbf v_B")
    st.markdown("**Step 2 — solve**"); st.latex(rf"\mathbf v_B = ({vB[0]:.3f},\ {vB[1]:.3f})\ \mathrm{{m/s}},\ |\mathbf v_B| = {np.hypot(*vB):.3f}\ \mathrm{{m/s}}")
    dT = 0.5*mA*(ax_**2 + ay_**2) + 0.5*mB*(vB @ vB) - 0.5*M*(Vx**2 + Vy**2)
    st.markdown("**Step 3 — energy released by the burst**"); st.latex(rf"\Delta T = {dT/1000:.3f}\ \mathrm{{kJ}}")

elif tool.startswith("Steady"):
    c = st.columns(5); md = c[0].number_input("ṁ (kg/s)", value=49.09, min_value=0.0); vax = c[1].number_input("v_A,x", value=25.0); vay = c[2].number_input("v_A,y", value=0.0)
    vbx = c[3].number_input("v_B,x", value=-12.5); vby = c[4].number_input("v_B,y", value=21.65)
    r = stream_force(md, (vax, vay), (vbx, vby))
    st.markdown("**Step 1 — Eq. (7–10), force on the stream**"); st.latex(rf"\sum\mathbf F = {md:g}\,[({vbx:g},\ {vby:g}) - ({vax:g},\ {vay:g})] = ({r['F_on_fluid'][0]:.1f},\ {r['F_on_fluid'][1]:.1f})\ \mathrm N")
    st.markdown("**Step 2 — force on the device (opposite)**"); st.latex(rf"\mathbf F = ({r['F_on_device'][0]:.1f},\ {r['F_on_device'][1]:.1f})\ \mathrm N,\ |\mathbf F| = {r['magnitude']:.1f}\ \mathrm N")

elif tool.startswith("Conveyor"):
    c = st.columns(3); md = c[0].number_input("ṁ (kg/s)", value=200.0, min_value=0.0); v = c[1].number_input("belt speed (m/s)", value=4.0, min_value=0.0); Fr = c[2].number_input("other resistance (N)", value=0.0, min_value=0.0)
    st.latex(rf"F = \dot m v + F_r = {md*v + Fr:.1f}\ \mathrm N;\quad P = Fv = {(md*v + Fr)*v:.1f}\ \mathrm W;\quad \text{{slip loss}} = \tfrac12\dot m v^2 = {0.5*md*v**2:.1f}\ \mathrm W")

else:
    c = st.columns(4); u = c[0].number_input("u (m/s)", value=2500.0, min_value=1.0); m0 = c[1].number_input("m₀ (kg)", value=10000.0, min_value=1.0)
    md = c[2].number_input("ṁ (kg/s)", value=60.0, min_value=0.0); t = c[3].number_input("t (s)", value=100.0, min_value=0.0)
    try:
        r = rocket_velocity(u, m0, md, t)
    except ValueError as e:
        st.error(str(e)); st.stop()
    st.markdown("**Step 1 — thrust and mass**"); st.latex(rf"\dot m u = {r['thrust']/1000:.2f}\ \mathrm{{kN}};\quad m = {r['m']:.1f}\ \mathrm{{kg}}")
    st.markdown("**Step 2 — Eq. (7–12) and Eq. (7–11)**"); st.latex(rf"v = {u:g}\ln\frac{{{m0:g}}}{{{r['m']:.1f}}} - 9.81({t:g}) = {r['v']:.2f}\ \mathrm{{m/s}};\quad a = {r['a']:.3f}\ \mathrm{{m/s^2}}")
    if md*u <= m0*G:
        st.warning("At t = 0 the thrust does not exceed the weight: in reality the rocket would not lift off until it is light enough.")
