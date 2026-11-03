# 26) REVIEWER-2 CHECKS for papers 1 and 3. Paste at the END of KPOP_Product_Analysis_v2_6 and run after cells 9/9L, 11 and 14
#     (needs T, K, Ii, MK, MI, HBk, HBi, MIR_COLS, SA, fem, zs, l2n, balanced). Writes tables/reviewer2_checks.xlsx.
#     Two inputs are added by hand before running (both are public, no participant data):
#       - column 'views' (YouTube views of the official MV) in MV_metadata_105_verified_v2.xlsx, sheet Metadata_105
#       - column 'kma_category' (e.g. 'modern rock', 'pop', 'folk', 'R&B', or 'not nominated') in KIndie_reference_corpus_FINAL.xlsx
#     Parts whose input is missing are skipped with a message.
from scipy.stats import spearmanr, mannwhitneyu
OUTX = {}
rng = np.random.default_rng(26)
artist_k = T.set_index('file_name').artist.reindex(MK.file_name).fillna('?').to_numpy()
artist_i = MI.file_name.str.split(' - ').str[0].str.strip().to_numpy()

# A) Paper 1: does selection on popularity drive the index? (index vs log views, act-clustered)
try:
    meta = pd.read_excel(OUT / 'tables' / 'MV_metadata_105_verified_v2.xlsx', sheet_name='Metadata_105')
    d = T.merge(meta[['file_name', 'views']], on='file_name', how='left').dropna(subset=['views'])
    d['lv'] = np.log10(d['views'].astype(float))
    r, p = spearmanr(d.index_balanced_z, d.lv); acts = d.artist.unique(); bs = []
    for _ in range(5000):
        s = pd.concat([d[d.artist == a] for a in rng.choice(acts, len(acts))]); bs.append(spearmanr(s.index_balanced_z, s.lv)[0])
    OUTX['A_index_vs_views'] = pd.DataFrame([dict(n=len(d), rho=r, p=p, act_boot_low=np.percentile(bs, 2.5), act_boot_high=np.percentile(bs, 97.5))])
except Exception as e: print('A skipped (add a views column):', e)

# A2) Paper 1 + 3: indie coherence for award nominees vs non-nominees (visual), and within the largest single category (audio)
try:
    ki = pd.read_excel(OUT / 'tables' / 'KIndie_reference_corpus_FINAL.xlsx', sheet_name='Indie_corpus')[['file_name', 'kma_category']]
    cat = ki.set_index('file_name').kma_category.reindex(MI.file_name).to_numpy()
    Vi = np.stack([Ii[x]['v'] for x in MI.file_name]); coh = lambda X: (l2n(X) @ l2n(X).T)[np.triu_indices(len(X), 1)].mean()
    rows = [dict(group=g, n=int((cat == g).sum()), visual_coherence=coh(Vi[cat == g])) for g in pd.unique(cat) if (cat == g).sum() >= 4]
    OUTX['A2_indie_by_category_visual'] = pd.DataFrame(rows)
except Exception as e: print('A2 skipped (add kma_category):', e)

# B) Paper 3: indicator tests on act means (35 vs ~30) and act-level bootstrap of Cohen's d
rows = []
for c in MIR_COLS:
    k = pd.DataFrame({'a': artist_k, 'v': MK[c].astype(float)}).groupby('a').v.mean().dropna()
    i = pd.DataFrame({'a': artist_i, 'v': MI[c].astype(float)}).groupby('a').v.mean().dropna()
    d_act = (k.mean() - i.mean()) / np.sqrt((k.var() + i.var()) / 2)
    bs = []
    for _ in range(2000):
        kb, ib = rng.choice(k.values, len(k)), rng.choice(i.values, len(i)); bs.append((kb.mean() - ib.mean()) / np.sqrt((kb.var(ddof=1) + ib.var(ddof=1)) / 2))
    rows.append(dict(indicator=c, n_acts_kpop=len(k), n_artists_indie=len(i), kpop_mean_of_acts=k.mean(), indie_mean_of_artists=i.mean(),
                     d_act_level=d_act, d_ci_low=np.nanpercentile(bs, 2.5), d_ci_high=np.nanpercentile(bs, 97.5), p_mannwhitney=mannwhitneyu(k, i).pvalue))
