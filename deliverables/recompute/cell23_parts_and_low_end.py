# 23) PART vs WHOLE and the LOW END. Paste as a new cell at the END of KPOP_Product_Analysis_v2_2 and run
#     after cells 1-6, 8, 9, 9b, 10 and 11 (same needs as cell 22: K, names, fem, V, S, balanced, zs, T).
#     Writes tables/parts_low_end.xlsx. Send me only that file.
from scipy.stats import spearmanr
PL = {}; rows = []
idx = zs(balanced(S, fem)); art = T.set_index('file_name').artist.reindex(names).to_numpy()
l2 = lambda X: X / np.linalg.norm(X, axis=1, keepdims=True)

# (A) Interchangeable parts: is an 8-second window of a video closer to windows of OTHER videos than to its own?
W = [l2(np.asarray(K[x]['W'], float)) for x in names]; own = np.concatenate([[i] * len(w) for i, w in enumerate(W)])
pos = np.concatenate([np.arange(len(w)) for w in W]); A = np.vstack(W); SIM = A @ A.T
near = (own[:, None] == own[None, :]) & (np.abs(pos[:, None] - pos[None, :]) <= 2)   # same video, overlapping or adjacent windows
SIM[near] = -np.inf
nn = SIM.argmax(1); other_act = art[own[nn]] != art[own]                       # nearest window is in a video of another act
swap = pd.Series(other_act).groupby(own).mean().to_numpy()
r, p = spearmanr(idx, swap)
rows.append(dict(check='rho(index, share of windows whose nearest window is in another act\'s video)', value=r, p=p))
for g, f_ in [('female', fem), ('male', ~fem)]:
    r_, p_ = spearmanr(idx[f_], swap[f_]); rows.append(dict(check=f'same, within {g} videos', value=r_, p=p_))
PL['parts_per_video'] = pd.DataFrame(dict(file_name=names, index_z=idx, share_parts_like_other_acts=swap))

# (B) Low end: do the least standardized videos share a SECOND template among themselves?
def coh(ix): s_ = V[ix] @ V[ix].T; return s_[np.triu_indices(len(ix), 1)].mean()
rng = np.random.default_rng(23); n = 15; o = np.argsort(idx)
rand = np.array([coh(rng.choice(len(names), n, replace=False)) for _ in range(5000)])
for lab, ix in [('lowest 15', o[:n]), ('highest 15', o[-n:])]:
    c = coh(ix); rows.append(dict(check=f'coherence among the {lab} videos (vs random 15)', value=c,
                                  random_median=np.median(rand), share_random_at_least_as_coherent=np.mean(rand >= c)))
lo = o[:n]; S_lo = V[lo] @ V[lo].T; np.fill_diagonal(S_lo, np.nan)
PL['lowest_15'] = pd.DataFrame(dict(file_name=np.array(names)[lo], artist=art[lo], index_z=idx[lo],
                                    mean_sim_to_other_low=np.nanmean(S_lo, 1))).sort_values('mean_sim_to_other_low', ascending=False)
PL['checks'] = pd.DataFrame(rows)
with pd.ExcelWriter(OUT / 'tables' / 'parts_low_end.xlsx', engine='xlsxwriter') as xw:
    for k_, v_ in PL.items(): v_.to_excel(xw, sheet_name=k_[:31], index=False)
display(PL['checks'].round(4)); display(PL['lowest_15'].round(3)); print('saved:', OUT / 'tables' / 'parts_low_end.xlsx')
