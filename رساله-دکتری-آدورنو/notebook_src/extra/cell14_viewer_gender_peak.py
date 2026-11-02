# 14) EXPLORATORY (not preregistered): women vs men viewers in the two sexualised, low-standardised female K-pop excerpts
# For every 1-s bin: one gaze map per viewer (same 4-deg smoothing as the main analysis), averaged within women and within men.
# Difference statistic = 1 - Pearson r between the women map and the men map (0 = same places, larger = looking at different places).
# Significance: permutation test (viewer gender labels shuffled 2000 times). p_fwe uses the maximum over all seconds of both clips,
# so it already corrects for having searched for the peak. Then: what are they looking at in the peak second (face / below face / other),
# and a picture of that frame with women's gaze in pink and men's gaze in blue.
from scipy.ndimage import gaussian_filter
W_ID, M_ID = 'زن', 'مرد'                       # values of the gender question on the site
VG = P.set_index('pid').gender
SEXC = CK.loc[(CK.corpus == 'kpop') & (CK.level == 'low') & (CK.gender == 'female'), 'clip'].tolist()
N_PERM = 2000; rng = np.random.default_rng(14)
print('excerpts:', SEXC, '| women:', int((VG[INC] == W_ID).sum()), '| men:', int((VG[INC] == M_ID).sum()))

def person_maps(clip, sec):
    gh = grid_h(clip)
    g = G[(G['clip'] == clip) & G.in_video & (G.bin == sec)]
    maps, sex, pids = [], [], []
    for p, x in g.groupby('pid'):
        if len(x) < MIN_SAMPLES or VG.get(p) not in (W_ID, M_ID) or (p, clip) not in RW: continue
        h = np.zeros((gh, GRID_W))
        np.add.at(h, (np.minimum((x.v * gh).astype(int), gh - 1), np.minimum((x.u * GRID_W).astype(int), GRID_W - 1)), 1)
        h = gaussian_filter(h, SIGMA_DEG * PPD[p] / RW[(p, clip)] * GRID_W, mode='constant')
        if h.sum() > 0: maps.append(h / h.sum()); sex.append(VG[p]); pids.append(p)
    return np.array(maps), np.array(sex), pids

def dissim(M, is_w):
    a, b = M[is_w].mean(0), M[~is_w].mean(0)
    return 1 - np.corrcoef(a, b)[0, 1]

rows, PERM = [], {}
for c in SEXC:
    for sec in range(1, EXC_S):
        maps, sex, pids = person_maps(c, sec)
        is_w = sex == W_ID
        if is_w.sum() < 3 or (~is_w).sum() < 3: continue
        M = maps.reshape(len(maps), -1); obs = dissim(M, is_w)
        perm = np.array([dissim(M, rng.permutation(is_w)) for _ in range(N_PERM)])
        PERM[(c, sec)] = perm
        rows.append(dict(clip=c, second=sec, n_women=int(is_w.sum()), n_men=int((~is_w).sum()), dissimilarity=obs,
                         perm_mean=perm.mean(), p_uncorrected=(np.sum(perm >= obs) + 1) / (N_PERM + 1)))
GD = pd.DataFrame(rows)
maxperm = np.max(np.vstack([PERM[(r.clip, r.second)] for r in GD.itertuples()]), axis=0)   # max over all seconds, per permutation
GD['p_fwe'] = [(np.sum(maxperm >= d) + 1) / (N_PERM + 1) for d in GD.dissimilarity]
GD['excess'] = GD.dissimilarity - GD.perm_mean                                               # difference beyond what random groups give

# what is looked at, per second, by women and by men (face / below face / other; each viewer weighted equally)
A = GA[GA['clip'].isin(SEXC)].copy(); A['viewer'] = A.pid.map(VG)
SH = A[A.viewer.isin([W_ID, M_ID])].groupby(['clip', 'bin', 'viewer', 'pid']).aoi.value_counts(normalize=True).unstack(fill_value=0)
for k in ['face', 'body', 'other']:
    if k not in SH: SH[k] = 0.0
SH = SH.groupby(['clip', 'bin', 'viewer'])[['face', 'body', 'other']].mean().unstack('viewer')
for k in ['face', 'body', 'other']:
    GD[f'{k}_women'] = [SH.loc[(r.clip, r.second), (k, W_ID)] if (r.clip, r.second) in SH.index else np.nan for r in GD.itertuples()]
    GD[f'{k}_men'] = [SH.loc[(r.clip, r.second), (k, M_ID)] if (r.clip, r.second) in SH.index else np.nan for r in GD.itertuples()]
