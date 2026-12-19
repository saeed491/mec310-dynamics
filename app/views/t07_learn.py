import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
import plotly.graph_objects as go
from mec310dyn import mass_centre, system_momentum, stream_force, rocket_velocity

setup()
st.title("T07 · Systems of Particles — Learn")
st.caption("Beer, Johnston & Cornwell §14.1–14.3 · Session 8, Wed 27 Jan 2027 · Project progress check 1 today")
G = 9.81

sec = st.radio("Section", ["1 Newton for a system", "2 Mass centre", "3 Energy of a system", "4 Steady streams", "5 Variable mass", "6 Choosing a method", "7 Worked examples"],
               horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    eq(r"\sum\mathbf F_{ext} = \sum_i m_i\mathbf a_i", "7–1"); eq(r"\sum\mathbf M_O = \sum_i\mathbf r_i\times m_i\mathbf a_i", "7–2")
    st.markdown("Each particle feels **external** forces (from outside the boundary you draw) and **internal** forces from the other particles. "
                "Internal forces come in equal and opposite pairs along one line (Newton's third law), so they cancel in both the force sum and the moment sum.")
    st.info("Decide what is inside the system first. A towline between a tug and a barge is internal to the tug–barge system, but external to the barge alone.")

elif sec.startswith("2"):
    eq(r"m\,\bar{\mathbf r} = \sum m_i\mathbf r_i", "7–3"); eq(r"\mathbf L = \sum m_i\mathbf v_i = m\bar{\mathbf v}", "7–4"); eq(r"\sum\mathbf F_{ext} = m\,\bar{\mathbf a}", "7–5")
    st.markdown("**The mass centre moves like one particle carrying all the mass and all the external forces.** Try it: drag the masses' positions.")
    c = st.columns(3); data = []
    for i, (cc, dm, dx, dy) in enumerate(zip(c, [20, 5, 15], [0.0, 4.0, 2.0], [0.0, 0.0, 3.0])):
        m_ = cc.number_input(f"m{i+1} (kg)", value=float(dm), min_value=0.1, key=f"m{i}"); x_ = cc.number_input(f"x{i+1} (m)", value=dx, key=f"x{i}"); y_ = cc.number_input(f"y{i+1} (m)", value=dy, key=f"y{i}")
        data.append((m_, x_, y_))
    ms = [d[0] for d in data]; rs = [(d[1], d[2]) for d in data]; G_ = mass_centre(ms, rs)
    fig = go.Figure([go.Scatter(x=[r[0] for r in rs], y=[r[1] for r in rs], mode="markers+text", text=[f"m{i+1}" for i in range(3)], textposition="top center",
                                marker=dict(size=[10 + 2*np.sqrt(m) for m in ms], color=BLUE)),
                     go.Scatter(x=[G_[0]], y=[G_[1]], mode="markers+text", text=["G"], textposition="bottom center", marker=dict(size=16, color="#B8860B", symbol="cross"))])
    fig.update_layout(height=320, showlegend=False, yaxis_scaleanchor="x", margin=dict(l=10, r=10, t=10, b=10)); st.plotly_chart(fig, width="stretch")
    st.latex(rf"\bar{{\mathbf r}} = ({G_[0]:.3f},\ {G_[1]:.3f})\ \mathrm m")

elif sec.startswith("3"):
    eq(r"\mathbf H_O = \sum\mathbf r_i\times m_i\mathbf v_i,\qquad \sum\mathbf M_O = \dot{\mathbf H}_O", "7–6")
    eq(r"T = \tfrac12 m\bar v^2 + \sum\tfrac12 m_i v_i'^2", "7–9")
    st.markdown("Internal forces cancel in momentum but **not** in work. Internal events (a burst, a coupling, a spring) can change T′ — the energy of motion relative to G — but never ½mv̄².")
    c = st.columns(4); mA = c[0].number_input("m_A (t)", value=200.0, min_value=0.1); vA = c[1].number_input("v_A (m/s)", value=2.0)
    mB = c[2].number_input("m_B (t)", value=800.0, min_value=0.1); vB = c[3].number_input("v_B (m/s)", value=0.0)
    mA *= 1000; mB *= 1000; vbar = (mA*vA + mB*vB)/(mA + mB); T = 0.5*mA*vA**2 + 0.5*mB*vB**2; TG = 0.5*(mA + mB)*vbar**2
    st.latex(rf"\bar v = {vbar:.3f}\ \mathrm{{m/s}};\quad T = {T/1000:.1f}\ \mathrm{{kJ}} = \underbrace{{{TG/1000:.1f}}}_{{\frac12 m\bar v^2}} + \underbrace{{{(T-TG)/1000:.1f}}}_{{T'}}\ \mathrm{{kJ}}")
    st.caption("If the bodies end up moving together (coupling, a towline snatching taut), all of T′ is lost.")

elif sec.startswith("4"):
    eq(r"\sum\mathbf F = \dot m\,(\mathbf v_B - \mathbf v_A)", "7–10")
    st.markdown("Force **on the stream** for a steady flow through a device; the stream pushes the device the opposite way. Use vectors.")
    c = st.columns(3); d = c[0].number_input("jet diameter (mm)", value=50.0, min_value=1.0); v = c[1].number_input("jet speed (m/s)", value=25.0, min_value=0.1)
    b = c[2].slider("turning angle β (deg)", 0, 180, 120)
    md = 1000*np.pi*(d/1000)**2/4*v; r = stream_force(md, (v, 0), (v*np.cos(np.radians(b)), v*np.sin(np.radians(b))))
    st.latex(rf"\dot m = {md:.2f}\ \mathrm{{kg/s}};\quad \mathbf F_{{vane}} = ({r['F_on_device'][0]:.0f},\ {r['F_on_device'][1]:.0f})\ \mathrm N,\ |\mathbf F| = {r['magnitude']:.0f}\ \mathrm N")
    st.caption("A conveyor that picks up material at rest needs F = ṁv and P = ṁv²; half of that power is lost to slip.")

elif sec.startswith("5"):
    eq(r"m\frac{dv}{dt} = \dot m\,u - mg", "7–11"); eq(r"v = u\ln\frac{m_0}{m_0 - \dot m t} - g t", "7–12")
    c = st.columns(4); m0 = c[0].number_input("m₀ (kg)", value=10000.0, min_value=1.0); mf = c[1].number_input("propellant (kg)", value=6000.0, min_value=0.0)
    md = c[2].number_input("ṁ (kg/s)", value=60.0, min_value=0.01); u = c[3].number_input("u (m/s)", value=2500.0, min_value=1.0)
    if md*u <= m0*G:
        st.warning(f"Thrust {md*u/1000:.1f} kN does not exceed the weight {m0*G/1000:.1f} kN: no lift-off.")
    elif mf >= m0:
        st.warning("The propellant must be less than the initial mass.")
    else:
        tb = mf/md; ts = np.linspace(0, tb, 150); v = [rocket_velocity(u, m0, md, t)["v"] for t in ts]
        fig = go.Figure(go.Scatter(x=ts, y=v, line=dict(color=NAVY, width=3))); fig.update_layout(height=280, xaxis_title="t (s)", yaxis_title="v (m/s)", margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, width="stretch"); st.latex(rf"\text{{thrust}} = {md*u/1000:.1f}\ \mathrm{{kN}};\quad t_b = {tb:.1f}\ \mathrm s;\quad v_b = {v[-1]:.0f}\ \mathrm{{m/s}}")

elif sec.startswith("6"):
    st.markdown("""
| The question asks for… | Use |
|---|---|
| where a system ends up, no external force | the mass centre does not move (7–3) |
| velocities after a burst, coupling or spring | momentum of the system (7–4) |
| energy released or lost | T before and after; T = ½mv̄² + T′ (7–9) |
| force from a jet, vane, pump or belt | ΣF = ṁ(v_B − v_A) (7–10) |
| rocket or a body losing mass | thrust ṁu, Eqs. 7–11 and 7–12 |
""")
    for s in ["Putting internal forces into ΣF.", "Conserving energy across a burst or coupling.", "Mixing 'relative to the barge' with 'relative to the water'.",
              "Using speeds instead of velocity vectors for a jet turned back.", "Taking the rocket's exhaust speed relative to the ground."]:
        st.markdown(f"- {s}")

else:
    ex = st.selectbox("Illustrative Problem", ["7.1 Shell bursting at the top", "7.2 Walking along a barge", "7.3 Three particles", "7.4 Wagons through a spring buffer",
                                               "7.5 Towline snatching taut", "7.6 Fire-monitor recoil", "7.7 Shiploader conveyor", "7.8 Launch vehicle"])
    lat = {"7.1": r"\mathbf v_B = 300\,\mathbf i - 50\,\mathbf j\ \mathrm{m/s}\ (304\ \mathrm{m/s});\quad \bar x = 200(9.03) = 1806\ \mathrm m",
           "7.2": r"80(6 + \Delta x_b) + 400\Delta x_b = 0 \Rightarrow \Delta x_b = -1.00\ \mathrm m",
           "7.3": r"\bar{\mathbf r} = (1.2,\ 1.1);\ \bar{\mathbf v} = (1.1,\ -0.1);\ H_O = 5.0;\ T = 20.0 = 6.1 + 13.9\ \mathrm J",
           "7.4": r"v = 0.80\ \mathrm{m/s};\ x_{max} = 80.0\ \mathrm{mm};\ v_A' = 0.40,\ v_B' = 1.60\ \mathrm{m/s}",
           "7.5": r"v = 0.40\ \mathrm{m/s};\ \Delta T = 320\ \mathrm{kJ} = T'",
           "7.6": r"\dot m = 500\ \mathrm{kg/s};\ F = 22.5\ \mathrm{kN};\ \text{at } 30^\circ:\ 19.5\ \mathrm{kN},\ 11.25\ \mathrm{kN}",
           "7.7": r"F = 800\ \mathrm N;\ P = 3.2\ \mathrm{kW};\ \tfrac12\dot m v^2 = 1.6\ \mathrm{kW}",
           "7.8": r"\text{thrust } 150\ \mathrm{kN};\ a_0 = 5.19\ \mathrm{m/s^2};\ v_b = 1310\ \mathrm{m/s}"}
    st.latex(lat[ex.split()[0]])
