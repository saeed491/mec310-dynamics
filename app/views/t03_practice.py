import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import projectile

setup()
st.title("T03 · Practice")
st.caption("Each problem gets fresh numbers every time. Solve on paper first, then type your answer. Tolerance ±1%.")
G = 9.81


def gen_hmax(r):
    v0 = r.choice([15, 20, 25, 30]); th = r.choice([30, 40, 45, 50, 60]); h0 = r.choice([0, 3, 5, 10]); res = projectile(v0, th, h0=h0)
    return dict(text=f"A ball is launched at **{v0} m/s**, **{th}°** above the horizontal, from **{h0} m** above the ground. Find its **maximum height** above the ground, in **m**.",
                answer=res["h_max"], unit="m", hint="At the top v_y = 0: h_max = h₀ + (v₀ sin θ)²/(2g).",
                solution=f"v_y0 = {v0} sin {th}° = {v0*np.sin(np.radians(th)):.3f} m/s; h_max = {h0} + {v0*np.sin(np.radians(th)):.3f}²/19.62 = **{res['h_max']:.3f} m**")


def gen_range_height(r):
    v0 = r.choice([15, 18, 20, 25, 30]); th = r.choice([20, 30, 35, 40]); h0 = r.choice([5, 8, 10, 12, 20]); res = projectile(v0, th, h0=h0)
    return dict(text=f"A heaving line is thrown at **{v0} m/s**, **{th}°** above the horizontal, from a deck **{h0} m** above the quay. How far from the ship's side does it land, in **m**?",
                answer=res["range"], unit="m", hint="Solve 0 = h₀ + (v₀ sin θ)t − 4.905t² for the positive t, then x = (v₀ cos θ)t. Do not use v₀² sin 2θ/g.",
                solution=f"t = {res['t_flight']:.4f} s; x = {v0} cos {th}° × t = **{res['range']:.3f} m**")


def gen_level_range(r):
    v0 = r.choice([10, 15, 20, 25]); th = r.choice([15, 30, 45, 60, 75]); R = v0**2*np.sin(np.radians(2*th))/G
    return dict(text=f"A projectile is launched over level ground at **{v0} m/s** and **{th}°**. Find its range in **m**.",
                answer=R, unit="m", hint="Launch and landing at the same height: R = v₀² sin 2θ / g.",
                solution=f"R = {v0}² sin {2*th}° / 9.81 = **{R:.3f} m**")


def gen_impact(r):
    v0 = r.choice([10, 15, 20, 25]); h0 = r.choice([5, 10, 15, 20, 30]); th = r.choice([0, 20, 30, 45]); v = np.sqrt(v0**2 + 2*G*h0)
    return dict(text=f"A stone is thrown at **{v0} m/s** ({th}° above horizontal) from a cliff **{h0} m** above the sea. Find its **speed** as it hits the water, in **m/s**.",
                answer=v, unit="m/s", hint="The angle does not matter for the speed: v² = v₀² + 2gh (v_x constant, v_y² changes by 2gh).",
                solution=f"v = √({v0}² + 2·9.81·{h0}) = **{v:.3f} m/s**")


def gen_angle_low(r):
    v0 = r.choice([30, 40, 50]); X = r.choice([60, 80, 100, 120]); Y = r.choice([0, 5, 10])
    A = G*X**2/(2*v0**2); disc = X**2 - 4*A*(Y + A)
    if disc < 0:
        return gen_angle_low(r)
    a = np.degrees(np.arctan((X - np.sqrt(disc))/(2*A)))
    return dict(text=f"A hose delivers water at **{v0} m/s**. Find the **lower** nozzle angle that hits a point **{X} m** away horizontally and **{Y} m** above the nozzle, in **degrees**.",
                answer=a, unit="°", hint="A tan²θ − x tanθ + (y + A) = 0 with A = gx²/(2v₀²). Take the smaller root.",
                solution=f"A = {A:.4f}; tanθ = [{X} − √{disc:.2f}]/(2A) = {(X - np.sqrt(disc))/(2*A):.4f} → **θ = {a:.2f}°**")


def gen_crossing(r):
    vw = r.choice([0.5, 1.0, 1.5, 2.0]); vb = r.choice([3.0, 4.0, 5.0, 6.0]); phi = np.degrees(np.arcsin(vw/vb))
    return dict(text=f"A boat moves at **{vb} m/s** relative to the water. The current flows east at **{vw} m/s**. At what angle **upstream of north** must it head to travel due north, in **degrees**?",
                answer=phi, unit="°", hint="The east component of v_boat/water must cancel the current: v_b sin φ = v_w.",
                solution=f"sin φ = {vw}/{vb} → **φ = {phi:.2f}°**")


