# convert ASCII digits to Persian outside citations, URLs, figure paths and Latin tokens; fill refs; check numbers vs English source
import re,sys
fa_md,en_md=sys.argv[1],sys.argv[2]
t=open(fa_md).read(); en=open(en_md).read()
refs=en.split('\n## References\n',1)[1].strip()
body=t.split('\n## منابع')[0].translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')).replace('٫','.')
P='۰۱۲۳۴۵۶۷۸۹'
prot=[]
def keep(m): prot.append(m.group(0)); return '\x00'+chr(0xE000+len(prot)-1)+'\x00'
pat=[r'\]\([^)]*\)', r'https?://\S+', r'\((?=[^()]*[A-Za-z]{2,})(?=[^()]*\d{4})[^()]*\)', r'[A-Za-z][\w.\-]*\d[\w.\-]*', r'\d+[A-Za-z][\w]*', r'(?<=[A-Za-z]{2}) \(?\d{4}[a-z]?\)?', r'(?<=[A-Za-z]) \d{4}[a-z]?/\d{4}[a-z]?']
for p in pat: body=re.sub(p,keep,body)
body=re.sub(r'(\d)\.(\d)',r'\1٫\2',body)
body=body.translate(str.maketrans('0123456789',P))
for k in range(len(prot)-1,-1,-1): body=body.replace('\x00'+chr(0xE000+k)+'\x00',prot[k])
out=body.rstrip()+'\n\n## منابع\n\n'+refs+'\n'
open(fa_md,'w').write(out)
# check
from collections import Counter
norm=lambda s:s.translate(str.maketrans(P,'0123456789')).replace('٫','.').replace('−','-')
def nums(s):
    s=norm(s); return Counter(x.lstrip('-') for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',s))
a=nums(en.split('\n## References')[0]); b=nums(out.split('\n## منابع')[0])
print('missing in fa:',dict(a-b) or '-'); print('extra in fa:',dict(b-a) or '-')
ca=Counter(re.findall(r'[A-Z][A-Za-z\'’-]+(?: et al\.)?,? \(?\d{4}',en.split('\n## References')[0]))
cb=Counter(re.findall(r'[A-Z][A-Za-z\'’-]+(?: et al\.)?,? \(?\d{4}',out.split('\n## منابع')[0]))
print('cits missing:',dict(ca-cb) or '-'); print('cits extra:',dict(cb-ca) or '-')
