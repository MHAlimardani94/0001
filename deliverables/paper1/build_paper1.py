import re
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
src='/home/user/0001/docs_src/refs_new.txt'
refs=open(src).read().splitlines()
keys=["Adorno, T. W. (1941)","Adorno, T. W. (1976a)","Anderson, C. S. (2014)","Anderson, C. S. (2020)","Armstrong","Askin","Bail","Braun","Broadwell","Byrne","DiMaggio, P. (1977)","Dosovitskiy","Garza","Hasler","Hayes","Hesmondhalgh, D. (2013)","Hesmondhalgh, D. (2022)","Hirsch","Horkheimer","Interiano","Jin, D. Y. (2017)","Jung, S.","Kim, G. (2019)","Kim, K. H.","Lee, M. H.","Liang","Lie, J. (2015)","Lie, J. (2022)","Lopes","Manovich","Mauch","McLevey","Meehl","Messerlin","Nosek","Oh, C. (2014)","Oh, C. (2017)","Oquab","Parc, J., & Kim, S. D.","Peterson","Radford","Serrà","Stuhler","Wang, Y., Li","Wang, Z. (2022)","Wu, W.","Yoon, K.","Zhang, H. (2025)"]
sel=[]
for k in keys:
    m=[r for r in refs if r.startswith(k)]
    assert len(m)==1,(k,m); sel.append(m[0])
md=open('paper1_visual_index.md').read().replace('REFS','\n\n'.join(sel))
open('paper1_visual_index.md','w').write(md)
d=Document()
st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(12)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
st.paragraph_format.line_spacing=1.5
for s in ['Title','Heading 1','Heading 2','Heading 3','Caption']:
    d.styles[s].font.name='Times New Roman'; d.styles[s].font.color.rgb=None
def runs(p,text):
    for part in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)',text):
        if part.startswith('**'): p.add_run(part[2:-2]).bold=True
        elif part.startswith('*') and len(part)>1: p.add_run(part[1:-1]).italic=True
        else: p.add_run(part)
lines=md.split('\n'); i=0; inref=False
while i<len(lines):
    l=lines[i]
    if not l.strip(): i+=1; continue
    if l.startswith('# '): d.add_heading(l[2:],0)
    elif l.startswith('## '):
        d.add_heading(l[3:],1); inref=l[3:]=='References'
    elif l.startswith('### '): d.add_heading(l[4:],2)
    elif l.startswith('!['):
        cap,path=re.match(r'!\[(.*)\]\((.*)\)',l).groups()
        d.add_picture(path,width=Cm(15)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
        p=d.add_paragraph(style='Caption'); runs(p,cap)
    elif l.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].startswith('|'):
            rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i+=1
        n=max(len(r) for r in rows)
        t=d.add_table(rows=len(rows),cols=n); t.style='Table Grid'
        for a,r in enumerate(rows):
            for b in range(n):
                c=t.cell(a,b); c.text=r[b] if b<len(r) else ''
                for pp in c.paragraphs:
                    pp.paragraph_format.line_spacing=1.0
                    for rr in pp.runs: rr.font.size=Pt(10); rr.bold=(a==0)
            if len(r)<n and r: # merge
                t.cell(a,len(r)-1).merge(t.cell(a,n-1)); t.cell(a,len(r)-1).text=r[-1]
        d.add_paragraph(); continue
    elif l.startswith('*Table'):
        p=d.add_paragraph(style='Caption'); runs(p,l.strip('*'))
    else:
        p=d.add_paragraph(); runs(p,l)
        if inref:
            p.paragraph_format.left_indent=Cm(1.27); p.paragraph_format.first_line_indent=Cm(-1.27)
    i+=1
d.save('Paper1_Visual_Standardization_KPOP.docx')
