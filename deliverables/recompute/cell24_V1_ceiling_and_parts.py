# 24) HUMAN CODING vs INDEX with tests that fit the data (ceiling, ties, binary elements)
#     + Adorno's "interchangeable parts" check and the low-end check (former cell 23).
#     Paste at the END of KPOP_Product_Analysis_v2_2 and run AFTER cell 18
#     (needs: V = coding table from cell 18c (v5) or 18/18b, and EL, SH, K, names, fem, S, balanced, zs, T, OUT).
#     Uses whatever codes EL lists: after 18c that is the 9 v5 elements, including el_chorus_same_choreo.
#     Writes tables/v1_parts.xlsx. Send me only that file.
from scipy.stats import spearmanr, kendalltau, mannwhitneyu
OUTX = {}; rng = np.random.default_rng(24)
assert isinstance(V, pd.DataFrame) and set(EL) <= set(V.columns), 'run cell 18c (or 18/18b) right before this cell'
CODE = V.copy()
VEC = np.stack([K[x]['v'] for x in names]); VEC = VEC / np.linalg.norm(VEC, axis=1, keepdims=True)
fem_c = (CODE['gender'].str.lower() == 'female').to_numpy(); ix = CODE['index_balanced_z'].to_numpy(float)
E = CODE[EL].apply(pd.to_numeric, errors='coerce').to_numpy(float)

def cliff(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float); return (np.sign(a[:, None] - b[None, :])).mean()
def boot_ci(fn, n=2000):
    v = [];
    for _ in range(n):
        s = rng.integers(0, len(CODE), len(CODE)); v.append(fn(s))
    return np.nanpercentile(v, [2.5, 97.5])

# (A) Ceiling diagnostics
prev = pd.Series(np.nanmean(E, 0), index=EL)
OUTX['A_element_prevalence'] = prev.rename('prevalence').reset_index().rename(columns={'index': 'element'})
skel = np.nansum(E, 1)                                   # skeleton count: how many template elements a video has
rows = [dict(test='elements with prevalence >= 0.9 (ceiling)', value=int((prev >= .9).sum()), note=f'of {len(EL)}'),
        dict(test='share of videos tied at the most common skeleton count', value=pd.Series(skel).value_counts(normalize=True).iloc[0])]

# (B) Rank association that handles ties: Kendall tau-b, skeleton count vs index
t, p = kendalltau(skel, ix); lo, hi = boot_ci(lambda s: kendalltau(skel[s], ix[s])[0])
rows.append(dict(test='Kendall tau-b, skeleton count vs index (all)', value=t, p=p, ci_low=lo, ci_high=hi, n=len(ix)))
for g, f_ in [('female', fem_c), ('male', ~fem_c)]:
    t, p = kendalltau(skel[f_], ix[f_]); rows.append(dict(test=f'Kendall tau-b, within {g}', value=t, p=p, n=int(f_.sum())))
r, p = spearmanr(skel, ix); rows.append(dict(test='Spearman, skeleton count vs index (for comparison)', value=r, p=p, n=len(ix)))
for c in ['typicality_1to5'] + SH:                       # holistic rating and the three shares (ordinal, many ties)
    if c in CODE:
        x = pd.to_numeric(CODE[c], errors='coerce').to_numpy(float); ok = ~np.isnan(x)
        t, p = kendalltau(x[ok], ix[ok]); rows.append(dict(test=f'Kendall tau-b, {c} vs index', value=t, p=p, n=int(ok.sum())))

# (C) Ends of the scale: top third vs bottom third of the index, cut WITHIN each gender
top = np.zeros(len(ix), bool); bot = np.zeros(len(ix), bool)
for f_ in (fem_c, ~fem_c):
    q1, q2 = np.quantile(ix[f_], [1/3, 2/3]); top |= f_ & (ix >= q2); bot |= f_ & (ix <= q1)
d = cliff(skel[top], skel[bot]); p = mannwhitneyu(skel[top], skel[bot], alternative='two-sided')[1]
bd = []
for _ in range(2000):
    a = rng.choice(skel[top], top.sum()); b = rng.choice(skel[bot], bot.sum()); bd.append(cliff(a, b))
