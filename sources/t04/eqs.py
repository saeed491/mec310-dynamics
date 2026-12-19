import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json

EQ = {
    "n2": r"\sum\mathbf{F} = m\,\mathbf{a}",
    "mom": r"\mathbf{L} = m\,\mathbf{v},\qquad \sum\mathbf{F} = \frac{d\mathbf{L}}{dt}",
    "fric": r"F \le \mu_s N\ \ (\text{no slip}),\qquad F = \mu_k N\ \ (\text{sliding, opposing the relative motion})",
    "rect": r"\sum F_x = m\,a_x,\qquad \sum F_y = m\,a_y,\qquad \sum F_z = m\,a_z",
    "ntk": r"\sum F_t = m\,\frac{dv}{dt},\qquad \sum F_n = m\,\frac{v^2}{\rho}",
    "dyneq": r"\sum\mathbf{F} + (-m\,\mathbf{a}) = 0\qquad(\text{dynamic equilibrium: } -m\mathbf{a} \text{ is the inertia vector})",
    "H": r"\mathbf{H}_O = \mathbf{r}\times m\mathbf{v},\qquad H_O = m\,r\,v_\theta = m\,r^2\dot\theta",
    "Hdot": r"\sum\mathbf{M}_O = \frac{d\mathbf{H}_O}{dt}",
    "polk": r"\sum F_r = m\left(\ddot r - r\dot\theta^2\right),\qquad \sum F_\theta = m\left(r\ddot\theta + 2\dot r\dot\theta\right)",
    "central": r"\sum\mathbf{M}_O = 0 \;\Rightarrow\; r^2\dot\theta = h = \text{constant},\qquad r_1 v_{\theta 1} = r_2 v_{\theta 2}",
    "grav": r"F = \frac{G M m}{r^2},\qquad GM = g R^2\ \ (R = \text{Earth's radius} = 6370\ \mathrm{km})",
    # ---- derivations (board layout) ----
    "d1_1": r"\sum\mathbf F = m\,\mathbf a",
    "d1_2": r"\mathbf L = m\,\mathbf v",
    "d1_3": r"\sum\mathbf F = m\frac{d\mathbf v}{dt} = \frac{d(m\mathbf v)}{dt} = \frac{d\mathbf L}{dt}",
    "d2_1": r"\sum F_y = 0:\quad N - mg\cos\theta = 0",
    "d2_2": r"N = mg\cos\theta",
    "d2_3": r"\sum F_x = m a:\quad mg\sin\theta - \mu_k N = m a",
    "d2_4": r"a = g(\sin\theta - \mu_k\cos\theta)",
    "d2_5": r"mg\sin\theta > \mu_s mg\cos\theta \;\Leftrightarrow\; \tan\theta > \mu_s",
    "d3_1": r"m\frac{dv}{dt} = W - c\,v^2",
    "d3_2": r"\frac{dv}{dt} = 0:\quad v_t = \sqrt{W/c}",
    "d3_3": r"\frac{dv}{v_t^2 - v^2} = \frac{c}{m}\,dt",
    "d3_4": r"v = v_t\tanh\left(\frac{c\,v_t}{m}\,t\right)",
    "d4_1": r"\mathbf a = \frac{dv}{dt}\,\mathbf e_t + \frac{v^2}{\rho}\,\mathbf e_n",
    "d4_2": r"\sum F_t = m\frac{dv}{dt}, \qquad \sum F_n = m\frac{v^2}{\rho}",
    "d4_3": r"\uparrow:\ N\cos\theta - mg = 0",
    "d4_4": r"\text{to the centre}:\ N\sin\theta = m\frac{v^2}{R}",
    "d4_5": r"v = \sqrt{gR\tan\theta}",
    "d5_1": r"\sum F_r = m(\ddot r - r\dot\theta^2), \qquad \sum F_\theta = m(r\ddot\theta + 2\dot r\dot\theta)",
    "d5_2": r"\mathbf H_O = \mathbf r\times m\mathbf v \;\Rightarrow\; H_O = m\,r\,v_\theta = m\,r^2\dot\theta",
    "d5_3": r"\frac{d\mathbf H_O}{dt} = \dot{\mathbf r}\times m\mathbf v + \mathbf r\times m\mathbf a = 0 + \mathbf r\times\sum\mathbf F",
    "d5_4": r"\sum\mathbf M_O = \frac{d\mathbf H_O}{dt}",
    "d5_5": r"\sum\mathbf M_O = 0 \;\Rightarrow\; r^2\dot\theta = \text{const}, \quad r_1 v_{\theta 1} = r_2 v_{\theta 2}",
    # Example 1.1
    "e11a": r"\sum F_y = 0:\ N = mg\cos 20^\circ = 120(9.81)(0.9397) = 1106\ \mathrm{N}",
    "e11b": r"\text{friction needed to hold: } F = mg\sin 20^\circ = 402.6\ \mathrm{N} \;>\; \mu_s N = 0.30(1106) = 331.9\ \mathrm{N} \;\Rightarrow\; \text{it slides}",
    "e11c": r"\sum F_x = m a_x\ (x \text{ down the ramp}):\ 402.6 - 0.25(1106) = 120\,a \;\Rightarrow\; a = 1.05\ \mathrm{m/s^2}\ \text{down the ramp}",
    "e11d": r"\text{up at } 0.5\ \mathrm{m/s^2}:\ P - 402.6 - 0.25(1106) = 120(0.5) \;\Rightarrow\; P = 739\ \mathrm{N}",
    "e11e": r"\text{hold (about to slide down, friction up the ramp)}:\ P + 0.30(1106) - 402.6 = 0 \;\Rightarrow\; P_{min} = 70.8\ \mathrm{N}",
    # Example 1.2
    "e12a": r"(x_P - x_A) + 2y_B = \text{constant} \;\Rightarrow\; a_A = 2a_B\quad(x_P = \text{fixed pulley})",
    "e12b": r"A:\ \ T - \mu_k m_A g = m_A a_A \;\Rightarrow\; T - 0.20(50)(9.81) = 50(2a_B)",
    "e12c": r"B:\ \ m_B g - 2T = m_B a_B \;\Rightarrow\; 40(9.81) - 2T = 40\,a_B",
    "e12d": r"392.4 - 2(98.1 + 100a_B) = 40a_B \;\Rightarrow\; a_B = 0.818\ \mathrm{m/s^2},\quad a_A = 1.64\ \mathrm{m/s^2},\quad T = 180\ \mathrm{N}",
    # Example 2.1
    "e21a": r"m\frac{dv}{dt} = W_{net} - c\,v^2:\quad 200\frac{dv}{dt} = 500 - 20v^2 \;\Rightarrow\; \frac{dv}{dt} = 0.1\,(25 - v^2)",
    "e21b": r"\frac{dv}{dt} = 0:\quad v_t = \sqrt{W_{net}/c} = \sqrt{500/20} = 5.00\ \mathrm{m/s}",
    "e21c": r"\int_0^v \frac{dv}{25 - v^2} = \int_0^t 0.1\,dt \;\Rightarrow\; v = 5\tanh(0.5t),\qquad v = 0.95v_t \text{ at } t = \frac{\tanh^{-1}0.95}{0.5} = 3.66\ \mathrm{s}",
    "e21d": r"v\frac{dv}{dx} = 0.1(25 - v^2) \;\Rightarrow\; x = 5\ln\frac{25}{25 - v^2} = 5\ln\frac{25}{25 - 4.75^2} = 11.6\ \mathrm{m}",
    # Example 3.1
    "e31a": r"\sum F_n = m\frac{v^2}{L}:\ T - mg\cos\theta = m\frac{v^2}{L} \;\Rightarrow\; T = 20\,000\left(9.81\cos 20^\circ + \frac{1.2^2}{12}\right) = 187\ \mathrm{kN}",
    "e31b": r"\sum F_t = m a_t:\ -mg\sin\theta = m a_t \;\Rightarrow\; a_t = -9.81\sin 20^\circ = -3.36\ \mathrm{m/s^2}",
    "e31c": r"\theta = 0,\ v = 3.95\ \mathrm{m/s}:\quad T = 20\,000\left(9.81 + \frac{3.955^2}{12}\right) = 222\ \mathrm{kN} = 1.13\,mg",
    # Example 3.2
    "e32a": r"\text{no friction}:\ N\cos\theta = mg,\ \ N\sin\theta = m\frac{v^2}{R} \;\Rightarrow\; v = \sqrt{gR\tan\theta} = \sqrt{9.81(80)\tan 15^\circ} = 14.5\ \mathrm{m/s}",
    "e32b": r"\text{about to slide out } (F = \mu_s N \text{ down the slope}):\ v_{max}^2 = gR\,\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}",
    "e32c": r"v_{max} = \sqrt{9.81(80)\frac{0.2588 + 0.25(0.9659)}{0.9659 - 0.25(0.2588)}} = 20.9\ \mathrm{m/s}\ (75.1\ \mathrm{km/h})",
    "e32d": r"\text{about to slide down } (F \text{ up the slope}):\ v_{min} = \sqrt{gR\,\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}} = 3.63\ \mathrm{m/s}\ (13.1\ \mathrm{km/h})",
    # Example 4.1
    "e41a": r"\sum F_r = 0\ (\text{smooth rod}):\ \ddot r - r\dot\theta^2 = 0 \;\Rightarrow\; \ddot r = 16\,r",
    "e41b": r"\ddot r = \dot r\frac{d\dot r}{dr}:\ \int_0^{\dot r}\dot r\,d\dot r = \int_{0.2}^{r} 16r\,dr \;\Rightarrow\; \dot r = 4\sqrt{r^2 - 0.04} = 4\sqrt{0.36 - 0.04} = 2.26\ \mathrm{m/s}",
    "e41c": r"\sum F_\theta = m(r\ddot\theta + 2\dot r\dot\theta) = 0.5\,(0 + 2 \times 2.263 \times 4) = 9.05\ \mathrm{N}",
    "e41d": r"r = 0.2\cosh 4t:\quad r = 0.6\ \text{at}\ t = \frac{\cosh^{-1}3}{4} = 0.441\ \mathrm{s}",
    # Example 4.2
    "e42a": r"r_1 v_1 = r_2 v_2:\quad v_2 = \frac{0.8(2)}{0.4} = 4.00\ \mathrm{m/s};\qquad T_1 = \frac{0.3(2)^2}{0.8} = 1.50\ \mathrm{N},\quad T_2 = \frac{0.3(4)^2}{0.4} = 12.0\ \mathrm{N}",
    "e42b": r"r_P = 6370 + 600 = 6970\ \mathrm{km},\ r_A = 8855\ \mathrm{km}:\quad v_A = \frac{r_P v_P}{r_A} = \frac{6970(8.00)}{8855} = 6.30\ \mathrm{km/s}",
}

if __name__ == "__main__":
    to_json(EQ, "eqs.json")
