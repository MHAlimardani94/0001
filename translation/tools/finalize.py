# Add title/TOC page breaks, page-number footer, and a pre-filled TOC (page numbers from a LibreOffice render).
# python3 finalize.py book.docx scratch_dir
import sys, re, zipfile, subprocess, os, shutil, html
from pypdf import PdfReader
src, S = sys.argv[1:3]
FA = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
PB = '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'
def load(p):
    z = zipfile.ZipFile(p); f = {n: z.read(n) for n in z.namelist()}; z.close(); return f
def save(f, p):
    with zipfile.ZipFile(p, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, d in f.items(): z.writestr(n, d)
f = load(src)
doc = f['word/document.xml'].decode()
heads = [html.unescape(re.sub(r'<[^>]+>', '', m)) for m in
         re.findall(r'<w:p><w:pPr><w:pStyle w:val="Heading1" />.*?</w:p>', doc)]
def toc_xml(pages):
    tab = '<w:tabs><w:tab w:val="left" w:leader="dot" w:pos="0"/></w:tabs>'
    ps = []
    for i, (h, pg) in enumerate(zip(heads, pages)):
        part = h.startswith('بخش ')
        rpr = '<w:rPr><w:b/><w:bCs/><w:rtl/></w:rPr>' if part else '<w:rPr><w:rtl/></w:rPr>'
        ind = '' if part or not h.startswith('فصل') else '<w:ind w:right="400"/>'
        pre = ('<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve">TOC \\o "1-1" \\h \\z \\u</w:instrText></w:r>'
               '<w:r><w:fldChar w:fldCharType="separate"/></w:r>') if i == 0 else ''
        post = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if i == len(heads) - 1 else ''
        ps.append(f'<w:p><w:pPr><w:pStyle w:val="TOC1"/><w:bidi/>{tab}{ind}<w:spacing w:after="60"/></w:pPr>{pre}'
                  f'<w:r>{rpr}<w:t xml:space="preserve">{html.escape(h)}</w:t></w:r><w:r><w:tab/></w:r>'
                  f'<w:r><w:rPr><w:rtl/></w:rPr><w:t>{str(pg).translate(FA)}</w:t></w:r>{post}</w:p>')
    return ''.join(ps)
# replace the empty field paragraph inside the TOC sdt
field = re.search(r'<w:p><w:pPr><w:bidi/></w:pPr><w:r><w:fldChar w:fldCharType="begin"[^§]*?</w:p>(?=</w:sdtContent>)', doc)
assert field
doc = doc.replace('<w:sdt>', PB + '<w:sdt>', 1).replace('</w:sdt>', '</w:sdt>' + PB, 1)
# right-aligned tab stop: use page text width
doc = doc.replace('<w:sectPr />', '<w:sectPr><w:footerReference w:type="default" r:id="rIdFtr1"/><w:footnotePr><w:numRestart w:val="eachPage"/></w:footnotePr><w:pgSz w:w="11906" w:h="16838"/>'
                  '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/><w:bidi/></w:sectPr>')
if 'xmlns:r=' not in doc[:2000]:
    doc = doc.replace('<w:document ', '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
f['word/footer1.xml'] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:p><w:pPr><w:jc w:val="center"/><w:bidi/></w:pPr><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>').encode()
rels = f['word/_rels/document.xml.rels'].decode()
if 'rIdFtr1' not in rels:
    rels = rels.replace('</Relationships>', '<Relationship Id="rIdFtr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
f['word/_rels/document.xml.rels'] = rels.encode()
ct = f['[Content_Types].xml'].decode()
if 'footer1.xml' not in ct:
    ct = ct.replace('</Types>', '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
f['[Content_Types].xml'] = ct.encode()
TW = 11906 - 2 * 1418
def build(pages):
    d = doc.replace(field.group(0), toc_xml(pages).replace('w:pos="0"', f'w:pos="{TW}"'))
    f['word/document.xml'] = d.encode(); save(f, f'{S}/_fin.docx')
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', S, f'{S}/_fin.docx'], capture_output=True)
    r = PdfReader(f'{S}/_fin.pdf'); out = {}
    def walk(o):
        for it in o:
            if isinstance(it, list): walk(it)
            else: out.setdefault(it.title.strip(), r.get_destination_page_number(it) + 1)
    walk(r.outline); return [out.get(h.strip(), 0) for h in heads], len(r.pages)
pages, _ = build([0] * len(heads))
for _ in range(3):
    new, n = build(pages)
    if new == pages: break
    pages = new
print(list(zip(heads, pages)), n)
shutil.move(f'{S}/_fin.docx', src)