B = pd.DataFrame(rows); from statsmodels.stats.multitest import multipletests
B['p_holm'] = multipletests(B.p_mannwhitney, method='holm')[1]; OUTX['B_indicators_act_level'] = B

# C) Paper 3: audio homogeneity within the largest single indie category (one song per artist), vs K-pop at the same n
try:
    big = pd.Series(cat).value_counts().index[0]; m = (cat == big)
    Zk, Zi = standardize('equal weight per corpus'); kk, ii = [], []
    for _ in range(2000):
        ia = np.where(m)[0]; ka = one_per_artist(artist_k, rng); n = len(ia)
        kk.append(dist_disp(Zk[rng.choice(ka, n, replace=False)])); ii.append(dist_disp(Zi[ia]))
    OUTX['C_audio_within_one_indie_category'] = pd.DataFrame([dict(category=big, n=n, kpop_distance=np.median(kk), indie_distance=np.median(ii),
                                                                   share_kpop_more_alike=np.mean(np.array(kk) < np.array(ii)))])
except Exception as e: print('C skipped (needs kma_category and cell 20 helpers):', e)

# D) Paper 3: is the larger chord count an effect of texture? chroma flatness = geometric / arithmetic mean of the
#    key-transposed mean chroma (first 12 columns of the harmony block, built in mir_song as np.r_[pc_rel, cnt]).
flat = lambda H: np.exp(np.log(H[:, :12] + 1e-9).mean(1)) / (H[:, :12].mean(1) + 1e-12)
fk, fi = flat(HBk), flat(HBi)
Dd = pd.DataFrame({'corpus': ['kpop'] * len(fk) + ['indie'] * len(fi), 'flatness': np.r_[fk, fi],
                   'chords': np.r_[MK.chord_vocabulary.astype(float), MI.chord_vocabulary.astype(float)]})
import statsmodels.formula.api as smf
Dd['is_kpop'] = (Dd.corpus == 'kpop').astype(int)
m0 = smf.ols('chords ~ is_kpop', Dd).fit(); m1 = smf.ols('chords ~ is_kpop + flatness', Dd).fit()
OUTX['D_chords_vs_texture'] = pd.DataFrame([
    dict(quantity='rho(chords, flatness) within K-pop', value=spearmanr(MK.chord_vocabulary, fk)[0]),
    dict(quantity='rho(chords, flatness) within indie', value=spearmanr(MI.chord_vocabulary, fi)[0]),
    dict(quantity='mean flatness K-pop / indie', value=f'{fk.mean():.3f} / {fi.mean():.3f}'),
    dict(quantity='K-pop minus indie chords, unadjusted', value=m0.params['is_kpop']),
    dict(quantity='K-pop minus indie chords, adjusted for flatness', value=m1.params['is_kpop']),
    dict(quantity='share of the difference explained by flatness', value=1 - m1.params['is_kpop'] / m0.params['is_kpop'])])

# E) Paper 3: internal uniformity vs BOTH audio index versions (raw and gender-balanced)
raw = zs(np.nanmean(SA, 1)); bal = zs(balanced(SA, fem))
OUTX['E_uniformity_vs_index_versions'] = pd.DataFrame([dict(index='raw', rho=spearmanr(MK.audio_repetition, raw)[0]),
                                                       dict(index='gender-balanced', rho=spearmanr(MK.audio_repetition, bal)[0])])

with pd.ExcelWriter(OUT / 'tables' / 'reviewer2_checks.xlsx', engine='xlsxwriter') as xw:
    for k, v in OUTX.items(): v.to_excel(xw, sheet_name=k[:31], index=False)
for k, v in OUTX.items(): print(k); display(v.round(3))
print('saved tables/reviewer2_checks.xlsx — send it back and the numbers go into papers 1 and 3')
