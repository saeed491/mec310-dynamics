import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np
from mec310dyn import spring_stop

setup()
st.title("T05 · Practice")
st.caption("Fresh numbers every time. Sketch positions 1 and 2 first. Tolerance ±1%.")
G = 9.81


def gen_lift_work(r):
    m = r.choice([500, 1000, 2000, 5000]); h = r.choice([5, 10, 20, 25])
    return dict(text=f"A crane lifts a **{m} kg** load **{h} m** at constant speed. Find the work done by the crane, in **kJ**.",
                answer=m*G*h/1000, unit="kJ", hint="At constant speed the tension equals the weight; U = mgh.", solution=f"U = {m}×9.81×{h} = **{m*G*h/1000:.3f} kJ**")


def gen_spring_work(r):
    k = r.choice([200, 500, 800, 1500]); x1 = r.choice([0.0, 0.05, 0.1]); x2 = x1 + r.choice([0.05, 0.1, 0.15])
    U = 0.5*k*(x2**2 - x1**2)
    return dict(text=f"Find the work needed to stretch a spring (k = **{k} N/m**) from a deflection of **{x1:g} m** to **{x2:g} m**, in **J**.",
                answer=U, unit="J", hint="½k(x₂² − x₁²), not ½k(x₂ − x₁)².", solution=f"U = ½×{k}×({x2:g}² − {x1:g}²) = **{U:.4f} J**")


def gen_drop(r):
    v0 = r.choice([0, 3, 5, 8]); h = r.choice([5, 10, 15, 20])
    return dict(text=f"A stone is thrown at **{v0} m/s** (any direction) from a quay **{h} m** above the water. Find its speed at the water, in **m/s**.",
                answer=np.sqrt(v0**2 + 2*G*h), unit="m/s", hint="Only gravity does work: ½mv² = ½mv₀² + mgh. The direction does not matter.",
                solution=f"v = √({v0}² + 2×9.81×{h}) = **{np.sqrt(v0**2 + 2*G*h):.4f} m/s**")


def gen_slide_floor(r):
    v = r.choice([3, 5, 8, 10]); mu = r.choice([0.2, 0.3, 0.4, 0.5]); d = v**2/(2*mu*G)
    return dict(text=f"A crate slides on a level floor at **{v} m/s** (μk = **{mu}**). How far does it slide before stopping, in **m**?",
                answer=d, unit="m", hint="½mv² = μk mg d; the mass cancels.", solution=f"d = v²/(2μk g) = **{d:.4f} m**")


def gen_chute(r):
    L = r.choice([4, 6, 8, 10]); th = r.choice([25, 30, 35]); mu = r.choice([0.1, 0.15, 0.2]); vA = r.choice([0, 1, 2])
    v = np.sqrt(vA**2 + 2*G*L*(np.sin(np.radians(th)) - mu*np.cos(np.radians(th))))
    return dict(text=f"A parcel enters a **{L} m** chute inclined at **{th}°** at **{vA} m/s** (μk = **{mu}**). Find its speed at the bottom, in **m/s**.",
                answer=v, unit="m/s", hint="T₁ + mgL sin θ − μk mg cos θ L = T₂; the mass cancels.",
                solution=f"v² = {vA}² + 2×9.81×{L}(sin {th}° − {mu} cos {th}°) → **v = {v:.4f} m/s**")


def gen_buffer(r):
    m = r.choice([1000, 2000, 5000]); v = r.choice([0.8, 1.0, 1.5, 2.0]); k = r.choice([20000, 50000, 100000]); x = spring_stop(m, v, k)["x_max"]
    return dict(text=f"A **{m} kg** trolley hits a buffer (k = **{k/1000:g} kN/m**) at **{v} m/s**. Neglecting friction, find the maximum compression, in **m**.",
                answer=x, unit="m", hint="½mv² = ½kx².", solution=f"x = v√(m/k) = **{x:.5f} m**")


def gen_k_design(r):
    m = r.choice([2000, 5000, 8000]); v = r.choice([1.0, 1.2, 1.5]); x = r.choice([0.2, 0.25, 0.3]); k = m*v**2/x**2
    return dict(text=f"A **{m} kg** trolley may hit a buffer at **{v} m/s**. Find the spring stiffness that limits the compression to **{x} m** (no friction), in **kN/m**.",
                answer=k/1000, unit="kN/m", hint="k = mv²/x².", solution=f"k = {m}×{v}²/{x}² = **{k/1000:.3f} kN/m**")


