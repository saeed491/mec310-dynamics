import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import incline_block, banked_curve

setup()
st.title("T04 · Practice")
st.caption("Fresh numbers every time. Draw the FBD on paper first, then type your answer. Tolerance ±1%.")
G = 9.81


def gen_braking(r):
    m = r.choice([1000, 1200, 1500, 1800]); vk = r.choice([54, 72, 90, 108]); d = r.choice([30, 40, 50, 60]); v = vk/3.6; a = v**2/(2*d)
    return dict(text=f"A **{m} kg** car braking uniformly stops from **{vk} km/h** in **{d} m**. Find the braking force, in **N**.",
                answer=m*a, unit="N", hint="Find a from v² = v₀² + 2a d, then F = ma.",
                solution=f"a = {v:.3f}²/(2×{d}) = {a:.4f} m/s²; F = {m}×{a:.4f} = **{m*a:.1f} N**")


def gen_lift(r):
    m = r.choice([500, 800, 1000, 1200]); a = r.choice([-1.5, -1.0, 0.8, 1.2, 1.5, 2.0])
    return dict(text=f"A **{m} kg** lift cage has an acceleration of **{a:+g} m/s²** (+ upwards). Find the cable tension, in **N**.",
                answer=m*(G + a), unit="N", hint="ΣF_y = m a_y: T − mg = ma.",
                solution=f"T = m(g + a) = {m}(9.81 + {a:g}) = **{m*(G + a):.1f} N**")


def gen_slide_down(r):
    m = r.choice([20, 50, 120]); th = r.choice([25, 30, 35, 40]); mus = r.choice([0.2, 0.3]); muk = mus - 0.05
    res = incline_block(m, th, mus, muk)
    return dict(text=f"A **{m} kg** crate is released from rest on a **{th}°** ramp (μs = {mus}, μk = {muk:.2f}). Find the magnitude of its acceleration, in **m/s²**.",
                answer=abs(res["a"]), unit="m/s²", hint="Check tan θ > μs (it slides), then a = g(sin θ − μk cos θ).",
                solution=f"tan {th}° = {np.tan(np.radians(th)):.3f} > {mus}, so it slides. a = 9.81(sin {th}° − {muk:.2f} cos {th}°) = **{abs(res['a']):.4f} m/s²**")


def gen_push_up(r):
    m = r.choice([40, 60, 100, 120]); th = r.choice([10, 15, 20, 30]); muk = r.choice([0.2, 0.25, 0.3]); a = r.choice([0.5, 1.0, 1.5])
    P = m*(a + G*np.sin(np.radians(th)) + muk*G*np.cos(np.radians(th)))
    return dict(text=f"Find the force P, parallel to a **{th}°** ramp, that moves a **{m} kg** crate **up** the ramp with acceleration **{a} m/s²** (μk = {muk}). Answer in **N**.",
                answer=P, unit="N", hint="Moving up: friction μk N acts down the ramp. P − mg sin θ − μk mg cos θ = ma.",
                solution=f"P = {m}({a} + 9.81 sin {th}° + {muk}×9.81 cos {th}°) = **{P:.1f} N**")


def gen_atwood(r):
    m1 = r.choice([10, 20, 30, 40]); m2 = m1 + r.choice([2, 5, 10]); a = G*(m2 - m1)/(m1 + m2)
    return dict(text=f"Masses of **{m1} kg** and **{m2} kg** hang over a light frictionless pulley. Find the acceleration, in **m/s²**.",
                answer=a, unit="m/s²", hint="Write Newton for each mass with the same T and the same |a|, then add.",
                solution=f"a = g(m₂ − m₁)/(m₁ + m₂) = 9.81×{m2 - m1}/{m1 + m2} = **{a:.4f} m/s²**")


def gen_table_pulley(r):
    mA = r.choice([20, 30, 50]); mB = r.choice([10, 15, 20]); mu = r.choice([0.1, 0.15, 0.2]); a = (mB - mu*mA)*G/(mA + mB)
    if a <= 0:
        return gen_table_pulley(r)
    return dict(text=f"Block A (**{mA} kg**) on a table (μk = {mu}) is tied over a pulley at the edge to a hanging block B (**{mB} kg**). Find the acceleration, in **m/s²**.",
                answer=a, unit="m/s²", hint="A: T − μk m_A g = m_A a. B: m_B g − T = m_B a. Add them.",
                solution=f"a = (m_B − μk m_A)g/(m_A + m_B) = ({mB} − {mu}×{mA})9.81/{mA + mB} = **{a:.4f} m/s²**")


