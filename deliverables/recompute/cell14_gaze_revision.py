# 14) REVISION ANALYSES (examination round). Paste as a new cell AFTER cell 13 of KPOP_Gaze_Analysis_v1_2 and run.
#     Needs everything from cells 1-13 in the same session (P, TR, S, TRI, G, CK, ES, RB, B, FEAT, h1a, excerpt_level, HI, LO, F_hi, ...).
#     Writes gaze/revision_results.xlsx and gaze/pip_freeze_gaze.txt. Send me only revision_results.xlsx.
import subprocess, time
t0 = time.time(); REV = {}

# (0) Bug fix: the old build() took the clip and in_video masks from the global G even when another gaze table was passed.
def build(pids, clips=None, sigma_deg=SIGMA_DEG, sigma_frac=None, bins=range(1, EXC_S), drop_post_cut=False, n_shuffle=N_SHUFFLE,
          seed=1, min_samples=MIN_SAMPLES, g_source=None, sigma_by_pid=None):
    clips = clips or CLIPS; G_ = G if g_source is None else g_source
    g = G_[G_.pid.isin(pids) & G_['clip'].isin(clips) & G_.in_video & G_.bin.isin(list(bins))]
    if drop_post_cut: g = g[~g.post_cut]
    cells = {}
    for (p, c, b), x in g.groupby(['pid', 'clip', 'bin']):
        if len(x) >= min_samples: cells[(p, c, b)] = (x.u.values, x.v.values)
    maps = {}
    for (p, c, b), (u, v) in cells.items():
        gh = grid_h(c); m = np.zeros((gh, GRID_W))
        np.add.at(m, (np.minimum((v * gh).astype(int), gh - 1), np.minimum((u * GRID_W).astype(int), GRID_W - 1)), 1)
        sd_deg = sigma_by_pid.get(p, sigma_deg) if sigma_by_pid else sigma_deg
        s = sigma_frac * GRID_W if sigma_frac else sd_deg * PPD[p] / RW[(p, c)] * GRID_W
        m = gaussian_filter(m, s, mode='constant'); maps[(p, c, b)] = m / m.sum()
    rng = np.random.default_rng(seed); out = []; by_cb, by_p = {}, {}
    for k in cells: by_p.setdefault(k[0], []).append(k)
    for (p, c, b) in maps: by_cb.setdefault((c, b), []).append(p)
    for (c, b), ps in by_cb.items():
        if len(ps) < 3: continue
        gh = grid_h(c); tot = sum(maps[(q, c, b)] for q in ps)
        for p in ps:
            C = (tot - maps[(p, c, b)]) / (len(ps) - 1); sd = C.std()
            if sd == 0: continue
            Z = (C - C.mean()) / sd
            def nss(u, v): return Z[np.minimum((v * gh).astype(int), gh - 1), np.minimum((u * GRID_W).astype(int), GRID_W - 1)].mean()
            obs = nss(*cells[(p, c, b)]); pool = [k for k in by_p[p] if k[1] != c]
            if not pool: continue
            pm = np.array([nss(*cells[k]) for k in pool]); base = pm[rng.integers(0, len(pm), n_shuffle)].mean()
            same = [nss(*cells[k]) for k in pool if k[2] == b]
            cc = np.corrcoef(maps[(p, c, b)].ravel(), C.ravel())[0, 1]
            out.append((p, c, b, len(cells[(p, c, b)][0]), obs, base, np.mean(same) if same else np.nan, cc))
    R = pd.DataFrame(out, columns=['pid', 'clip', 'bin', 'n', 'nss', 'base', 'base_same', 'cc'])
    R['surplus'] = R.nss - R.base; R['surplus_same'] = R.nss - R.base_same
    return R

