# Build the full book: python3 tools/book.py  (needs BOOK_PDF)
import subprocess, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.environ['BOOK_PDF']
PB = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'
def part(t): return PB + f'# {t}\n'
def ch(n, a, b):
    md = open(f'{ROOT}/chapters/ch{n:02d}.md', encoding='utf-8').read()
    refs = subprocess.run(['python3', f'{ROOT}/tools/refs.py', PDF, str(a), str(b)], capture_output=True, text=True, check=True).stdout
    md = md.replace('REFS_PLACEHOLDER', refs)
    # chapter title -> level 1 kept; sections -> level 2 already
    return PB + md
R = {1:(18,31),2:(32,53),4:(74,93),5:(94,113),6:(114,135),7:(136,155),8:(156,169),9:(170,187),10:(188,203),
     11:(204,225),12:(226,241),13:(242,259),14:(260,287),15:(288,309),34:(664,687),35:(688,711)}
out = [open(f'{ROOT}/chapters/intro.md', encoding='utf-8').read()]
out.append(part('بخش نخست: گذشته، حال و آینده یادگیری ماشین در جامعه‌شناسی'))
for n in (1,2): out.append(ch(n,*R[n]))
out.append(part('بخش دوم: یادگیری ماشین به‌مثابه جعبه‌ابزار روش‌شناختی'))
for n in range(4,16): out.append(ch(n,*R[n]))
out.append(part('بخش سوم: یادگیری ماشین و نظریه جامعه‌شناختی'))
for n in (34,35): out.append(ch(n,*R[n]))
out.append(PB + open(f'{ROOT}/chapters/glossary.md', encoding='utf-8').read())
md = '\n\n'.join(out).replace('ِ', '')
tmp = f'{ROOT}/docx/_book.md'; open(tmp,'w',encoding='utf-8').write(md)
res = f'{ROOT}/docx/book_raw.docx'
subprocess.run(['pandoc', tmp, '-o', res, '--reference-doc', f'{ROOT}/tools/reference.docx', '--resource-path', f'{ROOT}/chapters',
    '--toc', '--toc-depth=1', '-M', 'toc-title=فهرست مطالب', '-M', 'dir=rtl', '-M', 'lang=fa-IR',
    '-M', 'title=یادگیری ماشین در روش تحقیق جامعه‌شناسی',
    '-M', 'subtitle=گزیده‌ای از دستنامه آکسفورد جامعه‌شناسی یادگیری ماشین',
    '-M', 'author=ویراستاران: کریستین بورخ و خوان پابلو پاردو گررا', '-M', 'date=ترجمه: ............'], check=True)
os.remove(tmp)
print(res)
