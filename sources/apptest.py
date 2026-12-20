"""AppTest suite for the MEC 310 Streamlit app. Usage: python3 apptest.py [topic codes...]  (default: all pages)."""
import sys, os, re, math
from streamlit.testing.v1 import AppTest

APP = "/home/claude/mec310-dynamics/app"
os.chdir(APP); sys.path.insert(0, APP)
ok = fail = 0


def run(page, setup=None, label=""):
    """Run one view file, optionally after setting widgets; report exceptions."""
    global ok, fail
    at = AppTest.from_file(f"{APP}/views/{page}.py", default_timeout=120)
    at.run()
    if setup:
        setup(at); at.run()
    errs = [e.value for e in at.exception]
    name = f"{page}{' · ' + label if label else ''}"
    if errs:
        fail += 1; print(f"❌ {name}: {errs[0][:300]}")
    else:
        ok += 1; print(f"✅ {name}")
    return at


def radio_all(page, idx=0):
    """Visit every option of the page's first radio."""
    at = AppTest.from_file(f"{APP}/views/{page}.py", default_timeout=120); at.run()
    for opt in at.radio[idx].options:
        run(page, lambda a, o=opt: a.radio[idx].set_value(o), opt)


def quiz(page, tag):
    """Answer a quiz with the right answers; expect a full score."""
    global ok, fail
    at = AppTest.from_file(f"{APP}/views/{page}.py", default_timeout=120); at.run()
    at.radio[0].set_value(at.radio[0].options[1]); at.run()
    q = at.session_state[f"{tag}_quiz"]
    for i, (_, p) in enumerate(q, 1):
        at.number_input(key=f"{tag}_q{i}").set_value(p["answer"])
    at.button(key=f"{tag}_qsubmit").click(); at.run()
    score = [m.value for m in at.metric if m.label == "Score"]
    if score and score[0] == f"{len(q)} / {len(q)}" and not at.exception:
        ok += 1; print(f"✅ {page} quiz {score[0]}")
    else:
        fail += 1; print(f"❌ {page} quiz {score} {[e.value[:200] for e in at.exception]}")


def bank(page):
    """Every generator 30× with random seeds: answers finite, solution text present."""
    global ok, fail
    import random, importlib.util, types
    src = open(f"{APP}/views/{page}.py").read().split("BANK = {")[0]
    g = {"__file__": f"{APP}/views/{page}.py"}
    import streamlit as _st
    exec(compile(src.replace("setup()", "").replace("st.title", "(lambda *a, **k: None)").replace("st.caption", "(lambda *a, **k: None)"), page, "exec"), g)
    gens = [v for k, v in g.items() if k.startswith("gen_")]
    bad = []
    for gen in gens:
        for s in range(30):
            p = gen(random.Random(s))
            if not (isinstance(p["answer"], (int, float)) and math.isfinite(p["answer"]) and p["solution"] and p["text"]):
                bad.append((gen.__name__, s))
    if bad:
        fail += 1; print(f"❌ {page} bank: {bad[:5]}")
    else:
        ok += 1; print(f"✅ {page} bank: {len(gens)} generators × 30")


topics = sys.argv[1:] or ["course", "t01", "t02", "t03", "t04", "t05", "t06", "t07", "t08", "t09", "t10"]
if "course" in topics:
    for p in ["home", "colab", "schedule", "project", "library", "progress"]:
        run(p)
for t in [t for t in topics if t != "course"]:
    radio_all(f"{t}_learn"); radio_all(f"{t}_solve"); radio_all(f"{t}_simulate")
    run(f"{t}_practice"); bank(f"{t}_practice"); quiz(f"{t}_practice", t.upper())

