# 15) FURTHER CHECKS of the gaze analysis. Run cells 1-9 first (skip 10-14), then this cell.
#     Uses everything from cells 1-9 (recs, P, TR, TRI, S, G, CK, ES, RB, B, EL, FEAT, FACES, h1a, h1a_strat, build, make_G, ...).
#     Writes gaze/checks_results.xlsx. Send me only that file.
import time, json
# build() with the mask fix (same as in cell 14), so this cell does not need cell 14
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

t0 = time.time(); CHK = {}
say = lambda m: print(f'{time.time() - t0:6.0f}s  {m}')

# (1) Time-shifted baseline inside the same excerpt: a viewer's gaze at second b scored against the consensus of the
#     other viewers at a different second b' (|b - b'| >= 3) of the SAME excerpt. Surplus then measures moment-to-moment
#     synchrony, not a fixed favourite spot of the frame.
def build_shift(pids, clips=None, min_gap=3, seed=1):
    clips = clips or CLIPS
    g = G[G.pid.isin(pids) & G['clip'].isin(clips) & G.in_video & G.bin.isin(list(range(1, EXC_S)))]
    cells = {k: (x.u.values, x.v.values) for k, x in g.groupby(['pid', 'clip', 'bin']) if len(x) >= MIN_SAMPLES}
    maps = {}
    for (p, c, b), (u, v) in cells.items():
        gh = grid_h(c); m = np.zeros((gh, GRID_W))
        np.add.at(m, (np.minimum((v * gh).astype(int), gh - 1), np.minimum((u * GRID_W).astype(int), GRID_W - 1)), 1)
        m = gaussian_filter(m, SIGMA_DEG * PPD[p] / RW[(p, c)] * GRID_W, mode='constant'); maps[(p, c, b)] = m / m.sum()
    by_cb = {}
    for (p, c, b) in maps: by_cb.setdefault((c, b), []).append(p)
    Z = {}
    for (c, b), ps in by_cb.items():
        if len(ps) < 3: continue
        tot = sum(maps[(q, c, b)] for q in ps)
        for p in ps:
            C = (tot - maps[(p, c, b)]) / (len(ps) - 1); sd = C.std()
            if sd > 0: Z[(p, c, b)] = (C - C.mean()) / sd
    def nss(Zm, c, u, v): gh = grid_h(c); return Zm[np.minimum((v * gh).astype(int), gh - 1), np.minimum((u * GRID_W).astype(int), GRID_W - 1)].mean()
    out = []
    for (p, c, b), Zm in Z.items():
        obs = nss(Zm, c, *cells[(p, c, b)])
        other = [nss(Z[(p, c, b2)], c, *cells[(p, c, b)]) for b2 in range(1, EXC_S) if abs(b2 - b) >= min_gap and (p, c, b2) in Z]
        if other: out.append((p, c, b, obs, np.mean(other)))
    R = pd.DataFrame(out, columns=['pid', 'clip', 'bin', 'nss', 'base_shift']); R['surplus'] = R.nss - R.base_shift
    return R
RS = build_shift(INC); ES_s = excerpt_level(RS)
rows = [dict(analysis='H1a, time-shifted baseline (same excerpt, |shift| >= 3 s)', **h1a(ES_s))]
ELs = ES_s.stack().rename('surplus').reset_index().merge(CK, on='clip')
m_ = mixed('surplus ~ excerpt_index_z + female', ELs)
if len(m_): rows.append(dict(analysis='H1c slope, time-shifted baseline', mean_diff=m_.loc['excerpt_index_z', 'coef'], ci_low=m_.loc['excerpt_index_z', 'ci_low'], ci_high=m_.loc['excerpt_index_z', 'ci_high']))
say('time-shifted baseline done')

# (2) Concentration of the consensus map (entropy; lower = gaze piled on one spot) per excerpt, and H1c controlling for it
def ent(m): q = m.ravel() / m.sum(); q = q[q > 0]; return float(-(q * np.log(q)).sum())
CONC = []
for c in CLIPS:
    g = G[(G['clip'] == c) & G.in_video & G.pid.isin(INC)]; gh = grid_h(c); es = []
    for b, x in g.groupby('bin'):
        m = np.zeros((gh, GRID_W)); np.add.at(m, (np.minimum((x.v.values * gh).astype(int), gh - 1), np.minimum((x.u.values * GRID_W).astype(int), GRID_W - 1)), 1)
        es.append(ent(gaussian_filter(m, 2, mode='constant')))
    CONC.append(dict(clip=c, consensus_entropy=np.mean(es)))
