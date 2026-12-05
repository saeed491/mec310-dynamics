import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import motion_from_a, uniform_accel, dependent_motion

setup()
st.title("T02 · Step-by-step solvers")
st.caption("Type your numbers; the working appears in the same steps as the lecture notes. Use these to check hand solutions, not replace them.")

tool = st.radio("Solver", ["Integrate a = f(t), f(x) or f(v)", "Constant acceleration (any 3 → the rest)", "Two particles: meeting and gap", "Cables and pulleys"],
                horizontal=True, label_visibility="collapsed")

if tool.startswith("Integrate"):
    case = st.radio("The acceleration depends on", ["time t", "position x", "velocity v"], horizontal=True)
    var = case.split()[-1]
    presets = {"t": "3*t^2 - 2", "x": "-16*x", "v": "-0.5*v"}
    c1, c2, c3 = st.columns([3, 1, 1])
    text = c1.text_input(f"a = f({var})  (use {var}, numbers, + − * / ^, exp, sin, cos, sqrt)", value=presets[var], key=f"expr_{var}")
    v0 = c2.number_input("v₀ (m/s)", value={"t": 4.0, "x": 0.0, "v": 10.0}[var])
    x0 = c3.number_input("x₀ (m)", value={"t": 0.0, "x": 0.25, "v": 0.0}[var])
    try:
        a_expr, sym = safe_expr(text, var)
    except Exception as e:
        st.error(f"Could not read the formula: {e}"); st.stop()
    V0, X0 = sp.nsimplify(v0), sp.nsimplify(x0)
    try:
        if var == "t":
            v, x = motion_from_a(a_expr, sym, v0=V0, x0=X0)
            st.markdown("**Step 1 — dv = a dt, limits from the initial conditions (Eq. 2–1a)**")
            st.latex(rf"\int_{{{sp.latex(V0)}}}^{{v}} dv = \int_0^t \left({sp.latex(a_expr)}\right) dt \;\Rightarrow\; v(t) = {sp.latex(sp.expand(v))}")
            st.markdown("**Step 2 — dx = v dt (Eq. 2–1b)**")
            st.latex(rf"x(t) = {sp.latex(sp.expand(x))}")
            tq = st.number_input("Evaluate at t (s)", value=2.0, min_value=0.0)
            k1, k2 = st.columns(2); k1.metric(f"v({tq:g})", f"{float(v.subs(sym, tq)):.4g} m/s"); k2.metric(f"x({tq:g})", f"{float(x.subs(sym, tq)):.4g} m")
            st.markdown("**Step 3 — Check:** " + ("dv/dt = a ✓" if sp.simplify(sp.diff(v, sym) - a_expr) == 0 else "⚠ check failed"))
        elif var == "x":
            v2 = motion_from_a(a_expr, sym, v0=V0, x0=X0)
            st.markdown("**Step 1 — v dv = a dx (Eq. 2–2)**")
            st.latex(rf"\int_{{{sp.latex(V0)}}}^{{v}} v\,dv = \int_{{{sp.latex(X0)}}}^{{x}} \left({sp.latex(a_expr)}\right) dx \;\Rightarrow\; v^2(x) = {sp.latex(sp.expand(v2))}")
            xq = st.number_input("Evaluate at x (m)", value=0.0)
            val = float(v2.subs(sym, xq))
            if val < 0:
                st.warning(f"v² = {val:.4g} < 0: the particle never reaches x = {xq:g}.")
            else:
                st.metric(f"|v| at x = {xq:g} m", f"{np.sqrt(val):.4g} m/s")
            st.caption("Take the sign of v from the direction of motion.")
            roots = [float(r) for r in sp.solve(sp.Eq(v2, 0), sym) if r.is_real]
            if roots:
                st.markdown("**Turning points (v = 0):** x = " + ", ".join(f"{r:.4g} m" for r in sorted(roots)))
        else:
            if v0 == 0:
                st.error("For a = f(v), v₀ must be non-zero."); st.stop()
            tv, xv = motion_from_a(a_expr, sym, v0=V0, x0=X0)
            st.markdown("**Step 1 — time form, dt = dv / a (Eq. 2–3)**")
            st.latex(rf"t(v) = \int_{{{sp.latex(V0)}}}^{{v}} \frac{{dv}}{{{sp.latex(a_expr)}}} = {sp.latex(tv)}")
            st.markdown("**Step 2 — distance form, dx = v dv / a**")
            st.latex(rf"x(v) = {sp.latex(xv)}")
            vq = st.number_input("Evaluate at v (m/s)", value=float(v0)/10 if v0 else 1.0)
            try:
                k1, k2 = st.columns(2); k1.metric(f"t when v = {vq:g}", f"{float(tv.subs(sym, vq)):.4g} s"); k2.metric(f"x when v = {vq:g}", f"{float(xv.subs(sym, vq)):.4g} m")
            except Exception:
                st.warning("That speed is not reached with this acceleration law.")
    except Exception as e:
        st.error(f"SymPy could not integrate this form ({type(e).__name__}). Try a simpler expression.")

