import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np, sympy as sp
import plotly.graph_objects as go
from mec310dyn import t as T, kinematics_from_x, total_distance, reversal_times

setup("T01 Learn", "📘")
st.title("T01 · Introduction to Dynamics — Learn")
st.caption("Beer, Johnston & Cornwell Ch. 11 intro and §11.1A · Session 1, Mon 4 Jan 2027")

sec = st.radio("Section", ["1 What is dynamics?", "2 Newton's laws & weight", "3 Units & dimensions", "4 Position, velocity, acceleration", "5 Motion graphs", "6 Worked examples"], horizontal=True, label_visibility="collapsed")

if sec.startswith("1"):
    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown(
            """
**Dynamics** is the branch of mechanics dealing with bodies in **accelerated motion**. Statics assumed ΣF = 0; dynamics removes that restriction.

It has two parts, and kinematics always comes first:
- **Kinematics** — the *geometry* of motion: x, v, a and t, with no reference to forces. *How far does a car travel while reaching 100 km/h in 8 s?*
- **Kinetics** — the *causes* of motion: forces ↔ mass × acceleration. *What tyre force does that take?*

**Particle or rigid body?** A modelling choice, not a property of the object.
- **Particle:** mass but no size; use it when rotation does not matter (a ship on a 6 000 km voyage, a projectile).
- **Rigid body:** size and shape, with fixed distances between points; use it when rotation matters (a ship rolling, a connecting rod, a turbine rotor).
"""
        )
    with c2:
        fig = go.Figure()
        boxes = [("Mechanics", 0.5, 0.92, NAVY), ("Rigid bodies", 0.2, 0.68, BLUE), ("Deformable bodies", 0.5, 0.68, BLUE), ("Fluids", 0.8, 0.68, BLUE),
                 ("Statics", 0.08, 0.44, "#DCE6F2"), ("Dynamics", 0.32, 0.44, "#F9E4B7"), ("Kinematics", 0.2, 0.2, "white"), ("Kinetics", 0.44, 0.2, "white")]
        for name, x, y, col in boxes:
            fig.add_shape(type="rect", x0=x-0.11, x1=x+0.11, y0=y-0.07, y1=y+0.07, fillcolor=col, line=dict(color=NAVY))
            fig.add_annotation(x=x, y=y, text=f"<b>{name}</b>", showarrow=False, font=dict(color="white" if col in (NAVY, BLUE) else NAVY, size=12))
        for (x1, y1, x2, y2) in [(0.5,0.85,0.2,0.75),(0.5,0.85,0.5,0.75),(0.5,0.85,0.8,0.75),(0.2,0.61,0.08,0.51),(0.2,0.61,0.32,0.51),(0.32,0.37,0.2,0.27),(0.32,0.37,0.44,0.27)]:
            fig.add_shape(type="line", x0=x1, y0=y1, x1=x2, y1=y2, line=dict(color=NAVY, width=1))
        fig.update_xaxes(visible=False, range=[-0.05, 1]); fig.update_yaxes(visible=False, range=[0.08, 1.02])
        fig.update_layout(height=330, margin=dict(l=0, r=0, t=0, b=0), plot_bgcolor="white")
        st.plotly_chart(fig, width="stretch")
        st.caption("Figure 1–1 · MEC 310 is the shaded branch")
    st.markdown("**Course map:** kinematics of particles (Ch. 11) → kinetics of particles: Newton (Ch. 12) → energy & momentum (Ch. 13) → systems of particles (Ch. 14) → rigid-body kinematics (Ch. 15) → rigid-body kinetics (Ch. 16–17).")

