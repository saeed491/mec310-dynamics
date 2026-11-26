from common import *
import random, math, time
import sympy as sp
from mec310dyn import t as T, kinematics_from_x, total_distance, reversal_times

setup("T01 Practice", "✏️")
st.title("T01 · Practice")
st.caption("Each problem gets fresh numbers every time. Solve on paper first, then type your answer. Tolerance ±1%.")

# ---------------------------------------------------------------- problem generators
def gen_weight(r):
    m = r.choice([800, 1200, 1500, 2400, 5000, 12000, 24000]); return dict(
        text=f"A load has a mass of **{m:,} kg**. Find its weight in **kN** (g = 9.81 m/s²).",
        answer=m*9.81/1e3, unit="kN", hint="W = mg (Eq. 1–3). Divide N by 1000 for kN.",
        solution=f"W = mg = {m:,} × 9.81 = {m*9.81:,.0f} N = **{m*9.81/1e3:.2f} kN**")

def gen_tension(r):
    m = r.choice([1500, 2000, 8000, 15000, 24000]); a = r.choice([0.4, 0.5, 0.8, 1.2, 1.5]); up = r.choice([True, False])
    Tn = m*(9.81 + (a if up else -a)); d = "upward" if up else "downward"
    return dict(text=f"A crane lifts a **{m:,} kg** load with a **{d}** acceleration of **{a} m/s²**. Find the cable tension in **kN**.",
        answer=Tn/1e3, unit="kN", hint="Up positive: T − mg = m a_y. Decide the sign of a_y first.",
        solution=f"T − mg = ma_y → T = m(g {'+' if up else '−'} {a}) = {m:,} × {9.81 + (a if up else -a):.2f} = {Tn:,.0f} N = **{Tn/1e3:.2f} kN**")

def gen_distance(r):
    r1, r2 = sorted(r.sample([1, 2, 3, 4], 2)); c3 = r.choice([1, 2]); tf = r2 + r.choice([1, 2])
    x = c3*(T**3 - sp.Rational(3*(r1+r2), 2)*T**2 + 3*r1*r2*T) + r.choice([0, 2, 4, 5])
    x = sp.expand(x); d = total_distance(x, 0, tf); fx = sp.lambdify(T, x)
    pts = [0, r1, r2, tf]
    return dict(text=f"A particle moves along a line with **x = {sp.pretty(x)}** (m, s). Find the **total distance** travelled from t = 0 to t = {tf} s, in **m**.",
        answer=float(d), unit="m", hint=f"Differentiate, find where v = 0 (there are two reversals), then add |Δx| over each sub-interval.",
        solution=f"v = {sp.factor(sp.diff(x, T))} = 0 at t = {r1}, {r2} s. x = {', '.join(f'{float(fx(p)):.4g}' for p in pts)} m at t = {', '.join(map(str, pts))} s. d = " + " + ".join(f"|{float(fx(b)):.4g} − {float(fx(a)):.4g}|" for a, b in zip(pts[:-1], pts[1:])) + f" = **{float(d):.4g} m**")

def gen_displacement(r):
    p = gen_distance(r); x = None
    return p  # kept for symmetry

def gen_integrate(r):
    A = r.choice([0, 2, 4]); B = r.choice([2, 4, 6]); v0 = r.choice([0, 2, 3]); tf = r.choice([2, 3, 4])
    v = v0 + A*tf + 0.5*B*tf**2; x = v0*tf + 0.5*A*tf**2 + B*tf**3/6
    return dict(text=f"A particle starts at x = 0 with v₀ = **{v0} m/s** and has **a = {A} + {B}t** m/s². Find its **position at t = {tf} s**, in **m**.",
        answer=x, unit="m", hint="Integrate a to get v (initial condition as the lower limit), then v to get x.",
        solution=f"v = {v0} + {A}t + {B/2:g}t² → v({tf}) = {v:.4g} m/s;  x = {v0}t + {A/2:g}t² + {B/6:.4g}t³ → x({tf}) = **{x:.4g} m**")

def gen_graph(r):
    a1 = r.choice([1.0, 1.5, 2.0]); t1 = r.choice([10, 15, 20]); tc = r.choice([30, 40, 60]); t3 = r.choice([5, 8, 10])
    vmax = a1*t1; d = 0.5*vmax*t1 + vmax*tc + 0.5*vmax*t3
    return dict(text=f"A train accelerates from rest at **{a1} m/s² for {t1} s**, cruises for **{tc} s**, then brakes uniformly to rest in **{t3} s**. Find the **total distance**, in **m** (use areas under v–t).",
        answer=d, unit="m", hint="v_max = a₁t₁. Area = triangle + rectangle + triangle.",
        solution=f"v_max = {a1}×{t1} = {vmax:g} m/s. d = ½({vmax:g})({t1}) + ({vmax:g})({tc}) + ½({vmax:g})({t3}) = **{d:.4g} m**")

def gen_units(r):
    v = r.choice([54, 72, 90, 108, 120]); return dict(
        text=f"Convert **{v} km/h** to **m/s**.", answer=v/3.6, unit="m/s", hint="1 km/h = 1000 m / 3600 s.",
        solution=f"{v} × 1000/3600 = **{v/3.6:.3g} m/s**")

