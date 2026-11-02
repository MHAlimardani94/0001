# 25) DO PARTS BELONG TO THEIR OWN VIDEO? K-pop vs Korean indie (Adorno: interchangeable parts vs parts bound to the whole)
#     Paste at the END of KPOP_Product_Analysis_v2_2 and run after cells 1-6, 8, 9, 9b, 10 and 11 (needs K, Ii, names, T, OUT).
#     Uses only choruses found BY EAR: 16 K-pop choruses (eye-tracking shortlist, written below) and the indie choruses
#     you filled in tables/indie_chorus_check.xlsx (column chorus_start). No machine chorus is used.
#     Writes tables/parts_kpop_indie.xlsx. Send me only that file.
import re, unicodedata
from scipy.stats import mannwhitneyu
rng = np.random.default_rng(25); R = {}
norm = lambda s: re.sub(r'[\s_\-]+', '', unicodedata.normalize('NFC', str(s))).lower()

def segs(rec):                                         # 8-second segments of one video, unit length, with their start times
    W = np.asarray(rec['W'], float); W = W / np.linalg.norm(W, axis=1, keepdims=True)
    st = np.asarray(rec.get('starts', np.arange(len(W)) * 4.0), float); return W, st
KP = {x: segs(K[x]) for x in names}; ID = {x: segs(Ii[x]) for x in Ii}
art_k = T.set_index('file_name').artist.reindex(names).to_dict()
art = {**{x: art_k[x] for x in names}, **{x: x.split(' - ')[0].split('_')[0].strip() for x in ID}}
ALL = {**{('kpop', x): v for x, v in KP.items()}, **{('indie', x): v for x, v in ID.items()}}

# (1) WHOLE VIDEO: own-video belonging = similarity of a segment to the rest of its OWN video (not adjacent, |gap| > 8 s)
#     minus its similarity to segments of all OTHER acts' videos (both corpora pooled, same reference for everybody).
pool = np.vstack([v[0] for v in ALL.values()]); pool_key = np.concatenate([[k] * len(v[0]) for k, v in ALL.items()], axis=0)
pool_art = np.array([art[k[1]] for k in pool_key])
rows = []
for (c, x), (W, st) in ALL.items():
    Sown = W @ W.T; far = np.abs(st[:, None] - st[None, :]) > 8; np.fill_diagonal(far, False)
    if far.sum() == 0: continue
    own = Sown[far].mean(); other = (W @ pool[pool_art != art[x]].T).mean()
    rows.append(dict(corpus=c, file_name=x, act=art[x], own_rest=own, other_acts=other, belonging=own - other, n_segments=len(W)))
B = pd.DataFrame(rows); R['video_belonging'] = B

def act_boot(df, col):                                  # act-level bootstrap of the K-pop minus indie difference
    gk, gi = [g for _, g in df[df.corpus == 'kpop'].groupby('act')], [g for _, g in df[df.corpus == 'indie'].groupby('act')]
    d = []
    for _ in range(2000):
        a = pd.concat([gk[i] for i in rng.integers(0, len(gk), len(gk))]); b = pd.concat([gi[i] for i in rng.integers(0, len(gi), len(gi))])
        d.append(a[col].mean() - b[col].mean())
    return np.percentile(d, [2.5, 97.5])
def cliff(a, b): a, b = np.asarray(a), np.asarray(b); return np.sign(a[:, None] - b[None, :]).mean()
def summary(df, col, label):
    k, i = df[df.corpus == 'kpop'][col], df[df.corpus == 'indie'][col]; lo, hi = act_boot(df, col)
    return dict(test=label, kpop_mean=k.mean(), indie_mean=i.mean(), kpop_minus_indie=k.mean() - i.mean(), ci_low_act_boot=lo, ci_high_act_boot=hi,
                cliff_delta=cliff(k, i), p_mannwhitney=mannwhitneyu(k, i)[1], n_kpop=len(k), n_indie=len(i))
S1 = [summary(B, 'belonging', 'whole video: own-rest minus other-acts similarity (higher = parts belong to their own video)'),
      summary(B, 'own_rest', 'whole video: similarity to own rest only (internal unity; also raised by one set/outfit)')]
