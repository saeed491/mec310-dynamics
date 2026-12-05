"""Equation pipeline for the lecture notes.

to_json(EQ, out)            LaTeX dict -> Word OMML (via pandoc), with the two schema fixes Word needs.
inject(raw, eqjson, out)    replace EQ::key placeholder runs in a docx with the OMML.
"""
import json, re, subprocess, tempfile, os, zipfile


def _omml(latex):
    with tempfile.TemporaryDirectory() as d:
        src, out = os.path.join(d, "e.md"), os.path.join(d, "e.docx")
        open(src, "w").write("$$" + latex + "$$\n")
        subprocess.run(["pandoc", src, "-o", out], check=True)
        xml = zipfile.ZipFile(out).read("word/document.xml").decode()
    m = re.search(r"<m:oMathPara>.*?</m:oMathPara>", xml, re.S)
    if not m:
        raise ValueError("pandoc could not convert: " + latex)
    v = re.search(r"<m:oMath>.*</m:oMath>", m.group(0), re.S).group(0)
    v = v.replace('<m:sepChr m:val="" />', "")
    v = v.replace('<m:nor /><m:sty m:val="p" />', '<m:nor />')        # schema: nor and sty are exclusive
    v = re.sub(r'<m:mcJc m:val="(\w+)" /><m:count m:val="(\d+)" />', r'<m:count m:val="\2" /><m:mcJc m:val="\1" />', v)
    return v


def to_json(EQ, out):
    res = {k: _omml(v) for k, v in EQ.items()}
    json.dump(res, open(out, "w"))
    print(len(res), "equations ->", out)


def inject(raw, eqjson, out):
    eqs = json.load(open(eqjson))
    zin = zipfile.ZipFile(raw)
    xml = zin.read("word/document.xml").decode()
    if "xmlns:m=" not in xml[:3000]:
        xml = xml.replace("<w:document ", '<w:document xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" ', 1)
    missing = []

    def repl(m):
        k = m.group(1)
        if k not in eqs:
            missing.append(k)
            return m.group(0)
        return eqs[k]

    xml, n = re.subn(r"<w:r>(?:(?!</w:r>).)*?<w:t[^>]*>EQ::([A-Za-z0-9_]+)</w:t></w:r>", repl, xml, flags=re.S)
    left = re.findall(r"EQ::\w+", xml)
    if missing or left:
        raise SystemExit(f"missing equations: {missing} {left}")
    zout = zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        if item.filename.endswith("/"):
            continue
        zout.writestr(item, xml.encode() if item.filename == "word/document.xml" else zin.read(item.filename))
    zout.close()
    print(f"{n} equations injected -> {out}")
