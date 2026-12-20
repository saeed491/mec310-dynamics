import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import inertia, parallel_axis, pin_reaction, rolling_incline

setup()
st.title("T09 · Step-by-step solvers")
st.caption("Free-body diagram = kinetic diagram (mā at G, couple Īα). Choose the moment point that kills the most unknowns.")
G = 9.81
tool = st.radio("Solver", ["Composite inertia", "Translation", "Drum and hanging load", "Pinned body", "Rolling on a slope"], horizontal=True, label_visibility="collapsed")

if tool.startswith("Composite"):
    import pandas as pd
    st.markdown("Each part: its own Ī and the distance d of its G from the common axis. Use a negative mass for a hole.")
    df = st.data_editor(pd.DataFrame({"part": ["boom", "hook block", "", ""], "m (kg)": [4000.0, 1000.0, 0.0, 0.0], "Ī (kg·m²)": [133333.3, 0.0, 0.0, 0.0], "d (m)": [10.0, 20.0, 0.0, 0.0]}),
                        num_rows="fixed", width="stretch")
    df = df[df["m (kg)"] != 0]
    tot = 0.0
    for _, rw in df.iterrows():
        Ii = parallel_axis(rw["Ī (kg·m²)"], rw["m (kg)"], rw["d (m)"]); tot += Ii
        st.latex(rf"\text{{{rw['part'] or 'part'}}}:\ {rw['Ī (kg·m²)']:g} + {rw['m (kg)']:g}({rw['d (m)']:g})^2 = {Ii:,.2f}")
    M = df["m (kg)"].sum()
    st.latex(rf"I = {tot:,.2f}\ \mathrm{{kg\,m^2}}" + (rf";\quad k = {np.sqrt(tot/M):.4f}\ \mathrm m" if M > 0 and tot > 0 else ""))

elif tool.startswith("Translation"):
    st.markdown("Vehicle braking (a < 0) or accelerating (a > 0) on level ground, friction at road level. G is d_f behind the front axle and d_r ahead of the rear axle.")
    c = st.columns(5); m = c[0].number_input("m (kg)", value=12000.0, min_value=0.1); h = c[1].number_input("h of G (m)", value=1.5, min_value=0.0)
    df_ = c[2].number_input("d_f (m)", value=2.0, min_value=0.0); dr = c[3].number_input("d_r (m)", value=3.0, min_value=0.0); a = c[4].number_input("a (m/s², + forward)", value=-5.0)
    if df_ + dr <= 0:
        st.warning("Wheelbase must be positive."); st.stop()
    Nf = (m*G*dr - m*a*h)/(df_ + dr); Nr = m*G - Nf
    st.markdown("**Step 1 — ΣF_y = 0 and total friction**"); st.latex(rf"N_f + N_r = {m*G:,.0f}\ \mathrm N;\quad F = m a = {m*a:,.0f}\ \mathrm N")
    st.markdown("**Step 2 — ΣM_G = 0 (translation)**"); st.latex(rf"N_f({df_:g}) - N_r({dr:g}) + F({h:g}) = 0")
    st.markdown("**Step 3 — solve**"); st.latex(rf"N_f = {Nf:,.0f}\ \mathrm N;\quad N_r = {Nr:,.0f}\ \mathrm N")
    if min(Nf, Nr) < 0:
        st.error("A negative reaction means that axle lifts off: the vehicle would tip.")