elif tool.startswith("Constant"):
    st.markdown("Tick the **three** quantities you know. Eqs. (2–5) to (2–7) find the other two.")
    names = {"v0": ("v₀ (m/s)", 0.0), "v": ("v (m/s)", 0.0), "a": ("a (m/s²)", -9.81), "t": ("t (s)", 1.0), "dx": ("Δx (m)", -10.0)}
    defaults = {"v0": True, "a": True, "dx": True}
    known = {}
    cols = st.columns(5)
    for c, (k, (lab, dv)) in zip(cols, names.items()):
        chk = c.checkbox(lab, value=defaults.get(k, False), key=f"k_{k}")
        val = c.number_input(lab, value={"v0": 15.0, "dx": -10.0}.get(k, dv), key=f"v_{k}", label_visibility="collapsed", disabled=not chk)
        if chk: known[k] = val
    if len(known) != 3:
        st.info(f"Tick exactly three ({len(known)} ticked)."); st.stop()
    S = {k: sp.Symbol(k, real=True) for k in names}
    eqs = [sp.Eq(S["v"], S["v0"] + S["a"]*S["t"]), sp.Eq(S["dx"], S["v0"]*S["t"] + S["a"]*S["t"]**2/2)]
    sub = {S[k]: sp.nsimplify(v) for k, v in known.items()}
    unk = [S[k] for k in names if k not in known]
    sols = sp.solve([e.subs(sub) for e in eqs], unk, dict=True)
    good = []
    for s_ in sols:
        vals = {str(k): complex(sp.N(v)) for k, v in s_.items()}
        if all(abs(z.imag) < 1e-9 for z in vals.values()):
            vals = {k: z.real for k, z in vals.items()}
            if "t" not in vals or vals["t"] >= -1e-9:
                good.append(vals)
    st.latex(r"v = v_0 + at \qquad \Delta x = v_0 t + \tfrac12 a t^2 \qquad v^2 = v_0^2 + 2a\,\Delta x")
    if not good:
        st.error("No physical solution (t ≥ 0, real values) for these inputs.")
    for i, g_ in enumerate(good, 1):
        allv = {**known, **g_}
        st.markdown(f"**Solution {i}:** " + ",  ".join(f"{names[k][0].split(' (')[0]} = **{allv[k]:.4g}** {names[k][0].split('(')[1][:-1]}" for k in names))
        chk = abs(allv["v"]**2 - (allv["v0"]**2 + 2*allv["a"]*allv["dx"]))
        st.caption("Check with Eq. (2–7): " + ("v² = v₀² + 2aΔx ✓" if chk < 1e-6*max(1, allv["v"]**2) else "⚠"))
    if len(good) > 1:
        st.caption("Two solutions: the particle passes the same position twice (once on the way out, once on the way back).")