elif sec.startswith("2"):
    st.markdown("Four basic quantities: **space, time, mass** (absolute, independent) and **force** (defined through the second law). Valid far below light speed and far above atomic scale.")
    st.markdown("**First law (inertia).** No unbalanced force → velocity stays constant (including zero).")
    st.markdown("**Second law.** Unbalanced force → acceleration in its direction, proportional to it. Valid only in a **Newtonian (inertial) frame** — fixed or moving at constant velocity; Earth-fixed axes are fine for engineering.")
    eq(r"\sum \mathbf{F} = m\,\mathbf{a}", "1–1")
    st.markdown("**Third law.** Action and reaction: same magnitude and line of action, opposite sense — why free-body diagrams isolate *one* body.")
    st.markdown("**Gravitation and weight.**")
    eq(r"F = G\,\frac{M m}{r^{2}}, \qquad G = 6.674\times10^{-11}\ \mathrm{m^3/(kg\,s^2)}", "1–2")
    eq(r"W = m g, \qquad g = \frac{GM}{R^{2}} \approx 9.81\ \mathrm{m/s^2} = 32.2\ \mathrm{ft/s^2}", "1–3")
    st.markdown('<div class="warn"><b>Mass is not weight.</b> A 70 kg engineer is 70 kg everywhere. Weight is a force: 687 N on Earth, 113 N on the Moon. Never write "a 500 N mass".</div>', unsafe_allow_html=True)
    with st.expander("Try it: g at altitude (Eq. 1–2)"):
        h = st.slider("Altitude above Earth's surface (km)", 0, 36000, 400, 100)
        R = 6370.0
        gh = 9.81 * (R / (R + h)) ** 2
        st.metric("g at that altitude", f"{gh:.3f} m/s²", f"{gh/9.81*100:.1f}% of surface value")
        st.caption("At the ISS (400 km) gravity is still ~89% of surface g — astronauts float because they and the station are in free fall together.")

elif sec.startswith("3"):
    st.markdown("Three base quantities are chosen; the fourth is **derived** from ΣF = ma so no conversion constant is needed.")
    st.markdown(
        """
| Quantity | SI | US customary |
|---|---|---|
| Length | metre (m) — base | foot (ft) — base |
| Time | second (s) — base | second (s) — base |
| Mass | kilogram (kg) — base | slug = lb·s²/ft — **derived** |
| Force | newton = kg·m/s² — **derived** | pound (lb) — base |
| g | 9.81 m/s² | 32.2 ft/s² |

SI is an **absolute** system (mass is base); US customary is **gravitational** (force is base, m = W/g).
"""
    )
    with st.expander("Unit converter"):
        c1, c2, c3 = st.columns(3)
        v = c1.number_input("Speed", value=120.0); u = c1.selectbox("from", ["km/h", "m/s", "mi/h", "ft/s", "knot"])
        to_ms = {"km/h": 1/3.6, "m/s": 1, "mi/h": 0.44704, "ft/s": 0.3048, "knot": 0.514444}
        ms = v * to_ms[u]
        c2.metric("m/s", f"{ms:.3f}"); c2.metric("km/h", f"{ms*3.6:.2f}"); c3.metric("ft/s", f"{ms/0.3048:.2f}"); c3.metric("knot", f"{ms/0.514444:.2f}")
        f = st.number_input("Force (N)", value=1000.0); st.write(f"= **{f/4.448:.1f} lb** = **{f/4448:.3f} kip**")
    st.markdown("**Dimensional homogeneity.** Every term must have the same dimensions. Check before substituting numbers:")
    eq(r"x = v_0 t + \tfrac12 a t^2 \;\rightarrow\; [L] = \left[\tfrac{L}{T}\right][T] + \left[\tfrac{L}{T^2}\right][T^2] = [L] + [L]\ \checkmark")
    st.markdown("A homogeneous equation can still be wrong (the ½ isn't checked); a non-homogeneous one is *certainly* wrong.")
    st.markdown("**Numerical accuracy.** Three significant figures (four if the number starts with 1); keep full precision in intermediate steps; always give units.")

