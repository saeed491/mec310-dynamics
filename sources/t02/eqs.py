import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json

EQ = {
    # theory
    "c_t1": r"\frac{dv}{dt} = f(t) \;\Rightarrow\; \int_{v_0}^{v} dv = \int_0^t f(t)\,dt",
    "c_t2": r"\frac{dx}{dt} = v(t) \;\Rightarrow\; \int_{x_0}^{x} dx = \int_0^t v(t)\,dt",
    "c_x": r"v\,\frac{dv}{dx} = f(x) \;\Rightarrow\; \int_{v_0}^{v} v\,dv = \int_{x_0}^{x} f(x)\,dx \;\Rightarrow\; \tfrac12 v^2 - \tfrac12 v_0^2 = \int_{x_0}^{x} f(x)\,dx",
    "c_v": r"dt = \frac{dv}{f(v)} \;\Rightarrow\; t = \int_{v_0}^{v} \frac{dv}{f(v)}, \qquad dx = \frac{v\,dv}{f(v)} \;\Rightarrow\; x - x_0 = \int_{v_0}^{v} \frac{v\,dv}{f(v)}",
    "unif": r"x = x_0 + v\,t",
    "ua_v": r"v = v_0 + a\,t",
    "ua_x": r"x = x_0 + v_0\,t + \tfrac12 a\,t^2",
    "ua_vx": r"v^2 = v_0^2 + 2a\,(x - x_0)",
    "rel_x": r"x_{B/A} = x_B - x_A",
    "rel_v": r"v_{B/A} = v_B - v_A",
    "rel_a": r"a_{B/A} = a_B - a_A",
    "dep": r"\sum_i c_i\,x_i = \text{const} \;\Rightarrow\; \sum_i c_i\,v_i = 0, \qquad \sum_i c_i\,a_i = 0",
    "dep_ex": r"2y_A + 2y_B + y_C = \text{const} \;\Rightarrow\; 2v_A + 2v_B + v_C = 0",
    "graph": r"v_2 - v_1 = \int_{t_1}^{t_2} a\,dt = \text{area under } a\text{–}t, \qquad x_2 - x_1 = \int_{t_1}^{t_2} v\,dt = \text{area under } v\text{–}t",
    # ---- derivations (board layout) ----
    "d1_1": r"a = \frac{dv}{dt} = f(t) \;\Rightarrow\; dv = f(t)\,dt",
    "d1_2": r"\int_{v_0}^{v} dv = \int_0^t f(t)\,dt",
    "d1_3": r"v = v_0 + \int_0^t f(t)\,dt",
    "d1_4": r"v = \frac{dx}{dt} \;\Rightarrow\; dx = v(t)\,dt",
    "d1_5": r"x = x_0 + \int_0^t v(t)\,dt",
    "d2_1": r"a = \frac{dv}{dt} = \frac{dv}{dx}\,\frac{dx}{dt} = v\,\frac{dv}{dx}",
    "d2_2": r"v\,dv = f(x)\,dx",
    "d2_3": r"\int_{v_0}^{v} v\,dv = \int_{x_0}^{x} f(x)\,dx",
    "d2_4": r"\tfrac12 v^2 - \tfrac12 v_0^2 = \int_{x_0}^{x} f(x)\,dx",
    "d3_1": r"\frac{dv}{dt} = f(v) \;\Rightarrow\; dt = \frac{dv}{f(v)}",
    "d3_2": r"t = \int_{v_0}^{v} \frac{dv}{f(v)}",
    "d3_3": r"v\,\frac{dv}{dx} = f(v) \;\Rightarrow\; dx = \frac{v\,dv}{f(v)}",
    "d3_4": r"x - x_0 = \int_{v_0}^{v} \frac{v\,dv}{f(v)}",
    "d4_1": r"\int_{v_0}^{v} dv = a\int_0^t dt",
    "d4_2": r"v = v_0 + a\,t",
    "d4_3": r"\int_{x_0}^{x} dx = \int_0^t (v_0 + a\,t)\,dt",
    "d4_4": r"x = x_0 + v_0\,t + \tfrac12 a\,t^2",
    "d4_5": r"\int_{v_0}^{v} v\,dv = a\int_{x_0}^{x} dx",
    "d4_6": r"v^2 = v_0^2 + 2a\,(x - x_0)",
    "d5_1": r"x_B = x_A + x_{B/A}",
    "d5_2": r"x_{B/A} = x_B - x_A",
    "d5_3": r"v_{B/A} = v_B - v_A",
    "d5_4": r"a_{B/A} = a_B - a_A",
    "d6_1": r"L = 2y_A + 2y_B + y_C + \text{(constant lengths)}",
    "d6_2": r"0 = 2v_A + 2v_B + v_C",
    "d6_3": r"0 = 2a_A + 2a_B + a_C",
    "d6_4": r"\sum_i c_i\,x_i = \text{const} \Rightarrow \sum_i c_i\,v_i = 0,\ \sum_i c_i\,a_i = 0",
    "d7_1": r"dv = a\,dt \;\Rightarrow\; v_2 - v_1 = \int_{t_1}^{t_2} a\,dt",
    "d7_2": r"v_2 - v_1 = \text{area under the } a\text{–}t \text{ curve}",
    "d7_3": r"dx = v\,dt \;\Rightarrow\; x_2 - x_1 = \int_{t_1}^{t_2} v\,dt",
    "d7_4": r"x_2 - x_1 = \text{area under the } v\text{–}t \text{ curve}",
    # Example 1.1
    "e11a": r"\frac{dv}{dt} = -0.5\,v \;\Rightarrow\; \int_{10}^{v} \frac{dv}{v} = -0.5\int_0^t dt \;\Rightarrow\; \ln\frac{v}{10} = -0.5\,t \;\Rightarrow\; v = 10\,e^{-0.5t}",
    "e11b": r"\int_0^x dx = \int_0^t 10\,e^{-0.5t}\,dt \;\Rightarrow\; x = 20\left(1 - e^{-0.5t}\right)",
    "e11c": r"v\,\frac{dv}{dx} = -0.5\,v \;\Rightarrow\; dv = -0.5\,dx \;\Rightarrow\; v = 10 - 0.5\,x",
    "e11d": r"v = 1:\quad t = 2\ln 10 = 4.61\ \mathrm{s}, \qquad x = 2(10 - 1) = 18.0\ \mathrm{m}",
    # Example 1.2
    "e12a": r"a = -\frac{g R^2}{r^2} \quad\Rightarrow\quad v\,\frac{dv}{dr} = -\frac{g R^2}{r^2}",
    "e12b": r"\int_{v_0}^{v} v\,dv = -gR^2 \int_R^r \frac{dr}{r^2} \;\Rightarrow\; v^2 = v_0^2 - 2gR + \frac{2gR^2}{r}",
    "e12c": r"v = 0:\quad r_{max} = \frac{2gR^2}{2gR - v_0^2} = \frac{2(9.81)(6.37\times10^6)^2}{2(9.81)(6.37\times10^6) - (8000)^2} = 13.06\times10^6\ \mathrm{m}",
    "e12d": r"r \to \infty,\ v \to 0:\quad v_{esc} = \sqrt{2gR} = \sqrt{2(9.81)(6.37\times10^6)} = 11.18\ \mathrm{km/s}",
    # Example 2.1
    "e21a": r"y = 10 + 15t - 4.905t^2, \qquad v = 15 - 9.81t",
    "e21b": r"v = 0:\ t = 1.529\ \mathrm{s}, \qquad y_{max} = 10 + \frac{15^2}{2(9.81)} = 21.5\ \mathrm{m}",
    "e21c": r"y = 0:\ 4.905t^2 - 15t - 10 = 0 \;\Rightarrow\; t = 3.62\ \mathrm{s}\quad(\text{reject } t = -0.563\ \mathrm{s})",
    "e21d": r"v = 15 - 9.81(3.621) = -20.5\ \mathrm{m/s}; \qquad \text{check: } v^2 = 15^2 + 2(9.81)(10) = 421.2 \Rightarrow |v| = 20.5\ \mathrm{m/s}",
    # Example 3.1
    "e31a": r"x_A = \tfrac12(1.2)t^2 = 0.6t^2, \qquad x_B = 60 + 8t",
    "e31b": r"x_A = x_B:\ 0.6t^2 - 8t - 60 = 0 \;\Rightarrow\; t = 18.7\ \mathrm{s}, \qquad x = 209\ \mathrm{m}",
    "e31c": r"v_A = 1.2(18.69) = 22.4\ \mathrm{m/s}, \qquad v_{A/B} = v_A - v_B = 22.4 - 8 = 14.4\ \mathrm{m/s}",
    "e31d": r"x_{B/A} = 60 + 8t - 0.6t^2 \;\text{is largest when}\; v_{B/A} = 8 - 1.2t = 0:\ t = 6.67\ \mathrm{s},\ x_{B/A} = 86.7\ \mathrm{m}",
    # Example 3.2
    "e32a": r"2y_B + s = \text{const} \;\Rightarrow\; 2v_B + \dot s = 0, \qquad 2a_B + \ddot s = 0",
    "e32b": r"a_B = -\tfrac12(0.6) = -0.30\ \mathrm{m/s^2}\ (\text{up})",
    "e32c": r"t = 4\ \mathrm{s}:\ \dot s = 0.6(4) = 2.4\ \mathrm{m/s} \;\Rightarrow\; v_B = -1.20\ \mathrm{m/s}\ (\text{up}), \qquad \Delta y_B = -\tfrac12(0.30)(4)^2 = -2.40\ \mathrm{m}",
    # Example 4.1
    "e41a": r"v_{max} = (1.2)(2) = 2.4\ \mathrm{m/s}, \qquad v(11) = 2.4 - (0.8)(3) = 0",
    "e41b": r"h = \tfrac12(2)(2.4) + (6)(2.4) + \tfrac12(3)(2.4) = 2.4 + 14.4 + 3.6 = 20.4\ \mathrm{m}",
}

if __name__ == "__main__":
    to_json(EQ, "eqs.json")
