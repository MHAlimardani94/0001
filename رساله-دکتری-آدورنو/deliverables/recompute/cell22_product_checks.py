# 22) FURTHER CHECKS of the visual index. Paste as a new cell at the END of KPOP_Product_Analysis_v2_2 and run
#     after cells 1-6, 8, 9, 9b, 10 and 11 (needs K, names, fem, V, S, balanced, zs, T, Ii, OLD_VEC, list_videos, sha256, l2n).
#     Writes tables/product_checks.xlsx. Send me only that file.
from scipy.stats import spearmanr
PC = {}; rows = []
idx = zs(balanced(S, fem)); art = T.set_index('file_name').artist.reindex(names).to_numpy()

# (1) Split-half reliability of the index: odd windows vs even windows of every video
def vec(W): v = W.mean(0); return v / np.linalg.norm(v)
Vo = np.stack([vec(K[x]['W'][0::2]) for x in names]); Ve = np.stack([vec(K[x]['W'][1::2]) for x in names])
def bal_of(X): S_ = X @ X.T; np.fill_diagonal(S_, np.nan); return zs(balanced(S_, fem))
r = spearmanr(bal_of(Vo), bal_of(Ve))[0]; rows.append(dict(check='split-half reliability of the index (odd vs even windows), Spearman-Brown', value=2 * r / (1 + r), raw_rho=r))

# (2) Index without videos of the same act in the reference
S_na = S.copy(); same = art[:, None] == art[None, :]; S_na[same] = np.nan
idx_na = zs(balanced(S_na, fem)); rows.append(dict(check='rho(index, index without same-act videos in the reference)', value=spearmanr(idx, idx_na)[0]))
PC['index_without_same_act'] = pd.DataFrame(dict(file_name=names, index_balanced_z=idx, index_no_same_act_z=idx_na))

# (3) Centred version: subtract the K-pop mean vector before the cosine (removes what is common to every video for the model)
Vc = V - V.mean(0); Vc = Vc / np.linalg.norm(Vc, axis=1, keepdims=True); rows.append(dict(check='rho(index, centred-vector index)', value=spearmanr(idx, bal_of(Vc))[0]))
#     and partial out 'genericness': similarity to the indie centroid
if 'Ii' in globals() and len(Ii):
    ci = np.stack([Ii[x]['v'] for x in Ii]).mean(0); ci /= np.linalg.norm(ci); gen = V @ ci
    ra, rg = pd.Series(idx).rank().to_numpy(), pd.Series(gen).rank().to_numpy()
    resid = ra - np.polyval(np.polyfit(rg, ra, 1), rg)
    rows.append(dict(check='rho(index, similarity to indie centroid)', value=spearmanr(idx, gen)[0]))
    rows.append(dict(check='rho(index, index with indie-centroid similarity partialled out)', value=spearmanr(idx, resid)[0]))

# (4) K-pop vs indie visual coherence with act-level (cluster) bootstrap, one CI for the difference
if 'Ii' in globals() and len(Ii):
    Vi = np.stack([Ii[x]['v'] for x in Ii]); art_i = np.array([x.split(' - ')[0].split('_')[0].strip() for x in Ii])
    def coh(X): S_ = X @ X.T; return S_[np.triu_indices(len(X), 1)].mean()
    rng = np.random.default_rng(5); diffs = []
    ak, ai = np.unique(art), np.unique(art_i)
    for _ in range(2000):
        bk = np.concatenate([np.where(art == a)[0] for a in rng.choice(ak, len(ak))]); bi = np.concatenate([np.where(art_i == a)[0] for a in rng.choice(ai, len(ai))])
        diffs.append(coh(V[bk]) - coh(Vi[bi]))
    rows.append(dict(check='visual coherence K-pop minus indie (act-level bootstrap)', value=coh(V) - coh(Vi), ci_low=np.percentile(diffs, 2.5), ci_high=np.percentile(diffs, 97.5)))

# (5) Gender coherence difference with labels permuted at the act level
def gdiff(f_):
    S_ = V @ V.T; np.fill_diagonal(S_, np.nan); return np.nanmean(S_[np.ix_(f_, f_)]) - np.nanmean(S_[np.ix_(~f_, ~f_)])
obs = gdiff(fem); act_g = pd.Series(fem, index=art).groupby(level=0).first(); rng = np.random.default_rng(6); perm = []
for _ in range(2000):
    sh = pd.Series(rng.permutation(act_g.values), index=act_g.index); perm.append(gdiff(sh.reindex(art).to_numpy().astype(bool)))
rows.append(dict(check='coherence female minus male, act-level permutation p (two-sided)', value=obs, p=np.mean(np.abs(perm) >= abs(obs))))

# (6) Saturation at the act level: rank stability when only k acts are kept
acts = np.unique(art); rng = np.random.default_rng(7); SAT = []
for k in [10, 15, 20, 25, 30]:
    rs = []
    for _ in range(100):
        keep = np.isin(art, rng.choice(acts, k, replace=False)); f_ = fem[keep]
        if f_.all() or (~f_).all(): continue
        S_ = V[keep] @ V[keep].T; np.fill_diagonal(S_, np.nan); rs.append(spearmanr(zs(balanced(S_, f_)), idx[keep])[0])
    SAT.append(dict(acts_kept=k, median_rho=np.median(rs), p05=np.percentile(rs, 5)))
PC['saturation_by_acts'] = pd.DataFrame(SAT)

# (7) Reproducibility: new video vectors vs the first run (rule: minimum cosine above 0.995)
if OLD_VEC:
    paths = {p.name: p for p in list_videos(KPOP_DIR)}; cs = []
    for x in names:
        h = sha256(paths[x]) if x in paths else None
        if h in OLD_VEC: o = OLD_VEC[h]['vec']; cs.append(dict(file_name=x, cosine=float(o @ K[x]['v'] / np.linalg.norm(o))))
    CS = pd.DataFrame(cs); PC['vector_check_vs_first_run'] = CS
    rows.append(dict(check=f'vectors matched to the first run: {len(CS)} of {len(names)}; minimum cosine', value=CS.cosine.min() if len(CS) else np.nan))

PC['checks'] = pd.DataFrame(rows)
with pd.ExcelWriter(OUT / 'tables' / 'product_checks.xlsx', engine='xlsxwriter') as xw:
    for k_, v_ in PC.items(): v_.to_excel(xw, sheet_name=k_[:31], index=False)
display(PC['checks'].round(4)); display(PC['saturation_by_acts'].round(3)); print('saved:', OUT / 'tables' / 'product_checks.xlsx')
