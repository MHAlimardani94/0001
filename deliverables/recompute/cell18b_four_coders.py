# 18b) FOUR CODERS: reliability of every code for the old pair, the new pair and all four together,
#      then one value per video = mean of all coders who coded it (more coders -> more reliable mean).
#      Run right AFTER cell 18. Put the two new files in OUT/tables as coding_coder3.xlsx and coding_coder4.xlsx
#      (same template as before, sheet 'Video_level'). Cells 24 and 25 then use the four-coder values.
#      Writes tables/coding_four_coders.xlsx. Send me only that file.
C = {}
for k in (1, 2, 3, 4):
    d = pd.read_excel(OUT / 'tables' / f'coding_coder{k}.xlsx', sheet_name='Video_level')
    d = d[d['code_id'].astype(str).str.fullmatch(r'V\d\d')].copy(); d[list(LEVEL)] = d[list(LEVEL)].apply(pd.to_numeric, errors='coerce')
    C[k] = d.set_index('code_id'); print(f'coder {k}: videos with codes =', int(d[EL].notna().any(axis=1).sum()))
ids = sorted(set().union(*[c.index for c in C.values()]))
def kalpha(c, who):
    M = np.array([C[k][c].reindex(ids).to_numpy(float) for k in who])
    if np.isfinite(M).sum() < 4 or np.nanstd(M) == 0: return np.nan
    return krippendorff.alpha(reliability_data=M, level_of_measurement=LEVEL[c])
REL4 = pd.DataFrame([dict(code=c, level=LEVEL[c], alpha_old_pair=kalpha(c, (1, 2)), alpha_new_pair=kalpha(c, (3, 4)),
                          alpha_all_four=kalpha(c, (1, 2, 3, 4)),
                          n_videos_all_four=int(np.isfinite(np.array([C[k][c].reindex(ids).to_numpy(float) for k in (1, 2, 3, 4)])).sum(0).__ge__(2).sum()))
                     for c in LEVEL])
for col in ['alpha_old_pair', 'alpha_new_pair', 'alpha_all_four']: REL4[col.replace('alpha', 'ok')] = REL4[col] >= .67
display(REL4.round(3))

# one value per video from all four coders -> replaces V for cells 24 and 25
allc = pd.concat([C[k].reset_index() for k in C]).dropna(subset=EL, how='all')
V = allc.groupby('code_id')[EL + SH + ['typicality_1to5', 'sexualized_framing']].mean().reset_index()
V = V.merge(blind, on='code_id').merge(T[['file_name', 'gender', 'index_balanced_z']], on='file_name')
fem_v = (V['gender'].str.lower() == 'female').to_numpy()
def v1_of(cols):
    X = l2n(np.c_[V[cols].to_numpy(float), V[SH].to_numpy(float) / 3]); Sp = X @ X.T; np.fill_diagonal(Sp, np.nan)
    tc = zs(balanced(Sp, fem_v)); r, p = spearmanr(tc, V['index_balanced_z'])
    bt = [spearmanr(*pd.DataFrame({'a': tc, 'b': V['index_balanced_z']}).sample(len(V), replace=True, random_state=b).T.to_numpy())[0] for b in range(2000)]
    return dict(rho=r, ci_low=np.nanpercentile(bt, 2.5), ci_high=np.nanpercentile(bt, 97.5), p=p, n=len(V))
reliable = [c for c in EL if REL4.set_index('code').loc[c, 'alpha_all_four'] >= .67]
V1_4 = pd.DataFrame([dict(version='V1, four-coder means, all 8 elements + 3 shares', **v1_of(EL)),
                     dict(version=f'V1, four-coder means, only elements reliable across four coders ({len(reliable)})', **(v1_of(reliable) if reliable else {})),
                     dict(version='V1, only the 4 elements all four experts rated relevant (+ the 3 shares)', **v1_of(['el_group_dance_chorus', 'el_signature_move', 'el_solo_closeups', 'el_title_card']))])
display(V1_4.round(3))
with pd.ExcelWriter(OUT / 'tables' / 'coding_four_coders.xlsx', engine='xlsxwriter') as xw:
    REL4.to_excel(xw, sheet_name='reliability', index=False); V1_4.to_excel(xw, sheet_name='V1_four_coders', index=False)
    V.to_excel(xw, sheet_name='video_means', index=False)
print('saved:', OUT / 'tables' / 'coding_four_coders.xlsx', '| V now holds four-coder means: run cell 24 next')