elif tool.startswith("Two"):
    st.markdown("Both particles measured from the **same origin and direction**, each with constant acceleration.")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Particle A**"); xA0 = st.number_input("x_A0 (m)", value=0.0); vA0 = st.number_input("v_A0 (m/s)", value=0.0); aA = st.number_input("a_A (m/s²)", value=1.2)
    with c2:
        st.markdown("**Particle B**"); xB0 = st.number_input("x_B0 (m)", value=60.0); vB0 = st.number_input("v_B0 (m/s)", value=8.0); aB = st.number_input("a_B (m/s²)", value=0.0)
    da, dv, dx = aB - aA, vB0 - vA0, xB0 - xA0
    st.markdown("**Step 1 — relative motion (Eqs. 2–8 to 2–10)**")
    st.latex(rf"x_{{B/A}} = {dx:g} + ({dv:g})t + \tfrac12({da:g})t^2")
    if abs(da) < 1e-12:
        roots = [-dx/dv] if abs(dv) > 1e-12 else []
    else:
        disc = dv**2 - 2*da*dx
        roots = [] if disc < 0 else sorted({(-dv + np.sqrt(disc))/da, (-dv - np.sqrt(disc))/da})
    roots = [r for r in roots if r >= -1e-9]
    st.markdown("**Step 2 — they meet when x_B/A = 0**")
    if roots:
        for r in roots:
            st.write(f"t = **{r:.4g} s**, at x = {xA0 + vA0*r + 0.5*aA*r**2:.4g} m; v_B/A = {dv + da*r:.4g} m/s")
    else:
        st.write("They never meet (for t ≥ 0).")
    st.markdown("**Step 3 — extreme gap when v_B/A = 0**")
    if abs(da) > 1e-12 and -dv/da > 0:
        te = -dv/da; st.write(f"t = {te:.4g} s, x_B/A = **{dx + dv*te + 0.5*da*te**2:.4g} m**")
    else:
        st.write("v_B/A does not change sign for t > 0, so the gap only grows or only shrinks.")

else:
    st.markdown("Write each cable's length equation as coefficients of the block positions, e.g. **2A + 2B + C** for 2y_A + 2y_B + y_C = const. All positions measured from fixed points, same sense (e.g. downward positive).")
    n_c = st.radio("Number of cables", [1, 2], horizontal=True)
    texts = [st.text_input(f"Cable {i+1}", value=["2A + 2B + C", "B + 2D"][i], key=f"cab{i}") for i in range(n_c)]
    cons = []
    for t_ in texts:
        terms = re.findall(r"([+-]?\s*\d*\.?\d*)\s*([A-Z])", t_.replace(" ", ""))
        if not terms:
            st.error(f"Could not read '{t_}'. Use letters A–Z with numbers, e.g. 2A + B."); st.stop()
        cons.append({blk: float(c.replace("+", "") or 1) if c not in ("-",) else -1.0 for c, blk in terms})
    blocks = sorted({b for c in cons for b in c})
    dof = len(blocks) - len(cons)
    st.info(f"{len(blocks)} blocks, {len(cons)} cable(s) → **{dof} degree(s) of freedom**: give {dof} known velocit{'y' if dof == 1 else 'ies'}.")
    known = {}
    cols = st.columns(len(blocks))
    for c, b in zip(cols, blocks):
        if c.checkbox(f"know v_{b}", value=b in blocks[:dof], key=f"kn_{b}"):
            known[b] = c.number_input(f"v_{b} (m/s)", value=[0.3, -0.2, 0.1, 0.0][blocks.index(b) % 4], key=f"val_{b}")
    if len(known) != dof:
        st.warning(f"Tick exactly {dof} known velocit{'y' if dof == 1 else 'ies'}."); st.stop()
    try:
        res = dependent_motion(cons, known)
        st.markdown("**Constraint(s), differentiated:**")
        for c in cons:
            st.latex(" + ".join(f"{k:g}\\,v_{b}" for b, k in c.items()) + " = 0")
        for b, val in res.items():
            st.metric(f"v_{b}", f"{val:.4g} m/s", "positive sense" if val > 0 else ("negative sense" if val < 0 else "at rest"))
        st.caption("The same coefficients relate the accelerations: enter accelerations instead of velocities to get a.")
    except Exception as e:
        st.error(str(e))
