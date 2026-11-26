from common import *
import inspect
import mec310dyn

setup("Course library", "📚")
st.title("The course library: `mec310dyn`")
st.caption("Every function here was written in class. Your own copy lives in Google Drive → MEC310/mec310dyn.py; this is the reference version that powers this app.")

c1, c2, c3 = st.columns(3)
c1.metric("Version", mec310dyn.__version__); c2.metric("Sessions built", len(mec310dyn.SESSIONS_INCLUDED))
funcs = [(n, f) for n, f in inspect.getmembers(mec310dyn, inspect.isfunction) if f.__module__ == "mec310dyn"]
c3.metric("Functions", len(funcs))
for s in mec310dyn.SESSIONS_INCLUDED: st.write("✅", s)

st.markdown("### Use it in Colab")
st.code(f"!pip install -q git+{GITHUB}\nimport mec310dyn, sympy as sp\nt = mec310dyn.t\nmec310dyn.weight(1500)                                   # 14715.0 N\nmec310dyn.total_distance(2*t**3 - 15*t**2 + 24*t + 4, 0, 5)   # 49.0 m", language="python")
st.markdown("Or, to use **your own** library from Drive:")
st.code("from google.colab import drive; drive.mount('/content/drive')\nimport sys; sys.path.append('/content/drive/MyDrive/MEC310')\nimport mec310dyn", language="python")

st.markdown("### Functions")
for name, f in funcs:
    with st.expander(f"`{name}{inspect.signature(f)}` — {(f.__doc__ or '').strip().splitlines()[0]}"):
        st.code(inspect.getsource(f), language="python")

st.markdown("### Coming next")
st.markdown("Session 2 adds `motion_from_a()` (a = f(t), f(x), f(v)), `uniform_accel()` and `dependent_motion()`.")
st.link_button("View the source on GitHub", f"{GITHUB}/blob/main/mec310dyn/__init__.py")