CONC = pd.DataFrame(CONC).merge(CK[['clip', 'excerpt_index_z']], on='clip')
CONC['mean_surplus'] = ES[CLIPS].mean().reindex(CONC['clip']).values
ELc = EL.merge(CONC[['clip', 'consensus_entropy']], on='clip'); ELc['ent_s'] = (ELc.consensus_entropy - ELc.consensus_entropy.mean()) / ELc.consensus_entropy.std()
m_ = mixed('surplus ~ excerpt_index_z + female + ent_s', ELc)
if len(m_): rows.append(dict(analysis='H1c slope controlling consensus concentration', mean_diff=m_.loc['excerpt_index_z', 'coef'], ci_low=m_.loc['excerpt_index_z', 'ci_low'], ci_high=m_.loc['excerpt_index_z', 'ci_high']))
r_, p_ = spearmanr(CONC.consensus_entropy, CONC.mean_surplus); rows.append(dict(analysis='rho(consensus entropy, excerpt mean surplus), 12 excerpts', mean_diff=r_, ci_low=np.nan, ci_high=p_))
CHK['concentration_by_excerpt'] = CONC

# (3) Bootstrap seeds and leave-one-out with 2000 draws
for sd in [1, 2, 3, 4, 5]: rows.append(dict(analysis=f'H1a primary, bootstrap seed {sd}', **h1a(ES, seed=sd)))
LOO2 = [dict(left_out='participant ' + p, **h1a(excerpt_level(build([q for q in INC if q != p])), boot=N_BOOT)) for p in INC]
LOO2 += [dict(left_out='excerpt ' + c, **h1a(excerpt_level(build(INC, clips=[k for k in CLIPS if k != c])), [h for h in HI if h != c], [l for l in LO if l != c], boot=N_BOOT)) for c in HI + LO]
CHK['H1a_leave_one_out_2000'] = pd.DataFrame(LOO2); say('leave-one-out done')

# (4) H1c with 12 points, leaving out one excerpt at a time (permutation p each time)
xi_all = CK.set_index('clip').excerpt_index_z
L12 = []
for c in CLIPS:
    keep = [k for k in CLIPS if k != c]; x_ = xi_all.reindex(keep).to_numpy(); y_ = ES[keep].mean().to_numpy(); b_ = np.polyfit(x_, y_, 1)[0]
    rng = np.random.default_rng(3); pm = np.array([np.polyfit(rng.permutation(x_), y_, 1)[0] for _ in range(10000)])
    L12.append(dict(left_out=c, slope=b_, perm_p_two_sided=np.mean(np.abs(pm) >= abs(b_))))
CHK['H1c_12pt_leave_one_out'] = pd.DataFrame(L12)

# (5) H1a by geometry group (nominal fallback geometry or measured)
for lab, grp in [('measured geometry', P.loc[P.included & ~P.geometry_nominal, 'pid']), ('nominal geometry', P.loc[P.included & P.geometry_nominal, 'pid'])]:
    ids = [p for p in grp if p in ES.index]
    if len(ids) >= 3: rows.append(dict(analysis=f'H1a, {lab} ({len(ids)} viewers; subgroup of the primary estimate)', **h1a(ES.loc[ids])))

# (6) Surplus and drift on the fixation cross: does a larger drift go with a smaller surplus?
Td = TRI.merge(P[['pid', 'ppd']], on='pid'); Td['drift_deg'] = np.hypot(Td.drift_dx, Td.drift_dy) / Td.ppd
Td = Td.merge(ES.stack().rename('surplus').reset_index(), on=['pid', 'clip'])
r_, p_ = spearmanr(Td.drift_deg, Td.surplus); rows.append(dict(analysis='rho(drift on cross, surplus), viewer x excerpt', mean_diff=r_, ci_low=np.nan, ci_high=p_))
pp = Td.groupby('pid')[['drift_deg', 'surplus']].mean(); r_, p_ = spearmanr(pp.drift_deg, pp.surplus)
rows.append(dict(analysis='rho(mean drift, mean surplus), 28 viewers', mean_diff=r_, ci_low=np.nan, ci_high=p_))

# (7) Familiarity: H1a adjusted for the difference in song familiarity between high and low excerpts
fam = TRI.pivot_table(index='pid', columns='clip', values='fam_song')
dd = pd.DataFrame(dict(d=ES[HI].mean(1) - ES[LO].mean(1), fam_d=fam.reindex(columns=HI).mean(1) - fam.reindex(columns=LO).mean(1))).dropna()
dd['fam_c'] = dd.fam_d - dd.fam_d.mean()
mf = smf.ols('d ~ fam_c', dd).fit(); rows.append(dict(analysis='H1a adjusted for familiarity difference (intercept)', mean_diff=mf.params['Intercept'], ci_low=mf.conf_int().loc['Intercept', 0], ci_high=mf.conf_int().loc['Intercept', 1]))
rows.append(dict(analysis='familiarity: mean fam_song high minus low', mean_diff=dd.fam_d.mean(), ci_low=np.nan, ci_high=np.nan))