def make_G(pids, trials):   # same steps as cell 4 (drift-corrected gaze in video coordinates)
    g = S[S.pid.isin(pids)].merge(trials[['pid', 'clip', 'drift_dx', 'drift_dy', 'rect_l', 'rect_t', 'rect_w', 'rect_h', 'vw', 'vh']], on=['pid', 'clip'])
    g['xc'] = g.x - g.drift_dx; g['yc'] = g.y - g.drift_dy
    g['u'] = (g.xc - g.rect_l) / g.rect_w; g['v'] = (g.yc - g.rect_t) / g.rect_h
    g['in_video'] = g.u.between(0, 1, inclusive='left') & g.v.between(0, 1, inclusive='left')
    g = g[(g.vt >= 0) & (g.vt < EXC_S)].copy(); g['bin'] = np.floor(g.vt).astype(int)
    g['post_cut'] = [any(0 <= vt - c < POST_CUT for c in CUTS[cl]) for vt, cl in zip(g.vt, g['clip'])]
    return g.merge(P[['pid', 'ppd']], on='pid')

ROWS = []
def add(label, res): ROWS.append(dict(version=label, **res)); print(f'{time.time() - t0:6.0f}s  {label}')

add('primary, rebuilt with fixed build() (must equal cell 6)', h1a(excerpt_level(build(INC))))

# (1) drift-uncorrected and fixation-only sensitivity rows, now with the correct masks
G_nd = G.copy(); G_nd['u'] = (G_nd.x - G_nd.rect_l) / G_nd.rect_w; G_nd['v'] = (G_nd.y - G_nd.rect_t) / G_nd.rect_h
G_nd['in_video'] = G_nd.u.between(0, 1, inclusive='left') & G_nd.v.between(0, 1, inclusive='left')
add('drift-uncorrected gaze (mask bug fixed)', h1a(excerpt_level(build(INC, g_source=G_nd))))
add('fixation samples only (mask bug fixed)', h1a(excerpt_level(build(INC, g_source=fixations(G)))))

# (2) the participant screened out by the site although all 12 excerpts were watched
XP = P.loc[P.excl.str.startswith('screened out') & (P.n_trials == len(CLIPS)) & (P.acc_deg <= ACC_MAX_DEG), 'pid'].tolist()
print('screened-out participants with all excerpts and accuracy <= 4 deg:', XP)
if XP:
    TRX = TR[TR.pid.isin(XP)].copy(); TRX['trial_ok'] = (TRX.valid_share >= TRIAL_VALID) & ~TRX.left_fullscreen & ~TRX.tab_hidden & (TRX.stalls == 0)
    TRX = TRX[TRX.trial_ok]
    for r in TRX.itertuples(): RW[(r.pid, r.clip)] = r.rect_w
    G_x = pd.concat([G, make_G(XP, TRX)], ignore_index=True)
    ES_x = excerpt_level(build(INC + XP, g_source=G_x))
    add(f'with the screened-out participant(s) {XP}', h1a(ES_x))
    REV['ES_with_excluded'] = ES_x.reset_index()

# (3) accuracy from all three validations (start, mid-session, end)
P['err3_deg'] = P[['acc_deg', 'mid_err_deg', 'end_err_deg']].mean(axis=1, skipna=True)
p3v = P.loc[P.included & (P.err3_deg <= ACC_MAX_DEG), 'pid'].tolist()
add(f'exclusion by mean of three validations <= 4 deg ({len(p3v)} participants)', h1a(excerpt_level(build(p3v))) if len(p3v) >= 3 else dict(n=len(p3v)))
sig = {p: max(SIGMA_DEG, e) for p, e in P.set_index('pid').err3_deg.items() if e == e}
add('per-person smoothing: sigma = max(4, mean of three validation errors) deg', h1a(excerpt_level(build(INC, sigma_by_pid=sig))))

