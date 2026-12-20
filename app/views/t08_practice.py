import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np

setup()
st.title("T08 · Practice")
st.caption("Fresh numbers every time. Tolerance ±1%. Angles in degrees in the questions; use radians in your working.")


def gen_spinup(r):
    n = r.choice([60, 90, 120, 300]); t = r.choice([2, 3, 4, 5, 10]); w = n*2*np.pi/60
    return dict(text=f"A drum starts from rest and reaches **{n} rpm** in **{t} s** with constant α. How many revolutions does it make, in **rev**?",
                answer=0.5*w*t/(2*np.pi), unit="rev", hint="θ = ½(ω₀ + ω)t, then divide by 2π.", solution=f"θ = ½({w:.4f})({t}) = {0.5*w*t:.4f} rad = **{0.5*w*t/(2*np.pi):.4f} rev**")


def gen_rim(r):
    R = r.choice([0.3, 0.4, 0.6, 1.2]); n = r.choice([30, 60, 100, 150]); al = r.choice([0.5, 1, 2, 4]); w = n*2*np.pi/60
    return dict(text=f"A wheel of radius **{R} m** turns at **{n} rpm** and is speeding up at **{al} rad/s²**. Find the magnitude of the acceleration of a rim point, in **m/s²**.",
                answer=R*np.hypot(al, w**2), unit="m/s²", hint="a = √((rα)² + (rω²)²).", solution=f"a_t = {R*al:.4f}, a_n = {R*w**2:.4f} → **{R*np.hypot(al, w**2):.4f} m/s²**")


def gen_belt(r):
    ra = r.choice([50, 75, 100]); rb = r.choice([200, 250, 300, 400]); n = r.choice([960, 1450, 2900])
    return dict(text=f"Pulley A (radius **{ra} mm**) turns at **{n} rpm** and drives pulley B (radius **{rb} mm**) by a non-slipping belt. Find B's speed, in **rpm**.",
                answer=n*ra/rb, unit="rpm", hint="Equal rim speeds: r_A ω_A = r_B ω_B.", solution=f"n_B = {n}×{ra}/{rb} = **{n*ra/rb:.3f} rpm**")


def gen_ladder(r):
    L = r.choice([3, 4, 5, 6]); v = r.choice([0.5, 0.8, 1.0, 1.5]); th = r.choice([30, 40, 45, 50, 60]); t = np.radians(th)
    return dict(text=f"A **{L} m** ramp leans on a wall. Its foot is pulled away from the wall at **{v} m/s**. When it makes **{th}°** with the floor, find the speed of the top end, in **m/s**.",
                answer=v/np.tan(t), unit="m/s", hint="IC at the corner of the perpendiculars: ω = v_A/(L sin θ), v_B = ω L cos θ.", solution=f"ω = {v/(L*np.sin(t)):.4f} rad/s; v_B = v_A cot θ = **{v/np.tan(t):.4f} m/s**")


def gen_crank_w(r):
    rc = r.choice([0.05, 0.075, 0.1]); l = r.choice([0.2, 0.25, 0.3]); n = r.choice([600, 900, 1500]); th = r.choice([30, 45, 60, 120]); w = n*2*np.pi/60
    t = np.radians(th); p = np.arcsin(rc*np.sin(t)/l); wab = w*rc*np.cos(t)/(l*np.cos(p))
    return dict(text=f"Slider-crank: crank **{rc*1000:.0f} mm** at **{n} rpm**, rod **{l*1000:.0f} mm**, θ = **{th}°**. Find |ω_AB|, in **rad/s**.",
                answer=abs(wab), unit="rad/s", hint="j-components of v_B = v_A + ω_AB k × r_B/A: |ω_AB| = ω r cos θ /(l cos φ).", solution=f"φ = {np.degrees(p):.3f}°; |ω_AB| = **{abs(wab):.4f} rad/s**")


def gen_roll_top(r):
    R = r.choice([0.3, 0.5, 0.6]); v = r.choice([1, 2, 5, 10]); a = r.choice([0, 0.5, 1, 2])
    ax_, ay_ = 2*a, -v**2/R
    return dict(text=f"A wheel of radius **{R} m** rolls without slipping; its centre has v = **{v} m/s** and a = **{a} m/s²** (same direction). Find the magnitude of the acceleration of the top point, in **m/s²**.",
                answer=np.hypot(ax_, ay_), unit="m/s²", hint="Top: a_G + rα forwards (= 2a_G) and rω² downwards.", solution=f"(2a_G, −v²/r) = ({ax_:.3f}, {ay_:.3f}) → **{np.hypot(ax_, ay_):.4f} m/s²**")


def gen_contact(r):
    R = r.choice([0.25, 0.4, 0.5, 0.8]); v = r.choice([1, 2, 4, 6])
    return dict(text=f"A wheel of radius **{R} m** rolls without slipping at **{v} m/s** (constant). Find the acceleration of the contact point, in **m/s²**.",
                answer=v**2/R, unit="m/s²", hint="v = 0 there, but a = rω² towards the centre.", solution=f"ω = {v/R:.3f} rad/s; a = rω² = **{v**2/R:.4f} m/s²** (up)")


def gen_planet(r):
    Rs = r.choice([0.2, 0.3, 0.5, 1.5]); rp = r.choice([0.05, 0.1, 0.12, 0.15]); wa = r.choice([0.5, 2, 5, 10])
    return dict(text=f"An arm turning at **{wa} rad/s** carries a planet gear (radius **{rp} m**) round a fixed sun gear (radius **{Rs} m**). Find the planet's angular velocity, in **rad/s**.",
                answer=wa*(Rs + rp)/rp, unit="rad/s", hint="The contact point is the planet's IC: ω_p = v_A / r, with v_A = (R + r)ω_arm.", solution=f"ω_p = {wa}×{Rs + rp:.3f}/{rp} = **{wa*(Rs + rp)/rp:.4f} rad/s**")


BANK = {"Spin-up revolutions": gen_spinup, "Rim acceleration": gen_rim, "Belt drive": gen_belt, "Ramp on a wall (IC)": gen_ladder,
        "Slider-crank ω_AB": gen_crank_w, "Top of a rolling wheel": gen_roll_top, "Contact-point acceleration": gen_contact, "Planetary gear": gen_planet}
practice_page(BANK, "T08", quiz_n=6, quiz_minutes=10)
