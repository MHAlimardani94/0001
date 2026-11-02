# Crop a figure from a book page: crop.py pdf page x0 y0 x1 y1 out.png  (fractions of page)
import sys, subprocess, tempfile, os
from PIL import Image
pdf, page, x0, y0, x1, y1, out = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7]
d = tempfile.mkdtemp()
subprocess.run(['pdftoppm', '-r', '220', '-f', page, '-l', page, '-png', pdf, f'{d}/p'], check=True)
im = Image.open(f'{d}/' + os.listdir(d)[0]); W, H = im.size
im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H))).save(out)