# (4) bootstrap stratified by group gender: each draw keeps one female and one male pair (2 + 2 excerpts per level)
def h1a_strat(E, boot=N_BOOT, seed=7):
    d = (E[HI].mean(1) - E[LO].mean(1)).dropna(); X = E.loc[d.index]; rng = np.random.default_rng(seed); bs = []
    for _ in range(boot):
        pi = rng.integers(0, len(X), len(X))
        h = list(rng.choice(F_hi, len(F_hi))) + list(rng.choice(M_hi, len(M_hi))); l = list(rng.choice(F_lo, len(F_lo))) + list(rng.choice(M_lo, len(M_lo)))
        bs.append((X.iloc[pi][h].mean(1) - X.iloc[pi][l].mean(1)).mean())
    lo_, hi_ = np.nanpercentile(bs, [2.5, 97.5]); m = d.mean()
    return dict(n=len(d), mean_diff=m, ci_low=lo_, ci_high=hi_, n_positive=int((d > 0).sum()),
                verdict='consistent with H1a' if m > 0 and lo_ > 0 else ('inconsistent with H1a' if m <= 0 else 'indeterminate'))
def h1a_people_only(E, boot=N_BOOT, seed=7):
    d = (E[HI].mean(1) - E[LO].mean(1)).dropna(); rng = np.random.default_rng(seed)
    bs = [d.iloc[rng.integers(0, len(d), len(d))].mean() for _ in range(boot)]; lo_, hi_ = np.percentile(bs, [2.5, 97.5])
    return dict(n=len(d), mean_diff=d.mean(), ci_low=lo_, ci_high=hi_, n_positive=int((d > 0).sum()), verdict='reference only (excerpts fixed)')
add('bootstrap stratified by group gender', h1a_strat(ES))
add('bootstrap over participants only (excerpts treated as fixed; reference)', h1a_people_only(ES))

# (5) viewer gender (exploratory)
for gv, x in P[P.included].groupby('gender'):
    ids = [p for p in x.pid if p in ES.index]
    if len(ids) >= 3: add(f'viewer gender = {gv} ({len(ids)} viewers; exploratory)', h1a(ES.loc[ids]))
REV['H1a_revision'] = pd.DataFrame(ROWS)

# (6) H1c with the 12 excerpts as the units: slope of the excerpt mean surplus on the index, permutation p and participant bootstrap CI
xi = CK.set_index('clip').excerpt_index_z.reindex(CLIPS).to_numpy(); ym = ES[CLIPS].mean().to_numpy()
slope = lambda x, y: np.polyfit(x, y, 1)[0]
b0 = slope(xi, ym); rng = np.random.default_rng(11)
perm = np.array([slope(rng.permutation(xi), ym) for _ in range(20000)])
bs = np.array([slope(xi, ES.iloc[rng.integers(0, len(ES), len(ES))][CLIPS].mean().to_numpy()) for _ in range(N_BOOT)])
bs_both = []
for _ in range(N_BOOT):   # participants and excerpts both resampled
    k = rng.integers(0, 12, 12); E_ = ES.iloc[rng.integers(0, len(ES), len(ES))][CLIPS].mean().to_numpy()
    if len(set(xi[k])) > 2: bs_both.append(slope(xi[k], E_[k]))
rs, rp = spearmanr(xi, ym)
REV['H1c_12_points'] = pd.DataFrame([
    dict(quantity='slope of excerpt mean surplus on excerpt index (12 points)', value=b0),
    dict(quantity='permutation p, two-sided (index shuffled over the 12 excerpts, 20000 draws)', value=np.mean(np.abs(perm) >= abs(b0))),
    dict(quantity='permutation p, one-sided (slope > 0)', value=np.mean(perm >= b0)),
    dict(quantity='95% CI, participants resampled', value=f'{np.percentile(bs, 2.5):.4f} to {np.percentile(bs, 97.5):.4f}'),
    dict(quantity='95% CI, participants and excerpts resampled', value=f'{np.percentile(bs_both, 2.5):.4f} to {np.percentile(bs_both, 97.5):.4f}'),
    dict(quantity='Spearman rho (12 excerpts)', value=rs), dict(quantity='Spearman p', value=rp)])
print('H1c 12 points done', f'{time.time() - t0:.0f}s')

