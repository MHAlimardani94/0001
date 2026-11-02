# 15b) HEATMAPS AT MOMENTS: 4 K-pop excerpts (2 high, 2 low) and the 4 indie excerpts, each at 3 moments (5 s, 10 s, 15 s).
#      Each panel uses only the gaze within +-0.5 s of the shown frame (the earlier figure pooled all 20 s on one frame,
#      which piles every moment onto the screen centre). A fourth column shows where the excerpt draws gaze
#      MORE than the average of all 12 excerpts (removes the common pull to the screen centre).
#      Run after cell 15 in the gaze notebook (needs G, GA, CK, CLIPS, density_fast, overlay, frame_at, FIG, CMAP).
#      Writes figures/heatmaps_moments_kpop.png and figures/heatmaps_moments_indie.png. Send me both PNGs.
T_SHOW = [5, 10, 15]; HALF = 0.5
ck = CK.set_index('clip')
kp = ck[ck.corpus == 'kpop']
pick = list(kp[kp.level == 'high'].sort_values('excerpt_index_z', ascending=False).index[:2]) + \
       list(kp[kp.level == 'low'].sort_values('excerpt_index_z').index[:2])
Wd = 240
def dens_window(clip, t, Hd):
    g = G[(G['clip'] == clip) & G.in_video & (G.vt >= t - HALF) & (G.vt < t + HALF)]
    return density_fast(clip, Wd, Hd, g) if len(g) else np.zeros((Hd, Wd)), g.pid.nunique()
# average map of all 12 excerpts over the whole clip (the shared centre pull), on a common grid
Hc = int(Wd * 9 / 16)
def whole(clip):
    m = density_fast(clip, Wd, Hc, G[(G['clip'] == clip) & G.in_video]); return m / m.sum() if m.sum() else m
MEAN = np.mean([whole(c) for c in CLIPS], axis=0)
def draw(pick, fname):
    fig, ax = plt.subplots(len(pick), 4, figsize=(17, 3.4 * len(pick)))
    for r, c in enumerate(pick):
        for j, t in enumerate(T_SHOW):
            fr = frame_at(c, t); Hf, Wf = fr.shape[:2]; Hd = int(Wd * Hf / Wf)
            d, n = dens_window(c, t, Hd); d = cv2.resize(d, (Wf, Hf))
            ax[r, j].imshow(overlay(fr, d, np.percentile(d, 99.5) if d.max() > 0 else 1)[..., ::-1])
            ax[r, j].set_title(f"{c} ({ck.loc[c, 'corpus']}, {ck.loc[c, 'level']}), {t} s, {n} viewers", fontsize=9); ax[r, j].axis('off')
        fr = frame_at(c, 10); Hf, Wf = fr.shape[:2]
        diff = cv2.resize(whole(c), (Wd, Hc)) - MEAN; diff = cv2.resize(np.clip(diff, 0, None), (Wf, Hf))
        ax[r, 3].imshow(overlay(fr, diff, np.percentile(diff, 99.5) if diff.max() > 0 else 1)[..., ::-1])
        ax[r, 3].set_title(f"{c}: more than the 12-excerpt average", fontsize=9); ax[r, 3].axis('off')
    plt.tight_layout(); plt.savefig(FIG / fname, dpi=130); plt.show()
    print('saved:', FIG / fname)
ki = ck[ck.corpus != 'kpop'].sort_values('excerpt_index_z', ascending=False).index.tolist()
draw(pick, 'heatmaps_moments_kpop.png')
draw(ki, 'heatmaps_moments_indie.png')