#     control for the number of looks: K-pop videos change set/outfit more; residualize belonging on the video's own internal spread
B['spread'] = 1 - B['own_rest']
b_ = np.polyfit(B.spread, B.belonging, 1); B['belonging_adj'] = B.belonging - np.polyval(b_, B.spread)
S1.append(summary(B, 'belonging_adj', 'whole video: belonging adjusted for internal visual variety (sets/outfits)'))

# (2) CHORUS TO CHORUS (by ear only): is a chorus closer to the rest of its own video than to the OTHER choruses?
KCH = {'aespa 에스파  Supernova  MV_720p.mp4': 41, 'BABYMONSTER -  춤 (CHOOM)  M_V_720p.mp4': 67, 'NMIXX  O.O  M_V_720p.mp4': 63,
       'KISS OF LIFE (키스오브라이프)  Sticky  Official Music Video_720p.mp4': 53, 'NewJeans (뉴진스)  Super Shy  Official MV_720p.mp4': 66,
       'BABYMONSTER -  I LIKE IT  M_V_720p.mp4': 60, 'Stray Kids  神메뉴(God s Menu)  M_V_720p.mp4': 53, 'ZEROBASEONE (제로베이스원)  GOOD SO BAD  MV_720p.mp4': 58,
       'SHINee 샤이니  HARD  MV_720p.mp4': 53, 'V ‘FRI(END)S’ Official MV_720p.mp4': 93, 'BTS (방탄소년단)  Take Two  MV_720p.mp4': 67,
       'SEVENTEEN (세븐틴)  손오공  Official MV_720p.mp4': 70, 'TWICE  SET ME FREE  M_V_720p.mp4': 45,
       'LE SSERAFIM (르세라핌)  ANTIFRAGILE  OFFICIAL M_V_720p.mp4': 64, 'RIIZE 라이즈  Love 119  MV_720p.mp4': 91,
       'BOYNEXTDOOR (보이넥스트도어)  돌아버리겠다  Official MV_720p.mp4': 44}
def secs(v):
    if pd.isna(v) or str(v).strip() == '': return np.nan
    s_ = str(v).strip().replace('٫', '.'); return 60 * float(s_.split(':')[0]) + float(s_.split(':')[1]) if ':' in s_ else float(s_)
ck = pd.read_excel(OUT / 'tables' / 'indie_chorus_check.xlsx')
col = 'chorus_start' if 'chorus_start' in ck else 'true_chorus_s'
ICH = {r.file_name: secs(getattr(r, col)) for r in ck.itertuples() if not pd.isna(secs(getattr(r, col)))}
def match(d, keys):
    m = {norm(k): k for k in keys}; out = {}
    for k, v in d.items():
        if norm(k) in m: out[m[norm(k)]] = v
        else: print('no match, skipped:', k)
    return out
KCH, ICH = match(KCH, KP), match(ICH, ID); print('choruses used: K-pop', len(KCH), '| indie', len(ICH))
CH = {}
for c, D, src in [('kpop', KCH, KP), ('indie', ICH, ID)]:
    for x, t0 in D.items():
        W, st = src[x]; j = int(np.argmin(np.abs(st - t0)))     # the 8-second segment that starts closest to the chorus onset
        CH[(c, x)] = (W[j], W[np.abs(st - st[j]) > 8])          # chorus segment, rest of own video (not overlapping)
rows = []
for (c, x), (ch, rest) in CH.items():
    others = [v[0] for (c2, x2), v in CH.items() if art[x2] != art[x]]
    rows.append(dict(corpus=c, file_name=x, act=art[x], chorus_to_own_rest=(rest @ ch).mean(),
                     chorus_to_other_choruses=np.mean([o @ ch for o in others]),
                     chorus_to_other_choruses_same_corpus=np.mean([v[0] @ ch for (c2, x2), v in CH.items() if c2 == c and art[x2] != art[x]])))
C = pd.DataFrame(rows); C['chorus_belonging'] = C.chorus_to_own_rest - C.chorus_to_other_choruses; R['chorus_belonging'] = C
S1 += [summary(C, 'chorus_belonging', 'chorus: own-rest minus other choruses (by ear; higher = chorus bound to its own video)'),
       summary(C, 'chorus_to_other_choruses_same_corpus', 'chorus: similarity to other choruses of the same corpus (higher = choruses interchangeable)')]
