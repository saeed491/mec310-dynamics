import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json

EQ = {
    "dU": r"dU = \mathbf F\cdot d\mathbf r = F\cos\alpha\,ds",
    "U": r"U_{1\to 2} = \int_{s_1}^{s_2} F\cos\alpha\,ds\qquad(\text{constant force: } U_{1\to2} = F\cos\alpha\,\Delta s)",
    "Uw": r"U_{1\to2} = -W\,(y_2 - y_1) = -W\,\Delta y\qquad(y \text{ upwards})",
    "Us": r"U_{1\to2} = -\tfrac12 k\left(x_2^2 - x_1^2\right)\qquad(x = \text{deflection from the free length})",
    "Ug": r"U_{1\to2} = \frac{GMm}{r_2} - \frac{GMm}{r_1}",
    "T": r"T = \tfrac12 m v^2",
    "WE": r"T_1 + U_{1\to2} = T_2",
    "P": r"P = \frac{dU}{dt} = \mathbf F\cdot\mathbf v,\qquad \eta = \frac{\text{power output}}{\text{power input}}",
    "V": r"V_g = W y,\qquad V_g = -\frac{GMm}{r},\qquad V_e = \tfrac12 k x^2",
    "CE": r"T_1 + V_1 = T_2 + V_2",
    "CEnc": r"T_1 + V_1 + U_{1\to2}^{nc} = T_2 + V_2\qquad(U^{nc}: \text{friction, applied forces})",
    # ---- derivations (board layout) ----
    "d1_1": r"dU = \mathbf F\cdot d\mathbf r",
    "d1_2": r"\mathbf W = -W\,\mathbf j:\quad dU = -W\,dy",
    "d1_3": r"U_{1\to2} = -W(y_2 - y_1)",
    "d1_4": r"\mathbf F = -kx\,\mathbf i:\quad dU = -kx\,dx",
    "d1_5": r"U_{1\to2} = -\tfrac12 k\left(x_2^2 - x_1^2\right)",
    "d2_1": r"\sum F_t = m\frac{dv}{dt} = m\frac{dv}{ds}\frac{ds}{dt} = m v\frac{dv}{ds}",
    "d2_2": r"\sum F_t\,ds = m v\,dv",
    "d2_3": r"\int_{s_1}^{s_2}\sum F_t\,ds = \tfrac12 m v_2^2 - \tfrac12 m v_1^2",
    "d2_4": r"T_1 + U_{1\to2} = T_2",
    "d3_1": r"P = \frac{dU}{dt} = \frac{\mathbf F\cdot d\mathbf r}{dt}",
    "d3_2": r"P = \mathbf F\cdot\mathbf v",
    "d4_1": r"U_{1\to2} = V_1 - V_2\quad(\text{conservative forces})",
    "d4_2": r"T_1 + (V_1 - V_2) = T_2",
    "d4_3": r"T_1 + V_1 = T_2 + V_2",
    "d4_4": r"T_1 + V_1 + U^{nc}_{1\to2} = T_2 + V_2",
    # Example 1.1
    "e11a": r"U_W = mg\,(6\sin30^\circ) = 50(9.81)(3) = 1471.5\ \mathrm J,\qquad U_F = -\mu_k mg\cos30^\circ(6) = -509.7\ \mathrm J",
    "e11b": r"\tfrac12(50)(1)^2 + 1471.5 - 509.7 = \tfrac12(50)v_B^2 \;\Rightarrow\; v_B = 6.28\ \mathrm{m/s}",
    "e11c": r"\tfrac12(50)(6.283)^2 - 0.25(50)(9.81)\,d = 0 \;\Rightarrow\; d = \frac{v_B^2}{2\mu_k g} = 8.05\ \mathrm m",
    # Example 1.2
    "e12a": r"\tfrac12 m v_0^2 = \tfrac12 k x_{max}^2 \;\Rightarrow\; x_{max} = v_0\sqrt{m/k} = 1.5\sqrt{2000/50\,000} = 0.300\ \mathrm m",
    "e12b": r"F_{peak} = k x_{max} = 50\,000(0.300) = 15.0\ \mathrm{kN},\qquad a_{peak} = F/m = 7.50\ \mathrm{m/s^2}",
    "e12c": r"\tfrac12(2000)(1.5)^2 = \tfrac12(50\,000)x^2 + 500x \;\Rightarrow\; 25\,000x^2 + 500x - 2250 = 0 \;\Rightarrow\; x = 0.290\ \mathrm m",
    # Example 2.1
    "e21a": r"U_{1\to2} = m_Bg(2) - m_Ag\sin30^\circ(2) - \mu_k m_Ag\cos30^\circ(2) = 588.6 - 196.2 - 68.0 = 324.4\ \mathrm J",
    "e21b": r"0 + 324.4 = \tfrac12(m_A + m_B)v^2 = \tfrac12(50)v^2 \;\Rightarrow\; v = 3.60\ \mathrm{m/s}",
    # Example 3.1
    "e31a": r"P = Tv = mgv = 30\,000(9.81)(1.2) = 353\ \mathrm{kW};\qquad P_{in} = \frac{353}{0.85} = 415\ \mathrm{kW}",
    "e31b": r"\text{accelerating}: T = m(g + a) = 30\,000(10.11) = 303.3\ \mathrm{kN};\quad P = Tv = 182\ \mathrm{kW}\ (v = 0.6),\ 364\ \mathrm{kW}\ (v = 1.2)",
    # Example 4.1
    "e41a": r"A:\ T_A = 0,\ V_{g,A} = mg(0.3) = 5.886\ \mathrm J,\ V_{e,A} = 0\quad(\text{spring at its free length } 0.4\ \mathrm m)",
    "e41b": r"B:\ \text{spring length } \sqrt{0.4^2 + 0.3^2} = 0.5\ \mathrm m,\ x = 0.1\ \mathrm m,\ V_{e,B} = \tfrac12(300)(0.1)^2 = 1.50\ \mathrm J",
    "e41c": r"0 + 5.886 + 0 = \tfrac12(2)v_B^2 + 0 + 1.50 \;\Rightarrow\; v_B = 2.09\ \mathrm{m/s}",
    # Example 4.2
    "e42a": r"\tfrac12 mv_1^2 - mgL(1 - \cos20^\circ) = \tfrac12 mv_2^2 \;\Rightarrow\; v_2 = \sqrt{1.2^2 + 2(9.81)(12)(0.0603)} = 3.95\ \mathrm{m/s}",
    "e42b": r"v = 0 \text{ at } \theta_{max}:\ \cos\theta_{max} = 1 - \frac{v_2^2}{2gL} = 1 - \frac{15.64}{235.4} \;\Rightarrow\; \theta_{max} = 21.0^\circ",
    # Example 4.3
    "e43a": r"\tfrac12 mv_P^2 - \frac{GMm}{r_P} = \tfrac12 mv_A^2 - \frac{GMm}{r_A} \;\Rightarrow\; v_A = \sqrt{8.00^2 + 2(398\,600)\left(\frac{1}{8855} - \frac{1}{6970}\right)} = 6.30\ \mathrm{km/s}",
    "e43b": r"\text{escape } (v \to 0 \text{ as } r \to \infty):\ v_{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2gR} = \sqrt{2(9.81)(6.37\times10^6)} = 11.2\ \mathrm{km/s}",
}

if __name__ == "__main__":
    to_json(EQ, "eqs.json")
