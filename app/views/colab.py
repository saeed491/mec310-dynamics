import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

setup("Start here: Colab", "🚀")
st.title("Start here: Google Colab for MEC 310")
st.caption("Zero to running your first dynamics notebook in about 20 minutes. Work through the tabs in order.")

tabs = st.tabs(["1 · What is Colab?", "2 · Open the notebook", "3 · Run & save", "4 · Python in 15 min", "5 · Your course library", "6 · Checklist & FAQ"])

with tabs[0]:
    st.markdown(
        """
**Google Colab** is a free notebook that runs Python in your browser on Google's computers.
Nothing to install; it works on any laptop, tablet or even a phone. You only need a Google account.

A notebook is a list of **cells**. There are two kinds:

| Cell | What it holds | How you run it |
|---|---|---|
| **Text** | Headings, explanations, equations | Nothing to run — just read |
| **Code** | Python | Click the ▶ at its left, or press **Shift + Enter** |

When a code cell runs, its result appears directly under it: numbers, text, a plot or an interactive slider.

**Why we use it in Dynamics**
- The equations in the notes become *functions* you can call with any numbers — your own calculator for the course.
- Plots and sliders let you *see* how v and a change when x(t) changes.
- Everything you build is saved in your Google Drive and grows week by week into a complete toolkit, `mec310dyn`.
- The same functions power this web app.
"""
    )
    st.markdown('<div class="ok"><b>You will never lose work:</b> Colab autosaves to your Google Drive every few seconds.</div>', unsafe_allow_html=True)

with tabs[1]:
    st.markdown(
        f"""
### Open the Session 1 notebook

1. Click this button (it opens the notebook straight from the course GitHub repository):

   [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}/notebooks/Topic01_IntroDynamics.ipynb)

2. Sign in with your Google account if asked.
3. **Make your own copy first:** `File → Save a copy in Drive`. The tab title changes to *Copy of Topic01_IntroDynamics.ipynb*.
   Work in **your copy**; the original is read-only.
4. Your copy now lives in Google Drive under `My Drive → Colab Notebooks`. You can reopen it from there, or from `File → Open notebook → Google Drive` inside Colab.

### The Colab window
- **Left bar:** table of contents (📑), file browser (📁 — this is where you'll see your Drive after mounting it).
- **Top:** `+ Code` and `+ Text` add cells. `Runtime` menu runs everything or restarts Python.
- **Right of a code cell:** ▶ runs it; a spinning circle means it's still working; a green tick means done.
- **Bottom right:** RAM/Disk gauge — if it goes red, `Runtime → Restart session`.
"""
    )

with tabs[2]:
    st.markdown(
        """
### Run the whole notebook
`Runtime → Run all` (Ctrl + F9). The first cell installs small helpers and takes ~30 s. Scroll down and watch the sliders appear.

### The three things that go wrong — and the fix
| Symptom | Cause | Fix |
|---|---|---|
| `NameError: name 'np' is not defined` | You ran a cell before the **Setup** cell | Run the Setup cell (top of the notebook) first, then yours |
| Sliders don't appear, only text | The widget library needs a page refresh | `Runtime → Restart session and run all` |
| "Mount Google Drive" asks for permission | Normal — the notebook saves your library in Drive | Click *Connect to Google Drive* → choose your account → *Allow* |

### Saving and sharing
- Saving is automatic. `File → Save` (Ctrl + S) forces it.
- To hand in a notebook (Assignment 1, Problem 7): **Share → General access → Anyone with the link → Viewer → Copy link**, then paste the link on the LMS.
- `File → Download → .ipynb` gives you a file copy; `File → Print` gives a PDF of your work.
"""
    )
    st.markdown('<div class="warn"><b>Before you close Colab in class:</b> run the Section 5 save cell — that is what writes your functions to your Drive library and logs your attendance in the course tracker.</div>', unsafe_allow_html=True)

