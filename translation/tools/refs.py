# Extract and clean the reference list of a chapter from pdftotext output.
import re, sys, subprocess
pdf, first, last = sys.argv[1], sys.argv[2], sys.argv[3]
txt = subprocess.run(['pdftotext','-f',first,'-l',last,pdf,'-'],capture_output=True,text=True).stdout
txt = txt.replace('​','').replace('\f','\n')
m = re.search(r'\n(References|Bibliography)\n', txt)
if not m: sys.exit("no refs")
lines = [l.strip() for l in txt[m.end():].split('\n')]
out=[]
head = re.compile(r'^(\d+\s{2,}.*|.*\s{2,}\d+)$')
start = re.compile(r"^[A-ZÀ-Ýa-zĀ-ſ'’ -]{2,40}, (?:[A-Z][\.\-]|[A-Z][a-z]+[,.])|^[A-Z][\w&\.\s’'-]{1,60}\. \(\d{4}|^[A-Z][\w&\s’'-]{1,60}\(\d{4}")
for l in lines:
    if not l or head.match(l): continue
    if out and not (start.match(l) and re.search(r'[.)>\d]$', out[-1]) ):
        sep = '' if out[-1].endswith(('/','-','–')) else ' '
        out[-1] += sep + l
    else:
        out.append(l)
print('\n\n'.join(out))
