import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import direct_impact, oblique_impact

setup()
st.title("T06 · Practice")
st.caption("Fresh numbers every time. Choose a positive direction first. Tolerance ±1%.")
G = 9.81


def gen_avg_force(r):
    m = r.choice([0.15, 0.45, 1.0, 1500]); v = r.choice([10, 20, 25]) if m < 10 else r.choice([10, 13.9, 20]); dt = r.choice([0.005, 0.01, 0.02]) if m < 10 else r.choice([0.08, 0.1, 0.12])
    return dict(text=f"A **{m:g} kg** body at rest is given a speed of **{v} m/s** by a blow lasting **{dt} s**. Find the average force, in **N**.",
                answer=m*v/dt, unit="N", hint="F_avg Δt = m Δv.", solution=f"F = {m:g}×{v}/{dt} = **{m*v/dt:.2f} N**")


def gen_stop_time(r):
    m = r.choice([1e7, 2e7, 4e7]); v = r.choice([1.0, 1.5, 2.0]); F = r.choice([200e3, 300e3, 400e3])
    return dict(text=f"A **{m/1000:.0f} t** ship drifts at **{v} m/s**. A tug pushes against it with a constant **{F/1000:.0f} kN**. How long does it take to stop the ship, in **s**?",
                answer=m*v/F, unit="s", hint="mv₁ − Ft = 0.", solution=f"t = mv/F = **{m*v/F:.2f} s**")


def gen_ramp_impulse(r):
    Fm = r.choice([100, 200, 300]); T = r.choice([30, 60, 90]); m = r.choice([5e6, 1e7, 2e7])
    I = 0.5*Fm*1e3*T
    return dict(text=f"A force rises uniformly from 0 to **{Fm} kN** in **{T} s** and pushes a **{m/1000:.0f} t** barge from rest. Find its speed at **{T} s**, in **m/s**.",
                answer=I/m, unit="m/s", hint="Impulse = triangle area ½F_max T.", solution=f"Imp = ½×{Fm*1000}×{T} = {I:.4g} N·s; v = Imp/m = **{I/m:.4f} m/s**")


def gen_recoil(r):
    m1 = r.choice([50, 60, 80]); v1 = r.choice([2.0, 3.0, 4.0]); m2 = r.choice([150, 200, 300])
    return dict(text=f"A **{m1} kg** sailor jumps horizontally at **{v1} m/s** from a **{m2} kg** boat at rest. Find the boat's recoil **speed**, in **m/s**.",
                answer=m1*v1/m2, unit="m/s", hint="Total momentum stays zero.", solution=f"v = {m1}×{v1}/{m2} = **{m1*v1/m2:.4f} m/s**")


def gen_coupling(r):
    mA = r.choice([20, 30, 40]); vA = r.choice([1.0, 1.5, 2.0]); mB = r.choice([10, 15, 20]); vB = r.choice([0.0, 0.5])
    v = (mA*vA + mB*vB)/(mA + mB)
    return dict(text=f"Wagon A (**{mA} t**, **{vA} m/s**) runs into wagon B (**{mB} t**, **{vB} m/s**, same direction) and they couple. Find their common speed, in **m/s**.",
                answer=v, unit="m/s", hint="Momentum is conserved; e = 0.", solution=f"v = ({mA}×{vA} + {mB}×{vB})/{mA + mB} = **{v:.4f} m/s**")


def gen_coupling_loss(r):
    mA = r.choice([20, 30]); vA = r.choice([1.5, 2.0]); mB = r.choice([10, 20]); res = direct_impact(mA*1000, vA, mB*1000, 0, 0)
    return dict(text=f"Wagon A (**{mA} t**) at **{vA} m/s** couples with wagon B (**{mB} t**) at rest. Find the kinetic energy lost, in **kJ**.",
                answer=res["T_loss"]/1000, unit="kJ", hint="Find the common speed from momentum, then compare ½mv² before and after.",
                solution=f"v = {res['vA2']:.4f} m/s; loss = **{res['T_loss']/1000:.4f} kJ**")


def gen_direct_A(r):
    mA = r.choice([1, 2, 3]); vA = r.choice([4, 5, 6]); mB = r.choice([1, 2, 3]); vB = r.choice([0, -1, -2]); e = r.choice([0.4, 0.5, 0.6, 0.8]); res = direct_impact(mA, vA, mB, vB, e)
    return dict(text=f"Ball A (**{mA} kg**, **{vA} m/s**) hits ball B (**{mB} kg**, **{vB} m/s**) head-on; e = **{e}**. Find A's velocity after the impact, in **m/s** (signed, + in A's original direction).",
                answer=res["vA2"], unit="m/s", hint="Momentum + restitution: v_B′ − v_A′ = e(v_A − v_B).", solution=f"v_A′ = **{res['vA2']:.4f} m/s**, v_B′ = {res['vB2']:.4f} m/s")


