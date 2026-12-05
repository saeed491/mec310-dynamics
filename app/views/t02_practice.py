import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np

setup()
st.title("T02 · Practice")
st.caption("Each problem gets fresh numbers every time. Solve on paper first, then type your answer. Tolerance ±1%.")
G = 9.81


def gen_brake(r):
    v = r.choice([54, 72, 90, 100, 108]); d = r.choice([30, 40, 45, 50, 60]); v0 = v/3.6; a = v0**2/(2*d)
    return dict(text=f"A car travelling at **{v} km/h** stops in **{d} m** with constant deceleration. Find the magnitude of the deceleration in **m/s²**.",
                answer=a, unit="m/s²", hint="Eq. (2–7) with v = 0: 0 = v₀² − 2a d. Convert km/h to m/s first.",
                solution=f"v₀ = {v}/3.6 = {v0:.3f} m/s; a = v₀²/(2d) = {v0**2:.2f}/{2*d} = **{a:.3f} m/s²**")


def gen_stopping(r):
    v = r.choice([60, 72, 90, 108]); tr = r.choice([0.6, 0.75, 1.0, 1.2]); a = r.choice([5.0, 6.0, 7.0])
    v0 = v/3.6; d = v0*tr + v0**2/(2*a)
    return dict(text=f"A driver at **{v} km/h** has a reaction time of **{tr} s**, then brakes at **{a} m/s²**. Find the total stopping distance in **m**.",
                answer=d, unit="m", hint="Constant speed during the reaction time (Eq. 2–4), then Eq. (2–7) for braking.",
                solution=f"v₀ = {v0:.3f} m/s. Reaction: {v0:.3f}×{tr} = {v0*tr:.2f} m. Braking: v₀²/2a = {v0**2/(2*a):.2f} m. Total **{d:.2f} m**")


def gen_wall_time(r):
    h = r.choice([5, 8, 10, 12, 20]); v0 = r.choice([5, 8, 10, 12, 15])
    t = (v0 + np.sqrt(v0**2 + 2*G*h))/G
    return dict(text=f"A stone is thrown vertically **upward at {v0} m/s** from a wall **{h} m** above the water. After how many **seconds** does it hit the water?",
                answer=t, unit="s", hint="y up, a = −9.81: solve 0 = h + v₀t − 4.905t² and keep the positive root.",
                solution=f"4.905t² − {v0}t − {h} = 0 → t = [{v0} + √({v0}² + 2·9.81·{h})]/9.81 = **{t:.3f} s**")


def gen_wall_height(r):
    h = r.choice([5, 8, 10, 15]); v0 = r.choice([8, 10, 12, 15, 20])
    y = h + v0**2/(2*G)
    return dict(text=f"A stone is thrown vertically **upward at {v0} m/s** from a wall **{h} m** above the water. Find its **maximum height above the water** in **m**.",
                answer=y, unit="m", hint="At the top v = 0. Eq. (2–7): 0 = v₀² − 2g(y − h).",
                solution=f"y_max = h + v₀²/2g = {h} + {v0**2}/19.62 = **{y:.3f} m**")


def gen_drag_dist(r):
    k = r.choice([0.2, 0.25, 0.4, 0.5, 0.8]); v0 = r.choice([6, 8, 10, 12, 20]); f = r.choice([2, 4, 5])
    x = (v0 - v0/f)/k
    return dict(text=f"A body moving at **{v0} m/s** has **a = −{k}v** (m/s²). How far does it travel while its speed falls to **{v0/f:g} m/s**? Answer in **m**.",
                answer=x, unit="m", hint="a = f(v): use dx = v dv / a, which gives dx = −dv/k here.",
                solution=f"v dv/dx = −{k}v → dv = −{k} dx → x = (v₀ − v)/k = ({v0} − {v0/f:g})/{k} = **{x:.3f} m**")


def gen_drag_time(r):
    k = r.choice([0.2, 0.25, 0.4, 0.5]); f = r.choice([2, 4, 10]); t = np.log(f)/k
    return dict(text=f"A body has **a = −{k}v** (m/s²). How long does it take for its speed to fall to **1/{f}** of its initial value? Answer in **s**.",
                answer=t, unit="s", hint="dt = dv / a = −dv/(kv) → t = (1/k) ln(v₀/v).",
                solution=f"t = ln({f})/{k} = **{t:.3f} s**")