with tabs[3]:
    st.markdown("### The Python we actually use (that's all of it)")
    st.markdown("Read each block, then type it in a new code cell in Colab and run it. Change the numbers and run again.")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Numbers, variables and units in comments**")
        st.code("m = 24000        # kg\ng = 9.81         # m/s²\nW = m * g        # N\nprint(W, 'N')\nprint(f'W = {W/1e3:.1f} kN')   # formatted: 1 decimal, in kN", language="python")
        st.markdown("**Functions = reusable equations**")
        st.code("def weight(m, g=9.81):\n    \"\"\"W = m g  (Eq. 1-3)\"\"\"\n    return m * g\n\nweight(1500)          # 14715.0\nweight(1500, g=1.62)  # on the Moon", language="python")
        st.markdown("**Lists and loops**")
        st.code("masses = [500, 1000, 1500]\nfor m in masses:\n    print(m, 'kg →', weight(m), 'N')", language="python")
    with c2:
        st.markdown("**NumPy: arrays of numbers (for plots)**")
        st.code("import numpy as np\nt = np.linspace(0, 5, 6)     # 0,1,2,3,4,5\nx = 2*t**3 - 15*t**2 + 24*t + 4\nprint(x)", language="python")
        st.markdown("**SymPy: do calculus symbolically**")
        st.code("import sympy as sp\nt = sp.symbols('t')\nx = 2*t**3 - 15*t**2 + 24*t + 4\nv = sp.diff(x, t)          # dx/dt\na = sp.diff(v, t)          # dv/dt\nsp.solve(v, t)             # times when v = 0  → [1, 4]", language="python")
        st.markdown("**Matplotlib: plot it**")
        st.code("import matplotlib.pyplot as plt\ntt = np.linspace(0, 5, 200)\nplt.plot(tt, 2*tt**3 - 15*tt**2 + 24*tt + 4)\nplt.xlabel('t (s)'); plt.ylabel('x (m)'); plt.grid()", language="python")
    st.markdown(
        """
**Reading error messages.** Python tells you the *line* and the *kind* of problem; read the last line first.
`ZeroDivisionError` → you divided by 0 · `TypeError` → mixed text and numbers · `SyntaxError` → a missing bracket or colon · `IndentationError` → the lines inside a `def` or `for` must be indented by 4 spaces.
"""
    )

with tabs[4]:
    st.markdown(
        f"""
### Your course library: `mec310dyn.py`
Every session ends by **writing functions together** and saving them into one file in your Drive: `My Drive/MEC310/mec310dyn.py`.

```
Session 1  →  weight(), kinematics_from_x(), total_distance()
Session 2  →  motion_from_a(), uniform_accel(), dependent_motion()
   ...
Session 11 →  ~30 functions = the whole course
```

**Using it in any notebook** (after mounting Drive):
```python
import sys; sys.path.append('/content/drive/MyDrive/MEC310')
import mec310dyn
mec310dyn.weight(1500)
```

**Lost it, or missed a session?** Install the reference version from GitHub:
```python
!pip install -q git+{GITHUB}
import mec310dyn
```
Then copy any function you missed into your own file so your library stays complete.

**The rule in class:** a function is saved only when its tests show ✅. Tests are small checks with known answers from the worked examples — the same checks engineers use before trusting any code.
"""
    )

with tabs[5]:
    st.markdown("### Before Session 1 — tick these off")
    for item in ["I have a Google account and can open colab.research.google.com",
                 "I opened the Session 1 notebook and saved a copy in my Drive",
                 "I ran `Runtime → Run all` and saw the sliders in Section 1",
                 "I mounted Google Drive when asked (Section 5.1)",
                 "I typed the Python examples from tab 4 into a new cell and ran them",
                 "I entered my student ID and name in the notebook's Setup cell"]:
        st.checkbox(item, key="chk_" + item[:20])
    st.markdown(
        """
### FAQ
**Do I need to install Python on my laptop?** No. Everything runs in the browser. (If you want to, Anaconda is the easiest, but it is not required for this course.)

**Is Colab really free?** Yes for everything we do. The paid tiers only add faster GPUs, which we don't need.

**Can I use my phone?** You can read and run notebooks, but typing code is painful. A laptop is strongly recommended in class.

**What if the notebook disconnects?** Free sessions time out after ~90 minutes of inactivity. Your file is safe; just `Runtime → Run all` again.

**Can I use ChatGPT / Claude / Gemini to write the functions?** You may use them to *understand* an error. The functions in Section 5 are written together in class, and the assignments ask you to use *your own* library — you need to be able to explain every line in the quiz.
"""
    )
