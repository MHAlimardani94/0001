import re,sys
p=sys.argv[1]; s=open(p).read()
body,_,refs=s.partition('H1: منابع')
blocks=[b for b in refs.split('\n\n') if re.match(r'\s*[A-Z]',b)]
orph=[]
for b in blocks:
    m=re.match(r'\s*([^,(]+?)[,(].*?\((\d{4})',b)
    if not m: continue
    sur=m.group(1).strip().split()[-1] if ' ' in m.group(1).strip() and not m.group(1).strip().startswith('Van') else m.group(1).strip()
    yr=m.group(2)
    if not re.search(re.escape(sur)+r'[^)]{0,80}'+yr, body): orph.append((sur,yr))
print('orphan refs:',orph)
cites=set(re.findall(r'([A-Z][A-Za-z\-]+)(?: et al\.| & [A-Z][A-Za-z\-]+)?,? (?:\d{4}/)?(\d{4})',body))
miss=[c for c in cites if not re.search(re.escape(c[0])+r'.{0,200}\('+c[1], refs)]
print('cited, not in list:',sorted(miss))
