"""Run every 'mec310dyn.…' call printed in a topic's Check-it lines, the way a student would (plain sp.symbols)."""
import sys, json, re
sys.path.insert(0, "/home/claude/mec310-dynamics")
import sympy as sp, mec310dyn
t, x, v = sp.symbols("t x v")
for T in sys.argv[1:]:
    pj = json.load(open(f"/home/claude/course/t{T}/problems.json"))
    for p in pj["pairs"]:
        for side in "AB":
            for c in p[side].get("check", "").split(" · "):
                c = c.strip()
                if not c.startswith("mec310dyn."): continue
                code = re.split(r" gives | → | = ", c)[0].strip()
                if not code.endswith(")"): continue
                try:
                    r = eval(code)
                    if isinstance(r, dict): r = {k: (round(val, 4) if isinstance(val, float) else val) for k, val in r.items()}
                    print(f"✅ {p['num']}{side}: {code}\n     → {str(r)[:160]}")
                except Exception as e:
                    print(f"❌ {p['num']}{side}: {code}\n     → {type(e).__name__}: {e}")
