# Build a chapter .docx: python3 build.py chNN first_page last_page
import sys, subprocess, re, zipfile, shutil, os
ch, first, last = sys.argv[1:4]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.environ.get('BOOK_PDF')
md = open(f'{ROOT}/chapters/{ch}.md', encoding='utf-8').read()
if 'REFS_PLACEHOLDER' in md:
    refs = subprocess.run(['python3', f'{ROOT}/tools/refs.py', PDF, first, last], capture_output=True, text=True, check=True).stdout
    md = md.replace('REFS_PLACEHOLDER', refs)
md = md.replace('ِ', '')            # no explicit kasra
md = re.sub(r'\s*[—–]\s*', ' ', md) if False else md
tmp = f'{ROOT}/docx/_{ch}.md'
open(tmp, 'w', encoding='utf-8').write(md)
out = f'{ROOT}/docx/{ch}.docx'
subprocess.run(['pandoc', tmp, '-o', out, '--reference-doc', f'{ROOT}/tools/reference.docx',
                '--resource-path', f'{ROOT}/chapters', '-M', 'dir=rtl', '-M', 'lang=fa-IR'], check=True)
os.remove(tmp)
# post-process: force RTL paragraphs (except LTR divs) and Persian font everywhere
z = zipfile.ZipFile(out); files = {n: z.read(n) for n in z.namelist()}; z.close()
for name in ('word/document.xml', 'word/footnotes.xml'):
    x = files[name].decode('utf-8')
    def fix_p(m):
        p = m.group(0)
        if 'LTRBlock' in p:
            p = re.sub(r'<w:bidi[^>]*/>','',p)
            return re.sub(r'<w:rtl[^>]*/>','<w:rtl w:val="0"/>',p)
        if 'w:bidi' in p: return p
        if '<w:pPr>' in p: return p.replace('<w:pPr>', '<w:pPr><w:bidi/>', 1)
        return re.sub(r'(<w:p(?: [^>]*)?>)', r'\1<w:pPr><w:bidi/></w:pPr>', p, count=1)
    x = re.sub(r'<w:p(?: [^>]*)?>.*?</w:p>', fix_p, x, flags=re.S)
    x = re.sub(r'<w:tblPr>(?!<w:bidiVisual)', '<w:tblPr><w:bidiVisual/>', x)
    files[name] = x.encode('utf-8')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, d in files.items(): z.writestr(n, d)
print(out)
