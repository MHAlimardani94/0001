#!/bin/bash
# Builds the whole book into one Word file with a table of contents and page breaks.
set -e
cd "$(dirname "$0")"
tmp=$(mktemp -d)
pb='```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```'
toc='```{=openxml}
<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>فهرست مطالب</w:t></w:r></w:p>
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>برای ساخت فهرست، در Word روی این بخش راست‌کلیک کرده و Update Field را بزنید.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
```'
out="$tmp/book.md"
strip() { awk 'NR==1 && /^---$/ {y=1; next} y && /^---$/ {y=0; next} !y' "$1"; }
printf -- '---\nlang: fa\n---\n\n' > "$out"
strip 00-sarafsar.md >> "$out"
printf '\n\n%s\n\n%s\n\n' "$pb" "$toc" >> "$out"
for f in 01-moghaddame.md 02-fasl-1.md 03-fasl-2.md 04-fasl-3.md 05-fasl-4.md 06-fasl-5.md 07-fasl-6.md 07b-fasl-7.md 08-natije.md 09-peyvast.md 10-vazhename.md; do
  printf '\n\n%s\n\n' "$pb" >> "$out"
  strip "$f" >> "$out"
done
pandoc "$out" -o docx/kol-ketab.docx --reference-doc=docx/reference-fa.docx
python3 - docx/kol-ketab.docx <<'PY'
import sys, zipfile, shutil, os
p = sys.argv[1]; t = p + '.tmp'
with zipfile.ZipFile(p) as zi, zipfile.ZipFile(t, 'w', zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        d = zi.read(it.filename)
        if it.filename == 'word/document.xml':
            d = d.decode('utf-8').replace('<w:tblPr>', '<w:tblPr><w:bidiVisual/>').encode('utf-8')
        if it.filename == 'word/settings.xml':
            s = d.decode('utf-8')
            if 'updateFields' not in s:
                s = s.replace('</w:settings>', '<w:updateFields w:val="true"/></w:settings>')
            d = s.encode('utf-8')
        zo.writestr(it, d)
shutil.move(t, p)
PY
rm -rf "$tmp"
echo "built docx/kol-ketab.docx"
