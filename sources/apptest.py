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


topics = sys.argv[1:] or ["course", "t01", "t02", "t03"]
if "course" in topics:
    for p in ["home", "colab", "schedule", "library", "progress"]:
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
    txt = " ".join(l.value for l in a.latex); print("   75.8° and 16.6°:", "75.8" in txt, "16.6" in txt)
    run("t03_solve", lambda a: (a.radio[0].set_value(sopts[1]), a.run(), a.number_input[0].set_value(10.0)), "aiming out of reach")
    a = run("t03_solve", lambda a: a.radio[0].set_value(sopts[2]), "relative Ex 3.1")
    txt = " ".join(l.value for l in a.latex); print("   12.806 and 2343:", "12.806" in txt, "2343" in txt)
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

print(f"\n{ok} passed, {fail} failed")