if "t03" in topics:
    # T03 learn: worked-example selector and extreme sliders
    at = AppTest.from_file(APP + "/views/t03_learn.py", default_timeout=120); at.run(); opts = at.radio[0].options
    for ex in AppTest.from_file(APP + "/views/t03_learn.py").run().radio[0].options[-1:]:
        pass
    def exs(a):
        a.radio[0].set_value(opts[-1]); a.run()
    a = run("t03_learn", exs, "examples"); exopts = a.selectbox[0].options
    for o in exopts:
        run("t03_learn", lambda a, o=o: (a.radio[0].set_value(opts[-1]), a.run(), a.selectbox[0].set_value(o)), f"example {o[:20]}")
    run("t03_learn", lambda a: (a.radio[0].set_value(opts[1]), a.run(), a.slider[1].set_value(0.0), a.slider[2].set_value(0.0)), "projectile θ=0 h0=0")
    run("t03_learn", lambda a: (a.radio[0].set_value(opts[2]), a.run(), a.slider[0].set_value(3.0), a.slider[1].set_value(1.0)), "current > boat")
    run("t03_learn", lambda a: (a.radio[0].set_value(opts[4]), a.run(), a.slider[0].set_value(0.0), a.slider[1].set_value(0.0), a.slider[2].set_value(0.0)), "polar all zero")
    # T03 solve: numbers that match the notes
    sopts = AppTest.from_file(APP + "/views/t03_solve.py").run().radio[0].options
    a = run("t03_solve", None, "projectile defaults")
    txt = " ".join(l.value for l in a.latex)
    print("   range 94.888 shown:", "94.888" in txt, "| impact 31.281:", "31.281" in txt)
    run("t03_solve", lambda a: (a.number_input[2].set_value(0.0), a.number_input[3].set_value(10.0)), "never reaches landing")
    a = run("t03_solve", lambda a: a.radio[0].set_value(sopts[1]), "aiming Ex 2.2")
    txt = " ".join(l.value for l in a.latex); print("   75.79° and 16.59°:", "75.79" in txt, "16.59" in txt)
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[1]), a.run(), a.number_input[0].set_value(10.0)), "aiming out of reach")
    a = run("t03_solve", lambda a: a.radio[0].set_value(sopts[2]), "relative Ex 3.1")
    txt = " ".join(l.value for l in a.latex); print("   12.806 and 2342.6:", "12.806" in txt, "2342.6" in txt)
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[3]), a.run(), a.radio[1].set_value(a.radio[1].options[1])), "curvature y=x^2/500")
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[3]), a.run(), a.radio[1].set_value(a.radio[1].options[1]), a.run(), a.text_input[0].set_value("3*x + 2")), "straight road")
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[3]), a.run(), a.radio[1].set_value(a.radio[1].options[1]), a.run(), a.text_input[0].set_value("__import__('os')")), "injection rejected")
    a = run("t03_solve", lambda a: a.radio[0].set_value(sopts[4]), "polar Ex 5.1")
    txt = " ".join(l.value for l in a.latex); print("   v 8.4433, a 4.3225:", "8.4433" in txt, "4.3225" in txt)
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[4]), a.run(), a.text_input[0].set_value("1.5 - t^2/4"), a.text_input[1].set_value("0.8*t"), a.number_input[0].set_value(1.0)), "polar A2 P5")
    # T03 simulate edge cases
    mopts = AppTest.from_file(APP + "/views/t03_simulate.py").run().radio[0].options
    run("t03_simulate", lambda a: (a.radio[0].set_value(mopts[2]), a.run(), a.number_input[1].set_value(-8.0)), "car stops on the bend")
    run("t03_simulate", lambda a: (a.radio[0].set_value(mopts[2]), a.run(), a.number_input[1].set_value(0.0)), "car constant speed")
    run("t03_simulate", lambda a: (a.radio[0].set_value(mopts[1]), a.run(), a.number_input[0].set_value(0.0), a.number_input[1].set_value(0.0)), "crane at rest")
    run("t03_simulate", lambda a: (a.number_input[1].set_value(0.0), a.number_input[2].set_value(0.0)), "projectile θ=0 h0=0")

