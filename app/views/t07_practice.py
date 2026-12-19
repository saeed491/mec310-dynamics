import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np

setup()
st.title("T07 · Practice")
st.caption("Fresh numbers every time. Tolerance ±1%.")
G = 9.81


def gen_centre(r):
    m = [r.choice([2, 3, 4, 5]), r.choice([4, 6, 8]), r.choice([1, 2, 5])]; x = [0, r.choice([2, 3, 4]), r.choice([1, 5, 6])]
    xb = sum(a*b for a, b in zip(m, x))/sum(m)
    return dict(text=f"Masses of **{m[0]}, {m[1]} and {m[2]} kg** sit on a line at x = **{x[0]}, {x[1]} and {x[2]} m**. Find x̄, in **m**.",
                answer=xb, unit="m", hint="x̄ = Σmx / Σm.", solution=f"x̄ = {sum(a*b for a, b in zip(m, x))}/{sum(m)} = **{xb:.4f} m**")


def gen_barge(r):
    mp = r.choice([60, 70, 80, 90]); mb = r.choice([150, 250, 400, 600]); s = r.choice([3, 4, 5, 6, 8])
    return dict(text=f"A **{mp} kg** person walks **{s} m** along a **{mb} kg** barge at rest. How far does the barge move (magnitude), in **m**?",
                answer=mp*s/(mp + mb), unit="m", hint="G does not move: mp(s + Δx_b) + mb Δx_b = 0.", solution=f"|Δx_b| = {mp}×{s}/{mp + mb} = **{mp*s/(mp + mb):.4f} m**")


def gen_burst(r):
    M = r.choice([20, 30, 40]); V = r.choice([100, 150, 200]); mA = r.choice([5, 10]); vA = r.choice([0, -50, 100])
    vB = (M*V - mA*vA)/(M - mA)
    return dict(text=f"A **{M} kg** shell moving at **{V} m/s** splits along its line of motion. A **{mA} kg** fragment moves at **{vA} m/s** (same line). Find the other fragment's velocity, in **m/s**.",
                answer=vB, unit="m/s", hint="Momentum before = momentum after.", solution=f"v_B = ({M}×{V} − {mA}×{vA})/{M - mA} = **{vB:.3f} m/s**")


def gen_tprime(r):
    mA = r.choice([100, 200, 300]); mB = r.choice([400, 600, 800]); vA = r.choice([1.5, 2.0, 2.5])
    m = mA + mB; vbar = mA*vA/m; Tp = 0.5*mA*vA**2 - 0.5*m*vbar**2
    return dict(text=f"A **{mA} t** tug at **{vA} m/s** takes up the slack in a towline to a **{mB} t** barge at rest; they then move together. Find the kinetic energy lost, in **kJ**.",
                answer=Tp, unit="kJ", hint="Everything relative to G (T′) is lost when they move together.", solution=f"v̄ = {vbar:.4f} m/s; ΔT = {0.5*mA*vA**2:.2f} − {0.5*m*vbar**2:.2f} = **{Tp:.3f} kJ**")


def gen_jet(r):
    Q = r.choice([0.1, 0.2, 0.5]); v = r.choice([20, 30, 45])
    return dict(text=f"A monitor discharges **{Q} m³/s** of water at **{v} m/s** horizontally, drawing the water from rest. Find the recoil force on the boat, in **kN**.",
                answer=1000*Q*v/1000, unit="kN", hint="F = ṁ(v_B − v_A) with ṁ = ρQ.", solution=f"ṁ = {1000*Q:.0f} kg/s; F = {1000*Q:.0f}×{v} = **{Q*v:.3f} kN**")


def gen_vane(r):
    md = r.choice([20, 30, 50]); v = r.choice([10, 20, 25]); b = r.choice([90, 120, 150, 180])
    F = md*v*np.sqrt((np.cos(np.radians(b)) - 1)**2 + np.sin(np.radians(b))**2)
    return dict(text=f"A jet (ṁ = **{md} kg/s**, **{v} m/s**) is turned through **{b}°** by a fixed vane without losing speed. Find the magnitude of the force on the vane, in **N**.",
                answer=F, unit="N", hint="Subtract the velocity vectors: |v_B − v_A| = 2v sin(β/2).", solution=f"|F| = {md}×2×{v}×sin({b/2:g}°) = **{F:.2f} N**")


def gen_conveyor(r):
    md = r.choice([50, 100, 200]); v = r.choice([2.0, 2.5, 4.0])
    return dict(text=f"Material falls onto a horizontal belt at **{md} kg/s**; the belt runs at **{v} m/s**. Find the power needed, in **W** (no other losses).",
                answer=md*v*v, unit="W", hint="F = ṁv, P = Fv.", solution=f"P = {md}×{v}² = **{md*v*v:.1f} W** (half of it lost to slip)")


def gen_rocket(r):
    u = r.choice([1800, 2200, 2500]); m0 = r.choice([500, 1000, 10000]); f = r.choice([0.5, 0.6]); md = round(r.choice([1.5, 2.0, 2.5])*m0*G/u, 1)   # thrust 1.5–2.5 × weight
    tb = f*m0/md; v = u*np.log(1/(1 - f)) - G*tb
    return dict(text=f"A rocket (m₀ = **{m0} kg**, **{f*100:.0f}%** propellant) burns **{md:g} kg/s** with u = **{u} m/s**, vertically from rest. Find the burnout velocity, in **m/s**.",
                answer=v, unit="m/s", hint="t_b = propellant/ṁ, then v = u ln(m₀/m_b) − g t_b.", solution=f"t_b = {tb:.2f} s; v = {u}·ln({1/(1 - f):.3f}) − 9.81×{tb:.2f} = **{v:.2f} m/s**")


BANK = {"Mass centre": gen_centre, "Walking on a barge": gen_barge, "Burst along a line": gen_burst, "Energy lost (towline)": gen_tprime,
        "Monitor recoil": gen_jet, "Jet on a vane": gen_vane, "Conveyor power": gen_conveyor, "Rocket burnout": gen_rocket}
practice_page(BANK, "T07", quiz_n=6, quiz_minutes=10)