def gen_speedup(r):
    c3 = r.choice([1, 2]); r1, r2 = sorted(r.sample([1, 2, 3, 4], 2))
    v = sp.expand(3*c3*(T - r1)*(T - r2)); a = sp.diff(v, T); tm = (r1 + r2)/2
    return dict(text=f"A particle has **v = {sp.pretty(v)}** m/s. At what time t (s) in the interval {r1} < t < {r2} does the particle have **maximum speed**? (Hint: where a = 0.)",
        answer=tm, unit="s", hint="Maximum speed inside a reversal interval occurs where a = dv/dt = 0.",
        solution=f"a = {a} = 0 → t = **{tm:g} s** (v is most negative there; the particle is speeding up before it and slowing after).")

BANK = {"Weight": gen_weight, "Cable tension": gen_tension, "Unit conversion": gen_units, "Total distance from x(t)": gen_distance,
        "Integrate a(t)": gen_integrate, "Area under v–t": gen_graph, "Maximum speed (a = 0)": gen_speedup}

mode = st.radio("Mode", ["Practice (hints and solutions)", "Quiz (6 questions, timed, scored)"], horizontal=True, label_visibility="collapsed")
sid, _ = student()

# ---------------------------------------------------------------- practice
if mode.startswith("Practice"):
    kind = st.selectbox("Problem type", list(BANK))
    if st.button("🎲 New numbers") or "prob" not in st.session_state or st.session_state.get("prob_kind") != kind:
        st.session_state["prob"] = BANK[kind](random.Random()); st.session_state["prob_kind"] = kind; st.session_state["tries"] = 0; st.session_state["done"] = False
    p = st.session_state["prob"]
    st.markdown(f'<div class="eqbox">{p["text"]}</div>', unsafe_allow_html=True)
    c1, c2 = st.columns([2, 1])
    ans = c1.number_input(f"Your answer ({p['unit']})", value=None, placeholder="type a number", format="%.4f")
    if c2.button("Check", type="primary"):
        if ans is None:
            st.warning("Enter a number first.")
        else:
            st.session_state["tries"] += 1
            ok = math.isclose(ans, p["answer"], rel_tol=0.01, abs_tol=1e-6)
            if ok:
                st.success(f"Correct: {p['answer']:.4g} {p['unit']} ✓" + (f" (after {st.session_state['tries']} tries)" if st.session_state['tries'] > 1 else ""))
                if not st.session_state["done"]:
                    st.session_state["done"] = True
                    log_event("APP-T01-practice", kind, 1, 1)
            else:
                st.error("Not quite. Check your sign convention and units, then try again.")
                if st.session_state["tries"] >= 2:
                    log_event("APP-T01-practice", kind, 0, 1) if st.session_state["tries"] == 2 else None
    with st.expander("💡 Hint"): st.write(p["hint"])
    if st.session_state.get("tries", 0) >= 2 or st.session_state.get("done"):
        with st.expander("📖 Full solution"): st.markdown(p["solution"])
    if sid: st.caption(f"Signed in as {sid}: each first-time correct answer is saved to your progress.")
    else: st.caption("Sign in with your student ID (sidebar) to save your results.")

# ---------------------------------------------------------------- quiz
else:
    st.markdown("Six questions drawn from all types, 10 minutes, no hints — like the first part of Quiz 1. Results are saved to your progress if you are signed in.")
    if st.button("Start new quiz", type="primary") or "quiz" not in st.session_state:
        rr = random.Random(); kinds = rr.sample(list(BANK), 6)
        st.session_state["quiz"] = [(k, BANK[k](rr)) for k in kinds]; st.session_state["qstart"] = time.time(); st.session_state["qsubmitted"] = False
    q = st.session_state["quiz"]; elapsed = time.time() - st.session_state["qstart"]; left = max(0, 600 - elapsed)
    st.progress(min(1.0, elapsed/600), text=f"Time left: {int(left//60)}:{int(left%60):02d}")
    answers = []
    for i, (k, p) in enumerate(q, 1):
        st.markdown(f"**Q{i}.** {p['text']}")
        answers.append(st.number_input(f"Q{i} answer ({p['unit']})", value=None, key=f"q{i}", format="%.4f", label_visibility="collapsed", placeholder=f"answer in {p['unit']}"))
    if st.button("Submit quiz") and not st.session_state["qsubmitted"]:
        st.session_state["qsubmitted"] = True
        score = 0; rows = []
        for (k, p), a in zip(q, answers):
            ok = a is not None and math.isclose(a, p["answer"], rel_tol=0.01, abs_tol=1e-6); score += ok
            rows.append({"Question": k, "Your answer": "—" if a is None else f"{a:.4g}", "Correct": f"{p['answer']:.4g} {p['unit']}", "": "✅" if ok else "❌"})
        late = elapsed > 600
        st.metric("Score", f"{score} / 6", "over time" if late else f"in {int(elapsed//60)}:{int(elapsed%60):02d}", delta_color="inverse" if late else "normal")
        st.table(rows)
        status = log_event("APP-T01-quiz", "6-question quiz", score, 6)
        if sid: st.caption(f"Saved to progress ({status}).")
        with st.expander("Solutions"):
            for i, (k, p) in enumerate(q, 1): st.markdown(f"**Q{i}.** {p['solution']}")