#     swap test: does the chorus's nearest neighbour among ALL segments of the other videos + its own rest lie in its own video?
sw = []
for (c, x), (ch, rest) in CH.items():
    best_own = (rest @ ch).max() if len(rest) else -1
    best_other = max(v[0] @ ch for (c2, x2), v in CH.items() if art[x2] != art[x])
    sw.append(dict(corpus=c, file_name=x, nearest_is_other_chorus=best_other > best_own))
SW = pd.DataFrame(sw); R['chorus_swap'] = SW
S1.append(dict(test='share of choruses whose closest match is ANOTHER act\'s chorus (vs own video)',
               kpop_mean=SW[SW.corpus == 'kpop'].nearest_is_other_chorus.mean(), indie_mean=SW[SW.corpus == 'indie'].nearest_is_other_chorus.mean(),
               n_kpop=int((SW.corpus == 'kpop').sum()), n_indie=int((SW.corpus == 'indie').sum())))
# (3) Is the K-pop/indie gap only "videos with people vs videos without"? Repeat the visual coherence with indie videos that show performers.
#     Needs tables/indie_composition_filled.xlsx (columns file_name, performer, animation).
try:
    comp = pd.read_excel(OUT / 'tables' / 'indie_composition_filled.xlsx')
    with_perf = {norm(r.file_name) for r in comp.itertuples() if str(r.performer).strip().lower() not in ('no performer', '0', 'nan') and str(r.animation).strip().lower() not in ('yes', '1')}
    vec = lambda rec: (lambda v: v / np.linalg.norm(v))(np.asarray(rec['v'], float))
    Vk_ = {x: vec(K[x]) for x in names}; Vi_all = {x: vec(Ii[x]) for x in Ii}; Vi_p = {x: v for x, v in Vi_all.items() if norm(x) in with_perf}
    def coh_one_per_act(D, n, draws=2000):
        acts_ = pd.Series({x: art[x] for x in D}); out = []
        for _ in range(draws):
            pick = [rng.choice(g.index.to_numpy()) for _, g in acts_.groupby(acts_)]
            pick = rng.choice(pick, min(n, len(pick)), replace=False); M = np.stack([D[x] for x in pick]); S_ = M @ M.T
            out.append(S_[np.triu_indices(len(M), 1)].mean())
        return np.array(out)
    n_p = len({art[x] for x in Vi_p})
    ck_, ci_p, ci_a = coh_one_per_act(Vk_, n_p), coh_one_per_act(Vi_p, n_p), coh_one_per_act(Vi_all, n_p)
    S1 += [dict(test=f'visual coherence, K-pop vs indie WITH performers ({len(Vi_p)} videos, {n_p} acts; one per act, same n)',
                kpop_mean=np.median(ck_), indie_mean=np.median(ci_p), kpop_minus_indie=np.median(ck_ - ci_p),
                ci_low_act_boot=np.percentile(ck_ - ci_p, 2.5), ci_high_act_boot=np.percentile(ck_ - ci_p, 97.5), n_kpop=n_p, n_indie=n_p),
           dict(test=f'visual coherence, K-pop vs ALL indie (same n = {n_p}, for comparison)',
                kpop_mean=np.median(ck_), indie_mean=np.median(ci_a), kpop_minus_indie=np.median(ck_ - ci_a),
                ci_low_act_boot=np.percentile(ck_ - ci_a, 2.5), ci_high_act_boot=np.percentile(ck_ - ci_a, 97.5), n_kpop=n_p, n_indie=n_p)]
    if 'chorus_belonging' in C:
        C['indie_has_performer'] = [norm(x) in with_perf if c == 'indie' else np.nan for c, x in zip(C.corpus, C.file_name)]
except FileNotFoundError:
    print('indie_composition_filled.xlsx not in tables: performer check skipped')
R['summary'] = pd.DataFrame(S1)
with pd.ExcelWriter(OUT / 'tables' / 'parts_kpop_indie.xlsx', engine='xlsxwriter') as xw:
    for k_, v_ in R.items(): v_.to_excel(xw, sheet_name=k_[:31], index=False)
display(R['summary'].round(3)); print('saved:', OUT / 'tables' / 'parts_kpop_indie.xlsx')