def gen_power_hoist(r):
    m = r.choice([10, 20, 30, 40]); v = r.choice([0.5, 1.0, 1.5]); eta = r.choice([0.8, 0.85, 0.9]); P = m*1000*G*v/eta/1000
    return dict(text=f"A hoist lifts a **{m} t** load at a steady **{v} m/s**. The drive is **{int(eta*100)}%** efficient. Find the input power, in **kW**.",
                answer=P, unit="kW", hint="P_out = mgv; P_in = P_out/η.", solution=f"P_in = {m*1000}×9.81×{v}/{eta} = **{P:.3f} kW**")


def gen_power_hill(r):
    m = r.choice([1200, 1500, 1800]); grade = r.choice([0.04, 0.06, 0.08]); vk = r.choice([60, 72, 90]); R = r.choice([400, 500, 600])
    s = grade/np.sqrt(1 + grade**2); P = (m*G*s + R)*vk/3.6/1000
    return dict(text=f"A **{m} kg** car climbs a **{grade*100:g}%** grade at a steady **{vk} km/h** against **{R} N** of resistance. Find the power at the wheels, in **kW**.",
                answer=P, unit="kW", hint="Driving force = mg sin θ + R (sin θ ≈ grade); P = Fv with v in m/s.",
                solution=f"F = {m}×9.81×{s:.5f} + {R} = {m*G*s + R:.1f} N; P = F×{vk/3.6:.3f} = **{P:.3f} kW**")


def gen_pendulum(r):
    L = r.choice([0.8, 1.0, 1.5, 2.0]); th = r.choice([30, 45, 60, 90]); v = np.sqrt(2*G*L*(1 - np.cos(np.radians(th))))
    return dict(text=f"A pendulum of length **{L} m** is released from rest at **{th}°** to the vertical. Find its speed at the bottom, in **m/s**.",
                answer=v, unit="m/s", hint="It drops L(1 − cos θ): v = √(2gL(1 − cos θ)).", solution=f"v = √(2×9.81×{L}(1 − cos {th}°)) = **{v:.4f} m/s**")


def gen_loop(r):
    R = r.choice([0.3, 0.4, 0.5, 1.0, 5.0])
    return dict(text=f"A cart is released from rest on a smooth track that leads into a vertical loop of radius **{R} m**. Find the smallest release height above the bottom of the loop, in **m**.",
                answer=2.5*R, unit="m", hint="At the top, N = 0 gives v² = gR; then mgh = mg(2R) + ½m(gR).", solution=f"h = 2.5R = **{2.5*R:g} m**")


def gen_spring_launch(r):
    k = r.choice([400, 800, 1200]); x = r.choice([0.05, 0.1, 0.15]); m = r.choice([0.1, 0.2, 0.5]); h = r.choice([0.0, 0.3, 0.5])
    v2 = k*x**2/m - 2*G*h
    if v2 <= 0:
        return gen_spring_launch(r)
    return dict(text=f"A spring (k = **{k} N/m**) compressed **{x} m** launches a **{m} kg** ball up a smooth track. Find its speed after it has risen **{h} m**, in **m/s**.",
                answer=np.sqrt(v2), unit="m/s", hint="½kx² = ½mv² + mgh.", solution=f"v = √(kx²/m − 2gh) = **{np.sqrt(v2):.4f} m/s**")


def gen_escape(r):
    h = r.choice([0, 200, 500, 1000, 2000]); Rr = 6.37e6; v = np.sqrt(2*G*Rr**2/(Rr + h*1e3))/1000
    return dict(text=f"Find the escape velocity at an altitude of **{h} km** (R = 6370 km, GM = gR²), in **km/s**.",
                answer=v, unit="km/s", hint="½v² − GM/r = 0 → v = √(2GM/r).", solution=f"v = √(2gR²/(R + h)) = **{v:.4f} km/s**")


BANK = {"Work of a crane": gen_lift_work, "Work on a spring": gen_spring_work, "Speed after a drop": gen_drop, "Sliding to rest": gen_slide_floor,
        "Parcel down a chute": gen_chute, "Buffer compression": gen_buffer, "Buffer stiffness design": gen_k_design, "Hoist input power": gen_power_hoist,
        "Car on a hill: power": gen_power_hill, "Pendulum speed": gen_pendulum, "Loop: release height": gen_loop, "Spring launcher": gen_spring_launch, "Escape velocity": gen_escape}
practice_page(BANK, "T05", quiz_n=6, quiz_minutes=10)