def gen_rain(r):
    vr = r.choice([5, 6, 8, 10]); vs = r.choice([3, 4, 5, 6, 8]); v = np.hypot(vr, vs)
    return dict(text=f"Rain falls vertically at **{vr} m/s**. A ship sails at **{vs} m/s**. At what **speed** does the rain appear to fall to someone on deck, in **m/s**?",
                answer=v, unit="m/s", hint="v_rain/ship = v_rain − v_ship; the two vectors are perpendicular.",
                solution=f"|v_rain/ship| = √({vr}² + {vs}²) = **{v:.3f} m/s**")


def gen_an(r):
    vk = r.choice([36, 54, 72, 90]); R = r.choice([40, 50, 80, 100, 150]); at = r.choice([-3.0, -2.0, -1.0, 1.0, 1.5]); v = vk/3.6; a = np.hypot(at, v**2/R)
    return dict(text=f"A car at **{vk} km/h** on a curve of radius **{R} m** has a tangential acceleration of **{at} m/s²**. Find the **magnitude of its acceleration**, in **m/s²**.",
                answer=a, unit="m/s²", hint="a_n = v²/ρ with v in m/s; a = √(a_t² + a_n²).",
                solution=f"v = {v:.3f} m/s; a_n = {v:.3f}²/{R} = {v**2/R:.3f}; a = √({at}² + {v**2/R:.3f}²) = **{a:.3f} m/s²**")


def gen_vmax(r):
    R = r.choice([30, 50, 80, 120]); amax = r.choice([3.0, 4.0, 5.0, 6.0]); v = np.sqrt(amax*R)
    return dict(text=f"A truck rounds a curve of radius **{R} m** at constant speed. Its load shifts if the acceleration exceeds **{amax} m/s²**. Find the **maximum speed** in **m/s**.",
                answer=v, unit="m/s", hint="Constant speed → a = a_n = v²/ρ.",
                solution=f"v = √(a ρ) = √({amax}×{R}) = **{v:.3f} m/s**")


def gen_rho(r):
    k = r.choice([200, 300, 400, 500, 800]); x = r.choice([0, 50, 100, 150]); y1 = 2*x/k; rho = (1 + y1**2)**1.5/(2/k)
    return dict(text=f"A road follows **y = x²/{k}** (metres). Find the **radius of curvature** at **x = {x} m**, in **m**.",
                answer=rho, unit="m", hint="ρ = [1 + (dy/dx)²]^{3/2} / |d²y/dx²|, with dy/dx = 2x/k and d²y/dx² = 2/k.",
                solution=f"dy/dx = {y1:.4f}, d²y/dx² = {2/k:.5f}; ρ = (1 + {y1:.4f}²)^1.5 / {2/k:.5f} = **{rho:.2f} m**")


def gen_polar(r):
    w = r.choice([0.2, 0.4, 0.5, 0.8]); c = r.choice([0.5, 1.0, 1.5, 2.0]); r0 = r.choice([2, 4, 6]); T = r.choice([1, 2])
    rr, rd = r0 + c*T**2, 2*c*T; ar, ath = 2*c - rr*w**2, 2*rd*w; a = np.hypot(ar, ath)
    return dict(text=f"An arm rotates at a constant **θ̇ = {w} rad/s** while a slider moves out with **r = {r0} + {c}t²** (m). Find the **magnitude of the acceleration** of the slider at **t = {T} s**, in **m/s²**.",
                answer=a, unit="m/s²", hint="a_r = r̈ − rθ̇², a_θ = rθ̈ + 2ṙθ̇ (θ̈ = 0 here).",
                solution=f"r = {rr:g}, ṙ = {rd:g}, r̈ = {2*c:g}; a_r = {2*c:g} − {rr:g}({w})² = {ar:.3f}; a_θ = 2({rd:g})({w}) = {ath:.3f}; a = **{a:.3f} m/s²**")


def gen_coriolis(r):
    w = r.choice([0.3, 0.5, 1.0, 1.5]); rd = r.choice([0.5, 1.0, 2.0, 3.0])
    return dict(text=f"A bead slides outward along a rod at a constant **{rd} m/s** relative to the rod while the rod turns at a constant **{w} rad/s**. Find the **transverse** acceleration a_θ, in **m/s²**.",
                answer=2*rd*w, unit="m/s²", hint="With θ̈ = 0, a_θ is the Coriolis term only: 2ṙθ̇.",
                solution=f"a_θ = 2ṙθ̇ = 2({rd})({w}) = **{2*rd*w:g} m/s²**")


BANK = {"Projectile: maximum height": gen_hmax, "Projectile from a height: range": gen_range_height, "Level-ground range": gen_level_range,
        "Impact speed from a cliff": gen_impact, "Aiming: lower angle": gen_angle_low, "Boat crossing a current": gen_crossing,
        "Rain on a moving ship": gen_rain, "n–t: total acceleration": gen_an, "n–t: maximum speed on a curve": gen_vmax,
        "Radius of curvature of y = x²/k": gen_rho, "r–θ: acceleration magnitude": gen_polar, "Coriolis term": gen_coriolis}
practice_page(BANK, "T03", quiz_n=6, quiz_minutes=10)
