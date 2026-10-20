"""Assemble the full thesis as one Word file following the University of Tehran guide (ویرایش آبان ۱۴۰۳).

Order: Persian title page, بسم‌الله, originality pledge, AI-use statement, dedication, acknowledgements,
Persian abstract | TOC, list of tables, list of figures (abjad page letters) | chapters 1-6 (decimal pages from 1,
each chapter opens on its own title page without a printed number) | references | appendices A-C | glossary |
English abstract | English title page.

Fonts: B Nazanin (body 14, chapter titles 18 bold, sections 16 bold, subsections 15 bold), Times New Roman 12 for
Latin. Margins: right 3.5, left 2.5, top 3, bottom 2.5 cm. Line spacing 1 cm. First paragraph after a heading has
no indent, the others 1 cm. Table captions above tables, figure captions below figures.

Usage: python build_thesis.py OUT.docx
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

SRC = Path(__file__).resolve().parent
FA, LAT = 'B Nazanin', 'Times New Roman'
LATIN = re.compile(r'[A-Za-z]')
PERSIAN = re.compile(r'[؀-ۿ]')
LINE = Pt(28.35)  # 1 cm

TITLE_FA = ('آزمون تجربی یک بازسازی محدود از استانداردسازی در نقد صنعت فرهنگ آدورنو: '
            'استانداردسازی بصری و همگرایی نگاه در موزیک‌ویدئوهای کی‌پاپ')
TITLE_EN = ('An Empirical Test of a Limited Reconstruction of Standardization in Adorno\'s Critique of the '
            'Culture Industry: Visual Standardization and Gaze Convergence in K-pop Music Videos')
CHAPTERS = ['ch1_new.txt', 'ch2_new.txt', 'ch3_new.txt', 'ch4_new.txt', 'ch5_new.txt', 'ch6_new.txt']


# ---------------------------------------------------------------- low-level helpers
def is_rtl(text):
    return len(PERSIAN.findall(text)) >= len(LATIN.findall(text)) * 0.3 and bool(PERSIAN.search(text))


def set_bidi(p, rtl):
    pPr = p._p.get_or_add_pPr()
    for old in pPr.findall(qn('w:bidi')):
        pPr.remove(old)
    if rtl:
        pPr.insert(0, OxmlElement('w:bidi'))


def style_run(run, cs=14, lat=12, bold=False, rtl=True, italic=False):
    run.font.name = LAT
    run.font.size = Pt(lat)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts'); rPr.insert(0, rFonts)
    for k, v in (('w:ascii', LAT), ('w:hAnsi', LAT), ('w:cs', FA), ('w:eastAsia', LAT)):
        rFonts.set(qn(k), v)
    for tag in ('w:bCs', 'w:iCs', 'w:szCs', 'w:rtl', 'w:lang'):
        for old in rPr.findall(qn(tag)):
            rPr.remove(old)
    if bold:
        rPr.append(OxmlElement('w:bCs'))
    if italic:
        rPr.append(OxmlElement('w:iCs'))
    szCs = OxmlElement('w:szCs'); szCs.set(qn('w:val'), str(int(cs * 2))); rPr.append(szCs)
    if rtl:
        rPr.append(OxmlElement('w:rtl'))
    lang = OxmlElement('w:lang'); lang.set(qn('w:val'), 'en-US'); lang.set(qn('w:bidi'), 'fa-IR'); rPr.append(lang)


# ---- footnotes: write {{FN: text}} anywhere in body text ----
from docx.opc.part import Part as _Part
from docx.opc.packuri import PackURI as _PackURI
from docx.oxml import parse_xml as _parse_xml
_W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
_FN = {'part': None, 'el': None, 'n': 0}

def _fn_part(dp):
    if _FN['part'] is not None and _FN.get('dp') is dp:
        return _FN['el']
    xml = ('<w:footnotes xmlns:w="%s"><w:footnote w:type="separator" w:id="-1"><w:p><w:r><w:separator/></w:r></w:p></w:footnote>'
           '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:r><w:continuationSeparator/></w:r></w:p></w:footnote></w:footnotes>') % _W
    part = _Part(_PackURI('/word/footnotes.xml'), 'application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml', xml.encode('utf-8'), dp.package)
    dp.relate_to(part, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes')
    _FN.update(part=part, dp=dp, el=_parse_xml(xml), n=0)
    return _FN['el']

def _fn_flush():
    if _FN['part'] is not None:
        from lxml import etree
        _FN['part']._blob = etree.tostring(_FN['el'], xml_declaration=True, encoding='UTF-8', standalone=True)

def add_footnote(p, text, rtl=True):
    el = _fn_part(p.part)
    _FN['n'] += 1; i = _FN['n']
    bidi = '<w:bidi/>' if rtl else ''
    rt = '<w:rtl/>' if rtl else ''
    from xml.sax.saxutils import escape
    fn = _parse_xml(('<w:footnote xmlns:w="%s" w:id="%d"><w:p><w:pPr>%s<w:jc w:val="both"/></w:pPr>'
        '<w:r><w:rPr><w:vertAlign w:val="superscript"/>%s</w:rPr><w:footnoteRef/></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="B Nazanin"/>%s<w:sz w:val="20"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve"> %s</w:t></w:r></w:p></w:footnote>')
        % (_W, i, bidi, rt, rt, escape(text)))
    el.append(fn)
    r = _parse_xml('<w:r xmlns:w="%s"><w:rPr><w:vertAlign w:val="superscript"/>%s</w:rPr><w:footnoteReference w:id="%d"/></w:r>' % (_W, rt, i))
    p._p.append(r)


def add_runs(p, text, cs=14, lat=12, bold=False, rtl=True):
    """Text with *italic* spans (APA titles) rendered as italic; everything else plain."""
    if '{{FN:' in text:
        for seg in re.split(r'(\{\{FN:.*?\}\})', text):
            if seg.startswith('{{FN:'):
                add_footnote(p, seg[5:-2].strip(), rtl)
            elif seg:
                add_runs(p, seg, cs, lat, bold, rtl)
        return
    parts = re.split(r'(\*[^*]+\*)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('*') and part.endswith('*') and len(part) > 2:
            style_run(p.add_run(part[1:-1]), cs, lat, bold, rtl, italic=True)
        else:
            style_run(p.add_run(part.replace('*', '')), cs, lat, bold, rtl)


def para(doc, text, cs=14, lat=12, bold=False, align=None, before=0, after=0, indent=True, keep=False,
         style=None, rtl=None, line=LINE, hanging=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    rtl = is_rtl(text) if rtl is None else rtl
    set_bidi(p, rtl)
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    if line is not None:
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.line_spacing = line
    if keep:
        pf.keep_with_next = True
    if indent:
        pf.first_line_indent = Cm(1)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
        if rtl:
            pf.right_indent = Cm(hanging)
        else:
            pf.left_indent = Cm(hanging)
    if align is None:
        align = WD_ALIGN_PARAGRAPH.JUSTIFY if rtl else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.alignment = align
    add_runs(p, text, cs, lat, bold, rtl)
    return p


def page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)
    return p


def field(paragraph, instr, placeholder=''):
    """Complex field; Word recalculates it when fields are updated (F9 / on open)."""
    def fc(kind):
        r = paragraph.add_run(); el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), kind)
        if kind == 'begin':
            el.set(qn('w:dirty'), 'true')
        r._r.append(el); return r
    fc('begin')
    r = paragraph.add_run(); it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    r._r.append(it)
    fc('separate')
    r = paragraph.add_run(placeholder); style_run(r, 12, 11)
    fc('end')


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def add_table(doc, rows, rtl_table=True):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = 'Table Grid'
    if rtl_table:
        t._tbl.tblPr.append(OxmlElement('w:bidiVisual'))
    # repeat header row on each page
    trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); trPr.append(h)
    for i, r in enumerate(rows):
        for j in range(ncol):
            txt = r[j] if j < len(r) else ''
            cell = t.cell(i, j)
            p = cell.paragraphs[0]
            rtl = is_rtl(txt) or not LATIN.search(txt)
            set_bidi(p, rtl)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else (WD_ALIGN_PARAGRAPH.RIGHT if rtl else WD_ALIGN_PARAGRAPH.LEFT)
            pf = p.paragraph_format
            pf.space_after = Pt(0); pf.space_before = Pt(0); pf.line_spacing = 1.0
            add_runs(p, txt, cs=11, lat=10, bold=(i == 0), rtl=rtl)
            if i == 0:
                shade(cell, 'E7E6E6')
    # column widths in proportion to content (text width 15 cm)
    lens = [max(len(r[j]) if j < len(r) else 0 for r in rows) for j in range(ncol)]
    wts = [min(max(L, 6), 70) ** 0.8 for L in lens]
    tot = sum(wts)
    t.autofit = False
    for j in range(ncol):
        w = Cm(15.0 * wts[j] / tot)
        for i in range(len(rows)):
            t.cell(i, j).width = w
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(4)
    sp.paragraph_format.line_spacing = 1.0
    return t


def set_styles(doc):
    st = doc.styles
    normal = st['Normal']; normal.font.name = LAT; normal.font.size = Pt(12)
    rpr = normal.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    rf.set(qn('w:cs'), FA); rf.set(qn('w:ascii'), LAT); rf.set(qn('w:hAnsi'), LAT)
    for name, size in (('Heading 1', 18), ('Heading 2', 16), ('Heading 3', 15)):
        s = st[name]; s.font.size = Pt(size if name == 'Heading 1' else 13); s.font.bold = True
        s.font.color.rgb = RGBColor(0, 0, 0); s.font.name = LAT
        r = s.element.get_or_add_rPr()
        rf = r.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); r.insert(0, rf)
        for k in ('w:ascii', 'w:hAnsi'):
            rf.set(qn(k), LAT)
        rf.set(qn('w:cs'), FA)
        for k in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
            if rf.get(qn(k)) is not None:
                del rf.attrib[qn(k)]
        sz = OxmlElement('w:szCs'); sz.set(qn('w:val'), str(size * 2)); r.append(sz)
    from docx.enum.style import WD_STYLE_TYPE
    for name in ('Table Caption', 'Figure Caption'):
        s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH); s.base_style = st['Normal']
    # TOC entry styles: B Nazanin
    for lvl in (1, 2, 3):
        try:
            s = st['TOC %d' % lvl]
        except KeyError:
            s = st.add_style('TOC %d' % lvl, WD_STYLE_TYPE.PARAGRAPH)
        s.font.size = Pt(12)


# ---------------------------------------------------------------- sections and page numbers
def sect_setup(sec, rtl=True):
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.right_margin, sec.left_margin = Cm(3.5), Cm(2.5)
    sec.top_margin, sec.bottom_margin = Cm(3), Cm(2.5)
    sec.footer_distance = Cm(1.2)
    sp = sec._sectPr
    for old in sp.findall(qn('w:bidi')):
        sp.remove(old)
    if rtl:
        sp.append(OxmlElement('w:bidi'))


def pg_num(sec, fmt=None, start=None):
    sp = sec._sectPr
    for old in sp.findall(qn('w:pgNumType')):
        sp.remove(old)
    el = OxmlElement('w:pgNumType')
    if fmt:
        el.set(qn('w:fmt'), fmt)
    if start is not None:
        el.set(qn('w:start'), str(start))
    sp.append(el)


def footer_number(sec, show=True, first_page_blank=False):
    sec.footer.is_linked_to_previous = False
    p = sec.footer.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    if show:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_bidi(p, True)
        field(p, 'PAGE', '۱')
        for r in p.runs:
            style_run(r, 14, 12)
    sec.different_first_page_header_footer = first_page_blank
    if first_page_blank:
        sec.first_page_footer.is_linked_to_previous = False
    sec.header.is_linked_to_previous = False


def new_section(doc, rtl=True):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sect_setup(sec, rtl)
    return sec


# ---------------------------------------------------------------- body renderer
CAP_TABLE = re.compile(r'^جدول [۰-۹الفبج]+-[۰-۹]+\.')


def render(doc, text, chapter_mode=False, drop_refs=True, heading_offset=0, ltr_body=False):
    """Render markup. heading_offset shifts H levels (appendix: H1 stays H1)."""
    blocks = [b.strip() for b in text.split('\n\n') if b.strip()]
    # merge consecutive table blocks (some chapters separate rows with blank lines)
    merged = []
    for b in blocks:
        if all(l.startswith('|') for l in b.split('\n')) and merged and all(l.startswith('|') for l in merged[-1].split('\n')):
            merged[-1] += '\n' + b
        else:
            merged.append(b)
    after_heading = True
    i = 0
    while i < len(merged):
        b = merged[i]
        lines = b.split('\n')
        if drop_refs and b.startswith('H1: منابع'):
            break
        if all(l.startswith('|') for l in lines):
            add_table(doc, [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines], rtl_table=not ltr_body)
            after_heading = True; i += 1; continue
        if b.startswith('H1: '):
            p = para(doc, b[4:], cs=18, lat=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=18,
                     indent=False, keep=True, style='Heading 1')
            after_heading = True; i += 1; continue
        if b.startswith('H2: '):
            para(doc, b[4:], cs=16, lat=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT if is_rtl(b) else WD_ALIGN_PARAGRAPH.LEFT,
                 before=14, after=4, indent=False, keep=True, style='Heading 2')
            after_heading = True; i += 1; continue
        if b.startswith('H3: '):
            para(doc, b[4:], cs=15, lat=12, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT if is_rtl(b) else WD_ALIGN_PARAGRAPH.LEFT,
                 before=10, after=2, indent=False, keep=True, style='Heading 3')
            after_heading = True; i += 1; continue
        if b.startswith('IMG: '):
            path, cap = [t.strip() for t in b[5:].split('|', 1)]
            doc.add_picture(path, width=Cm(15))
            pic = doc.paragraphs[-1]; pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pic.paragraph_format.keep_with_next = True; set_bidi(pic, True)
            caption(doc, cap, 'Figure Caption')
            after_heading = True; i += 1; continue
        if b.startswith('SUB: '):
            para(doc, b[5:], cs=14, lat=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=10, indent=False)
            after_heading = True; i += 1; continue
        if CAP_TABLE.match(b) and i + 1 < len(merged) and merged[i + 1].startswith('|'):
            caption(doc, b, 'Table Caption')
            i += 1; continue
        if b.startswith('- '):
            for l in lines:
                para(doc, '• ' + l[2:].strip(), indent=False, hanging=0.6)
            after_heading = True; i += 1; continue
        para(doc, ' '.join(lines), indent=not after_heading)
        after_heading = False
        i += 1


def caption(doc, text, style):
    """Caption: 'جدول ۴-۱.' bold 15 + title 14, centred; table captions keep with the table."""
    p = doc.add_paragraph(style=style)
    set_bidi(p, True)
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY; pf.line_spacing = LINE
    pf.space_before = Pt(6 if style == 'Table Caption' else 2); pf.space_after = Pt(4 if style == 'Table Caption' else 10)
    pf.keep_with_next = style == 'Table Caption'
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    m = re.match(r'^((?:جدول|شکل) [۰-۹الفبج]+-[۰-۹]+\.)\s*(.*)$', text)
    if m:
        add_runs(p, m.group(1) + ' ', cs=15, lat=12, bold=True)
        add_runs(p, m.group(2), cs=14, lat=12)
    else:
        add_runs(p, text, cs=14, lat=12)


# ---------------------------------------------------------------- front and back matter
def centred(doc, text, cs=14, lat=12, bold=False, before=0, after=0, rtl=True):
    return para(doc, text, cs=cs, lat=lat, bold=bold, align=WD_ALIGN_PARAGRAPH.CENTER, before=before, after=after,
                indent=False, rtl=rtl)


def front_title(doc, text, rtl=True):
    return para(doc, text, cs=18, lat=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=18, indent=False, rtl=rtl)


def title_page_fa(doc):
    centred(doc, '[نشان دانشگاه تهران]', before=0, after=6)
    centred(doc, 'دانشگاه تهران', bold=True)
    centred(doc, 'دانشکدگان ........', bold=True)
    centred(doc, 'دانشکده ........', bold=True, after=24)
    centred(doc, 'رساله برای دریافت درجه دکتری تخصصی PhD')
    centred(doc, 'رشته جامعه‌شناسی، گرایش ........', after=24)
    centred(doc, TITLE_FA, cs=18, lat=14, bold=True, after=24)
    centred(doc, 'نگارنده'); centred(doc, '........', after=12)
    centred(doc, 'استاد (اساتید) راهنما'); centred(doc, '........'); centred(doc, '........', after=12)
    centred(doc, 'استاد (اساتید) مشاور'); centred(doc, '........'); centred(doc, '........', after=24)
    centred(doc, '........ ۱۴۰۵')


def pledge(doc):
    centred(doc, '[نشان دانشگاه تهران]', after=4)
    centred(doc, 'بسمه تعالی', bold=True, after=24)
    front_title(doc, 'تعهدنامه اصالت اثر')
    para(doc, 'اینجانب ........ گواهی و تعهد می‌دهم که مطالب مندرج در این رساله، حاصل کار پژوهشی اینجانب است و به '
              'دستاوردهای پژوهشی دیگران که در این پژوهش از آن‌ها استفاده شده، مطابق مقررات و اصول مرتبط با درج منابع و '
              'مأخذ، ارجاع داده‌ام. این رساله قبلاً برای دریافت هیچ مدرک تحصیلی دیگری ارائه نشده است. ضمن پایبندی به '
              'رعایت مقررات و اصول اخلاق در پژوهش، می‌پذیرم که در هر زمانی، خلاف این گواهی اثبات شود، دانشگاه تهران '
              'حق دارد مدرک تحصیلی صادرشده را از درجه اعتبار ساقط نماید.', indent=False)
    para(doc, 'کلیه حقوق مادی و معنوی این اثر متعلق به دانشگاه تهران است.', indent=False, after=24)
    for t in ('نام و نام خانوادگی دانشجو:', 'امضاء:', 'تاریخ:'):
        para(doc, t, indent=False, align=WD_ALIGN_PARAGRAPH.RIGHT)


def ai_statement(doc):
    front_title(doc, 'بیانیه استفاده از ابزارهای هوش مصنوعی')
    para(doc, 'در تدوین این رساله از دستیار هوش مصنوعی Claude (شرکت Anthropic) استفاده شده است. این استفاده در سه '
              'زمینه بود: ویرایش و بازنویسی نثر فصل‌ها و تهیه پیش‌نویس بخش‌هایی از متن بر پایه یادداشت‌ها، منابع، داده‌ها '
              'و دستورهای پژوهشگر؛ نوشتن و اشکال‌زدایی کد نوتبوک‌های تحلیل و صفحه آزمون برخط ردیابی چشم؛ و تنظیم '
              'جدول‌ها، شکل‌ها و قالب نهایی رساله.', indent=False)
    para(doc, 'طرح پژوهش، تصمیم‌های روش‌شناختی و پیش‌ثبت، گردآوری داده، اجرای نوتبوک‌ها روی داده و داوری درباره نتایج '
              'و تفسیرها بر عهده پژوهشگر بوده است. پژوهشگر متن و کد را بازبینی کرده و مسئولیت همه محتوای رساله را '
              'می‌پذیرد. هیچ داده یا نتیجه‌ای با ابزار هوش مصنوعی ساخته نشده است.')


def placeholder_page(doc, title, text):
    front_title(doc, title)
    para(doc, text, indent=False, align=WD_ALIGN_PARAGRAPH.CENTER)


def abstract_fa(doc):
    front_title(doc, 'چکیده')
    body, kw = open(SRC / 'final' / 'abstract_fa.txt', encoding='utf8').read().strip().split('\n\n')
    para(doc, body, cs=13, lat=11, indent=False, line=Pt(21))
    p = para(doc, '', indent=False, before=8)
    k, v = kw.split(':', 1)
    add_runs(p, k + ':', cs=13, lat=11, bold=True); add_runs(p, v, cs=13, lat=11)


def toc_page(doc, title, instr):
    front_title(doc, title)
    p = doc.add_paragraph(); set_bidi(p, True)
    field(p, instr, 'برای ساختن این فهرست، در Word همه متن را برگزینید (Ctrl+A) و کلید F9 را بزنید.')


def chapter_title_page(doc, label, title):
    sp = doc.add_paragraph(); sp.paragraph_format.space_before = Pt(220); set_bidi(sp, True)
    para(doc, label, cs=22, lat=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=12)
    para(doc, title, cs=20, lat=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, style='Heading 1')
    page_break(doc)


def english_abstract(doc):
    para(doc, 'Abstract', cs=16, lat=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=18,
         rtl=False, style='Heading 1')
    body, kw = open(SRC / 'final' / 'abstract_en.txt', encoding='utf8').read().strip().split('\n\n')
    para(doc, body, cs=12, lat=12, indent=False, rtl=False, line=Pt(18.5))
    p = para(doc, '', indent=False, rtl=False, before=8)
    k, v = kw.split(':', 1)
    add_runs(p, k + ':', cs=12, lat=12, bold=True, rtl=False); add_runs(p, v, cs=12, lat=12, rtl=False)


def english_title(doc):
    def c(t, size=12, bold=False, after=0):
        para(doc, t, cs=size, lat=size, bold=bold, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, rtl=False, after=after)
    c('[University of Tehran logo]', after=6)
    c('University of Tehran'); c('College of ........'); c('Faculty of ........', after=28)
    c('A Thesis Submitted for the Degree of Doctor of Philosophy in Sociology (........)', after=28)
    c(TITLE_EN, size=14, bold=True, after=28)
    c('by'); c('........', after=16)
    c('Supervisor(s)'); c('........'); c('........', after=16)
    c('Advisor(s)'); c('........'); c('........', after=28)
    c('........ 2026')


# ---------------------------------------------------------------- appendix sources
def appendix_a():
    t = open(SRC / 'coding_manual_v4.txt', encoding='utf8').read()
    blocks = [b.strip() for b in t.split('\n\n') if b.strip()]
    out = ['H1: پیوست الف: دفترچه کد تحلیل محتوا',
           'این پیوست متن کامل راهنمای کدگذاری نسخه ۴ است که همراه با برگه کدگذاری به دو کدگذار داده شد '
           '(روش در ۳-۶ و نتایج در ۴-۳-۲ تا ۴-۳-۴). کدگذاران نمره شاخص ویدئوها و دلیل انتخابشان را نمی‌دانستند.']
    fa = '۰۱۲۳۴۵۶۷۸۹'
    sec, tab, last_h = 0, 0, ''
    for b in blocks:
        if b.startswith('H1: '):
            continue
        if b.startswith('SUB: '):
            out.append(b[5:]); continue
        m = re.match(r'H2: [۰-۹]+\. (.*)', b)
        if m:
            sec += 1; last_h = m.group(1)
            out.append('H2: الف-%s %s' % (fa[sec], last_h)); continue
        if b.startswith('|'):
            tab += 1
            out.append('جدول الف-%s. %s' % (''.join(fa[int(d)] for d in str(tab)), last_h))
        out.append(b)
    return '\n\n'.join(out)


def appendix_b():
    t = open(SRC / 'osf_prereg.txt', encoding='utf8').read()
    blocks = [b.strip() for b in t.split('\n\n') if b.strip()]
    out = ['H1: پیوست ب: پیش‌ثبت OSF',
           'این پیوست متن پیش‌ثبت مطالعه ردیابی چشم را به همان زبان انگلیسی ثبت‌شده می‌آورد. پیش‌ثبت در ۲۱ مهر ۱۴۰۵ '
           '(۱۳ اکتبر ۲۰۲۶)، پیش از نخستین مشارکت‌کننده، در OSF Registries ثبت شد (https://osf.io/hr6x5). '
           'شماره بندهای این متن همان شماره‌هایی است که فصل‌های سوم و پنجم به آن‌ها ارجاع می‌دهند (برای نمونه بند ۵.۶ '
           'قاعده‌های حذف و بند ۵.۸ ماتریس تفسیر). جای نام نگارنده در متن ثبت‌شده خالی مانده بود.']
    caps = iter(['هشت قطعه کی‌پاپ و شاخص قطعه (z میان قطعه‌ها)', 'دوازده قطعه در مقیاس مشترک شاخص',
                 'ماتریس تفسیر نتیجه‌های ممکن (بند ۵.۸)', 'جدول ثبت‌شده', 'جدول ثبت‌شده'])
    fa = '۰۱۲۳۴۵۶۷۸۹'; tab = 0
    for b in blocks:
        if b.startswith('H1: '):
            continue
        if b.startswith('SUB: '):
            out.append('SUB: ' + b[5:]); continue
        if b.startswith('H2: '):
            out.append('H3: ' + b[4:]); continue
        if b.startswith('H3: '):
            out.append('H4: ' + b[4:]); continue
        if b.startswith('|'):
            tab += 1
            out.append('جدول ب-%s. %s' % (fa[tab], next(caps)))
        out.append(b)
    return '\n\n'.join(out)


def render_ltr_block(doc, text):
    """Appendix B body: English, left-to-right; H3/H4 as small headings; tables LTR."""
    blocks = [b.strip() for b in text.split('\n\n') if b.strip()]
    i = 0
    while i < len(blocks):
        b = blocks[i]
        lines = b.split('\n')
        if b.startswith('H1: '):
            para(doc, b[4:], cs=18, lat=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=18, indent=False,
                 keep=True, style='Heading 1')
        elif b.startswith('SUB: '):
            para(doc, b[5:], cs=13, lat=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=8, indent=False, rtl=False)
        elif b.startswith('H3: '):
            para(doc, b[4:], cs=13, lat=13, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, before=12, after=2, indent=False,
                 keep=True, rtl=False, style='Heading 2')
        elif b.startswith('H4: '):
            para(doc, b[4:], cs=12, lat=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, before=6, after=0, indent=False,
                 keep=True, rtl=False)
        elif all(l.startswith('|') for l in lines):
            add_table(doc, [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines], rtl_table=False)
        elif CAP_TABLE.match(b):
            caption(doc, b, 'Table Caption')
        elif b.startswith('- '):
            for l in lines:
                para(doc, '• ' + l[2:].strip(), cs=12, lat=11, indent=False, rtl=False, line=Pt(18), hanging=0.6)
        else:
            rtl = is_rtl(b)
            para(doc, ' '.join(lines), cs=14 if rtl else 12, lat=12 if rtl else 11, indent=False, rtl=rtl,
                 line=LINE if rtl else Pt(18), after=0 if rtl else 4)
        i += 1



# ---------------------------------------------------------------- schema order (Word rejects out-of-order children)
ORDER = {
    'rPr': 'rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em lang eastAsianLayout specVanish oMath'.split(),
    'pPr': 'pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange'.split(),
    'sectPr': 'headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter docGrid printerSettings sectPrChange'.split(),
    'tblPr': 'tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription'.split(),
}


def fix_order(root):
    W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    for name, order in ORDER.items():
        idx = {t: i for i, t in enumerate(order)}
        for el in root.iter(W + name):
            kids = list(el)
            if not kids:
                continue
            def key(k):
                tag = k.tag.split('}')[-1] if isinstance(k.tag, str) else ''
                return idx.get(tag, len(order))
            srt = sorted(kids, key=key)  # stable
            if srt != kids:
                for k in kids:
                    el.remove(k)
                for k in srt:
                    el.append(k)


def settings_update_fields(doc):
    W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    s = doc.settings.element
    for old in s.findall(W + 'updateFields'):
        s.remove(old)
    upd = OxmlElement('w:updateFields'); upd.set(qn('w:val'), 'true')
    after = 'hdrShapeDefaults footnotePr endnotePr compat docVars rsids mathPr attachedSchema themeFontLang clrSchemeMapping doNotIncludeSubdocsInStats doNotAutoCompressPictures forceUpgrade captions readModeInkLockDown smartTagType schemaLibrary shapeDefaults doNotEmbedSmartTags decimalSymbol listSeparator'.split()
    for k in s:
        if isinstance(k.tag, str) and k.tag.split('}')[-1] in after:
            k.addprevious(upd); return
    s.append(upd)


# ---------------------------------------------------------------- build
def build(out):
    doc = Document()
    set_styles(doc)
    sec = doc.sections[0]; sect_setup(sec); footer_number(sec, show=False)

    # 1. front pages without numbers
    title_page_fa(doc); page_break(doc)
    for _ in range(10):
        doc.add_paragraph()
    centred(doc, 'بسم الله الرحمن الرحیم', cs=26, lat=18, bold=True); page_break(doc)
    pledge(doc); page_break(doc)
    ai_statement(doc); page_break(doc)
    placeholder_page(doc, 'تقدیم', '[متن تقدیم به انتخاب نگارنده]'); page_break(doc)
    placeholder_page(doc, 'سپاسگزاری', '[متن سپاسگزاری به انتخاب نگارنده]'); page_break(doc)
    abstract_fa(doc)

    # 2. contents and lists, abjad page letters
    sec = new_section(doc); pg_num(sec, 'arabicAbjad', 1); footer_number(sec, show=True)
    toc_page(doc, 'فهرست مطالب', 'TOC \\o "1-3" \\h \\z \\u'); page_break(doc)
    toc_page(doc, 'فهرست جدول‌ها', 'TOC \\h \\z \\t "Table Caption,1"'); page_break(doc)
    toc_page(doc, 'فهرست شکل‌ها', 'TOC \\h \\z \\t "Figure Caption,1"')

    # 3. chapters: decimal pages from 1; title page of each chapter without a printed number
    for k, f in enumerate(CHAPTERS):
        text = open(SRC / f, encoding='utf8').read()
        blocks = [b.strip() for b in text.split('\n\n') if b.strip()]
        label, title = blocks[0][4:], blocks[1][4:]
        assert blocks[0].startswith('H1: فصل') and blocks[1].startswith('H1: '), f
        body = '\n\n'.join(b for b in blocks[2:] if not b.startswith('عنوان پژوهش:'))
        sec = new_section(doc); pg_num(sec, 'decimal', 1 if k == 0 else None); footer_number(sec, True, True)
        chapter_title_page(doc, label, title)
        render(doc, body)

    # 4. references
    sec = new_section(doc); pg_num(sec, 'decimal'); footer_number(sec, True, True)
    refs = [b.strip() for b in open(SRC / 'refs_new.txt', encoding='utf8').read().split('\n\n') if b.strip()]
    for b in refs:
        if b.startswith('H1: '):
            para(doc, b[4:], cs=18, lat=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=18, indent=False,
                 keep=True, style='Heading 1')
        elif b.startswith('H2: '):
            para(doc, b[4:], cs=16, lat=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=12, after=6,
                 indent=False, keep=True, style='Heading 2')
        else:
            rtl = is_rtl(b)
            para(doc, b, cs=13 if rtl else 12, lat=12, indent=False, rtl=rtl, hanging=1.0,
                 line=LINE if rtl else Pt(20), after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

    # 5. appendices
    sec = new_section(doc); pg_num(sec, 'decimal'); footer_number(sec, True, True)
    render(doc, appendix_a(), drop_refs=False)
    sec = new_section(doc); pg_num(sec, 'decimal'); footer_number(sec, True, True)
    render_ltr_block(doc, appendix_b())
    sec = new_section(doc); pg_num(sec, 'decimal'); footer_number(sec, True, True)
    render(doc, open(SRC / 'final' / 'appendix_c.txt', encoding='utf8').read(), drop_refs=False)

    # 6. glossary
    sec = new_section(doc); pg_num(sec, 'decimal'); footer_number(sec, True, True)
    render(doc, open(SRC / 'final' / 'glossary.txt', encoding='utf8').read(), drop_refs=False)

    # 7. English abstract (still numbered), English title page (last, no number)
    sec = new_section(doc, rtl=False); pg_num(sec, 'decimal'); footer_number(sec, True, False)
    english_abstract(doc)
    sec = new_section(doc, rtl=False); footer_number(sec, show=False)
    english_title(doc)

    settings_update_fields(doc)
    fix_order(doc.element.body)
    fix_order(doc.styles.element)
    for s in doc.sections:
        for part in (s.footer, s.first_page_footer, s.header):
            fix_order(part._element)
    _fn_flush()
    doc.save(out)
    print('built', out)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'Thesis_Final.docx')
