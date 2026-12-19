import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json
EQ = {
    "sysF": r"\sum\mathbf F_{ext} = \sum_i m_i\mathbf a_i",
    "sysM": r"\sum\mathbf M_O = \sum_i \mathbf r_i\times m_i\mathbf a_i",
    "rbar": r"m\,\bar{\mathbf r} = \sum_i m_i\mathbf r_i, \qquad m = \sum_i m_i",
    "Lsys": r"\mathbf L = \sum_i m_i\mathbf v_i = m\,\bar{\mathbf v}",
    "Gmot": r"\sum\mathbf F_{ext} = \dot{\mathbf L} = m\,\bar{\mathbf a}",
    "HO":   r"\mathbf H_O = \sum_i \mathbf r_i\times m_i\mathbf v_i, \qquad \sum\mathbf M_O = \dot{\mathbf H}_O",
    "cons": r"\sum\mathbf F_{ext} = 0 \;\Rightarrow\; \mathbf L = \text{const},\ \bar{\mathbf v} = \text{const}",
    "Tsys": r"T = \tfrac12 m\bar v^2 + \sum_i \tfrac12 m_i v_i'^2",
    "WEsys": r"T_1 + U_{1\to2} = T_2 \quad(\text{work of internal and external forces})",
    "IMsys": r"\sum m_i\mathbf v_{i1} + \sum\mathbf{Imp}_{ext} = \sum m_i\mathbf v_{i2}",
    "stream": r"\sum\mathbf F = \dot m\,(\mathbf v_B - \mathbf v_A)",
    "thrust": r"m\frac{dv}{dt} = \dot m\,u - mg",
    "rocket": r"v = u\ln\frac{m_0}{m_0 - \dot m t} - g t",
    # ---- derivations (board layout) ----
    "d1_1": r"\mathbf F_i + \sum_{j} \mathbf f_{ij} = m_i\mathbf a_i",
    "d1_2": r"\sum_i\mathbf F_i + \sum_i\sum_j\mathbf f_{ij} = \sum_i m_i\mathbf a_i",
    "d1_3": r"\mathbf f_{ij} = -\mathbf f_{ji} \;\Rightarrow\; \sum_i\sum_j\mathbf f_{ij} = 0",
    "d1_4": r"\sum\mathbf F_{ext} = \sum_i m_i\mathbf a_i",
    "d2_1": r"m\,\bar{\mathbf r} = \sum_i m_i\mathbf r_i",
    "d2_2": r"m\,\bar{\mathbf v} = \sum_i m_i\mathbf v_i = \mathbf L",
    "d2_3": r"m\,\bar{\mathbf a} = \sum_i m_i\mathbf a_i = \sum\mathbf F_{ext}",
    "d3_1": r"\mathbf v_i = \bar{\mathbf v} + \mathbf v_i'",
    "d3_2": r"T = \sum\tfrac12 m_i(\bar{\mathbf v} + \mathbf v_i')\cdot(\bar{\mathbf v} + \mathbf v_i')",
    "d3_3": r"T = \tfrac12 m\bar v^2 + \bar{\mathbf v}\cdot\sum m_i\mathbf v_i' + \sum\tfrac12 m_i v_i'^2",
    "d3_4": r"\sum m_i\mathbf v_i' = 0 \;\Rightarrow\; T = \tfrac12 m\bar v^2 + \sum\tfrac12 m_i v_i'^2",
    "d4_1": r"\Delta m\,\mathbf v_A + \sum\mathbf F\,\Delta t = \Delta m\,\mathbf v_B",
    "d4_2": r"\sum\mathbf F = \frac{\Delta m}{\Delta t}(\mathbf v_B - \mathbf v_A)",
    "d4_3": r"\sum\mathbf F = \dot m\,(\mathbf v_B - \mathbf v_A)",
    "d5_1": r"mv - W\Delta t = (m - \Delta m)(v + \Delta v) + \Delta m(v - u)",
    "d5_2": r"-W\,\Delta t = m\,\Delta v - \Delta m\,u",
    "d5_3": r"m\frac{dv}{dt} = \dot m\,u - mg",
    "d5_4": r"dv = \frac{\dot m u}{m_0 - \dot m t}\,dt - g\,dt",
    "d5_5": r"v = u\ln\frac{m_0}{m_0 - \dot m t} - g t",
}
if __name__ == "__main__":
    to_json(EQ, "eqs.json")
