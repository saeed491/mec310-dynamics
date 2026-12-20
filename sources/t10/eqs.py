import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json
EQ = {
    "T": r"T = \tfrac12 m\bar v^2 + \tfrac12\bar I\omega^2",
    "TO": r"T = \tfrac12 I_O\,\omega^2 \qquad(\text{fixed axis O, or rolling about C})",
    "Ucouple": r"U_{1\to2} = \int_{\theta_1}^{\theta_2} M\,d\theta = M\,(\theta_2 - \theta_1)\ \ (M\ \text{const})",
    "WE": r"T_1 + U_{1\to2} = T_2, \qquad T_1 + V_1 = T_2 + V_2",
    "P": r"P = \mathbf F\cdot\mathbf v + M\omega",
    "IMlin": r"m\bar{\mathbf v}_1 + \sum\int\mathbf F\,dt = m\bar{\mathbf v}_2",
    "IMang": r"\bar I\omega_1 + \sum\int M_G\,dt = \bar I\omega_2",
    "IMO": r"I_O\,\omega_1 + \sum\int M_O\,dt = I_O\,\omega_2",
    "consH": r"\sum\int M_O\,dt = 0 \;\Rightarrow\; (H_O)_1 = (H_O)_2",
    "ecc": r"(v_B' - v_A')_n = -e\,(v_B - v_A)_n \qquad(\text{points in contact})",
    # derivations
    "d1_1": r"T = \sum\tfrac12 m_i v_i^2, \qquad \mathbf v_i = \bar{\mathbf v} + \omega\,\mathbf k\times\mathbf r_i'",
    "d1_2": r"T = \tfrac12 m\bar v^2 + \bar{\mathbf v}\cdot\Big(\omega\,\mathbf k\times\sum m_i\mathbf r_i'\Big)",
    "d1_2b": r"\qquad + \tfrac12\Big(\sum m_i r_i'^2\Big)\omega^2",
    "d1_3": r"\sum m_i\mathbf r_i' = 0 \;\Rightarrow\; T = \tfrac12 m\bar v^2 + \tfrac12\bar I\omega^2",
    "d2_1": r"\bar v = \bar r\,\omega \;\Rightarrow\; T = \tfrac12(m\bar r^2 + \bar I)\,\omega^2",
    "d2_2": r"T = \tfrac12 I_O\,\omega^2",
    "d3_1": r"dU = F\,(r\,d\theta) = M\,d\theta",
    "d3_2": r"U_{1\to2} = \int_{\theta_1}^{\theta_2} M\,d\theta",
    "d4_1": r"\mathbf L = m\bar{\mathbf v}, \qquad H_G = \bar I\omega",
    "d4_2": r"H_O = \bar I\omega + \bar r\,(m\bar v) = (\bar I + m\bar r^2)\,\omega = I_O\,\omega",
    "d4_3": r"\sum M_O = \frac{dH_O}{dt} \;\Rightarrow\; I_O\omega_1 + \int_{t_1}^{t_2}\sum M_O\,dt = I_O\omega_2",
    "d5_1": r"H_P\ (\text{before}) = m v_1 (r - h) + \bar I\,\frac{v_1}{r}",
    "d5_2": r"H_P\ (\text{after}) = (\bar I + m r^2)\,\omega_2",
}
if __name__ == "__main__":
    to_json(EQ, "eqs.json")
