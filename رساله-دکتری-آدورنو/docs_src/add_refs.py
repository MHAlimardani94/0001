import sys, re
def add(path, refs):
    s = open(path, encoding='utf8').read()
    head, sep, tail = s.partition('H1: منابع')
    assert sep, 'no refs'
    blocks = tail.strip().split('\n\n')
    for r in refs:
        key = r.split('(')[0].strip().lower()
        if any(b.lower().startswith(key[:25]) for b in blocks): print('exists', key[:30]); continue
        pos = len(blocks)
        for i, b in enumerate(blocks):
            if re.match(r'[A-Za-z]', b) and b.lower() > r.lower():
                pos = i; break
        blocks.insert(pos, r)
    open(path, 'w', encoding='utf8').write(head + sep + '\n\n' + '\n\n'.join(blocks) + '\n')
    print('refs ok', path)
liang = 'Liang, V. W., Zhang, Y., Kwon, Y., Yeung, S., & Zou, J. (2022). Mind the gap: Understanding the modality gap in multi-modal contrastive representation learning. In Advances in Neural Information Processing Systems 35 (NeurIPS 2022).'
add('ch1_new.txt', [liang])
add('ch2_new.txt', [liang,
 'Jung, S. (2011). Korean masculinities and transcultural consumption: Yonsama, Rain, Oldboy, K-pop idols. Hong Kong University Press.',
 'Epstein, S., & Turnbull, J. (2014). Girls\' Generation? Gender, (dis)empowerment, and K-pop. In K. H. Kim & Y. Choe (Eds.), The Korean popular culture reader (pp. 314–336). Duke University Press.'])
