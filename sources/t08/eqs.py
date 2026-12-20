import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json
EQ = {
    "trans": r"\mathbf v_B = \mathbf v_A, \qquad \mathbf a_B = \mathbf a_A",
    "rotv": r"\mathbf v = \omega\,\mathbf k\times\mathbf r, \qquad v = r\omega",
    "rota": r"\mathbf a = \alpha\,\mathbf k\times\mathbf r - \omega^2\mathbf r, \qquad a_t = r\alpha,\ \ a_n = r\omega^2",
    "wdef": r"\omega = \frac{d\theta}{dt}, \qquad \alpha = \frac{d\omega}{dt} = \omega\frac{d\omega}{d\theta}",
    "consta": r"\omega = \omega_0 + \alpha t, \quad \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2, \quad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0)",
    "relv": r"\mathbf v_B = \mathbf v_A + \omega\,\mathbf k\times\mathbf r_{B/A}",
    "ic": r"v_P = \omega\,r_{P/I}, \qquad \mathbf v_P \perp \mathbf r_{P/I}",
    "rela": r"\mathbf a_B = \mathbf a_A + \alpha\,\mathbf k\times\mathbf r_{B/A} - \omega^2\mathbf r_{B/A}",
    "roll": r"v_G = r\omega, \qquad a_G = r\alpha \qquad(\text{rolling, no slip})",
    "cor": r"\mathbf a_P = \mathbf a_{P'} + \mathbf a_{P/\mathcal F} + 2\,\boldsymbol\Omega\times\mathbf v_{P/\mathcal F}",
    # ---- derivations ----
    "d1_1": r"\mathbf r = r(\cos\theta\,\mathbf i + \sin\theta\,\mathbf j)",
    "d1_2": r"\mathbf v = r\dot\theta(-\sin\theta\,\mathbf i + \cos\theta\,\mathbf j) = \omega\,\mathbf k\times\mathbf r",
    "d1_3": r"\mathbf a = \dot\omega\,\mathbf k\times\mathbf r + \omega\,\mathbf k\times\dot{\mathbf r}",
    "d1_4": r"\mathbf k\times(\mathbf k\times\mathbf r) = -\mathbf r \;\Rightarrow\; \mathbf a = \alpha\,\mathbf k\times\mathbf r - \omega^2\mathbf r",
    "d2_1": r"d\omega = \alpha\,dt \;\Rightarrow\; \omega = \omega_0 + \alpha t",
    "d2_2": r"d\theta = \omega\,dt \;\Rightarrow\; \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2",
    "d2_3": r"\omega\,d\omega = \alpha\,d\theta \;\Rightarrow\; \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0)",
    "d3_1": r"\mathbf r_B = \mathbf r_A + \mathbf r_{B/A}",
    "d3_2": r"\mathbf v_B = \mathbf v_A + \frac{d}{dt}\mathbf r_{B/A}",
    "d3_3": r"|\mathbf r_{B/A}| = \text{const} \;\Rightarrow\; \frac{d}{dt}\mathbf r_{B/A} = \omega\,\mathbf k\times\mathbf r_{B/A}",
    "d3_4": r"\mathbf v_B = \mathbf v_A + \omega\,\mathbf k\times\mathbf r_{B/A}",
    "d4_1": r"\mathbf a_B = \mathbf a_A + \dot\omega\,\mathbf k\times\mathbf r_{B/A} + \omega\,\mathbf k\times\dot{\mathbf r}_{B/A}",
    "d4_2": r"\omega\,\mathbf k\times(\omega\,\mathbf k\times\mathbf r_{B/A}) = -\omega^2\mathbf r_{B/A}",
    "d4_3": r"\mathbf a_B = \mathbf a_A + \alpha\,\mathbf k\times\mathbf r_{B/A} - \omega^2\mathbf r_{B/A}",
    "d5_1": r"\mathbf v_C = 0 \;\Rightarrow\; \mathbf v_G = \omega\,\mathbf k\times\mathbf r_{G/C}",
    "d5_2": r"v_G = r\omega \;\Rightarrow\; a_G = r\alpha",
    "d5_3": r"\mathbf a_C = \mathbf a_G + \alpha\,\mathbf k\times\mathbf r_{C/G} - \omega^2\mathbf r_{C/G}",
    "d5_4": r"\mathbf a_C = r\omega^2\ \text{towards } G \quad(\text{not zero})",
}
if __name__ == "__main__":
    to_json(EQ, "eqs.json")