if "t04" in topics:
    lo = AppTest.from_file(APP + "/views/t04_learn.py").run().radio[0].options
    a = run("t04_learn", lambda a: (a.radio[0].set_value(lo[-1]),), "examples")
    for o in a.selectbox[0].options:
        run("t04_learn", lambda a, o=o: (a.radio[0].set_value(lo[-1]), a.run(), a.selectbox[0].set_value(o)), f"example {o[:24]}")
    run("t04_learn", lambda a: (a.slider[1].set_value(60), a.slider[2].set_value(0.0), a.slider[3].set_value(0.5)), "μk > μs capped")
    run("t04_learn", lambda a: (a.radio[0].set_value(lo[1]), a.run(), a.slider[1].set_value(5), a.slider[2].set_value(0.8)), "pulley no motion")
    so = AppTest.from_file(APP + "/views/t04_solve.py").run().radio[0].options
    a = run("t04_solve", None, "incline defaults"); txt = " ".join(l.value for l in a.latex); print("   a = -1.0506:", "-1.0506" in txt)
    run("t04_solve", lambda a: a.number_input[1].set_value(5.0), "incline holds")
    run("t04_solve", lambda a: (a.number_input[4].set_value(5000.0), a.number_input[5].set_value(80.0)), "push lifts block")
    a = run("t04_solve", lambda a: a.radio[0].set_value(so[1]), "pulley Ex 1.2"); txt = " ".join(l.value for l in a.latex); print("   a_B 0.8175:", "0.8175" in txt)
    run("t04_solve", lambda a: (a.radio[0].set_value(so[1]), a.run(), a.radio[1].set_value(a.radio[1].options[1])), "direct hang")
    run("t04_solve", lambda a: (a.radio[0].set_value(so[2]), a.run(), a.number_input[2].set_value(5.0)), "bank huge friction")
    run("t04_solve", lambda a: (a.radio[0].set_value(so[2]), a.run(), a.number_input[3].set_value(150.0)), "bank too fast")
    run("t04_solve", lambda a: (a.radio[0].set_value(so[3]), a.run(), a.number_input[2].set_value(180.0), a.number_input[3].set_value(0.5)), "slack string")
    run("t04_solve", lambda a: a.radio[0].set_value(so[4]), "angular momentum")
    a = run("t04_solve", lambda a: a.radio[0].set_value(so[5]), "any force ROV"); print("   v(8) = 4.9966:", any("4.9966" in str(m.value) for m in a.metric))
    run("t04_solve", lambda a: (a.radio[0].set_value(so[5]), a.run(), a.text_input[0].set_value("-4*x + 2*sin(3*t) - 0.5*v")), "forced oscillator")
    run("t04_solve", lambda a: (a.radio[0].set_value(so[5]), a.run(), a.text_input[0].set_value("open('x')")), "injection rejected")
    run("t04_solve", lambda a: (a.radio[0].set_value(so[5]), a.run(), a.text_input[0].set_value("1/(t - 1)")), "singular force")
    mo = AppTest.from_file(APP + "/views/t04_simulate.py").run().radio[0].options
    run("t04_simulate", lambda a: a.number_input[1].set_value(5.0), "crate holds")
    run("t04_simulate", lambda a: a.number_input[4].set_value(900.0), "crate pushed up")
    run("t04_simulate", lambda a: (a.radio[0].set_value(mo[1]), a.run(), a.number_input[1].set_value(80.0)), "big swing")
    run("t04_simulate", lambda a: (a.radio[0].set_value(mo[2]), a.run(), a.number_input[1].set_value(0.5)), "collar far out")

