# 19) Recheck of the three low-reliability codes (manual v4.1) and V1 recomputed.
#     Run AFTER cell 18 in the same session (it uses V, EL, SH, l2n, balanced, zs, T, OUT from cells above).
#     Put coding_recheck_coder1.xlsx and coding_recheck_coder2.xlsx in OUT / 'tables'.
import krippendorff
RC = ['solo_closeups', 'signature_move', 'sexualized_framing']
LV = {'solo_closeups': 'nominal', 'signature_move': 'nominal', 'sexualized_framing': 'ordinal'}
r1 = pd.read_excel(OUT / 'tables' / 'coding_recheck_coder1.xlsx', sheet_name='Recheck')
r2 = pd.read_excel(OUT / 'tables' / 'coding_recheck_coder2.xlsx', sheet_name='Recheck')
for d in (r1, r2): d[RC] = d[RC].apply(pd.to_numeric, errors='coerce')
B = r1[['code_id'] + RC].merge(r2[['code_id'] + RC], on='code_id', suffixes=('_1', '_2'))
print('videos coded by both:', len(B), '| missing cells:', int(B.isna().sum().sum()))
REL2 = pd.DataFrame([dict(code=c, n_videos=int(B[[f'{c}_1', f'{c}_2']].notna().all(1).sum()),
                          alpha=krippendorff.alpha(reliability_data=B[[f'{c}_1', f'{c}_2']].T.to_numpy(float), level_of_measurement=LV[c]),
                          exact_agreement=float((B[f'{c}_1'] == B[f'{c}_2']).mean())) for c in RC])
REL2['meets_.67'] = REL2['alpha'] >= .67
display(REL2.round(3))

# V1 recomputed: same registered profile (8 elements + 3 shares), the two rechecked elements replaced by the mean of both coders
NEW = B.assign(el_solo_closeups=B[['solo_closeups_1', 'solo_closeups_2']].mean(1),
               el_signature_move=B[['signature_move_1', 'signature_move_2']].mean(1),
               sexualized_framing_new=B[['sexualized_framing_1', 'sexualized_framing_2']].mean(1))[['code_id', 'el_solo_closeups', 'el_signature_move', 'sexualized_framing_new']]
W = V.drop(columns=['el_solo_closeups', 'el_signature_move']).merge(NEW, on='code_id')
fem_w = (W['gender'].str.lower() == 'female').to_numpy()
def v1(cols_el):
    X = l2n(np.c_[W[cols_el].to_numpy(float), W[SH].to_numpy(float) / 3]); Sp = X @ X.T; np.fill_diagonal(Sp, np.nan)
    tc = zs(balanced(Sp, fem_w)); r, p = spearmanr(tc, W['index_balanced_z'])
    bt = [spearmanr(*pd.DataFrame({'a': tc, 'b': W['index_balanced_z']}).sample(len(W), replace=True, random_state=b).T.to_numpy())[0] for b in range(2000)]
    lo, hi = np.nanpercentile(bt, [2.5, 97.5])
    rf = spearmanr(tc[fem_w], W.loc[fem_w, 'index_balanced_z'])[0]; rm = spearmanr(tc[~fem_w], W.loc[~fem_w, 'index_balanced_z'])[0]
    return dict(rho=r, ci_low=lo, ci_high=hi, p=p, rho_female=rf, rho_male=rm, n=len(W))
EL_ALL = EL                                              # registered profile, rechecked codes inserted
EL_NO_CONST = [c for c in EL if c not in ('el_many_outfits', 'el_title_card', 'el_formation_pose')]   # without near-constant elements
RES = pd.DataFrame([dict(version='registered profile, rechecked codes', **v1(EL_ALL)),
                    dict(version='without near-constant elements (outfits, title card, formation)', **v1(EL_NO_CONST))])
display(RES.round(3))
print('Report: the registered V1 (0.36) stays the registered result; these rows are the recheck promised in 3-6-4 and must be reported whatever they show.')
with pd.ExcelWriter(OUT / 'tables' / 'coding_recheck_results.xlsx', engine='xlsxwriter') as xw:
    REL2.to_excel(xw, sheet_name='reliability_recheck', index=False); RES.to_excel(xw, sheet_name='V1_recheck', index=False)
    B.to_excel(xw, sheet_name='codes_both', index=False)
