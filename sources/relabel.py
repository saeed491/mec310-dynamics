"""Relabel old 'Example n.m' / 'Practice n.m' references in a topic's notebook builder and app pages.
usage: relabel.py TT 'old=new,...' 'Practice a.b=Your Turn x.y,...'"""
import sys, re, glob
T, emap, pmap = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""
E = dict(kv.split("=") for kv in emap.split(","))
Pm = dict(kv.split("=") for kv in pmap.split(",")) if pmap else {}
files = [f"/home/claude/course/t{T}/make_nb.py"] + glob.glob(f"/home/claude/mec310-dynamics/app/views/t{T}_*.py")
for f in files:
    s = open(f).read(); s0 = s
    for a, b in Pm.items(): s = s.replace(a, b)
    s = re.sub(r"Examples (\d\.\d), (\d\.\d)", lambda m: f"Illustrative Problems {E[m.group(1)]}, {E[m.group(2)]}", s)
    s = re.sub(r"Example (\d\.\d)\b", lambda m: f"Illustrative Problem {E[m.group(1)]}", s)
    if f.endswith("_learn.py"):
        s = s.replace('st.selectbox("Example", ["', 'st.selectbox("Illustrative Problem", ["')
        s = re.sub(r'"(\d\.\d) ', lambda m: f'"{E.get(m.group(1), m.group(1))} ', s)
        s = re.sub(r'startswith\("(\d\.\d)"\)', lambda m: f'startswith("{E.get(m.group(1), m.group(1))}")', s)
    if s != s0: open(f, "w").write(s); print("relabelled", f)
    left = re.findall(r"(?:Example|Practice) \d\.\d", s)
    if left: print("  still:", sorted(set(left)))
