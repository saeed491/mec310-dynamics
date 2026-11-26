# MEC 310 — Dynamics (Abu Dhabi University, Winter 2026–27)

Course repository: lecture notes, Colab notebooks, assignments, the course Python library
`mec310dyn` built in class, and the Streamlit web app that runs on it.

```
mec310dyn/        reference library (what the class builds, session by session) + tracking.py
app/              Streamlit web app  →  Home.py + one page per tool
notebooks/        Colab notebooks (Topic01_IntroDynamics.ipynb, ...)
notes/            lecture notes (.docx)
assignments/      assignments and solution keys
tracking/         Google Apps Script for the progress sheet
```

## One-time set-up (about 30 minutes)

### 1. GitHub
1. Create a **public** repository called `mec310-dynamics` at github.com/new (public lets students `pip install` it without tokens).
2. On your PC, in this folder:
   ```
   git init
   git add .
   git commit -m "MEC 310: Session 1 materials, library v0.1.0, app skeleton"
   git branch -M main
   git remote add origin https://github.com/saeed491/mec310-dynamics.git
   git push -u origin main
   ```
3. Replace `saeed491` in `app/Home.py`, `mec310dyn/__init__.py` and the notebooks with your GitHub user name.

### 2. Streamlit Community Cloud (free)
1. Go to share.streamlit.io, sign in with GitHub, click **Create app**.
2. Repository: `saeed491/mec310-dynamics` · Branch: `main` · Main file path: `app/Home.py`.
3. Choose an app URL such as `mec310-dynamics.streamlit.app` and click Deploy. The first build takes 2–3 minutes.
4. From then on, every `git push` redeploys the app automatically.

### 3. Progress tracker (Google Sheet)
Follow the comment block at the top of `tracking/apps_script.gs`, then paste the Web-app URL into
`mec310dyn/tracking.py` (`TRACK_URL`) and into the setup cell of each notebook.

## Weekly routine (after each session, about 15 minutes)
1. Copy the reference functions from the session's notebook into `mec310dyn/__init__.py`; bump `__version__` and add the session to `SESSIONS_INCLUDED`.
2. Add one page per new tool under `app/pages/`, numbered to keep the sidebar in order (`04_T02_...py`).
3. Drop the session's notes, notebook and assignment into their folders.
4. `git add . && git commit -m "Session N" && git push` — the app updates itself.

## Students
- Open the session notebook in Colab, run all cells, build the functions in Section 5, run the tests, save.
- Their library lives in their own Google Drive: `MyDrive/MEC310/mec310dyn.py`.
- To get the reference version at any time: `!pip install -q git+https://github.com/saeed491/mec310-dynamics`