display(GD.sort_values('excess', ascending=False).head(8).round(3))

# whole-excerpt test: share of gaze below the face, women vs men (permutation over viewers)
BT = []
for c in SEXC:
    x = AOI_P[AOI_P['clip'] == c].assign(viewer=lambda d: d.pid.map(VG)); x = x[x.viewer.isin([W_ID, M_ID])]
    b = x.body.values if 'body' in x else np.zeros(len(x)); w = (x.viewer == W_ID).values
    obs = b[~w].mean() - b[w].mean(); perm = np.array([b[~(pw := rng.permutation(w))].mean() - b[pw].mean() for _ in range(N_PERM)])
    BT.append(dict(clip=c, body_share_men=b[~w].mean(), body_share_women=b[w].mean(), men_minus_women=obs,
                   p_two_sided=(np.sum(np.abs(perm) >= abs(obs)) + 1) / (N_PERM + 1)))
BT = pd.DataFrame(BT); print('Whole excerpt: share of gaze below the face'); display(BT.round(3))

# time course with the family-wise 95% threshold
fig, ax = plt.subplots(1, len(SEXC), figsize=(6 * len(SEXC), 3), sharey=True)
for a, c in zip(np.atleast_1d(ax), SEXC):
    d = GD[GD['clip'] == c]; a.plot(d.second, d.dissimilarity, 'o-', color='#7b2cbf', label='women vs men')
    a.plot(d.second, d.perm_mean, '--', color='grey', label='random split (mean)')
    a.axhline(np.percentile(maxperm, 95), color='red', lw=.8, label='95% family-wise threshold')
    a.set_title(c); a.set_xlabel('second'); a.legend(fontsize=7)
np.atleast_1d(ax)[0].set_ylabel('1 - r (women map, men map)'); plt.tight_layout(); plt.savefig(FIG / 'viewer_gender_timecourse.png', dpi=150); plt.show()

# picture of the peak second of each excerpt: women pink, men blue, overlap white-ish
def group_density(clip, sec, sex_id, Wd, Hd):
    maps, sex, _ = person_maps(clip, sec); m = maps[sex == sex_id].mean(0) if (sex == sex_id).any() else np.zeros((grid_h(clip), GRID_W))
    return cv2.resize(m, (Wd, Hd), interpolation=cv2.INTER_CUBIC)
for c in SEXC:
    r = GD[GD['clip'] == c].sort_values('excess', ascending=False).iloc[0]; sec = int(r.second)
    fr = frame_at(c, sec + 0.5); Hf, Wf = fr.shape[:2]
    dw, dm = group_density(c, sec, W_ID, Wf, Hf), group_density(c, sec, M_ID, Wf, Hf)
    dw, dm = dw / (dw.max() or 1), dm / (dm.max() or 1)
    base = (cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR) * 0.45).astype(np.float32)
    pink, blue = np.array([180, 105, 255], np.float32), np.array([255, 140, 40], np.float32)      # BGR
    aw, am = (0.85 * np.clip((dw - .2) / .8, 0, 1))[..., None], (0.85 * np.clip((dm - .2) / .8, 0, 1))[..., None]
    img = np.clip(base * (1 - np.maximum(aw, am)) + pink * aw + blue * am, 0, 255).astype(np.uint8)
    out = FIG / f'viewer_gender_peak_{c}_s{sec}.png'; cv2.imwrite(str(out), img)
    plt.figure(figsize=(9, 5)); plt.imshow(img[..., ::-1]); plt.axis('off')
    plt.title(f"{c}, second {sec}: women = pink, men = blue | 1-r = {r.dissimilarity:.2f}, p_fwe = {r.p_fwe:.3f} | "
              f"below face: women {r.body_women:.0%}, men {r.body_men:.0%}", fontsize=9)
    plt.show(); print('saved', out)

with pd.ExcelWriter(GZ / 'viewer_gender_peak.xlsx') as xw:
    GD.to_excel(xw, sheet_name='per_second', index=False); BT.to_excel(xw, sheet_name='whole_excerpt_body', index=False)
print('EXPLORATORY ONLY (not preregistered). p_fwe < .05 means the peak difference is larger than the largest difference random women/men splits produce.')
