"""Fidelity check: numbers and citations in OLD that are missing in NEW; plus style counts."""
import re, sys, collections
old, new = [open(p, encoding='utf-8').read() for p in sys.argv[1:3]]
FA = str.maketrans('۰۱۲۳۴۵۶۷۸۹٫', '0123456789.')
def nums(t): return collections.Counter(re.findall(r'\d+(?:\.\d+)?', t.translate(FA).replace('−', '-')))
def cites(t): return collections.Counter(re.findall(r'[A-Z][A-Za-z\-\']+(?: et al\.| (?:&|and) [A-Z][A-Za-z\-]+)?,? (?:\d{4}[a-z]?|n\.d\.)', t))
for name, f in [('numbers', nums), ('citations', cites)]:
    o, n = f(old), f(new); miss = {k: o[k] - n[k] for k in o if o[k] > n[k]}
    print(f'{name}: old {sum(o.values())} new {sum(n.values())} | missing ({len(miss)}):', dict(list(miss.items())[:60]))
    add = {k: n[k] - o[k] for k in n if n[k] > o[k]}
    print(f'{name} added ({len(add)}):', dict(list(add.items())[:40]))
print('kasra', new.count('ِ'), '| dashes', len(re.findall(r' [–—] |ـ', new)), '| guillemets', new.count('«'), 'vs old', old.count('«'))
print('lines old/new', len(old.splitlines()), len(new.splitlines()), '| chars', len(old), len(new))
print('headings old', len(re.findall(r'^H[123]:', old, re.M)), 'new', len(re.findall(r'^H[123]:', new, re.M)))
