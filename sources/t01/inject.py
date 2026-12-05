import json, re, zipfile, shutil, sys

eqs = json.load(open("eqs.json"))
src, dst = "raw.docx", sys.argv[1]
zin = zipfile.ZipFile(src)
xml = zin.read("word/document.xml").decode()

if 'xmlns:m=' not in xml[:3000]:
    xml = xml.replace("<w:document ", '<w:document xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" ', 1)

missing = []
def repl(m):
    key = m.group(1)
    if key not in eqs:
        missing.append(key); return m.group(0)
    return eqs[key]

# a run containing only the placeholder text
pat = re.compile(r'<w:r>(?:(?!</w:r>).)*?<w:t[^>]*>EQ::([A-Za-z0-9_]+)</w:t></w:r>', re.S)
xml, n = pat.subn(repl, xml)
left = re.findall(r"EQ::\w+", xml)
print("replaced", n, "missing", missing, "left", left)
assert not missing and not left

zout = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
for item in zin.infolist():
    if item.filename.endswith("/"):
        continue
    data = xml.encode() if item.filename == "word/document.xml" else zin.read(item.filename)
    zout.writestr(item, data)
zout.close()
print("wrote", dst)
