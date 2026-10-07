import re, sys
def strip(s):
    # remove pandoc span wrappers, marks, escapes
    for _ in range(4):
        s = re.sub(r'\[([^\[\]]*)\]\{[^}]*\}', r'\1', s)
    s = s.replace('\\', '').replace('[??]', '??')
    return s.strip()
num_re = re.compile(r'^([۰-۹0-9]+(?:[.\-][۰-۹0-9]+)*)[.\-]?\s')
def level(t):
    m = num_re.match(t)
    if not m: return 1
    seps = len(re.findall(r'[.\-]', m.group(1)))
    return min(3, seps + 1)
out = []
for line in open(sys.argv[1], encoding='utf8'):
    line = line.rstrip('\n')
    if not line.strip(): continue
    if line.startswith('|'):
        if re.match(r'^\|[\s\-:|]+\|$', line): continue
        cells = [strip(c).replace('**', '') for c in line.strip().strip('|').split('|')]
        out.append('| ' + ' | '.join(cells) + ' |'); continue
    t = strip(line)
    if re.match(r'^\*\*.*\*\*$', t) and t.count('**') == 2:
        h = t.strip('*').strip()
        out.append(f'H{level(h)}: {h}'); continue
    if re.match(r'^(-|•|\*)\s+', t):
        out.append('- ' + re.sub(r'^(-|•|\*)\s+', '', t).replace('**', '')); continue
    if t.startswith('•'):
        out.append('- ' + t[1:].strip()); continue
    out.append(t.replace('**', ''))
open(sys.argv[2], 'w', encoding='utf8').write('\n\n'.join(out) + '\n')
