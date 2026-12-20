import numpy as np
def fourbar(AB, BC, CD, D, th_deg, w):
    """A at origin, crank AB at th, coupler BC, rocker CD to ground pivot D. Open configuration (C above AD).
    Returns B, C, w_BC, w_CD (relative-velocity solution) and the IC of BC."""
    th = np.radians(th_deg); A = np.zeros(2); D = np.asarray(D, float)
    B = AB*np.array([np.cos(th), np.sin(th)]); d = np.linalg.norm(D - B); a = (BC**2 - CD**2 + d**2)/(2*d); h = np.sqrt(BC**2 - a**2)
    P = B + a*(D - B)/d; n = np.array([-(D - B)[1], (D - B)[0]])/d; C = max([P + h*n, P - h*n], key=lambda c: c[1])
    k = lambda wv, r: wv*np.array([-r[1], r[0]])
    vB = k(w, B - A)
    # vC = vB + wBC k×(C−B) = wCD k×(C−D)  → 2 linear equations in wBC, wCD
    M_ = np.column_stack([k(1, C - B), -k(1, C - D)]); wBC, wCD = np.linalg.solve(M_, -vB)
    # IC of BC: intersection of line AB and line DC
    u1 = B - A; u2 = C - D; s = np.linalg.solve(np.column_stack([u1, -u2]), D - A); I = A + s[0]*u1
    return dict(B=B, C=C, vB=vB, vC=k(wCD, C - D), wBC=wBC, wCD=wCD, I=I, IB=np.linalg.norm(B - I), IC_=np.linalg.norm(C - I))
if __name__ == "__main__":
    for th in (90, 60):
        r = fourbar(0.1, 0.25, 0.2, (0.25, 0), th, 4.0)
        print(th, {k: np.round(v, 4) for k, v in r.items()}, "IC check w_BC:", round(np.linalg.norm(r['vB'])/r['IB'], 4))
