import sys; sys.path.insert(0, "/home/claude/course")
from eqlib import to_json

EQ = {
    "vel": r"\mathbf{v} = \frac{d\mathbf{r}}{dt}",
    "acc": r"\mathbf{a} = \frac{d\mathbf{v}}{dt} = \frac{d^2\mathbf{r}}{dt^2}",
    "rect_v": r"v_x = \dot x,\qquad v_y = \dot y,\qquad v_z = \dot z",
    "rect_a": r"a_x = \ddot x,\qquad a_y = \ddot y,\qquad a_z = \ddot z",
    "proj_a": r"a_x = 0,\qquad a_y = -g",
    "proj_x": r"x = x_0 + (v_0\cos\theta)\,t",
    "proj_y": r"y = y_0 + (v_0\sin\theta)\,t - \tfrac12 g t^2",
    "proj_vy": r"v_y = v_0\sin\theta - g t,\qquad v_y^2 = (v_0\sin\theta)^2 - 2g(y - y_0)",
    "traj": r"y = x\tan\theta - \frac{g\,x^2}{2v_0^2\cos^2\theta}",
    "level": r"R = \frac{v_0^2\sin 2\theta}{g},\qquad h_{max} = \frac{(v_0\sin\theta)^2}{2g}\qquad(\text{launch and landing at the same level})",
    "rel_r": r"\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}",
    "rel_v": r"\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A},\qquad \mathbf{a}_B = \mathbf{a}_A + \mathbf{a}_{B/A}",
    "nt": r"\mathbf{v} = v\,\mathbf{e}_t,\qquad \mathbf{a} = \frac{dv}{dt}\,\mathbf{e}_t + \frac{v^2}{\rho}\,\mathbf{e}_n",
    "rho": r"\rho = \frac{\left[1 + (dy/dx)^2\right]^{3/2}}{\left|d^2y/dx^2\right|}",
    "pol_v": r"\mathbf{v} = \dot r\,\mathbf{e}_r + r\dot\theta\,\mathbf{e}_\theta",
    "pol_a": r"\mathbf{a} = \left(\ddot r - r\dot\theta^2\right)\mathbf{e}_r + \left(r\ddot\theta + 2\dot r\dot\theta\right)\mathbf{e}_\theta",
    # Example 1.1
    "e11a": r"\mathbf{v} = 4\,\mathbf{i} + (t - 2)\,\mathbf{j},\qquad \mathbf{a} = 1\,\mathbf{j}\ \mathrm{m/s^2}",
    "e11b": r"t = 3\ \mathrm{s}:\quad \mathbf{v} = 4\mathbf{i} + 1\mathbf{j},\quad v = \sqrt{4^2 + 1^2} = 4.12\ \mathrm{m/s},\quad \tan^{-1}(1/4) = 14.0^\circ",
    "e11c": r"a_t = \frac{\mathbf{a}\cdot\mathbf{v}}{v} = \frac{1}{4.123} = 0.243\ \mathrm{m/s^2},\qquad a_n = \sqrt{a^2 - a_t^2} = 0.970\ \mathrm{m/s^2}",
    "e11d": r"\rho = \frac{v^2}{a_n} = \frac{17}{0.970} = 17.5\ \mathrm{m}",
    # Example 2.1
    "e21a": r"v_{x} = 30\cos 40^\circ = 22.98\ \mathrm{m/s},\qquad v_{y0} = 30\sin 40^\circ = 19.28\ \mathrm{m/s}",
    "e21b": r"v_y = 0:\ t = \frac{19.28}{9.81} = 1.97\ \mathrm{s},\qquad h_{max} = 4 + \frac{19.28^2}{2(9.81)} = 23.0\ \mathrm{m}",
    "e21c": r"y = 0:\ 4 + 19.28t - 4.905t^2 = 0 \;\Rightarrow\; t = 4.13\ \mathrm{s},\qquad R = 22.98(4.129) = 94.9\ \mathrm{m}",
    "e21d": r"v_y = 19.28 - 9.81(4.129) = -21.22\ \mathrm{m/s},\qquad v = \sqrt{22.98^2 + 21.22^2} = 31.3\ \mathrm{m/s}\ \text{at } 42.7^\circ\ \text{below horizontal}",
    # Example 2.2
    "e22a": r"\frac{1}{\cos^2\theta} = 1 + \tan^2\theta \;\Rightarrow\; \frac{g x^2}{2v_0^2}\tan^2\theta - x\tan\theta + \left(y + \frac{g x^2}{2v_0^2}\right) = 0",
    "e22b": r"\frac{9.81(120)^2}{2(50)^2} = 28.25 \;\Rightarrow\; 28.25\tan^2\theta - 120\tan\theta + 33.25 = 0",
    "e22c": r"\tan\theta = 3.949 \text{ or } 0.298 \;\Rightarrow\; \theta = 75.8^\circ \text{ or } 16.6^\circ",
    "e22d": r"t = \frac{x}{v_0\cos\theta}:\quad 9.78\ \mathrm{s}\ (75.8^\circ),\qquad 2.50\ \mathrm{s}\ (16.6^\circ)",
    # Example 3.1
    "e31a": r"\mathbf{v}_{B/A} = \mathbf{v}_B - \mathbf{v}_A = 8\,\mathbf{i} - 10\,\mathbf{j}\ \mathrm{m/s}",
    "e31b": r"v_{B/A} = \sqrt{8^2 + 10^2} = 12.8\ \mathrm{m/s},\qquad \tan^{-1}(10/8) = 51.3^\circ\ \text{south of east}",
    "e31c": r"\mathbf{r}_{B/A} = (-3000 + 8t)\,\mathbf{i} - 10t\,\mathbf{j},\qquad d^2 = (-3000 + 8t)^2 + (10t)^2",
    "e31d": r"\frac{d(d^2)}{dt} = 0:\ t = \frac{3000(8)}{8^2 + 10^2} = 146\ \mathrm{s},\qquad d_{min} = \sqrt{1829^2 + 1463^2} = 2340\ \mathrm{m}",
    # Example 4.1
    "e41a": r"v = 54/3.6 = 15\ \mathrm{m/s}:\quad a_n = \frac{v^2}{\rho} = \frac{15^2}{50} = 4.50\ \mathrm{m/s^2},\qquad a_t = -2.00\ \mathrm{m/s^2}",
    "e41b": r"a = \sqrt{a_t^2 + a_n^2} = \sqrt{2^2 + 4.5^2} = 4.92\ \mathrm{m/s^2}",
    "e41c": r"\text{top: } v = 22.98\ \mathrm{m/s},\ a_n = g \;\Rightarrow\; \rho = \frac{22.98^2}{9.81} = 53.8\ \mathrm{m}",
    "e41d": r"\text{nozzle: } v = 30\ \mathrm{m/s},\ a_n = g\cos 40^\circ = 7.51\ \mathrm{m/s^2} \;\Rightarrow\; \rho = \frac{30^2}{7.51} = 120\ \mathrm{m}",
    # Example 5.1
    "e51a": r"r = 10 + 2t^2,\ \dot r = 4t,\ \ddot r = 4;\qquad \dot\theta = 0.15\ \mathrm{rad/s},\ \ddot\theta = 0",
    "e51b": r"t = 2\ \mathrm{s}:\quad r = 18\ \mathrm{m},\ \dot r = 8\ \mathrm{m/s},\ \ddot r = 4\ \mathrm{m/s^2}",
    "e51c": r"v_r = \dot r = 8.00\ \mathrm{m/s},\quad v_\theta = r\dot\theta = 18(0.15) = 2.70\ \mathrm{m/s},\quad v = 8.44\ \mathrm{m/s}",
    "e51d": r"a_r = \ddot r - r\dot\theta^2 = 4 - 18(0.15)^2 = 3.60\ \mathrm{m/s^2},\quad a_\theta = r\ddot\theta + 2\dot r\dot\theta = 0 + 2(8)(0.15) = 2.40\ \mathrm{m/s^2}",
    "e51e": r"a = \sqrt{3.595^2 + 2.40^2} = 4.32\ \mathrm{m/s^2}",
}

if __name__ == "__main__":
    to_json(EQ, "eqs.json")
