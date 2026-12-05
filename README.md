# MEC 310 — Dynamics (Abu Dhabi University, Winter 2026–27)

Course repository: lecture notes, Colab notebooks, assignments, the course Python library
`mec310dyn` built in class, and the Streamlit web app that runs on it.

```
mec310dyn/        reference library (built in class, session by session) + tracking.py
app/Home.py       Streamlit router: grouped sidebar (Course · one group per topic · Tools)
app/common.py     shared helpers: schedule, materials, sign-in, tracker, safe formula parser, practice/quiz engine
app/views/        one file per page: home, colab, schedule, library, progress, tNN_learn/solve/simulate/practice
notebooks/        Colab notebooks (TopicNN_*.ipynb)
notes/            lecture notes (.docx) and the 6-week schedule
assignments/      assignment question sheets only (this repo is public: solution keys stay off GitHub)
tracking/         Google Apps Script for the progress sheet
sources/          scripts that generate the notes, figures and notebooks (sources/tNN/ per topic)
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

## Weekly routine (one topic)
1. Library: add the session's functions to `mec310dyn/__init__.py`, bump `__version__`, add the session to `SESSIONS_INCLUDED`.
2. App: add `app/views/tNN_learn.py`, `tNN_solve.py`, `tNN_simulate.py`, `tNN_practice.py`; add one line in `app/Home.py`
   (`"TNN · Title": topic("tNN")`) and one entry in `MATERIALS` in `app/common.py`.
3. Materials: notes → `notes/`, notebook → `notebooks/`, assignment question sheet → `assignments/` (and `ASSIGN_BY_TOPIC` in `views/schedule.py`).
   **Never commit solution keys** — `.gitignore` blocks `*SolutionKey*` and the assignment build scripts.
4. Test: `python3 sources/apptest.py tNN` (Streamlit AppTest on every page, solver and quiz).
5. `git add . && git commit -m "Session N" && git push` — Streamlit redeploys by itself.

## Students
- Open the session notebook in Colab, run all cells, build the functions in Section 5, run the tests, save.
- Their library lives in their own Google Drive: `MyDrive/MEC310/mec310dyn.py`.
- To get the reference version at any time: `!pip install -q git+https://github.com/saeed491/mec310-dynamics`
