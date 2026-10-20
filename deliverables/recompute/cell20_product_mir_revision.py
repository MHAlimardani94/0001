# 20) REVISION: audio (MIR) coherence of K-pop vs indie without the pooled z-scoring artefact,
#     and the indie chorus-onset check by listening.
#     Paste as a new cell at the END of KPOP_Product_Analysis_v2_1 and run after cell 14 (it needs MK, TBk, HBk, MI, TBi, HBi, MIR_COLS, T).
#     Writes tables/mir_revision.xlsx and tables/pip_freeze_product.txt. Send me mir_revision.xlsx.
import subprocess
from scipy.stats import mannwhitneyu
assert 'MI' in globals(), 'run cell 14 with the indie corpus first'
artist_k = T.set_index('file_name').artist.reindex(MK.file_name).fillna('?').to_numpy()
artist_i = MI.file_name.str.split(' - ').str[0].str.strip().to_numpy()   # indie file names start with the artist

def blocks(TB, HB, MM): return [TB, HB, MM[MIR_COLS].to_numpy(dtype=float)]
BK, BI = blocks(TBk, HBk, MK), blocks(TBi, HBi, MI)

def standardize(mode):
    out_k, out_i = [], []
    for k_, i_ in zip(BK, BI):
        k_ = np.nan_to_num(k_); i_ = np.nan_to_num(i_)
        if mode == 'pooled (as in thesis)':
            A = np.vstack([k_, i_]); mu, sd = A.mean(0), A.std(0) + 1e-9
        elif mode == 'equal weight per corpus':          # the two corpora count equally in the centre and the scale
            mu = (k_.mean(0) + i_.mean(0)) / 2; sd = np.sqrt((k_.var(0) + i_.var(0)) / 2 + ((k_.mean(0) - i_.mean(0)) / 2) ** 2) + 1e-9
        out_k.append((k_ - mu) / sd); out_i.append((i_ - mu) / sd)
    return np.hstack(out_k), np.hstack(out_i)

def one_per_artist(art, rng):
    idx = pd.Series(range(len(art))).groupby(pd.Series(art)).apply(lambda s: rng.choice(s.values)).to_numpy(); return idx

cos_coh = lambda X: (l2n(X) @ l2n(X).T)[np.triu_indices(len(X), 1)].mean()
def dist_disp(X):                                       # mean pairwise Euclidean distance: does not depend on where the origin is
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)); return D[np.triu_indices(len(X), 1)].mean()

rows = []; rng = np.random.default_rng(12); NB = 2000
for mode in ['pooled (as in thesis)', 'equal weight per corpus']:
    Zk, Zi = standardize(mode)
    for meas, fn, better in [('cosine coherence (higher = more alike)', cos_coh, 'higher'), ('mean pairwise distance (lower = more alike)', dist_disp, 'lower')]:
        kk, ii = [], []
        for _ in range(NB):
            ia = one_per_artist(artist_i, rng); ka = one_per_artist(artist_k, rng)
            n = min(len(ia), len(ka)); ka = rng.choice(ka, n, replace=False); ia = rng.choice(ia, n, replace=False)
            kk.append(fn(Zk[ka])); ii.append(fn(Zi[ia]))
        kk, ii = np.array(kk), np.array(ii); diff = kk - ii
        rows.append(dict(scaling=mode, measure=meas, n_per_draw=n, kpop_median=np.median(kk), indie_median=np.median(ii),
                         kpop_minus_indie=np.median(diff), ci_low=np.percentile(diff, 2.5), ci_high=np.percentile(diff, 97.5),
                         share_kpop_more_alike=np.mean(diff > 0) if better == 'higher' else np.mean(diff < 0)))
MIRREV = {'audio_coherence': pd.DataFrame(rows)}

