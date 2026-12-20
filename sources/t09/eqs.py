import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json
EQ = {
    "Idef": r"\bar I = \int r^2\,dm = m k^2",
    "Ishapes": r"\text{rod } \tfrac{1}{12}mL^2,\ \ \text{disk } \tfrac12 mr^2,\ \ \text{ring } mr^2,\ \ \text{plate } \tfrac{1}{12}m(a^2 + b^2)",
    "pax": r"I = \bar I + m d^2",
    "Fma": r"\sum\mathbf F = m\bar{\mathbf a} \qquad (\sum F_x = m\bar a_x,\ \sum F_y = m\bar a_y)",
    "MG": r"\sum M_G = \bar I\alpha",
    "HG": r"H_G = \bar I\omega",
    "MP": r"\sum M_P = \bar I\alpha + (\bar{\mathbf r}_{G/P}\times m\bar{\mathbf a})\cdot\mathbf k",
    "MO": r"\sum M_O = I_O\,\alpha, \qquad \bar a_t = \bar r\alpha,\ \ \bar a_n = \bar r\omega^2",
    "roll": r"\bar a = r\alpha, \qquad F \le \mu_s N \qquad(\text{rolling, no slip})",
    "slip": r"F = \mu_k N, \qquad \bar a \ne r\alpha \qquad(\text{rolling and slipping})",
    # derivations
    "d1_1": r"\mathbf H_G = \sum_i \mathbf r_i'\times m_i\mathbf v_i'",
    "d1_2": r"\mathbf v_i' = \omega\,\mathbf k\times\mathbf r_i' \;\Rightarrow\; \mathbf r_i'\times(\omega\,\mathbf k\times\mathbf r_i') = \omega\,r_i'^2\,\mathbf k",
    "d1_3": r"\mathbf H_G = \Big(\sum m_i r_i'^2\Big)\omega\,\mathbf k = \bar I\omega\,\mathbf k",
    "d1_4": r"\sum\mathbf M_G = \dot{\mathbf H}_G \;\Rightarrow\; \sum M_G = \bar I\alpha",
    "d2_1": r"I_O = \sum m_i\,|\bar{\mathbf r} + \mathbf r_i'|^2",
    "d2_2": r"I_O = \sum m_i\bar r^2 + 2\bar{\mathbf r}\cdot\sum m_i\mathbf r_i' + \sum m_i r_i'^2",
    "d2_3": r"\sum m_i\mathbf r_i' = 0 \;\Rightarrow\; I_O = \bar I + m\bar r^2",
    "d3_1": r"\sum M_O = \bar I\alpha + \bar r\,(m\bar a_t)",
    "d3_2": r"\bar a_t = \bar r\alpha \;\Rightarrow\; \sum M_O = (\bar I + m\bar r^2)\alpha",
    "d3_3": r"\sum M_O = I_O\,\alpha",
    "d4_1": r"\sum M_C = \bar I\alpha + r\,(m\bar a)",
    "d4_2": r"\bar a = r\alpha \;\Rightarrow\; \sum M_C = (\bar I + m r^2)\alpha = I_C\,\alpha",
    "d5_1": r"mg\sin\theta - F = m\bar a, \qquad F r = \bar I\alpha = \bar I\frac{\bar a}{r}",
    "d5_2": r"\bar a = \frac{g\sin\theta}{1 + \bar I/(mr^2)}, \qquad F = \frac{\bar I}{r^2}\,\bar a",
    "d5_3": r"\mu_s \ge \frac{F}{N} = \frac{\tan\theta}{1 + mr^2/\bar I}",
}
if __name__ == "__main__":
    to_json(EQ, "eqs.json")
