# 18c) CODING v5: four coders, all 30 videos, revised manual (v5). Reliability of every code + V1 (three versions).
#      Self-contained: run after cell 9L (or 9). Cell 18 is NOT needed. Put coding_v5_coder1..4.xlsx in OUT/tables.
#      Afterwards V holds the four-coder means, so cells 24 and 25 run on the v5 data. Writes tables/coding_v5_results.xlsx.
%pip install -q krippendorff
import krippendorff, unicodedata, re
from scipy.stats import spearmanr
EL = ['el_group_dance_chorus', 'el_chorus_same_choreo', 'el_signature_move', 'el_dance_break', 'el_formation_pose',
      'el_solo_closeups', 'el_many_outfits', 'el_narrative_insert', 'el_title_card']
SH = ['share_sync_dance', 'share_camera_address', 'share_built_set']
LEVEL = {**{c: 'nominal' for c in EL}, **{c: 'ordinal' for c in SH}, 'typicality_1to5': 'ordinal', 'performers_gender': 'nominal', 'sexualized_framing': 'ordinal'}
EXPERT5 = ['el_group_dance_chorus', 'el_signature_move', 'el_solo_closeups', 'el_title_card']   # + share_sync_dance: the 5 codes all four experts rated relevant
C5 = {}
for k in (1, 2, 3, 4):
    d = pd.read_excel(OUT / 'tables' / f'coding_v5_coder{k}.xlsx', sheet_name='Video_level')
    d = d[d['code_id'].astype(str).str.fullmatch(r'V\d\d')].copy(); d[list(LEVEL)] = d[list(LEVEL)].apply(pd.to_numeric, errors='coerce')
    C5[k] = d.set_index('code_id'); print(f'coder {k}: videos coded =', int(d[EL].notna().any(axis=1).sum()))
ids = sorted(set().union(*[c.index for c in C5.values()]))
def ka(c):
    M = np.array([C5[k][c].reindex(ids).to_numpy(float) for k in C5])
    if np.isfinite(M).sum() < 4 or np.nanstd(M) == 0: return np.nan
    return krippendorff.alpha(reliability_data=M, level_of_measurement=LEVEL[c])
def agree(c):                                          # share of videos where all coders gave the same value (used when alpha is undefined)
    M = pd.DataFrame({k: C5[k][c].reindex(ids) for k in C5}).dropna(); return float((M.nunique(axis=1) == 1).mean()) if len(M) else np.nan
REL5 = pd.DataFrame([dict(code=c, level=LEVEL[c], alpha_four_coders=ka(c), all_coders_agree=agree(c),
                          prevalence_or_mean=float(pd.concat([C5[k][c] for k in C5]).mean())) for c in LEVEL])
REL5['ok_.67'] = REL5.alpha_four_coders >= .67; display(REL5.round(3))

# code_id -> file_name from the 'videos' sheet of the coding files, matched robustly to the analysed file names
_nk = lambda x: re.sub(r'[^0-9a-z\uac00-\ud7a3]+', '', unicodedata.normalize('NFC', str(x)).lower())
_tmap = {_nk(x): x for x in T.file_name}
blind = pd.read_excel(OUT / 'tables' / 'coding_v5_coder1.xlsx', sheet_name='videos')[['code_id', 'file_name']]
blind['file_name'] = [_tmap.get(_nk(x), x) for x in blind.file_name]
print('coded videos matched to the index:', int(blind.file_name.isin(T.file_name).sum()), 'of', len(blind))
allc = pd.concat([C5[k].reset_index() for k in C5])
V = allc.groupby('code_id')[EL + SH + ['typicality_1to5', 'sexualized_framing']].mean().reset_index()
V = V.merge(blind, on='code_id').merge(T[['file_name', 'gender', 'index_balanced_z']], on='file_name')
fem_v = (V['gender'].str.lower() == 'female').to_numpy()
def v1_of(els, shs):
    X = l2n(np.c_[V[els].to_numpy(float), V[shs].to_numpy(float) / 3]); Sp = X @ X.T; np.fill_diagonal(Sp, np.nan)
    tc = zs(balanced(Sp, fem_v)); r, p = spearmanr(tc, V['index_balanced_z'])
    bt = [spearmanr(*pd.DataFrame({'a': tc, 'b': V['index_balanced_z']}).sample(len(V), replace=True, random_state=b).T.to_numpy())[0] for b in range(2000)]
    return dict(rho=r, ci_low=np.nanpercentile(bt, 2.5), ci_high=np.nanpercentile(bt, 97.5), p=p, n=len(V), n_codes=len(els) + len(shs))
rel_ok = REL5.set_index('code').alpha_four_coders.ge(.67)
V1_5 = pd.DataFrame([dict(version='all 9 elements + 3 shares (v5, four-coder means)', **v1_of(EL, SH)),
                     dict(version='only codes reliable across four coders (alpha >= .67)', **v1_of([c for c in EL if rel_ok.get(c, False)], [c for c in SH if rel_ok.get(c, False)])),
                     dict(version='only the 5 codes all four experts rated relevant (I-CVI = 1.00)', **v1_of(EXPERT5, ['share_sync_dance']))])
display(V1_5.round(3))
with pd.ExcelWriter(OUT / 'tables' / 'coding_v5_results.xlsx', engine='xlsxwriter') as xw:
    REL5.to_excel(xw, sheet_name='reliability', index=False); V1_5.to_excel(xw, sheet_name='V1', index=False); V.to_excel(xw, sheet_name='video_means', index=False)
print('saved:', OUT / 'tables' / 'coding_v5_results.xlsx', '| V now holds v5 four-coder means: run cells 24 and 25 next')