rows.append(dict(test="Cliff's delta, skeleton count, top vs bottom third (within gender)", value=d, p=p,
                 ci_low=np.percentile(bd, 2.5), ci_high=np.percentile(bd, 97.5), n=f'{top.sum()} vs {bot.sum()}',
                 mean_top=skel[top].mean(), mean_bottom=skel[bot].mean()))

# (D) Element by element: do videos WITH the element have a higher index? (only elements that vary)
er = []
for j, c in enumerate(EL):
    has = E[:, j] >= .5; pr = has.mean()
    if pr >= .9 or pr <= .1: er.append(dict(element=c, prevalence=pr, note='skipped: almost constant')); continue
    er.append(dict(element=c, prevalence=pr, n_with=int(has.sum()), cliff_delta_index=cliff(ix[has], ix[~has]),
                   p=mannwhitneyu(ix[has], ix[~has], alternative='two-sided')[1]))
ER = pd.DataFrame(er)
if 'p' in ER:
    ok = ER.p.notna(); o = ER.loc[ok, 'p'].sort_values(); m = len(o)
    holm = np.maximum.accumulate([min(1, (m - i) * v) for i, v in enumerate(o.values)])
    ER.loc[o.index, 'p_holm'] = holm
OUTX['D_element_by_element'] = ER
OUTX['BC_tests'] = pd.DataFrame(rows)

# (E) Adorno's parts: is an 8-second segment closer to segments of OTHER acts' videos than to the rest of its own video?
art = T.set_index('file_name').artist.reindex(names).to_numpy(); idx = zs(balanced(S, fem))
W_ = [np.asarray(K[x]['W'], float) for x in names]; W_ = [w / np.linalg.norm(w, axis=1, keepdims=True) for w in W_]
own = np.concatenate([[i] * len(w) for i, w in enumerate(W_)]); pos = np.concatenate([np.arange(len(w)) for w in W_])
A_ = np.vstack(W_); SIM = A_ @ A_.T
SIM[(own[:, None] == own[None, :]) & (np.abs(pos[:, None] - pos[None, :]) <= 2)] = -np.inf   # drop overlapping/adjacent segments
nn = SIM.argmax(1); swap = pd.Series(art[own[nn]] != art[own]).groupby(own).mean().to_numpy()
pr_ = []
r, p = spearmanr(idx, swap); pr_.append(dict(test="rho(index, share of segments whose nearest segment is in another act's video)", value=r, p=p, n=len(idx)))
for g, f_ in [('female', fem), ('male', ~fem)]:
    r, p = spearmanr(idx[f_], swap[f_]); pr_.append(dict(test=f'same, within {g}', value=r, p=p, n=int(f_.sum())))

# (F) Low end: do the 15 least standardized videos share a second template among themselves?
def coh(i_): s_ = VEC[i_] @ VEC[i_].T; return s_[np.triu_indices(len(i_), 1)].mean()
o_ = np.argsort(idx); rand = np.array([coh(rng.choice(len(names), 15, replace=False)) for _ in range(5000)])
for lab, i_ in [('lowest 15', o_[:15]), ('highest 15', o_[-15:])]:
    c = coh(i_); pr_.append(dict(test=f'coherence among the {lab} videos', value=c, random_median=np.median(rand),
                                 share_random_at_least_as_coherent=np.mean(rand >= c)))
OUTX['EF_parts_low_end'] = pd.DataFrame(pr_)
OUTX['parts_per_video'] = pd.DataFrame(dict(file_name=names, index_z=idx, share_parts_like_other_acts=swap))

with pd.ExcelWriter(OUT / 'tables' / 'v1_parts.xlsx', engine='xlsxwriter') as xw:
    for k_, v_ in OUTX.items(): v_.to_excel(xw, sheet_name=k_[:31], index=False)
for k_ in ['A_element_prevalence', 'BC_tests', 'D_element_by_element', 'EF_parts_low_end']: display(OUTX[k_].round(3))
print('saved:', OUT / 'tables' / 'v1_parts.xlsx')
