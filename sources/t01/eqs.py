import json, subprocess, zipfile, re, io, os, tempfile

EQ = {
    "newton2": r"\sum \mathbf{F} = m\,\mathbf{a}",
    "grav": r"F = G\,\frac{M\,m}{r^{2}}",
    "Gval": r"G = 6.674\times 10^{-11}\ \mathrm{m^{3}/(kg\cdot s^{2})}",
    "weight": r"W = m\,g, \qquad g = \frac{G\,M}{R^{2}} \approx 9.81\ \mathrm{m/s^{2}} = 32.2\ \mathrm{ft/s^{2}}",
    "newton_unit": r"1\ \mathrm{N} = (1\ \mathrm{kg})(1\ \mathrm{m/s^{2}}) = 1\ \mathrm{kg\cdot m/s^{2}}",
    "slug": r"1\ \mathrm{slug} = \frac{1\ \mathrm{lb}}{1\ \mathrm{ft/s^{2}}} = 1\ \mathrm{lb\cdot s^{2}/ft}",
    "dimcheck": r"x = v_{0}\,t + \tfrac{1}{2}\,a\,t^{2} \;\rightarrow\; [L] = \left[\frac{L}{T}\right][T] + \left[\frac{L}{T^{2}}\right][T^{2}] = [L] + [L]\ \checkmark",
    "vecA": r"\mathbf{A} = A_{x}\,\mathbf{i} + A_{y}\,\mathbf{j} + A_{z}\,\mathbf{k}, \qquad \left|\mathbf{A}\right| = \sqrt{A_{x}^{2} + A_{y}^{2} + A_{z}^{2}}",
    "dot": r"\mathbf{A}\cdot\mathbf{B} = A_{x}B_{x} + A_{y}B_{y} + A_{z}B_{z} = \left|\mathbf{A}\right|\left|\mathbf{B}\right|\cos\theta",
    "cross": r"\mathbf{A}\times\mathbf{B} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ A_{x} & A_{y} & A_{z} \\ B_{x} & B_{y} & B_{z} \end{vmatrix}",
    "vecderiv": r"\frac{d\mathbf{A}}{dt} = \dot{A}_{x}\,\mathbf{i} + \dot{A}_{y}\,\mathbf{j} + \dot{A}_{z}\,\mathbf{k}",
    "chain": r"a = \frac{dv}{dt} = \frac{dv}{dx}\,\frac{dx}{dt} = v\,\frac{dv}{dx}",
    "defint": r"\int_{x_{0}}^{x} dx = \int_{0}^{t} v\,dt \quad\Rightarrow\quad x = x_{0} + \int_{0}^{t} v\,dt",
    "disp": r"\Delta x = x_{2} - x_{1}",
    "vavg": r"v_{avg} = \frac{\Delta x}{\Delta t}",
    "vel": r"v = \lim_{\Delta t \to 0} \frac{\Delta x}{\Delta t} = \frac{dx}{dt} = \dot{x}",
    "acc": r"a = \frac{dv}{dt} = \frac{d^{2}x}{dt^{2}} = \ddot{x}",
    "accx": r"a = v\,\frac{dv}{dx}",
    # Example 1.1
    "e11a": r"W = m\,g = (24\,000)(9.81) = 235\,440\ \mathrm{N} = 235\ \mathrm{kN}",
    "e11b": r"W = \frac{235\,440\ \mathrm{N}}{4.448\ \mathrm{N/lb}} = 52\,900\ \mathrm{lb}",
    "e11c": r"+\uparrow\ \sum F_{y} = m\,a_{y}: \qquad T - m\,g = m\,a",
    "e11d": r"T = m\,(g + a) = (24\,000)(9.81 + 0.50) = 247\,440\ \mathrm{N} = 247\ \mathrm{kN}",
    "e11e": r"\frac{T}{W} = \frac{247.4}{235.4} = 1.05",
    # Example 2.1
    "e21x": r"x = 2t^{3} - 15t^{2} + 24t + 4",
    "e21v": r"v = \frac{dx}{dt} = 6t^{2} - 30t + 24 = 6\,(t-1)(t-4)",
    "e21a": r"a = \frac{dv}{dt} = 12t - 30",
    "e21d": r"\Delta x = x(5) - x(0) = -1 - 4 = -5\ \mathrm{m}",
    "e21dist": r"d = |15 - 4| + |-12 - 15| + |-1 - (-12)| = 11 + 27 + 11 = 49\ \mathrm{m}",
    # Example 3.1
    "e31v": r"\int_{2}^{v} dv = \int_{0}^{t} 6t\,dt \quad\Rightarrow\quad v - 2 = 3t^{2} \quad\Rightarrow\quad v = 2 + 3t^{2}",
    "e31x": r"\int_{0}^{x} dx = \int_{0}^{t} \left(2 + 3t^{2}\right) dt \quad\Rightarrow\quad x = 2t + t^{3}",
    "e31r": r"v(3) = 2 + 3(3)^{2} = 29\ \mathrm{m/s}, \qquad x(3) = 2(3) + (3)^{3} = 33\ \mathrm{m}",
    "e31chk": r"\frac{dx}{dt} = 2 + 3t^{2} = v\ \checkmark \qquad \frac{dv}{dt} = 6t = a\ \checkmark",
}

def to_omml(latex):
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "e.md"); out = os.path.join(d, "e.docx")
        open(src, "w").write("$$" + latex + "$$\n")
        subprocess.run(["pandoc", src, "-o", out], check=True)
        xml = zipfile.ZipFile(out).read("word/document.xml").decode()
    m = re.search(r"<m:oMathPara>.*?</m:oMathPara>", xml, re.S)
    inner = re.search(r"<m:oMath>.*</m:oMath>", m.group(0), re.S).group(0)
    return inner

res = {k: to_omml(v) for k, v in EQ.items()}
json.dump(res, open("eqs.json", "w"))
print(len(res), "equations converted")
