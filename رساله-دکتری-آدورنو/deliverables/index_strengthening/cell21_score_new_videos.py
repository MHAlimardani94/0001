# 21) SCORE NEW MUSIC VIDEOS with all three models (InternVideo2 + CLIP + DINOv2) against the 105 K-pop videos.
#     Paste as a new cell at the END of KPOP_Product_Analysis_v2_1. Run cells 1-8 first (paths, model functions, K, names, fem, V, balanced, zs).
#     Put the new videos (.mp4) in KPOP\new_videos and reference_105.npz (from the DINOv2 notebook) in analysis_v2_0\tables.
#     Output: analysis_v2_0\tables\new_video_scores.xlsx
import tempfile, open_clip
from PIL import Image
from transformers import AutoImageProcessor, AutoModel as _AM
NEW_DIR = BASE / 'new_videos'; REF_FILE = OUT / 'tables' / 'reference_105.npz'
REF = np.load(REF_FILE, allow_pickle=True)
order = [list(names).index(f) for f in REF['file_name']]                 # put the InternVideo2 vectors in the reference order
Vi = V[order]; fem_r = REF['female'].astype(bool)
Si = Vi @ Vi.T; np.fill_diagonal(Si, np.nan); bal_i = balanced(Si, fem_r)
iv_mean, iv_sd = np.nanmean(bal_i), np.nanstd(bal_i, ddof=1)
check = np.corrcoef(zs(balanced(S, fem)), T.set_index('file_name').index_balanced_z.reindex(names))[0, 1]
print('InternVideo2 reference reproduces index_balanced_z: r =', round(check, 4))

dev_ = 'cuda' if torch.cuda.is_available() else 'cpu'
cm, _, cp = open_clip.create_model_and_transforms('ViT-B-16-quickgelu', pretrained='openai'); cm = cm.to(dev_).eval()
dp = AutoImageProcessor.from_pretrained('facebook/dinov2-base'); dm = _AM.from_pretrained('facebook/dinov2-base').to(dev_).eval()
WIN, STR, NF = 8.0, 4.0, 8
def frame_windows(path):   # same sampling as the CLIP and DINOv2 notebooks
    cap = cv2.VideoCapture(str(path)); fps = cap.get(cv2.CAP_PROP_FPS) or 25; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); out = []
    for s_ in np.arange(0, max(n / fps - WIN, 0) + 1e-6, STR):
        ims = []
        for i in np.linspace(s_ * fps, (s_ + WIN) * fps - 1, NF).astype(int):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(min(i, n - 1))); ok, fr = cap.read()
            if ok: ims.append(fr)
        if ims: out.append(ims)
    cap.release(); return out
@torch.no_grad()
def clip_dino_vectors(path):
    wc, wd = [], []
    for ims in frame_windows(path):
        e = cm.encode_image(torch.stack([cp(Image.fromarray(cv2.cvtColor(cv2.resize(f, (224, 224)), cv2.COLOR_BGR2RGB))) for f in ims]).to(dev_)).float()
        e = e / e.norm(dim=-1, keepdim=True); w = e.mean(0); wc.append((w / w.norm()).cpu().numpy())
        x = dp(images=[Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)) for f in ims], return_tensors='pt').to(dev_)
        e = torch.nn.functional.normalize(dm(**x).pooler_output.float(), dim=-1); w = e.mean(0); wd.append((w / w.norm()).cpu().numpy())
    vc, vd = np.mean(wc, 0), np.mean(wd, 0); return vc / np.linalg.norm(vc), vd / np.linalg.norm(vd)
def zscore_new(v, X, mu, sd):
    s = X @ v; return ((0.5 * s[fem_r].mean() + 0.5 * s[~fem_r].mean()) - mu) / sd

rows = []
for path in list_videos(NEW_DIR):
    with tempfile.TemporaryDirectory() as td:                    # InternVideo2 exactly as for the corpus (frozen windows and preprocessing)
        stage_embeddings(path, Path(td), force_new=True)
        e = np.load(Path(td) / 'embeddings.npz'); W = l2n(e['clip_embeddings'].astype(np.float64)); vi = l2n(W.mean(0))
    vc, vd = clip_dino_vectors(path)
    z_iv = zscore_new(vi, Vi, iv_mean, iv_sd); z_cl = zscore_new(vc, REF['clip'], float(REF['clip_mean']), float(REF['clip_sd']))
    z_di = zscore_new(vd, REF['dino'], float(REF['dino_mean']), float(REF['dino_sd']))
    z_co = (np.mean([z_iv, z_cl, z_di]) - float(REF['comb_mean'])) / float(REF['comb_sd'])
    rows.append(dict(file_name=path.name, internvideo2_z=z_iv, clip_z=z_cl, dino_z=z_di, combined_z=z_co,
                     percentile_vs_105_internvideo2=float((T.index_balanced_z < z_iv).mean() * 100)))
    print(path.name, {k: round(v, 2) for k, v in rows[-1].items() if k.endswith('_z')})
NEWS = pd.DataFrame(rows); NEWS.to_excel(OUT / 'tables' / 'new_video_scores.xlsx', index=False); display(NEWS.round(2))
print('0 = like the average K-pop video of the corpus; +1 = one SD more standardized; negative = farther from the shared template')