def gen_terminal(r):
    m = r.choice([0.2, 0.5, 1.0, 2.0]); c = r.choice([0.01, 0.02, 0.05, 0.1]); vt = np.sqrt(m*G/c)
    return dict(text=f"A **{m} kg** object falls in air with drag F_D = **{c}v²** (N). Find its terminal velocity, in **m/s**.",
                answer=vt, unit="m/s", hint="At terminal velocity ΣF = 0: mg = c v_t².",
                solution=f"v_t = √(mg/c) = √({m}×9.81/{c}) = **{vt:.4f} m/s**")


def gen_pendulum(r):
    m = r.choice([0.2, 0.5, 2.0, 10.0]); L = r.choice([0.5, 0.8, 1.2, 2.0]); v = r.choice([2.0, 3.0, 4.0])
    return dict(text=f"A **{m} kg** bob on a **{L} m** string passes the lowest point at **{v} m/s**. Find the string tension, in **N**.",
                answer=m*(G + v**2/L), unit="N", hint="ΣF_n = mv²/L towards the centre (upwards here): T − mg = mv²/L.",
                solution=f"T = m(g + v²/L) = {m}(9.81 + {v}²/{L}) = **{m*(G + v**2/L):.4f} N**")


def gen_hump(r):
    R = r.choice([20, 30, 40, 60, 80])
    return dict(text=f"At what speed does a car just lose contact with the top of a hump of radius **{R} m**? Answer in **m/s**.",
                answer=np.sqrt(G*R), unit="m/s", hint="At the top, mg − N = mv²/R; contact is lost when N = 0.",
                solution=f"v = √(gR) = √(9.81×{R}) = **{np.sqrt(G*R):.4f} m/s**")


def gen_flat_curve(r):
    R = r.choice([40, 50, 80, 120]); mu = r.choice([0.4, 0.5, 0.6, 0.7]); v = np.sqrt(mu*G*R)
    return dict(text=f"Find the highest speed for a car on a **flat** curve of radius **{R} m** with μs = **{mu}**. Answer in **m/s**.",
                answer=v, unit="m/s", hint="Friction provides the normal force: μs mg = mv²/R.",
                solution=f"v = √(μs g R) = √({mu}×9.81×{R}) = **{v:.4f} m/s**")


def gen_bank(r):
    R = r.choice([60, 80, 100, 150, 200]); th = r.choice([8, 10, 12, 15, 20]); v = banked_curve(R, th)["v_design"]
    return dict(text=f"A curve of radius **{R} m** is banked at **{th}°**. Find the speed at which no friction is needed, in **m/s**.",
                answer=v, unit="m/s", hint="N cos θ = mg and N sin θ = mv²/R give tan θ = v²/(gR).",
                solution=f"v = √(gR tan θ) = √(9.81×{R}×tan {th}°) = **{v:.4f} m/s**")


def gen_angmom(r):
    r1 = r.choice([0.6, 0.8, 1.0, 1.2]); v1 = r.choice([1.5, 2.0, 3.0]); r2 = round(r1*r.choice([0.25, 0.4, 0.5]), 2)
    return dict(text=f"A puck circles at **{v1} m/s** on a **{r1} m** string through a hole in a smooth table. The string is pulled until the radius is **{r2} m**. Find the new speed, in **m/s**.",
                answer=r1*v1/r2, unit="m/s", hint="The string force passes through the hole, so r v is constant.",
                solution=f"v₂ = r₁v₁/r₂ = {r1}×{v1}/{r2} = **{r1*v1/r2:.4f} m/s**")


def gen_orbit(r):
    h = r.choice([300, 400, 500, 800, 1000]); Rr = 6.37e6; v = np.sqrt(G*Rr**2/(Rr + h*1e3))/1000
    return dict(text=f"Find the speed of a satellite in a circular orbit **{h} km** above the Earth (R = 6370 km, GM = gR²), in **km/s**.",
                answer=v, unit="km/s", hint="GMm/r² = mv²/r → v = √(GM/r), with r = R + h.",
                solution=f"v = √(gR²/(R + h)) = √(9.81×6.37e6²/{(Rr + h*1e3):.4g}) = **{v:.4f} km/s**")


BANK = {"Braking force": gen_braking, "Lift cable tension": gen_lift, "Crate sliding down a ramp": gen_slide_down, "Push up a ramp": gen_push_up,
        "Atwood machine": gen_atwood, "Table and hanging block": gen_table_pulley, "Terminal velocity": gen_terminal, "Pendulum at the bottom": gen_pendulum,
        "Car over a hump": gen_hump, "Flat curve": gen_flat_curve, "Banked curve design speed": gen_bank, "Angular momentum: puck": gen_angmom, "Circular orbit": gen_orbit}
practice_page(BANK, "T04", quiz_n=6, quiz_minutes=10)
