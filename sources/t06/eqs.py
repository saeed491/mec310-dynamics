import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json

EQ = {
    "imp": r"\mathbf{Imp}_{1\to2} = \int_{t_1}^{t_2}\mathbf F\,dt\qquad(\text{N·s; area under } F\text{–}t)",
    "IM": r"m\mathbf v_1 + \sum\mathbf{Imp}_{1\to2} = m\mathbf v_2",
    "IMc": r"m v_{x1} + \sum\int F_x\,dt = m v_{x2},\qquad m v_{y1} + \sum\int F_y\,dt = m v_{y2}",
    "cons": r"\sum m\mathbf v_1 = \sum m\mathbf v_2\qquad(\text{no external impulse})",
    "dmom": r"m_A v_A + m_B v_B = m_A v_A' + m_B v_B'",
    "e": r"e = \frac{v_B' - v_A'}{v_A - v_B}\qquad(0 \le e \le 1;\ e = 0 \text{ plastic},\ e = 1 \text{ perfectly elastic})",
    "obl": r"(v_A')_t = (v_A)_t,\quad (v_B')_t = (v_B)_t;\qquad n\text{: Eqs. (6–5) and (6–6) with the } n\text{-components}",
    "drop": r"e = \frac{v'}{v} = \sqrt{\frac{h_2}{h_1}}\qquad(\text{ball dropped on a fixed surface})",
    # ---- derivations (board layout) ----
    "d1_1": r"\sum\mathbf F = m\frac{d\mathbf v}{dt}",
    "d1_2": r"\sum\mathbf F\,dt = m\,d\mathbf v",
    "d1_3": r"\int_{t_1}^{t_2}\sum\mathbf F\,dt = m\mathbf v_2 - m\mathbf v_1",
    "d1_4": r"m\mathbf v_1 + \sum\mathbf{Imp}_{1\to2} = m\mathbf v_2",
    "d2_1": r"A:\ m_A\mathbf v_{A1} + \int\mathbf F\,dt = m_A\mathbf v_{A2}",
    "d2_2": r"B:\ m_B\mathbf v_{B1} - \int\mathbf F\,dt = m_B\mathbf v_{B2}",
    "d2_3": r"m_A\mathbf v_{A1} + m_B\mathbf v_{B1} = m_A\mathbf v_{A2} + m_B\mathbf v_{B2}",
    "d3_1": r"m_A v_A - \int P\,dt = m_A u",
    "d3_2": r"m_A u - \int R\,dt = m_A v_A'",
    "d3_3": r"e = \frac{\int R\,dt}{\int P\,dt} = \frac{u - v_A'}{v_A - u}",
    "d3_4": r"e = \frac{v_B' - u}{u - v_B}",
    "d3_5": r"e = \frac{v_B' - v_A'}{v_A - v_B}",
    "d4_1": r"v = \sqrt{2gh_1}, \qquad v' = \sqrt{2gh_2}",
    "d4_2": r"e = \frac{v'}{v} = \sqrt{\frac{h_2}{h_1}}",
    "d5_1": r"(v_A')_t = (v_A)_t, \qquad (v_B')_t = (v_B)_t",
    "d5_2": r"m_A(v_A)_n + m_B(v_B)_n = m_A(v_A')_n + m_B(v_B')_n",
    "d5_3": r"(v_B')_n - (v_A')_n = e\left[(v_A)_n - (v_B)_n\right]",
    # Ex 1.1
    "e11a": r"m v_1 - F t = m v_2:\quad 4\times10^7(2) - 4\times10^5\,t = 0 \;\Rightarrow\; t = 200\ \mathrm s",
    "e11b": r"\text{distance} = \tfrac12(2 + 0)(200) = 200\ \mathrm m;\qquad \text{check: } F d = 8.0\times10^7\ \mathrm J = \tfrac12 m v_1^2\ \checkmark",
    # Ex 1.2
    "e12a": r"\text{starts when } 25t = \mu_s mg = 0.4(20)(9.81) = 78.48\ \mathrm N \;\Rightarrow\; t_1 = 3.14\ \mathrm s",
    "e12b": r"0 + \int_{3.14}^{6}\left(25t - 0.3(20)(9.81)\right)dt = 20\,v_2 \;\Rightarrow\; 326.8 - 168.4 = 20v_2 \;\Rightarrow\; v_2 = 7.92\ \mathrm{m/s}",
    # Ex 1.3
    "e13a": r"m v_1 - F_{avg}\,\Delta t = m v_2:\quad 1500(13.89) - F_{avg}(0.12) = 1500(-1.389)",
    "e13b": r"F_{avg} = \frac{1500(13.89 + 1.389)}{0.12} = 191\ \mathrm{kN} \approx 13\,W",
    # Ex 2.1, 2.2
    "e21": r"0 = 60(3.0) + 200\,v_B \;\Rightarrow\; v_B = -0.90\ \mathrm{m/s}",
    "e22a": r"x:\ 6000(1.5) + 2000(0) = 8000\,v \;\Rightarrow\; v = 1.125\ \mathrm{m/s}",
    "e22b": r"\Delta T = \tfrac12(6000)(1.5)^2 - \tfrac12(8000)(1.125)^2 = 6750 - 5063 = 1688\ \mathrm J\ \text{lost}",
    # Ex 3.1
    "e31a": r"2(6) + 3(-2) = 2v_A' + 3v_B' \;\Rightarrow\; 2v_A' + 3v_B' = 6",
    "e31b": r"v_B' - v_A' = 0.6\,[6 - (-2)] = 4.8",
    "e31c": r"v_A' = -1.68\ \mathrm{m/s},\quad v_B' = +3.12\ \mathrm{m/s};\qquad T_1 = 42.0\ \mathrm J,\ T_2 = 17.4\ \mathrm J,\ \text{loss} = 24.6\ \mathrm J",
    "e31d": r"e = \sqrt{1.2/2.0} = 0.775",
    # Ex 4.1
    "e41a": r"(v_A)_n = 4\cos30^\circ = 3.464,\quad (v_A)_t = 4\sin30^\circ = 2.000;\quad (v_B)_n = (v_B)_t = 0",
    "e41b": r"n:\ 0.2(3.464) = 0.2(v_A')_n + 0.2(v_B')_n;\qquad (v_B')_n - (v_A')_n = 0.8(3.464)",
    "e41c": r"(v_A')_n = 0.346,\ (v_B')_n = 3.118 \;\Rightarrow\; v_A' = \sqrt{0.346^2 + 2.000^2} = 2.03\ \mathrm{m/s}\ \text{at } 80.2^\circ \text{ to } n;\quad v_B' = 3.12\ \mathrm{m/s} \text{ along } n",
    # Ex 4.2
    "e42": r"v_t' = 10\cos40^\circ = 7.660,\quad v_n' = 0.6(10\sin40^\circ) = 3.857 \;\Rightarrow\; v' = 8.58\ \mathrm{m/s}\ \text{at } 26.7^\circ \text{ to the floor}",
    # Ex 5.1
    "e51a": r"\text{fall (energy)}:\ v_H = \sqrt{2g(2)} = 6.26\ \mathrm{m/s}",
    "e51b": r"\text{impact (momentum, } e = 0):\ 500(6.264) = 600\,v \;\Rightarrow\; v = 5.22\ \mathrm{m/s};\quad \text{lost: } 1.64\ \mathrm{kJ}",
    "e51c": r"\text{penetration (work–energy)}:\ \tfrac12(600)(5.220)^2 + 600(9.81)d - 150\,000\,d = 0 \;\Rightarrow\; d = 0.0567\ \mathrm m",
}

if __name__ == "__main__":
    to_json(EQ, "eqs.json")