elif tool.startswith("Drum"):
    st.markdown("A load hangs from a cable wound on a drum. Positive a = load moving **up**. Positive M = motor torque lifting.")
    c = st.columns(4); I = c[0].number_input("drum Ī (kg·m²)", value=24.0, min_value=0.0); r = c[1].number_input("r (m)", value=0.4, min_value=0.001)
    m = c[2].number_input("load (kg)", value=200.0, min_value=0.0); M = c[3].number_input("M (N·m)", value=1000.0)
    a = r*(M - m*G*r)/(I + m*r**2); T = m*(G + a)
    st.markdown("**Step 1 — drum and load**"); st.latex(rf"M - Tr = \bar I\alpha \qquad T - mg = ma \qquad a = r\alpha")
    st.markdown("**Step 2 — eliminate T**"); st.latex(rf"\alpha = \frac{{{M:g} - {m:g}(9.81)({r:g})}}{{{I:g} + {m:g}({r:g})^2}} = {a/r:.4f}\ \mathrm{{rad/s^2}}")
    st.markdown("**Step 3 — load and tension**"); st.latex(rf"a = {a:.4f}\ \mathrm{{m/s^2}};\quad T = {T:.1f}\ \mathrm N")
    if T < 0:
        st.error("T < 0: the cable would go slack — the drum cannot pull the load down faster than free fall.")

elif tool.startswith("Pinned"):
    c = st.columns(5); m = c[0].number_input("m (kg)", value=1500.0, min_value=0.001); I = c[1].number_input("Ī (kg·m²)", value=18000.0, min_value=0.0)
    rb = c[2].number_input("r̄ = OG (m)", value=6.0, min_value=0.0); th = c[3].number_input("OG angle above horizontal (deg)", value=60.0); w = c[4].number_input("ω (rad/s)", value=0.0)
    R = pin_reaction(m, I, rb, th, w)
    st.markdown("**Step 1 — I_O (Eq. 9–2)**"); st.latex(rf"I_O = {I:g} + {m:g}({rb:g})^2 = {R['I_O']:,.2f}")
    st.markdown("**Step 2 — ΣM_O = I_O α (Eq. 9–7)**"); st.latex(rf"\alpha = \frac{{-mg\bar r\cos\theta}}{{I_O}} = {R['alpha']:.4f}\ \mathrm{{rad/s^2}}")
    st.markdown("**Step 3 — ā and the pin force R = mā − W**"); st.latex(rf"\bar{{\mathbf a}} = ({R['a_G'][0]:.4f},\ {R['a_G'][1]:.4f});\quad \mathbf R = ({R['R'][0]:,.1f},\ {R['R'][1]:,.1f})\ \mathrm N,\ |\mathbf R| = {np.linalg.norm(R['R']):,.1f}\ \mathrm N")

else:
    c = st.columns(6); m = c[0].number_input("m (kg)", value=500.0, min_value=0.001); r = c[1].number_input("r (m)", value=0.4, min_value=0.001)
    I = c[2].number_input("Ī (kg·m²)", value=40.0, min_value=0.0001); th = c[3].number_input("slope (deg)", value=30.0, min_value=0.0, max_value=89.0)
    ms = c[4].number_input("μ_s", value=0.15, min_value=0.0); mk = c[5].number_input("μ_k", value=0.12, min_value=0.0)
    R = rolling_incline(m, r, I, th, ms, mk)
    st.markdown("**Step 1 — assume rolling**"); st.latex(rf"\bar a = \frac{{g\sin\theta}}{{1 + \bar I/(mr^2)}};\quad F = \frac{{\bar I}}{{r^2}}\bar a;\quad \mu_{{needed}} = {R['mu_needed']:.4f}")
    if R["rolls"]:
        st.markdown("**Step 2 — check: rolls ✓**"); st.latex(rf"\bar a = {R['a_G']:.4f};\ \alpha = {R['alpha']:.4f};\ F = {R['F']:.1f}\ \mathrm N \le {ms:g}({R['N']:.1f})")
    else:
        st.markdown("**Step 2 — check fails: slips**"); st.latex(rf"F = \mu_k N = {R['F']:.1f}\ \mathrm N;\ \bar a = {R['a_G']:.4f}\ \mathrm{{m/s^2}};\ \alpha = \frac{{Fr}}{{\bar I}} = {R['alpha']:.4f}\ \mathrm{{rad/s^2}}")
