import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import rigid_KE, spin_change, pinned_impact, kerb_climb

setup()
st.title("T10 · Rigid Bodies: Energy and Momentum — Learn")
st.caption("Beer, Johnston & Cornwell §17.1–17.3 · Session 11, Mon 8 Feb 2027 · A5 due, A6 issued · final review in the last 30 min")
G = 9.81

sec = st.radio("Section", ["1 Kinetic energy", "2 Work, energy, power", "3 Energy (IC)", "4 Angular impulse", "5 Conservation of H", "6 Eccentric impact", "7 Choosing a method", "8 Worked examples"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    eq(r"T = \tfrac12 m\bar v^2 + \tfrac12\bar I\omega^2", "10–1"); eq(r"T = \tfrac12 I_O\omega^2\ \ (\text{fixed axis or rolling about C})", "10–2")
    c = st.columns(3); shape = c[0].selectbox("rolling body", ["solid cylinder", "thin pipe", "solid sphere"]); m = c[1].number_input("m (kg)", value=2000.0, min_value=0.01); v = c[2].number_input("v̄ (m/s)", value=5.0)
    r = 0.8; f = {"solid cylinder": 0.5, "thin pipe": 1.0, "solid sphere": 0.4}[shape]
    K = rigid_KE(m, f*m*r**2, v, v/r)
    st.latex(rf"T = {K['T_trans']/1000:.3f} + {K['T_rot']/1000:.3f} = {K['T']/1000:.3f}\ \mathrm{{kJ}}\quad({100*K['T_rot']/K['T']:.0f}\%\ \text{{in spin}})")
    st.caption("Mass and radius cancel in the fraction: only the shape factor Ī/(mr²) matters.")

elif sec.startswith("2"):
    eq(r"U_{1\to2} = \int M\,d\theta", "10–3"); eq(r"T_1 + U_{1\to2} = T_2", "10–4"); eq(r"P = M\omega", "10–5")
    st.markdown("Pins, normal forces and the friction on a body **rolling without slipping** do no work. Race down a ramp:")
    c = st.columns(2); th = c[0].slider("slope (deg)", 1, 45, 10); L = c[1].slider("length (m)", 1, 50, 20)
    h = L*np.sin(np.radians(th))
    for nm, f in [("frictionless block", 0), ("solid sphere", 0.4), ("solid cylinder", 0.5), ("thin pipe", 1.0)]:
        st.write(f"**{nm}**: v = √(2gh/(1 + {f})) = {np.sqrt(2*G*h/(1 + f)):.3f} m/s")

elif sec.startswith("3"):
    st.markdown("Use the instantaneous centre for T: T = ½I_C ω². Ramp sliding on a smooth wall and floor (I_C = mL²/3):")
    c = st.columns(3); L = c[0].number_input("L (m)", value=5.0, min_value=0.1); t1 = c[1].slider("start angle (deg)", 10, 89, 60); t2 = c[2].slider("angle now (deg)", 5, 89, 40)
    tl = np.degrees(np.arcsin(2/3*np.sin(np.radians(t1))))
    if t2 >= t1:
        st.warning("The 'now' angle must be below the start angle.")
    else:
        w = np.sqrt(3*G*(np.sin(np.radians(t1)) - np.sin(np.radians(t2)))/L)
        st.latex(rf"\omega = {w:.4f}\ \mathrm{{rad/s}};\ v_A = {w*L*np.sin(np.radians(t2)):.3f};\ v_B = {w*L*np.cos(np.radians(t2)):.3f}\ \mathrm{{m/s}}")
        if t2 < tl: st.error(f"Below {tl:.1f}° end B has left the wall: this result is not valid.")

elif sec.startswith("4"):
    eq(r"I_O\omega_1 + \sum\int M_O\,dt = I_O\omega_2", "10–7")
    st.markdown("Drum + load as one system: H_O = (Ī + mr²)ω. Time for a hoist to reach a speed:")
    c = st.columns(5); I = c[0].number_input("Ī (kg·m²)", value=30.0, min_value=0.0); r = c[1].number_input("r (m)", value=0.3, min_value=0.01); m = c[2].number_input("load (kg)", value=250.0, min_value=0.0)
    M = c[3].number_input("M (N·m)", value=900.0); v = c[4].number_input("target v (m/s)", value=1.5, min_value=0.0)
    net = M - m*G*r
    if net <= 0: st.warning("The motor cannot lift the load.")
    else: st.latex(rf"t = \frac{{(\bar I + mr^2)\,v/r}}{{M - mgr}} = \frac{{{I + m*r**2:.2f}({v/r:.3f})}}{{{net:.2f}}} = {(I + m*r**2)*v/r/net:.3f}\ \mathrm s")

elif sec.startswith("5"):
    eq(r"(H_O)_1 = (H_O)_2", "10–8")
    c = st.columns(4); I = c[0].number_input("crane I (10⁶ kg·m²)", value=2.0, min_value=0.01); m = c[1].number_input("load (t)", value=20.0, min_value=0.0)
    r1 = c[2].number_input("r₁ (m)", value=30.0, min_value=0.0); r2 = c[3].number_input("r₂ (m)", value=15.0, min_value=0.0)
    S = spin_change(I*1e6 + m*1000*r1**2, 0.2, I*1e6 + m*1000*r2**2)
    st.latex(rf"\omega_1 = 0.2 \to \omega_2 = {S['omega2']:.4f}\ \mathrm{{rad/s}};\quad T: {S['T1']/1000:.0f} \to {S['T2']/1000:.0f}\ \mathrm{{kJ}}")
    st.caption("H is conserved, T is not: the trolley drive does work pulling the load in.")

elif sec.startswith("6"):
    eq(r"(v_B' - v_A')_n = -e\,(v_B - v_A)_n", "10–9")
    st.markdown("Pendulum tester: bar (pinned at O, released horizontal) hits a block at its tip.")
    c = st.columns(4); mb = c[0].number_input("bar (kg)", value=10.0, min_value=0.01); L = c[1].number_input("L (m)", value=1.2, min_value=0.01)
    mk = c[2].number_input("block (kg)", value=5.0, min_value=0.01); e = c[3].slider("e", 0.0, 1.0, 0.5, 0.05)
    IO = mb*L**2/3; w1 = np.sqrt(mb*G*L/IO); R = pinned_impact(IO, mk, L, w1, 0, e)
    st.latex(rf"\omega_1 = {w1:.3f};\ \omega_2 = {R['omega2']:.4f}\ \mathrm{{rad/s}};\ v_2 = {R['v2']:.3f}\ \mathrm{{m/s}};\ \Delta T = {R['T_loss']:.2f}\ \mathrm J")
    st.markdown("**Kerb:** angular momentum about the corner P, then energy to climb.")
    c = st.columns(2); r = c[0].number_input("radius (m)", value=0.5, min_value=0.01); h = c[1].number_input("kerb h (m)", value=0.1, min_value=0.0)
    if h < r:
        K = kerb_climb(1.0, r, 0.5*r**2, h, 1.0); st.latex(rf"\text{{solid cylinder: }} v_{{min}} = {K['v_min']:.3f}\ \mathrm{{m/s}}")
    else: st.warning("h must be below r.")

elif sec.startswith("7"):
    st.markdown("""
| Given / asked for | Method | Topics |
|---|---|---|
| forces ↔ accelerations at one instant | ΣF = mā, ΣM_G = Īα | 04, 09 |
| speeds ↔ positions | work–energy | 05, 10 |
| speeds ↔ times; impulsive forces | impulse–momentum | 06, 10 |
| impacts | momentum about the right point + restitution | 06, 10 |
| linkage velocities and accelerations | relative motion, IC | 08 |
""")

else:
    ex = st.selectbox("Illustrative Problem", ["10.1 Braking a load being lowered", "10.2 Steel coil rolling 20 m", "10.3 Loading ramp (energy and IC)", "10.4 Winch motor power",
                                               "10.5 Time for a hoist to reach speed", "10.6 Slewing crane pulling in its load", "10.7 Pendulum impact tester", "10.8 Cable reel into a kerb"])
    lat = {"10.1": r"T_1 = 700\ \mathrm J;\ U = 2943 - 3.75M_b \Rightarrow M_b = 971.5\ \mathrm{N\,m}",
           "10.2": r"v = \sqrt{\tfrac43 gh} = 6.740;\ \text{pipe } 5.837;\ \text{block } 8.255\ \mathrm{m/s}",
           "10.3": r"\omega = 1.1463\ \mathrm{rad/s};\ v_A = 3.684;\ v_B = 4.391\ \mathrm{m/s}",
           "10.4": r"M = 775.75\ \mathrm{N\,m};\ P = 3878.8\ \mathrm W;\ v_{max} = 2.320\ \mathrm{m/s}",
           "10.5": r"t = 52.5(5)/164.25 = 1.598\ \mathrm s",
           "10.6": r"\omega_2 = 0.6154\ \mathrm{rad/s};\ T: 400 \to 1231\ \mathrm{kJ}",
           "10.7": r"\omega_1 = 4.952;\ v_2 = 3.566\ \mathrm{m/s};\ \omega_2 = 0.4952;\ \Delta T = 26.49\ \mathrm J",
           "10.8": r"\omega_2 = 1.7333\,v_1;\ v_1 \ge 1.320\ \mathrm{m/s}"}
    st.latex(lat[ex.split()[0]])
