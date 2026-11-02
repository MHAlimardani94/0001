#!/bin/bash
# Usage: ./build-en.sh file.md   -> docx/file.docx (with checks)
#        ./build-en.sh book      -> docx/were-it-not-for-bread.docx (whole book)
set -e
cd "$(dirname "$0")"
check() {
python3 - "$1" <<'PY'
import re,sys
f=sys.argv[1]; s=open(f).read()
warn=[]
if re.search(r'[؀-ۿ]',s):
    for i,l in enumerate(s.split('\n'),1):
        if re.search(r'[؀-ۿ]',l): warn.append(f'{i}: Arabic/Persian script: {l[:80]}')
for i,l in enumerate(s.split('\n'),1):
    if '—' in l: warn.append(f'{i}: em dash')
    if re.search(r'\D–|–\D',l): warn.append(f'{i}: en dash outside a number range')
    for w in ['delve','tapestry','intricate','multifaceted','nuanced','it is worth noting','it is important to note','in today\'s world','a testament to','pivotal','underscore','holistic']:
        if w in l.lower(): warn.append(f'{i}: cliché "{w}"')
refs=set(re.findall(r'\[\^([^\]]+)\](?!:)',s)); defs=set(re.findall(r'^\[\^([^\]]+)\]:',s,re.M))
for r in sorted(refs-defs): warn.append(f'footnote without definition: {r}')
for d in sorted(defs-refs): warn.append(f'unused footnote: {d}')
print('\n'.join(f'WARN {f} {w}' for w in warn))
PY
}
fix_docx() {
python3 - "$1" <<'PY'
import sys, zipfile, shutil
p=sys.argv[1]; t=p+'.tmp'
with zipfile.ZipFile(p) as zi, zipfile.ZipFile(t,'w',zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        d=zi.read(it.filename)
        if it.filename=='word/settings.xml':
            s=d.decode()
            if 'updateFields' not in s: s=s.replace('</w:settings>','<w:updateFields w:val="true"/></w:settings>')
            d=s.encode()
        zo.writestr(it,d)
shutil.move(t,p)
PY
}
if [ "$1" != "book" ]; then
  check "$1"
  out="docx/$(basename "${1%.md}").docx"
  pandoc "$1" -o "$out" --reference-doc=docx/reference-en.docx
  echo "built $out"; exit 0
fi
tmp=$(mktemp -d); out="$tmp/book.md"
pb='```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```'
toc='```{=openxml}
<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Contents</w:t></w:r></w:p>
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>Right-click here and choose Update Field to build the table of contents.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
```'
strip() { awk 'NR==1 && /^---$/ {y=1; next} y && /^---$/ {y=0; next} !y' "$1"; }
printf -- '---\nlang: en\n---\n\n' > "$out"
strip 00-front.md >> "$out"
printf '\n\n%s\n\n%s\n\n' "$pb" "$toc" >> "$out"
for f in 01-introduction.md 01b-prologue.md 02-chapter-1.md 03-chapter-2.md 04-chapter-3.md 05-chapter-4.md 06-chapter-5.md 07-chapter-6.md 07b-chapter-7.md 08-conclusion.md 09-appendices.md 10-glossary.md 11-bibliography.md; do
  check "$f"
  printf '\n\n%s\n\n' "$pb" >> "$out"; strip "$f" >> "$out"
done
python3 - "$out" <<'PY'
import re,sys
s=open(sys.argv[1]).read()
labels=re.findall(r'^\[\^([^\]]+)\]:',s,re.M)
d=[l for l in set(labels) if labels.count(l)>1]
if d: print('WARN duplicate footnote labels across book:',d)
PY
pandoc "$out" -o docx/were-it-not-for-bread.docx --reference-doc=docx/reference-en.docx
fix_docx docx/were-it-not-for-bread.docx
rm -rf "$tmp"; echo "built docx/were-it-not-for-bread.docx"
