import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import impulse_of_force, direct_impact, oblique_impact

setup()
st.title("T06 · Step-by-step solvers")
st.caption("Choose a positive direction and keep it. Then check each step here.")
G = 9.81

tool = st.radio("Solver", ["Impulse and momentum", "Average impact force", "Direct impact", "Oblique impact", "Bounce off a fixed surface", "Pile driver"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Impulse"):
    st.markdown("Straight-line motion: a force F(t) acts from t₁ to t₂ together with an optional constant force (e.g. −friction).")
    c = st.columns([3, 1, 1, 1, 1, 1]); text = c[0].text_input("F(t) in N", value="25*t"); F0 = c[1].number_input("constant force (N)", value=-58.86)
    t1 = c[2].number_input("t₁ (s)", value=3.1392); t2 = c[3].number_input("t₂ (s)", value=6.0); m = c[4].number_input("m (kg)", value=20.0, min_value=0.001); v1 = c[5].number_input("v₁ (m/s)", value=0.0)
    try:
        F, T = safe_expr(text, "t")
    except Exception as e:
        st.error(f"Could not read the formula: {e}"); st.stop()
    I1 = impulse_of_force(F, t1, t2, t=T); I0 = F0*(t2 - t1)
    st.markdown("**Step 1 — impulses (Eq. 6–1)**"); st.latex(rf"\int_{{{t1:g}}}^{{{t2:g}}}\left({sp.latex(F)}\right)dt = {I1:.4f},\qquad {F0:g}\,({t2:g} - {t1:g}) = {I0:.4f}\ \mathrm{{N\,s}}")
    st.markdown("**Step 2 — impulse and momentum (Eq. 6–2)**"); st.latex(rf"{m:g}({v1:g}) + {I1 + I0:.4f} = {m:g}\,v_2 \;\Rightarrow\; v_2 = {(m*v1 + I1 + I0)/m:.4f}\ \mathrm{{m/s}}")
    st.caption("Check that the body is actually moving over the whole interval (static friction phase!).")

elif tool.startswith("Average"):
    c = st.columns(4); m = c[0].number_input("m (kg)", value=1500.0, min_value=0.001); v1 = c[1].number_input("v before (m/s, + towards the obstacle)", value=13.889)
    v2 = c[2].number_input("v after (m/s)", value=-1.389); dt = c[3].number_input("contact time (s)", value=0.12, min_value=1e-6)
    Imp = m*(v2 - v1)
    st.markdown("**Step 1 — impulse = change of momentum**"); st.latex(rf"\mathrm{{Imp}} = m(v_2 - v_1) = {m:g}({v2:g} - {v1:g}) = {Imp:.2f}\ \mathrm{{N\,s}}")
    st.markdown("**Step 2 — average force**"); st.latex(rf"F_{{avg}} = \frac{{\mathrm{{Imp}}}}{{\Delta t}} = {Imp/dt:.1f}\ \mathrm N = {abs(Imp/dt)/(m*G):.2f}\,W")

elif tool.startswith("Direct"):
    c = st.columns(5); mA = c[0].number_input("m_A (kg)", value=2.0, min_value=0.0001); vA = c[1].number_input("v_A (m/s)", value=6.0)
    mB = c[2].number_input("m_B (kg)", value=3.0, min_value=0.0001); vB = c[3].number_input("v_B (m/s)", value=-2.0); e = c[4].number_input("e", value=0.6, min_value=0.0, max_value=1.0)
    if vA <= vB:
        st.info("v_A ≤ v_B: A never catches B, so there is no impact."); st.stop()
    r = direct_impact(mA, vA, mB, vB, e)
    st.markdown("**Step 1 — momentum (Eq. 6–5)**"); st.latex(rf"{mA:g}({vA:g}) + {mB:g}({vB:g}) = {mA:g}v_A' + {mB:g}v_B' = {mA*vA + mB*vB:.4f}")
    st.markdown("**Step 2 — restitution (Eq. 6–6)**"); st.latex(rf"v_B' - v_A' = {e:g}\,[{vA:g} - ({vB:g})] = {e*(vA - vB):.4f}")
    st.markdown("**Step 3 — solve**"); st.latex(rf"v_A' = {r['vA2']:.4f}\ \mathrm{{m/s}},\qquad v_B' = {r['vB2']:.4f}\ \mathrm{{m/s}}")
    st.markdown("**Step 4 — energy**"); st.latex(rf"\Delta T = {r['T_loss']:.4f}\ \mathrm J\ \text{{lost}};\qquad \text{{impulse on B}} = {r['impulse_on_B']:.4f}\ \mathrm{{N\,s}}")

elif tool.startswith("Oblique"):
    st.markdown("Angles are measured from the line of impact n (the line of centres, from A to B), positive towards t.")
    c = st.columns(7); mA = c[0].number_input("m_A", value=0.2, min_value=0.0001); vA = c[1].number_input("v_A", value=4.0, min_value=0.0); aA = c[2].number_input("angle A (°)", value=30.0)
    mB = c[3].number_input("m_B", value=0.2, min_value=0.0001); vB = c[4].number_input("v_B", value=0.0, min_value=0.0); aB = c[5].number_input("angle B (°)", value=0.0); e = c[6].number_input("e", value=0.8, min_value=0.0, max_value=1.0)
    An, At, Bn, Bt = vA*np.cos(np.radians(aA)), vA*np.sin(np.radians(aA)), vB*np.cos(np.radians(aB)), vB*np.sin(np.radians(aB))
    if An <= Bn:
        st.info("The n-components are not approaching (v_An ≤ v_Bn): no impact."); st.stop()
    r = oblique_impact(mA, vA, aA, mB, vB, aB, e); d = direct_impact(mA, An, mB, Bn, e)
    st.markdown("**Step 1 — components**"); st.latex(rf"(v_A)_n = {An:.4f},\ (v_A)_t = {At:.4f};\qquad (v_B)_n = {Bn:.4f},\ (v_B)_t = {Bt:.4f}")
    st.markdown("**Step 2 — along n: momentum and e; along t: unchanged**"); st.latex(rf"(v_A')_n = {d['vA2']:.4f},\quad (v_B')_n = {d['vB2']:.4f}")
    st.markdown("**Step 3 — recombine**"); st.latex(rf"v_A' = {r['vA2']:.4f}\ \text{{at}}\ {r['angA2_deg']:.2f}^\circ,\qquad v_B' = {r['vB2']:.4f}\ \text{{at}}\ {r['angB2_deg']:.2f}^\circ\ \text{{to }} n;\qquad \Delta T = {r['T_loss']:.4f}\ \mathrm J")

elif tool.startswith("Bounce"):
    c = st.columns(3); v = c[0].number_input("impact speed (m/s)", value=10.0, min_value=0.0); a = c[1].number_input("angle to the surface (°)", value=40.0, min_value=0.0, max_value=90.0)
    e = c[2].number_input("e", value=0.6, min_value=0.0, max_value=1.0)
    vt, vn = v*np.cos(np.radians(a)), e*v*np.sin(np.radians(a))
    st.markdown("**Step 1 — tangential unchanged, normal reversed and multiplied by e**"); st.latex(rf"v_t' = {v:g}\cos{a:g}^\circ = {vt:.4f},\qquad v_n' = {e:g}({v:g}\sin{a:g}^\circ) = {vn:.4f}")
    st.markdown("**Step 2 — combine**"); st.latex(rf"v' = {np.hypot(vt, vn):.4f}\ \mathrm{{m/s}}\ \text{{at}}\ {np.degrees(np.arctan2(vn, vt)):.2f}^\circ\ \text{{to the surface}}")
    with st.expander("Drop test: find e from two heights"):
        h1 = st.number_input("drop height (m)", value=2.0, min_value=1e-6); h2 = st.number_input("rebound height (m)", value=1.2, min_value=0.0)
        st.latex(rf"e = \sqrt{{h_2/h_1}} = {np.sqrt(h2/h1):.4f}")

else:
    c = st.columns(5); h = c[0].number_input("drop (m)", value=2.0, min_value=0.0); mH = c[1].number_input("hammer (kg)", value=500.0, min_value=0.01)
    mP = c[2].number_input("pile (kg)", value=100.0, min_value=0.01); R = c[3].number_input("resistance (kN)", value=150.0, min_value=0.0); e = c[4].number_input("e", value=0.0, min_value=0.0, max_value=1.0)
    vH = np.sqrt(2*G*h); r = direct_impact(mH, vH, mP, 0, e)
    st.markdown("**Stage 1 — fall (energy)**"); st.latex(rf"v_H = \sqrt{{2gh}} = {vH:.4f}\ \mathrm{{m/s}}")
    st.markdown("**Stage 2 — impact (momentum + e)**"); st.latex(rf"v_H' = {r['vA2']:.4f},\ v_P' = {r['vB2']:.4f}\ \mathrm{{m/s}};\qquad \text{{lost}}\ {r['T_loss']:.1f}\ \mathrm J")
    m = mH + mP if e == 0 else mP; net = R*1000 - m*G
    st.markdown("**Stage 3 — penetration (work–energy)**" + ("" if e == 0 else " — pile alone, the hammer has bounced"))
    if net <= 0:
        st.error("The resistance cannot even hold the weight: the pile keeps sinking.")
    else:
        st.latex(rf"\tfrac12({m:g})({r['vB2']:.4f})^2 = ({R*1000:g} - {m*G:.1f})\,d \;\Rightarrow\; d = {0.5*m*r['vB2']**2/net*1000:.2f}\ \mathrm{{mm}}")
