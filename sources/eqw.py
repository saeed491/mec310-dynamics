import json, re, sys
import matplotlib; matplotlib.use("Agg")
from matplotlib.mathtext import MathTextParser
sys.path.insert(0, "."); sys.path.insert(0, "/home/claude/course")
P = MathTextParser("path")
src = {}
exec(open("eqs.py").read().split('if __name__')[0], src)
EQ = src["EQ"]
pj = json.load(open("problems.json"))
import importlib.util
# solution equations: rebuild from plib by running problems.py's book
spec = importlib.util.spec_from_file_location("pr", "problems.py"); pr = importlib.util.module_from_spec(spec); spec.loader.exec_module(pr)
pr.B.save(EQ, "/tmp/pj.json"); allq = dict(EQ); allq.update(pr.B.eq)
def width(tex):
    t = re.sub(r"\\tfrac(\d)(\d)", r"\\frac{\1}{\2}", tex).replace(r"\tfrac", r"\frac").replace(r"\Big", "").replace("–", "-")
    t = re.sub(r"\\text\{([^}]*)\}", lambda m: r"\mathrm{" + m.group(1).replace(" ", r"\ ") + "}", t)
    t = re.sub(r"\\(mathrm|mathbf) ?([A-Za-z])(?![A-Za-z{])", r"\\\1{\2}", t)
    t = t.replace(r"\le ", r"\leq ").replace(r"\ge ", r"\geq ").replace(r"\left", "").replace(r"\right", "")
    w, h, d, *_ = P.parse("$" + t + "$", dpi=72, prop=matplotlib.font_manager.FontProperties(size=11.5))
    return w / 72
limits = {}
for k in pr.B.cardset.values(): limits[k["key"]] = ("card", 1.85)
for k in EQ:
    if re.match(r"d\d_", k): limits[k] = ("deriv", 3.1)
for p in pj["pairs"]:
    for side in "AB":
        for s in p[side]["steps"]:
            for k in s.get("eqs", []): limits[k] = ("main" if side == "A" else "appendix", 4.55 if side == "A" else 6.6)
bad = []
for k, (kind, lim) in limits.items():
    try: w = width(allq[k])
    except Exception as e: print("parse?", k, e); continue
    if w > lim: bad.append((kind, k, round(w, 2), lim))
for b in sorted(bad): print(b)
print(len(limits), "checked,", len(bad), "too wide")
