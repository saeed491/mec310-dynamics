#!/bin/bash
# usage: check.sh file.docx prefix   -> validate, render pdf, page jpgs, contact sheets
set -e
F="$1"; PRE="$2"
SK=/root/.claude/skills/synced/cdbd21f0-a5ab-4a38-a816-e815c9762a40_a1a93822-54ba-4d63-9f69-37c5ed3029f4/docx/scripts/office
zip -d "$F" '*/' >/dev/null 2>&1 || true
python3 $SK/validate.py "$F" 2>&1 | tail -1
python3 $SK/soffice.py --headless --convert-to pdf "$F" >/dev/null 2>&1
rm -f ${PRE}-*.jpg ${PRE}sheet*.jpg
pdftoppm -jpeg -r 55 "${F%.docx}.pdf" "$PRE"
python3 - "$PRE" <<'EOF'
import sys, glob
from PIL import Image
pre = sys.argv[1]
fs = sorted(glob.glob(pre + "-*.jpg"))
ims = [Image.open(f) for f in fs]
w, h = ims[0].size
for g in range(0, len(ims), 6):
    chunk = ims[g:g+6]
    s = Image.new("RGB", (w*3, h*((len(chunk)+2)//3)), "white")
    for j, im in enumerate(chunk): s.paste(im, ((j % 3)*w, (j//3)*h))
    s.save(f"{pre}sheet{g//6}.jpg", quality=80)
print(len(ims), "pages")
EOF