elif sec.startswith("4"):
    st.markdown("A particle on a straight line is in **rectilinear motion**; one coordinate x from a fixed origin O describes it. Choose a positive direction and keep it.")
    eq(r"\Delta x = x_2 - x_1 \quad\text{(displacement: signed, start and end only)}")
    st.markdown("**Total distance** adds |Δx| over each interval in which the particle moves one way — find where v = 0 first.")
    eq(r"v = \lim_{\Delta t\to0}\frac{\Delta x}{\Delta t} = \frac{dx}{dt} = \dot x", "1–4")
    eq(r"a = \frac{dv}{dt} = \frac{d^2x}{dt^2} = \ddot x", "1–5")
    eq(r"a = v\,\frac{dv}{dx}\quad\text{(chain rule; use when } a = f(x)\text{)}", "1–6")
    st.markdown('<div class="warn"><b>The sign of a is not "speeding up / slowing down".</b> Speeding up ⇔ v and a have the same sign. A particle moving in −x with a &lt; 0 is speeding up.</div>', unsafe_allow_html=True)
    st.markdown("**Try it:** drag the time and watch the particle and the signs.")
    tt = st.slider("t (s)", 0.0, 5.0, 0.6, 0.05)
    x = 2*T**3 - 15*T**2 + 24*T + 4
    v, a = kinematics_from_x(x)
    xv, vv, av = float(x.subs(T, tt)), float(v.subs(T, tt)), float(a.subs(T, tt))
    fig = go.Figure()
    fig.add_shape(type="line", x0=-15, x1=20, y0=0, y1=0, line=dict(color="black", width=2))
    fig.add_trace(go.Scatter(x=[xv], y=[0], mode="markers", marker=dict(size=22, color=BLUE), name="particle"))
    fig.add_annotation(x=xv, y=0, ax=xv + np.sign(vv) * min(abs(vv), 15) * 0.6 if vv else xv, ay=0.5, axref="x", ayref="y", text="", showarrow=True, arrowhead=2, arrowcolor=BLUE, arrowwidth=3)
    fig.add_annotation(x=xv, y=0, ax=xv + np.sign(av) * min(abs(av), 15) * 0.4 if av else xv, ay=-0.5, axref="x", ayref="y", text="", showarrow=True, arrowhead=2, arrowcolor=RED, arrowwidth=3)
    fig.add_annotation(x=0, y=-0.25, text="O", showarrow=False)
    fig.update_xaxes(range=[-15, 20], title="x (m)"); fig.update_yaxes(visible=False, range=[-1, 1])
    fig.update_layout(height=220, margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
    st.plotly_chart(fig, width="stretch")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("x", f"{xv:.2f} m"); c2.metric("v (blue arrow)", f"{vv:.2f} m/s"); c3.metric("a (red arrow)", f"{av:.2f} m/s²")
    state = "speeding up" if vv * av > 0 else ("slowing down" if vv * av < 0 else "instantaneously at rest / a = 0")
    c4.metric("Motion", state)

elif sec.startswith("5"):
    st.markdown(
        """
| Graph | Slope gives | Area under the curve gives |
|---|---|---|
| x–t | v | — |
| v–t | a | displacement x₂ − x₁ |
| a–t | (jerk — not used) | change in velocity v₂ − v₁ |

1. x–t maximum/minimum ⇒ v = 0 (reversal). 2. v–t maximum/minimum ⇒ a = 0. 3. Area below the t-axis is negative displacement; add absolute areas for distance. 4. Constant a ⇒ v–t straight, x–t parabola.
"""
    )
    st.markdown("**Build a motion from an a–t profile** (like the metro-train problem):")
    c = st.columns(5)
    a1 = c[0].number_input("a₁ (m/s²)", value=1.0); t1 = c[1].number_input("until t₁ (s)", value=20.0, min_value=0.1)
    t2 = c[2].number_input("cruise until t₂ (s)", value=80.0, min_value=0.1); a3 = c[3].number_input("a₃ (m/s²)", value=-0.8); t3 = c[4].number_input("until t₃ (s)", value=105.0, min_value=0.1)
    tt = np.linspace(0, t3, 600)
    aa = np.where(tt < t1, a1, np.where(tt < t2, 0.0, a3))
    vv = np.concatenate([[0], np.cumsum((aa[1:] + aa[:-1]) / 2 * np.diff(tt))])
    xx = np.concatenate([[0], np.cumsum((vv[1:] + vv[:-1]) / 2 * np.diff(tt))])
    from plotly.subplots import make_subplots
    fig = make_subplots(rows=3, cols=1, shared_xaxes=True, subplot_titles=("a–t", "v–t (area = displacement)", "x–t"))
    fig.add_trace(go.Scatter(x=tt, y=aa, line=dict(color=RED)), 1, 1)
    fig.add_trace(go.Scatter(x=tt, y=vv, line=dict(color=BLUE), fill="tozeroy", fillcolor="rgba(46,117,182,0.15)"), 2, 1)
    fig.add_trace(go.Scatter(x=tt, y=xx, line=dict(color=NAVY)), 3, 1)
    fig.update_layout(height=520, showlegend=False, margin=dict(l=10, r=10, t=30, b=10)); fig.update_xaxes(title="t (s)", row=3)
    st.plotly_chart(fig, width="stretch")
    k1, k2, k3 = st.columns(3)
    k1.metric("v_max", f"{vv.max():.2f} m/s"); k2.metric("v at end", f"{vv[-1]:.2f} m/s"); k3.metric("Distance (area under v–t)", f"{xx[-1]:.1f} m")

else:
    ex = st.selectbox("Illustrative Problem", ["1.1 Container lifted by a quay crane", "1.4 Motion defined by x(t)", "1.6 Acceleration given as a function of time"])
    if ex.startswith("1.1"):
        st.markdown("A loaded 20 ft container has m = 24 000 kg. (a) Weight in kN and lb. (b) Cable tension when lifted with a = 0.50 m/s² upward.")
        st.markdown("**Step 1 — Weight (Eq. 1–3)**"); st.latex(r"W = mg = 24\,000(9.81) = 235\,440\ \mathrm{N} = 235\ \mathrm{kN} = 52\,900\ \mathrm{lb}")
        st.markdown("**Step 2 — Model: particle; FBD = kinetic diagram; up positive.**")
        st.markdown("**Step 3 — Newton's second law (Eq. 1–1)**"); st.latex(r"+\uparrow\ \sum F_y = ma_y:\quad T - mg = ma \;\Rightarrow\; T = m(g+a) = 24\,000(10.31) = 247\ \mathrm{kN}")
        st.markdown("**Step 4 — Reflect.** T/W = 1.05 > 1 ✓ — cranes are rated with a *dynamic factor* for exactly this.")
    elif ex.startswith("1.4"):
        st.markdown("x = 2t³ − 15t² + 24t + 4 (m, s). Find the reversal times, the displacement and total distance 0–5 s, and when the particle speeds up.")
        st.latex(r"v = 6t^2 - 30t + 24 = 6(t-1)(t-4), \qquad a = 12t - 30")
        st.markdown("**v = 0 at t = 1 s and 4 s.** x(0)=4, x(1)=15, x(4)=−12, x(5)=−1 m.")
        st.latex(r"\Delta x = -1-4 = -5\ \mathrm{m};\qquad d = |15-4| + |-12-15| + |-1+12| = 49\ \mathrm{m}")
        st.markdown("| Interval | v | a | Motion |\n|---|---|---|---|\n| 0–1 s | + | − | slowing |\n| 1–2.5 s | − | − | **speeding up** |\n| 2.5–4 s | − | + | slowing |\n| > 4 s | + | + | **speeding up** |")
        st.caption("Open *T01 Simulate* to watch this motion, or *T01 Solve* to run it with your own numbers.")
    else:
        st.markdown("a = 6t m/s², with v = 2 m/s and x = 0 at t = 0. Find v and x at t = 3 s.")
        st.latex(r"\int_2^v dv = \int_0^t 6t\,dt \Rightarrow v = 2 + 3t^2;\qquad \int_0^x dx = \int_0^t (2+3t^2)\,dt \Rightarrow x = 2t + t^3")
        st.latex(r"v(3) = 29\ \mathrm{m/s},\qquad x(3) = 33\ \mathrm{m}")
        st.markdown("**Check:** differentiate back — dx/dt = 2 + 3t² = v ✓, dv/dt = 6t = a ✓. v never changes sign, so the distance is also 33 m.")