def gen_spring(r):
    k = r.choice([4, 9, 16, 25, 36]); x0 = r.choice([0.1, 0.2, 0.25, 0.4, 0.5]); v = np.sqrt(k)*x0
    return dict(text=f"A particle has **a = −{k}x** (m/s², x in m) and is released from rest at **x = {x0} m**. Find its speed as it passes **x = 0**, in **m/s**.",
                answer=v, unit="m/s", hint="a = f(x): v dv = a dx → v² = k(x₀² − x²).",
                solution=f"v² = {k}({x0}² − 0) = {k*x0**2:.4g} → v = **{v:.4g} m/s**")


def gen_overtake(r):
    aA = r.choice([1.0, 1.2, 1.5, 2.0]); vB = r.choice([5, 8, 10, 12]); d = r.choice([20, 40, 60, 80])
    tc = (vB + np.sqrt(vB**2 + 2*aA*d))/aA
    return dict(text=f"Truck A starts from rest with **a = {aA} m/s²**. Truck B is **{d} m ahead**, moving the same way at a constant **{vB} m/s**. After how many **seconds** does A overtake B?",
                answer=tc, unit="s", hint="Common origin at A's start: ½a_A t² = d + v_B t. Keep the positive root.",
                solution=f"{aA/2:g}t² − {vB}t − {d} = 0 → t = [{vB} + √({vB}² + 2·{aA}·{d})]/{aA} = **{tc:.3f} s**")


def gen_pulley(r):
    n = r.choice([2, 3, 4]); sd = r.choice([0.6, 0.9, 1.2, 1.5, 2.4])
    return dict(text=f"A load hangs from a hook block supported by **{n} parts** of rope. The winch reels in rope at **{sd} m/s**. At what speed does the load rise, in **m/s**?",
                answer=sd/n, unit="m/s", hint=f"Cable length: {n}y_B + s = const → {n}v_B + ṡ = 0.",
                solution=f"v_B = −ṡ/{n} = −{sd}/{n} → the load rises at **{sd/n:.4g} m/s**")


def gen_lift(r):
    a1 = r.choice([0.8, 1.0, 1.2, 1.5]); t1 = r.choice([2, 3, 4]); tc = r.choice([4, 6, 8, 10]); t3 = r.choice([2, 3, 4, 5])
    vm = a1*t1; h = 0.5*vm*t1 + vm*tc + 0.5*vm*t3
    return dict(text=f"A lift accelerates from rest at **{a1} m/s² for {t1} s**, moves at constant speed for **{tc} s**, then decelerates uniformly to rest in **{t3} s**. How high does it rise, in **m**?",
                answer=h, unit="m", hint="Area under the v–t curve: triangle + rectangle + triangle.",
                solution=f"v_max = {a1}×{t1} = {vm:g} m/s. h = ½({vm:g})({t1}) + ({vm:g})({tc}) + ½({vm:g})({t3}) = **{h:.4g} m**")


def gen_at(r):
    A = r.choice([2, 3, 4]); B = r.choice([1, 2, 3]); v0 = r.choice([0, 2, 4]); t = r.choice([2, 3])
    v = v0 + A*t**2 - B*t
    return dict(text=f"A particle has **a = {2*A}t − {B}** m/s² and **v₀ = {v0} m/s**. Find its velocity at **t = {t} s**, in **m/s**.",
                answer=v, unit="m/s", hint="a = f(t): integrate dv = a dt from 0 to t.",
                solution=f"v = {v0} + {A}t² − {B}t → v({t}) = {v0} + {A*t**2} − {B*t} = **{v:g} m/s**")


BANK = {"Braking deceleration": gen_brake, "Stopping distance with reaction": gen_stopping, "Free fall: time to water": gen_wall_time,
        "Free fall: maximum height": gen_wall_height, "a = −kv: distance": gen_drag_dist, "a = −kv: time": gen_drag_time,
        "a = −kx: speed at x = 0": gen_spring, "Overtaking time": gen_overtake, "Pulley: load speed": gen_pulley,
        "Area under v–t: lift height": gen_lift, "a = f(t): velocity": gen_at}
practice_page(BANK, "T02", quiz_n=6, quiz_minutes=10)