# (7) H1b with a participant x excerpt random component (bins of one viewer on one excerpt are not independent)
Bp = B.copy(); Bp['pc'] = Bp.pid.astype(str) + '_' + Bp['clip'].astype(str); Bp['one'] = 1
f_ = 'surplus ~ high + female + lum_z + con_z + mot_z + cuts_z'
Bp = Bp.dropna(subset=['surplus', 'lum_z', 'con_z', 'mot_z', 'cuts_z'])
try:
    m = smf.mixedlm(f_, Bp, groups='one', vc_formula={'pid': '0 + C(pid)', 'clip': '0 + C(clip)', 'pc': '0 + C(pc)'}, re_formula='0').fit(reml=True, method='lbfgs')
    REV['H1b_pid_x_excerpt'] = pd.DataFrame(dict(coef=m.params, ci_low=m.conf_int()[0], ci_high=m.conf_int()[1], p=m.pvalues)).rename_axis('term').reset_index().assign(converged=m.converged, n_obs=len(Bp))
except Exception as e:
    print('H1b with pid x excerpt failed:', e); REV['H1b_pid_x_excerpt'] = pd.DataFrame([dict(term='failed', note=str(e))])
print('H1b done', f'{time.time() - t0:.0f}s')

# (8) why did the validation error grow during the session?
Qx = P[P.included].copy()
Qx['growth_mid'] = Qx.mid_err_deg - Qx.acc_deg; Qx['growth_end'] = Qx.end_err_deg - Qx.acc_deg
Qx = Qx.merge(Q[['pid', 'drift_deg', 'rate_hz', 'frame_lag_ms']], on='pid', how='left')
cor = []
for y in ['growth_mid', 'growth_end', 'end_err_deg']:
    for x in ['acc_deg', 'prec_deg', 'n_calibrations', 'view_dist_mm', 'ppd', 'rate_hz', 'drift_deg', 'preload_s', 'geometry_nominal', 'no_card']:
        j = Qx[[x, y]].dropna().astype(float)
        if len(j) > 5 and j[x].std() > 0: r, p = spearmanr(j[x], j[y]); cor.append(dict(outcome=y, predictor=x, n=len(j), rho=r, p=p))
REV['error_growth_correlates'] = pd.DataFrame(cor)
Tq = TRI.merge(P[['pid', 'ppd']], on='pid'); Tq['drift_deg'] = np.hypot(Tq.drift_dx, Tq.drift_dy) / Tq.ppd
REV['drift_by_trial_order'] = Tq.groupby('order').agg(n=('pid', 'size'), drift_deg_mean=('drift_deg', 'mean'), drift_deg_median=('drift_deg', 'median')).reset_index()
try:
    md = smf.mixedlm('drift_deg ~ order', Tq.dropna(subset=['drift_deg']), groups='pid').fit()
    REV['drift_order_model'] = pd.DataFrame(dict(coef=md.params, ci_low=md.conf_int()[0], ci_high=md.conf_int()[1], p=md.pvalues)).rename_axis('term').reset_index()
except Exception as e: print('drift model failed:', e)
REV['participant_errors'] = Qx[['pid', 'acc_deg', 'mid_err_deg', 'end_err_deg', 'err3_deg', 'growth_mid', 'growth_end', 'n_calibrations', 'drift_deg']]

# (9) package versions for Appendix C
(GZ / 'pip_freeze_gaze.txt').write_text(subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True).stdout)

with pd.ExcelWriter(GZ / 'revision_results.xlsx', engine='xlsxwriter') as xw:
    for k, v in REV.items(): v.to_excel(xw, sheet_name=k[:31], index=False)
display(REV['H1a_revision'].round(3)); display(REV['H1c_12_points']); display(REV['H1b_pid_x_excerpt'].round(4))
print('saved:', GZ / 'revision_results.xlsx', '| total', f'{(time.time() - t0) / 60:.1f} min')
