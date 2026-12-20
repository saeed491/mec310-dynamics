import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
import numpy as np

setup()
st.title("T09 · Practice")
st.caption("Fresh numbers every time. Tolerance ±1%. g = 9.81 m/s².")
G = 9.81


def gen_rod_end(r):
    m = r.choice([50, 200, 1500, 4000]); L = r.choice([2, 4, 6, 12, 20])
    return dict(text=f"A uniform slender boom has mass **{m} kg** and length **{L} m**. Find its moment of inertia about one end, in **kg·m²**.",
                answer=m*L**2/3, unit="kg·m²", hint="Ī = mL²/12, then add m(L/2)².", solution=f"I = {m}×{L}²/12 + {m}×{L/2:g}² = **{m*L**2/3:.2f} kg·m²**")


def gen_composite(r):
    mr = r.choice([60, 120, 200]); md = r.choice([10, 20, 30]); R = r.choice([0.3, 0.4, 0.5])
    I = mr*R**2 + 2*0.5*md*R**2
    return dict(text=f"A drum is a thin cylindrical shell (**{mr} kg**, radius **{R} m**) with two solid end discs (each **{md} kg**, same radius). Find Ī, in **kg·m²**.",
                answer=I, unit="kg·m²", hint="Shell mr², each disc ½mr².", solution=f"Ī = {mr}×{R}² + 2×½×{md}×{R}² = **{I:.4f} kg·m²**")


def gen_tip(r):
    b = r.choice([0.6, 0.8, 1.0, 1.2]); h = r.choice([1.5, 2.0, 2.5]); mu = r.choice([0.3, 0.4, 0.5, 0.6, 0.7])
    a = min(mu*G, G*b/h)
    return dict(text=f"A crate **{b} m** long (in the direction of travel) and **{h} m** high stands on a truck bed with μ_s = **{mu}**. Find the largest acceleration before it slides or tips, in **m/s²**.",
                answer=a, unit="m/s²", hint="Slide at μ_s g; tip at g b/h. The smaller one wins.", solution=f"slide {mu*G:.3f}, tip {G*b/h:.3f} → **{a:.3f} m/s²** ({'slides' if mu*G < G*b/h else 'tips'})")


def gen_hoist(r):
    I = r.choice([10, 24, 40]); rr = r.choice([0.3, 0.4, 0.5]); m = r.choice([100, 200, 300]); M = round(m*G*rr*r.choice([1.2, 1.5, 2.0]), -1)
    a = rr*(M - m*G*rr)/(I + m*rr**2)
    return dict(text=f"A motor applies **{M:g} N·m** to a drum (Ī = **{I} kg·m²**, r = **{rr} m**) that lifts a **{m} kg** load on a cable. Find the load's acceleration, in **m/s²**.",
                answer=a, unit="m/s²", hint="M − Tr = Īα, T − mg = ma, a = rα.", solution=f"α = ({M:g} − {m*G*rr:.2f})/({I} + {m*rr**2:g}) = {a/rr:.4f}; a = **{a:.4f} m/s²**")


def gen_hatch(r):
    m = r.choice([300, 600, 900, 1200]); b = r.choice([1.5, 2.0, 3.0, 4.0])
    return dict(text=f"A uniform hatch cover (**{m} kg**, **{b} m** from hinge to edge) is released from the horizontal. Find the hinge reaction just after release, in **N**.",
                answer=m*G/4, unit="N", hint="α = 3g/(2b); R = m(g − (b/2)α).", solution=f"α = {3*G/(2*b):.4f} rad/s²; R = mg/4 = **{m*G/4:.2f} N**")


def gen_roll(r):
    th = r.choice([5, 10, 15, 20]); shape, c = r.choice([("solid cylinder", 0.5), ("thin pipe", 1.0), ("solid sphere", 0.4)])
    a = G*np.sin(np.radians(th))/(1 + c)
    return dict(text=f"A **{shape}** rolls without slipping from rest down a **{th}°** slope. Find the acceleration of its centre, in **m/s²**.",
                answer=a, unit="m/s²", hint="ā = g sin θ /(1 + Ī/mr²).", solution=f"Ī/mr² = {c}; ā = **{a:.4f} m/s²**")


def gen_mu(r):
    th = r.choice([10, 20, 25, 30, 35]); shape, c = r.choice([("solid cylinder", 0.5), ("thin pipe", 1.0), ("solid sphere", 0.4)])
    mu = np.tan(np.radians(th))*c/(1 + c)
    return dict(text=f"What is the smallest μ_s that lets a **{shape}** roll without slipping down a **{th}°** slope?",
                answer=mu, unit="—", hint="μ ≥ tan θ /(1 + mr²/Ī).", solution=f"μ = tan {th}° × {c}/{1 + c} = **{mu:.4f}**")


def gen_reel(r):
    M = r.choice([100, 200, 300]); kk = r.choice([0.3, 0.4, 0.45]); ro = r.choice([0.6, 0.8]); ri = r.choice([0.2, 0.3]); P = r.choice([200, 400, 600])
    IC = M*kk**2 + M*ro**2; a = ro*P*(ro - ri)/IC
    return dict(text=f"A reel (**{M} kg**, k = **{kk} m**) rolls on flanges of radius **{ro} m**. A cable from the bottom of its **{ri} m** hub is pulled horizontally with **{P} N**. Find ā, in **m/s²**.",
                answer=a, unit="m/s²", hint="Moments about C: P(r_o − r_i) = I_C α, I_C = m(k² + r_o²); ā = r_o α.", solution=f"I_C = {IC:.3f}; α = {P*(ro - ri)/IC:.4f}; ā = **{a:.4f} m/s²** (towards the pull)")


BANK = {"Rod about its end": gen_rod_end, "Composite drum": gen_composite, "Slide or tip": gen_tip, "Hoist drum": gen_hoist,
        "Hatch hinge reaction": gen_hatch, "Rolling down a slope": gen_roll, "Friction needed to roll": gen_mu, "Pulling a reel": gen_reel}
practice_page(BANK, "T09", quiz_n=6, quiz_minutes=10)