# same check for the visual index side (cosine of InternVideo2 vectors needs no z-scoring; reported for comparison)
try:
    Vk = np.stack([K[x]['v'] for x in MK.file_name]); Vi = np.stack([Ii[x]['v'] for x in MI.file_name]); vv = []
    for _ in range(NB):
        ia = one_per_artist(artist_i, rng); ka = one_per_artist(artist_k, rng); n = min(len(ia), len(ka))
        vv.append(cos_coh(Vk[rng.choice(ka, n, replace=False)]) - cos_coh(Vi[rng.choice(ia, n, replace=False)]))
    MIRREV['visual_coherence_same_draws'] = pd.DataFrame([dict(measure='visual cosine coherence, K-pop minus indie, one per artist',
                                                               median=np.median(vv), ci_low=np.percentile(vv, 2.5), ci_high=np.percentile(vv, 97.5), share_kpop_more_alike=np.mean(np.array(vv) > 0))])
except Exception as e: print('visual comparison skipped:', e)

# indie chorus onset checked by ear: put the filled indie_chorus_check.xlsx in tables/ (column chorus_start as 1:15 or 75)
CHK = OUT / 'tables' / 'indie_chorus_check.xlsx'
if not CHK.exists():
    pd.DataFrame(dict(file_name=MI.file_name, machine_first_hook_s=MI.first_hook_s.round(1), true_chorus_s=np.nan,
                      no_clear_chorus=np.nan, note='')).to_excel(CHK, index=False)
    print('WROTE', CHK, '-> fill true_chorus_s (or 1 in no_clear_chorus), save, run this cell again')
else:
    ck = pd.read_excel(CHK)
    def secs(v):   # accepts 75, 75.5 or '1:15'
        if pd.isna(v) or str(v).strip() == '': return np.nan
        s_ = str(v).strip().replace('٫', '.')
        if ':' in s_: m_, x_ = s_.split(':'); return 60 * float(m_) + float(x_)
        return float(s_)
    if 'chorus_start' in ck: ck['true_chorus_s'] = ck.chorus_start.map(secs)
    ck = ck.drop(columns=['machine_first_hook_s'], errors='ignore').merge(MI[['file_name', 'first_hook_s']].rename(columns={'first_hook_s': 'machine_first_hook_s'}), on='file_name', how='left')
    print('rows not matched to the indie corpus:', int(ck.machine_first_hook_s.isna().sum()))
    ok = ck.true_chorus_s.notna()
    print('indie songs checked by ear:', int(ok.sum()), 'of', len(ck), '| without a clear chorus:', int(ck.no_clear_chorus.fillna(0).sum()))
    if ok.sum() >= 10:
        ki = MK.first_hook_s.dropna(); iv = ck.loc[ok, 'true_chorus_s']
        err = (ck.loc[ok, 'machine_first_hook_s'] - iv)
        MIRREV['indie_chorus_check'] = pd.DataFrame([
            dict(quantity='indie songs checked', value=int(ok.sum())), dict(quantity='indie without clear chorus', value=int(ck.no_clear_chorus.fillna(0).sum())),
            dict(quantity='machine minus ear, median abs error (s)', value=float(err.abs().median())),
            dict(quantity='machine within 10 s of ear (share)', value=float((err.abs() < 10).mean())),
            dict(quantity='K-pop mean first hook (machine, s)', value=float(ki.mean())), dict(quantity='indie mean first chorus (ear, s)', value=float(iv.mean())),
            dict(quantity='d K-pop minus indie (ear for indie)', value=float((ki.mean() - iv.mean()) / np.sqrt((ki.var() + iv.var()) / 2))),
            dict(quantity='Mann-Whitney p', value=float(mannwhitneyu(ki, iv)[1]))])

(OUT / 'tables' / 'pip_freeze_product.txt').write_text(subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True).stdout)
with pd.ExcelWriter(OUT / 'tables' / 'mir_revision.xlsx', engine='xlsxwriter') as xw:
    for k, v in MIRREV.items(): v.to_excel(xw, sheet_name=k[:31], index=False)
for v in MIRREV.values(): display(v.round(3))
print('saved:', OUT / 'tables' / 'mir_revision.xlsx')
