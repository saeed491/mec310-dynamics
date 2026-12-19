"""Build one topic end to end: problems -> notes (docx) -> notebook (executed) -> copy into the repo.
usage: python3 build.py 02 [--no-nb]"""
import sys, os, subprocess, glob, shutil, json
sys.path.insert(0, "/home/claude/course")
from eqlib import inject
T = sys.argv[1]; D = f"/home/claude/course/t{T}"; REPO = "/home/claude/mec310-dynamics"
os.chdir(D)
run = lambda c: subprocess.run(c, shell=True, check=True)
if os.path.exists("problems.py"):
    run("python3 problems.py")
else:
    run("python3 eqs.py")
run("node notes.js")
inject("raw.docx", "eqs.json", f"Topic{T}_LectureNotes.docx")
run(f"bash ../check.sh Topic{T}_LectureNotes.docx pg 2>&1 | grep -v Warning")
if "--no-nb" not in sys.argv:
    run("python3 make_nb.py")
    nbf = glob.glob(f"Topic{T}_*.ipynb")[0]
    import nbformat
    from nbclient import NotebookClient
    nb = nbformat.read(nbf, 4)
    NotebookClient(nb, timeout=300, kernel_name="python3", allow_errors=True).execute(cwd=D)
    errs = [o for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.output_type == "error"]
    print(nbf, "executed; errors:", [e.ename for e in errs])
    # repo keeps the clean (unexecuted) notebook
    shutil.copy(nbf, f"{REPO}/notebooks/{nbf}")
shutil.copy(f"Topic{T}_LectureNotes.docx", f"{REPO}/notes/")
os.makedirs(f"{REPO}/sources/t{T}", exist_ok=True)
for f in ["eqs.py", "figs.py", "make_nb.py", "notes.js", "problems.py"]:
    if os.path.exists(f): shutil.copy(f, f"{REPO}/sources/t{T}/")
for f in ["notes_lib.js", "pairs_lib.js", "board_lib.js", "plib.py", "eqlib.py", "nb_lib.py", "check.sh", "build.py"]:
    shutil.copy(f"/home/claude/course/{f}", f"{REPO}/sources/")
print("done", T)
