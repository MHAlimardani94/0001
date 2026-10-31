# usage: python3 build_fa.py input_fa.md output.docx   (run from the paper's folder so figure paths resolve)
import re,sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src,out=sys.argv[1],sys.argv[2]
md=open(src).read()
d=Document()
FA='B Nazanin'
def setfont(style,size=None):
    style.font.name='Times New Roman'
    rpr=style.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
    rf.set(qn('w:cs'),FA); rf.set(qn('w:ascii'),'Times New Roman'); rf.set(qn('w:hAnsi'),'Times New Roman')
    if size:
        style.font.size=Pt(size)
        for tag in ('w:szCs',):
            e=OxmlElement(tag); e.set(qn('w:val'),str(int(size*2))); rpr.append(e)
setfont(d.styles['Normal'],12); d.styles['Normal'].paragraph_format.line_spacing=1.5
for s,z in [('Title',18),('Heading 1',15),('Heading 2',13),('Heading 3',12),('Caption',10)]:
    setfont(d.styles[s],z); d.styles[s].font.color.rgb=None
def rtl(p,on=True):
    ppr=p._p.get_or_add_pPr()
    if on:
        b=OxmlElement('w:bidi'); ppr.insert(0,b)
        p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY if p.style.name=='Normal' else WD_ALIGN_PARAGRAPH.RIGHT
    else: p.alignment=WD_ALIGN_PARAGRAPH.LEFT
def runs(p,text,size=None):
    for part in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)',text):
        if not part: continue
        if part.startswith('**'): r=p.add_run(part[2:-2]); r.bold=True
        elif part.startswith('*') and len(part)>1: r=p.add_run(part[1:-1]); r.italic=True
        else: r=p.add_run(part)
        r._r.get_or_add_rPr().append(OxmlElement('w:rtl')) if p._p.pPr is not None and p._p.pPr.find(qn('w:bidi')) is not None else None
        if size: r.font.size=Pt(size)
lines=md.split('\n'); i=0; inref=False
while i<len(lines):
    l=lines[i]
    if not l.strip(): i+=1; continue
    if l.startswith('# '): p=d.add_heading('',0); rtl(p); runs(p,l[2:])
    elif l.startswith('## '):
        inref=l[3:].strip() in ('منابع','References'); p=d.add_heading('',1); rtl(p); runs(p,l[3:])
    elif l.startswith('### '): p=d.add_heading('',2); rtl(p); runs(p,l[4:])
    elif l.startswith('!['):
        cap,path=re.match(r'!\[(.*)\]\((.*)\)',l).groups()
        d.add_picture(path,width=Cm(15)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
        p=d.add_paragraph(style='Caption'); rtl(p); runs(p,cap)
    elif l.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].startswith('|'):
            rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i+=1
        n=max(len(r) for r in rows)
        t=d.add_table(rows=len(rows),cols=n); t.style='Table Grid'
        tp=t._tbl.tblPr; bv=OxmlElement('w:bidiVisual'); tp.append(bv)
        for a,r in enumerate(rows):
            for b in range(n):
                c=t.cell(a,b); c.text=''
                pp=c.paragraphs[0]; rtl(pp); pp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
                pp.paragraph_format.line_spacing=1.0
                txt=r[b] if b<len(r) else ''
                runs(pp,('**'+txt+'**') if a==0 and txt and not txt.startswith('**') else txt,10)
        d.add_paragraph(); continue
    elif re.match(r'^\*(جدول|Table)',l):
        p=d.add_paragraph(style='Caption'); rtl(p); runs(p,l.strip('*'))
    else:
        p=d.add_paragraph()
        if inref and not re.search('[؀-ۿ]',l):
            rtl(p,False); p.paragraph_format.left_indent=Cm(1.27); p.paragraph_format.first_line_indent=Cm(-1.27)
        else: rtl(p)
        runs(p,l)
    i+=1
d.save(out); print('saved',out)