def gen_direct_B(r):
    mA = r.choice([2, 3, 4]); vA = r.choice([3, 5, 6]); mB = r.choice([1, 2, 5]); e = r.choice([0.5, 0.7, 0.9, 1.0]); res = direct_impact(mA, vA, mB, 0, e)
    return dict(text=f"A **{mA} kg** ball at **{vA} m/s** hits a **{mB} kg** ball at rest; e = **{e}**. Find the struck ball's velocity, in **m/s**.",
                answer=res["vB2"], unit="m/s", hint="v_B′ = m_A(1 + e)v_A/(m_A + m_B) when B starts at rest.", solution=f"v_B′ = {mA}(1 + {e})({vA})/{mA + mB} = **{res['vB2']:.4f} m/s**")


def gen_drop_e(r):
    h1 = r.choice([1.0, 2.0, 3.0]); h2 = round(h1*r.choice([0.36, 0.49, 0.64, 0.81]), 3)
    return dict(text=f"A ball dropped from **{h1} m** onto a floor rebounds to **{h2} m**. Find the coefficient of restitution.",
                answer=np.sqrt(h2/h1), unit="", hint="v ∝ √h, so e = √(h₂/h₁).", solution=f"e = √({h2}/{h1}) = **{np.sqrt(h2/h1):.4f}**")


def gen_bounce_angle(r):
    v = r.choice([5, 8, 10, 12]); a = r.choice([30, 40, 45, 60]); e = r.choice([0.5, 0.6, 0.7, 0.8]); ang = np.degrees(np.arctan2(e*v*np.sin(np.radians(a)), v*np.cos(np.radians(a))))
    return dict(text=f"A ball hits a smooth floor at **{v} m/s**, **{a}°** to the floor; e = **{e}**. Find the rebound angle to the floor, in **degrees**.",
                answer=ang, unit="°", hint="Tangential unchanged; normal × e. tan θ′ = e tan θ.", solution=f"tan θ′ = {e} tan {a}° → **θ′ = {ang:.3f}°**")


def gen_oblique(r):
    a = r.choice([20, 30, 40, 45]); e = r.choice([0.6, 0.8, 1.0]); v = r.choice([2, 4, 5]); res = oblique_impact(1, v, a, 1, 0, 0, e)
    return dict(text=f"A sphere moving at **{v} m/s** at **{a}°** to the line of centres hits an identical sphere at rest (smooth, e = **{e}**). Find the struck sphere's speed, in **m/s**.",
                answer=res["vB2"], unit="m/s", hint="Only the n-component takes part: v_B′ = (1 + e)v cos θ/2 for equal masses.", solution=f"v_B′ = (1 + {e})({v} cos {a}°)/2 = **{res['vB2']:.4f} m/s**")


def gen_pile(r):
    h = r.choice([1.0, 1.5, 2.0]); mH = r.choice([500, 800, 1000]); mP = r.choice([100, 200]); vH = np.sqrt(2*G*h); v = mH*vH/(mH + mP)
    return dict(text=f"A **{mH} kg** hammer falls **{h} m** onto a **{mP} kg** pile and does not rebound. Find their common speed just after impact, in **m/s**.",
                answer=v, unit="m/s", hint="Energy for the fall (v = √(2gh)), then momentum across the impact.", solution=f"v_H = {vH:.4f}; v = {mH}×{vH:.4f}/{mH + mP} = **{v:.4f} m/s**")


BANK = {"Average impact force": gen_avg_force, "Time to stop a ship": gen_stop_time, "Ramp-force impulse": gen_ramp_impulse, "Recoil": gen_recoil,
        "Coupling: common speed": gen_coupling, "Coupling: energy lost": gen_coupling_loss, "Direct impact: v_A′": gen_direct_A, "Direct impact: v_B′": gen_direct_B,
        "Drop test e": gen_drop_e, "Bounce angle": gen_bounce_angle, "Oblique: struck sphere": gen_oblique, "Pile driver speed": gen_pile}
practice_page(BANK, "T06", quiz_n=6, quiz_minutes=10)