if "t05" in topics:
    lo = AppTest.from_file(APP + "/views/t05_learn.py").run().radio[0].options
    a = run("t05_learn", lambda a: (a.radio[0].set_value(lo[-1]),), "examples")
    for o in a.selectbox[0].options:
        run("t05_learn", lambda a, o=o: (a.radio[0].set_value(lo[-1]), a.run(), a.selectbox[0].set_value(o)), f"example {o[:24]}")
    a = run("t05_learn", None, "work default"); print("   U = -12.0000:", any("-12.0000" in l.value for l in a.latex))
    run("t05_learn", lambda a: a.text_input[0].set_value("50"), "constant force")
    run("t05_learn", lambda a: a.text_input[0].set_value("__import__('os')"), "injection rejected")
    run("t05_learn", lambda a: (a.radio[0].set_value(lo[1]), a.run(), a.slider[3].set_value(0.8), a.slider[2].set_value(5)), "parcel stops")
    run("t05_learn", lambda a: (a.radio[0].set_value(lo[2]), a.run(), a.slider[0].set_value(100), a.slider[1].set_value(5)), "B too light")
    run("t05_learn", lambda a: (a.radio[0].set_value(lo[4]), a.run(), a.slider[0].set_value(3000), a.slider[2].set_value(0.6)), "collar never gets there")
    so = AppTest.from_file(APP + "/views/t05_solve.py").run().radio[0].options
    a = run("t05_solve", None, "Ex 1.1"); print("   v2 6.2825:", any("6.2825" in l.value for l in a.latex))
    run("t05_solve", lambda a: a.number_input[4].set_value(0.9), "stops on slope")
    a = run("t05_solve", lambda a: a.radio[0].set_value(so[1]), "Ex 4.1 energy"); print("   v 2.0943:", any("2.0943" in x.value for x in a.success))
    run("t05_solve", lambda a: (a.radio[0].set_value(so[1]), a.run(), a.number_input[2].set_value(-1.0)), "cannot reach")
    run("t05_solve", lambda a: a.radio[0].set_value(so[2]), "buffer")
    run("t05_solve", lambda a: (a.radio[0].set_value(so[2]), a.run(), a.number_input[3].set_value(1e6)), "buffer huge resistance")
    run("t05_solve", lambda a: a.radio[0].set_value(so[3]), "power hoist")
    a = run("t05_solve", lambda a: a.radio[0].set_value(so[4]), "satellite"); print("   v2 6.2970:", any("6.2970" in x.value for x in a.success))
    run("t05_solve", lambda a: (a.radio[0].set_value(so[4]), a.run(), a.number_input[1].set_value(1.0)), "never reaches r2")
    mo = AppTest.from_file(APP + "/views/t05_simulate.py").run().radio[0].options
    run("t05_simulate", lambda a: a.number_input[3].set_value(0.0), "buffer frictionless")
    run("t05_simulate", lambda a: a.number_input[3].set_value(5e5), "buffer resistance wins")
    for h in [1.1, 0.7, 0.3]:
        run("t05_simulate", lambda a, h=h: (a.radio[0].set_value(mo[1]), a.run(), a.number_input[1].set_value(h)), f"loop h={h}")
    run("t05_simulate", lambda a: (a.radio[0].set_value(mo[2]), a.run(), a.number_input[0].set_value(0.0)), "collar no spring")
    run("t05_simulate", lambda a: (a.radio[0].set_value(mo[2]), a.run(), a.number_input[0].set_value(3000.0)), "stiff spring")