# (8) Position in the session: H1b and H1c with trial order as a covariate
Bo = B.merge(TRI[['pid', 'clip', 'order']], on=['pid', 'clip']); Bo['order_z'] = (Bo.order - Bo.order.mean()) / Bo.order.std()
m_ = mixed('surplus ~ high + female + lum_z + con_z + mot_z + cuts_z + order_z', Bo)
if len(m_): rows.append(dict(analysis='H1b level coefficient with trial order', mean_diff=m_.loc['high', 'coef'], ci_low=m_.loc['high', 'ci_low'], ci_high=m_.loc['high', 'ci_high']))
Eo = EL.merge(TRI[['pid', 'clip', 'order']], on=['pid', 'clip']); Eo['order_z'] = (Eo.order - Eo.order.mean()) / Eo.order.std()
m_ = mixed('surplus ~ excerpt_index_z + female + order_z', Eo)
if len(m_): rows.append(dict(analysis='H1c slope with trial order', mean_diff=m_.loc['excerpt_index_z', 'coef'], ci_low=m_.loc['excerpt_index_z', 'ci_low'], ci_high=m_.loc['excerpt_index_z', 'ci_high']))

# (9) Timing: gaze shifted by +100 and +200 ms relative to the video (unknown tracker latency)
for lag in [0.1, 0.2]:
    Gl = G.copy(); Gl['vt'] = Gl.vt - lag; Gl = Gl[(Gl.vt >= 0) & (Gl.vt < EXC_S)].copy(); Gl['bin'] = np.floor(Gl.vt).astype(int)
    rows.append(dict(analysis=f'H1a with gaze assigned {int(lag * 1000)} ms earlier in the video', **h1a(excerpt_level(build(INC, g_source=Gl)))))
say('lag versions done')

# (10) Reliability within excerpts: odd/even bins after removing each excerpt's mean
def sb(a, b): j = pd.concat([a, b], axis=1).dropna(); r = j.corr().iloc[0, 1]; return 2 * r / (1 + r)
o = RB[RB.bin % 2 == 1].groupby(['pid', 'clip']).surplus.mean(); e = RB[RB.bin % 2 == 0].groupby(['pid', 'clip']).surplus.mean()
oc = o - o.groupby(level='clip').transform('mean'); ec = e - e.groupby(level='clip').transform('mean')
rows.append(dict(analysis='split-half reliability within excerpts (excerpt means removed)', mean_diff=sb(oc, ec), ci_low=np.nan, ci_high=np.nan))
rows.append(dict(analysis='split-half reliability, raw (as registered)', mean_diff=sb(o, e), ci_low=np.nan, ci_high=np.nan))

# (11) Face box size in degrees (how coarse the face AOI is relative to the tracker error)
fs = []
for c in CLIPS:
    f = FACES[c]['faces']
    if len(f) == 0: continue
    wfrac = float(np.median(f[:, 3].astype(float)) / float(FACES[c]['W']))   # face box width as a share of the video width
    for p, x in TRI[TRI['clip'] == c].groupby('pid'):
        if wfrac == wfrac: fs.append(dict(clip=c, pid=p, face_w_deg=wfrac * x.rect_w.iloc[0] / PPD[p]))
CHK['face_size_deg'] = pd.DataFrame(fs).groupby('clip').face_w_deg.median().reset_index() if fs else pd.DataFrame([dict(note='face width not stored in FACES; skipped')])

# (12) Full-screen refusals and calibration attempts (from the raw records)
fsd = sum(json.dumps(d).count('fs_denied') for d in recs if d['participant_id'] in INC)
rows.append(dict(analysis='count of "fs_denied" entries in included sessions', mean_diff=fsd, ci_low=np.nan, ci_high=np.nan))
cal = []
for d in recs:
    if d['participant_id'] not in INC: continue
    for c in d.get('calibration', []): cal.append(dict(pid=d['participant_id'], **{k: (v if not isinstance(v, (dict, list)) else str(v)[:40]) for k, v in c.items() if k in ('pass', 'label', 'phase', 'when', 'after_trial', 'reason')}))
CHK['calibration_attempts'] = pd.DataFrame(cal) if cal else pd.DataFrame([dict(note='no calibration records')])

CHK['checks'] = pd.DataFrame(rows)
with pd.ExcelWriter(GZ / 'checks_results.xlsx', engine='xlsxwriter') as xw:
    for k, v in CHK.items(): v.to_excel(xw, sheet_name=k[:31], index=False)
display(CHK['checks'].round(3)); print('saved:', GZ / 'checks_results.xlsx', f'| {(time.time() - t0) / 60:.1f} min')
