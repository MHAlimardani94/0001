#!/bin/bash
# Usage: ./build.sh file.md   -> docx/file.docx, plus style checks
set -e
cd "$(dirname "$0")"
f="$1"; out="docx/$(basename "${f%.md}").docx"
python3 - "$f" <<'PY'
import sys,re
t=open(sys.argv[1]).read()
bad={'—':'em dash','–':'en dash','ـ':'kashida'}
for ch,n in bad.items():
    if ch in t: print('WARN',n,t.count(ch))
# kasra outside Arabic quotes is a warning; report lines
for i,l in enumerate(t.split('\n'),1):
    if 'ِ' in l:
        stripped=re.sub(r'«[^»]*»','',l)
        stripped=re.sub(r'\[\^[^\]]*\]:.*','',stripped)
        if 'ِ' in stripped: print('KASRA outside quote, line',i)
refs=set(re.findall(r'\[\^([^\]]+)\](?!:)',t)); defs=set(re.findall(r'\[\^([^\]]+)\]:',t))
if refs-defs: print('MISSING FOOTNOTE DEFS',refs-defs)
if defs-refs: print('UNUSED FOOTNOTES',defs-refs)
PY
pandoc "$f" -o "$out" --reference-doc=docx/reference-fa.docx
echo "built $out"