if "t06" in topics:
    lo = AppTest.from_file(APP + "/views/t06_learn.py").run().radio[0].options
    a = run("t06_learn", lambda a: (a.radio[0].set_value(lo[6]),), "examples")
    for o in a.selectbox[0].options:
        run("t06_learn", lambda a, o=o: (a.radio[0].set_value(lo[6]), a.run(), a.selectbox[0].set_value(o)), f"example {o[:24]}")
    a = run("t06_learn", None, "impulse default"); print("   v2 = 6.5493:", any("6.5493" in l.value for l in a.latex))
    run("t06_learn", lambda a: a.text_input[0].set_value("100"), "constant force")
    run("t06_learn", lambda a: a.text_input[0].set_value("exec('1')"), "injection rejected")
    run("t06_learn", lambda a: (a.radio[0].set_value(lo[2]), a.run(), a.slider[1].set_value(-5.0)), "no impact")
    run("t06_learn", lambda a: (a.radio[0].set_value(lo[3]), a.run(), a.slider[0].set_value(0), a.slider[1].set_value(1.0)), "head-on elastic")
    run("t06_learn", lambda a: (a.radio[0].set_value(lo[4]), a.run(), a.slider[4].set_value(0.3)), "pile with rebound")
    run("t06_learn", lambda a: (a.radio[0].set_value(lo[4]), a.run(), a.slider[3].set_value(20), a.slider[1].set_value(3000)), "pile keeps sinking")
    so = AppTest.from_file(APP + "/views/t06_solve.py").run().radio[0].options
    a = run("t06_solve", None, "Ex 1.2"); print("   v2 = 7.92:", any("7.92" in l.value for l in a.latex))
    run("t06_solve", lambda a: a.radio[0].set_value(so[1]), "average force")
    a = run("t06_solve", lambda a: a.radio[0].set_value(so[2]), "direct Ex 3.1"); print("   vA' -1.6800:", any("-1.6800" in l.value for l in a.latex))
    run("t06_solve", lambda a: (a.radio[0].set_value(so[2]), a.run(), a.number_input[1].set_value(-5.0)), "no impact")
    a = run("t06_solve", lambda a: a.radio[0].set_value(so[3]), "oblique Ex 4.1"); print("   2.0298:", any("2.0298" in l.value for l in a.latex))
    run("t06_solve", lambda a: (a.radio[0].set_value(so[3]), a.run(), a.number_input[2].set_value(90.0)), "oblique grazing")
    run("t06_solve", lambda a: a.radio[0].set_value(so[4]), "bounce")
    a = run("t06_solve", lambda a: a.radio[0].set_value(so[5]), "pile Ex 5.1"); print("   d = 56.73:", any("56.73" in l.value for l in a.latex))
    run("t06_solve", lambda a: (a.radio[0].set_value(so[5]), a.run(), a.number_input[3].set_value(1.0)), "pile sinks")
    mo = AppTest.from_file(APP + "/views/t06_simulate.py").run().radio[0].options
    run("t06_simulate", lambda a: a.number_input[4].set_value(1.0), "wagons elastic")
    run("t06_simulate", lambda a: a.number_input[1].set_value(-1.0), "wagons no impact")
    for b in [0.0, 0.5, 0.99]:
        run("t06_simulate", lambda a, b=b: (a.radio[0].set_value(mo[1]), a.run(), a.number_input[0].set_value(b), a.number_input[3].set_value(1.0)), f"oblique offset {b}")
    a = run("t06_simulate", lambda a: (a.radio[0].set_value(mo[1]), a.run(), a.number_input[0].set_value(0.5), a.number_input[3].set_value(1.0)), "90° check")
    print("   90.0°:", any(m.value == "90.0°" for m in a.metric))
    run("t06_simulate", lambda a: (a.radio[0].set_value(mo[2]), a.run(), a.number_input[1].set_value(0.98)), "bouncing e=0.98")
    run("t06_simulate", lambda a: (a.radio[0].set_value(mo[2]), a.run(), a.number_input[1].set_value(0.05)), "bouncing e=0.05")

# every worked-problem option on every Learn page (labels were renumbered to the Illustrative Problems)
for tt in ["t01", "t02", "t03", "t04", "t05", "t06", "t07", "t08", "t09", "t10"]:
    try:
        base = AppTest.from_file(f"{APP}/views/{tt}_learn.py", default_timeout=120); base.run()
        last = base.radio[0].options[-1] if base.radio else None
        if last is None: continue
        probe = AppTest.from_file(f"{APP}/views/{tt}_learn.py", default_timeout=120); probe.run(); probe.radio[0].set_value(last); probe.run()
        if not probe.selectbox: continue
        for o in probe.selectbox[0].options:
            run(f"{tt}_learn", lambda a, o=o: (a.radio[0].set_value(last), a.run(), a.selectbox[0].set_value(o)), f"worked {o[:24]}")
    except Exception as ex:
        fail += 1; print("❌", tt, ex)

print(f"\n{ok} passed, {fail} failed")
