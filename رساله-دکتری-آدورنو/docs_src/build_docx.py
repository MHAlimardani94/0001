"""Render the simple markup (H1:/H2:/H3:, '- ' bullets, '|' tables, plain paragraphs) to an RTL Word file
with the formatting of the original chapters: B Lotus (complex script), Times New Roman (Latin), 12 pt, justified, 1.5 lines."""
import re
import sys
from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

FA_FONT, LAT_FONT = 'B Lotus', 'Times New Roman'
LATIN = re.compile(r'[A-Za-z]')
PERSIAN = re.compile(r'[؀-ۿ]')


def set_bidi(p, rtl=True):
    pPr = p._p.get_or_add_pPr()
    for old in pPr.findall(qn('w:bidi')):
        pPr.remove(old)
    if rtl:
        pPr.insert(0, OxmlElement('w:bidi'))


def style_run(run, size=12, bold=False, rtl=True, color=None):
    run.font.name = LAT_FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts'); rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'), LAT_FONT); rFonts.set(qn('w:hAnsi'), LAT_FONT)
    rFonts.set(qn('w:cs'), FA_FONT); rFonts.set(qn('w:eastAsia'), FA_FONT)
    szCs = OxmlElement('w:szCs'); szCs.set(qn('w:val'), str(int(size * 2))); rPr.append(szCs)
    if bold:
        rPr.append(OxmlElement('w:bCs'))
    if rtl:
        rPr.append(OxmlElement('w:rtl'))
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def is_rtl(text):
    return len(PERSIAN.findall(text)) >= len(LATIN.findall(text)) * 0.3


def add_par(doc, text, size=12, bold=False, align=None, before=0, after=6, line=1.5, keep=False, indent_right=None, style=None):
    text = text.replace('*', '')
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    rtl = is_rtl(text)
    set_bidi(p, rtl)
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), line
    if keep:
        pf.keep_with_next = True
    if indent_right is not None:
        pf.right_indent = Cm(indent_right) if rtl else None
        if not rtl:
            pf.left_indent = Cm(indent_right)
    p.alignment = align if align is not None else (WD_ALIGN_PARAGRAPH.JUSTIFY if rtl else WD_ALIGN_PARAGRAPH.LEFT)
    style_run(p.add_run(text), size=size, bold=bold, rtl=rtl, color='000000' if style else None)
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def add_table(doc, rows):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = 'Table Grid'
    tblPr = t._tbl.tblPr
    tblPr.append(OxmlElement('w:bidiVisual'))
    for i, r in enumerate(rows):
        for j in range(ncol):
            txt = r[j] if j < len(r) else ''
            cell = t.cell(i, j)
            p = cell.paragraphs[0]
            rtl = is_rtl(txt) or not LATIN.search(txt)
            set_bidi(p, rtl)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if rtl else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.15
            style_run(p.add_run(txt), size=10, bold=(i == 0), rtl=rtl)
            if i == 0:
                shade(cell, 'D9E1F2')
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_page_number(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for kind, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if kind:
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), kind)
        else:
            el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = txt
        run._r.append(el)


def build(src, out):
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin = sec.right_margin = Cm(2.5); sec.top_margin = sec.bottom_margin = Cm(2.5)
    sec._sectPr.append(OxmlElement('w:bidi'))
    add_page_number(sec)
    normal = doc.styles['Normal']; normal.font.name = LAT_FONT; normal.font.size = Pt(12)
    blocks = [b for b in open(src, encoding='utf8').read().split('\n\n') if b.strip()]
    first = True
    for b in blocks:
        b = b.strip()
        lines = b.split('\n')
        if all(l.startswith('|') for l in lines):
            add_table(doc, [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines]); continue
        if b.startswith('H1: '):
            add_par(doc, b[4:], size=18 if first else 16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=12, after=10, keep=True, style='Heading 1')
            first = False; continue
        if b.startswith('H2: '):
            add_par(doc, b[4:], size=14, bold=True, before=14, after=6, keep=True, style='Heading 2'); continue
        if b.startswith('H3: '):
            add_par(doc, b[4:], size=12.5, bold=True, before=10, after=4, keep=True, style='Heading 3'); continue
        if b.startswith('IMG: '):
            path, cap = [t.strip() for t in b[5:].split('|', 1)]
            doc.add_picture(path, width=Cm(15)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_par(doc, cap, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=10); continue
        if b.startswith('SUB: '):
            add_par(doc, b[5:], size=13, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, after=10); continue
        if b.startswith('- '):
            for l in lines:
                add_par(doc, '• ' + l[2:].strip(), after=3, indent_right=0.6)
            continue
        add_par(doc, ' '.join(lines))
    doc.save(out)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
    print('built', sys.argv[2])
