# Post-process a pandoc docx for RTL Persian: python3 rtlfix.py in.docx out.docx
import sys, re, zipfile
src, dst = sys.argv[1:3]
z = zipfile.ZipFile(src); files = {n: z.read(n) for n in z.namelist()}; z.close()
def fix_p(m):
    p = m.group(0)
    if 'LTRBlock' in p:
        p = re.sub(r'<w:bidi[^>]*/>', '', p)
        return re.sub(r'<w:rtl[^>]*/>', '<w:rtl w:val="0"/>', p)
    if 'w:bidi' in p: return p
    if '<w:pPr>' in p: return p.replace('<w:pPr>', '<w:pPr><w:bidi/>', 1)
    return re.sub(r'(<w:p(?: [^>]*)?>)', r'\1<w:pPr><w:bidi/></w:pPr>', p, count=1)
for name in ('word/document.xml', 'word/footnotes.xml'):
    x = files[name].decode('utf-8')
    x = re.sub(r'<w:p(?: [^>]*)?>.*?</w:p>', fix_p, x, flags=re.S)
    x = re.sub(r'<w:tblPr>(?!<w:bidiVisual)', '<w:tblPr><w:bidiVisual/>', x)
    files[name] = x.encode('utf-8')
s = files['word/settings.xml'].decode('utf-8')
if 'updateFields' not in s:
    s = re.sub(r'(<w:settings[^>]*>)', r'\1<w:updateFields w:val="true"/>', s, count=1)
files['word/settings.xml'] = s.encode('utf-8')
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, d in files.items(): z.writestr(n, d)
