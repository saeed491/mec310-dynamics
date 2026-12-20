import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np

setup()
st.title("T10 · Practice")
st.caption("Fresh numbers every time. Tolerance ±1%. g = 9.81 m/s².")
G = 9.81


def gen_roll(r):
    th = r.choice([5, 10, 15, 20]); L = r.choice([5, 10, 20, 30]); shape, c = r.choice([("solid cylinder", 0.5), ("thin pipe", 1.0), ("solid sphere", 0.4)])
    v = np.sqrt(2*G*L*np.sin(np.radians(th))/(1 + c))
    return dict(text=f"A **{shape}** rolls without slipping from rest **{L} m** down a **{th}°** slope. Find its speed, in **m/s**.",
                answer=v, unit="m/s", hint="mgh = ½mv²(1 + Ī/mr²).", solution=f"h = {L*np.sin(np.radians(th)):.4f} m; v = **{v:.4f} m/s**")


def gen_hinge(r):
    b = r.choice([1.5, 2, 3, 4]); t0 = r.choice([30, 45, 60, 90])
    w = np.sqrt(3*G*np.sin(np.radians(t0))/b)
    return dict(text=f"A uniform hatch cover, **{b} m** from hinge to edge, falls from rest at **{t0}°** above the horizontal to the horizontal. Find its angular velocity, in **rad/s**.",
                answer=w, unit="rad/s", hint="mg(b/2)sin θ₀ = ½(mb²/3)ω².", solution=f"ω = √(3g sin {t0}°/{b}) = **{w:.4f} rad/s**")


def gen_power(r):
    m = r.choice([100, 250, 500]); rr = r.choice([0.2, 0.3, 0.4]); v = r.choice([0.5, 1.0, 1.5, 2.0]); Mf = r.choice([0, 20, 40])
    P = (m*G*rr + Mf)*v/rr
    return dict(text=f"A winch (drum r = **{rr} m**, friction torque **{Mf} N·m**) lifts **{m} kg** at a constant **{v} m/s**. Find the power, in **W**.",
                answer=P, unit="W", hint="M = mgr + M_f, ω = v/r, P = Mω.", solution=f"M = {m*G*rr + Mf:.2f} N·m, ω = {v/rr:.3f} → **{P:.1f} W**")


def gen_brake(r):
    I = r.choice([10, 24, 50]); n = r.choice([300, 600, 900]); rev = r.choice([2, 5, 10]); w = n*2*np.pi/60
    M = 0.5*I*w**2/(rev*2*np.pi)
    return dict(text=f"A drum (I = **{I} kg·m²**) turning at **{n} rpm** is stopped by a constant brake torque in **{rev} revolutions**. Find the torque, in **N·m**.",
                answer=M, unit="N·m", hint="½Iω² = Mθ.", solution=f"½({I})({w:.3f})² = M({rev}×2π) → **{M:.2f} N·m**")


def gen_spinup(r):
    I = r.choice([200, 800, 1500]); M = r.choice([1000, 2000, 3000]); n = r.choice([60, 120, 180])
    t = I*n*2*np.pi/60/M
    return dict(text=f"A net torque of **{M} N·m** spins a shaft (I = **{I} kg·m²**) from rest to **{n} rpm**. How long does it take, in **s**?",
                answer=t, unit="s", hint="(ΣM)t = Iω.", solution=f"t = {I}×{n*2*np.pi/60:.4f}/{M} = **{t:.4f} s**")


def gen_clutch(r):
    I1 = r.choice([2, 4, 6]); I2 = r.choice([4, 8, 12, 18]); n = r.choice([1000, 1500, 3000])
    return dict(text=f"A flywheel (I = **{I1} kg·m²**) at **{n} rpm** is clutched to a drum (I = **{I2} kg·m²**) at rest. Find the common speed, in **rpm**.",
                answer=n*I1/(I1 + I2), unit="rpm", hint="I₁ω₁ = (I₁ + I₂)ω₂.", solution=f"n₂ = {n}×{I1}/{I1 + I2} = **{n*I1/(I1 + I2):.3f} rpm** (lost fraction {I2/(I1 + I2):.0%})")


def gen_slew(r):
    I = r.choice([1, 2, 5]); m = r.choice([10, 20, 40]); r1 = r.choice([25, 30, 40]); r2 = r.choice([5, 10, 15]); w1 = r.choice([0.1, 0.2, 0.3])
    w2 = (I*1e6 + m*1000*r1**2)*w1/(I*1e6 + m*1000*r2**2)
    return dict(text=f"A crane (I = **{I}×10⁶ kg·m²**) slews freely at **{w1} rad/s** with a **{m} t** load at **{r1} m**. The load is pulled in to **{r2} m**. Find the new ω, in **rad/s**.",
                answer=w2, unit="rad/s", hint="(I + mr₁²)ω₁ = (I + mr₂²)ω₂.", solution=f"ω₂ = **{w2:.4f} rad/s**")


def gen_kerb(r):
    rr = r.choice([0.3, 0.4, 0.5, 0.6]); h = r.choice([0.03, 0.05, 0.08, 0.1]); shape, c = r.choice([("solid cylinder", 0.5), ("thin pipe", 1.0)])
    k = ((rr - h) + c*rr)/((c + 1)*rr**2); v = np.sqrt(2*G*h/((c + 1)*rr**2))/k
    return dict(text=f"A **{shape}** (radius **{rr} m**) rolls into a **{h*1000:.0f} mm** kerb without rebound or slip. Find the smallest speed that lets it climb, in **m/s**.",
                answer=v, unit="m/s", hint="H about the corner: m v(r − h) + Ī v/r = I_P ω₂; then ½I_Pω₂² = mgh.", solution=f"ω₂ = {k:.4f} v₁; v_min = **{v:.4f} m/s**")


BANK = {"Rolling down a slope": gen_roll, "Hinged cover falling": gen_hinge, "Winch power": gen_power, "Brake torque": gen_brake,
        "Spin-up time": gen_spinup, "Clutch engagement": gen_clutch, "Slewing crane": gen_slew, "Kerb climbing": gen_kerb}
practice_page(BANK, "T10", quiz_n=6, quiz_minutes=10)
