"""Builds Kpop_InternVideo2_windows.ipynb from the cell sources below."""
import nbformat as nbf
import sys

cells = []


def md(s):
    cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))


def code(s):
    cells.append(nbf.v4.new_code_cell(s.strip("\n")))


md(r"""
# استخراج پنجره‌ای InternVideo2 و تحلیل محصول (۱۰۵ نماهنگ کی‌پاپ + پیکره مرجع ایندی)

این نوتبوک همه کارهای سمت محصول را که به خود فایل‌های ویدئو نیاز دارند، یک‌جا انجام می‌دهد:

1. استخراج دوباره با **ذخیره بردار تک‌تک پنجره‌ها** (پنجره ۸ ثانیه، گام ۴ ثانیه، ۸ فریم، ۲۲۴).
2. وارسی هم‌خوانی با بردارهای قبلی (باید شباهت بردار میانگین جدید و قدیم نزدیک ۱ باشد).
3. ساخت چهار نسخه شاخص: خام، **مرجع متوازن (شاخص اصلی)**، درون‌جنسیتی و knn10.
4. آزمون اثر میانگین‌گیری پنجره‌ها و شاخص **تکرار بصری** (RQ5).
5. ویژگی‌های خودکار (تحلیل محتوای کمّی خودکار و خط پایه H1b): روشنایی، کنتراست، رنگ‌مایه، حرکت، برش، چهره و کلوزآپ.
6. MIR: تمپو، شاخص تکرار صوتی و **پیشنهاد نقطه شروع کورس** برای بازبینی دستی.
7. برگه‌های تماس (contact sheet) برای کدگذاری انسانی.
8. توصیف دو تیپ جنسیتی با ویژگی‌های خودکار.
9. مقایسه توصیفی با پیکره مرجع ایندی کره‌ای.
10. ساخت شاخص قطعه کورس و انتخاب ۸ قطعه برای ردیابی چشم.

**ترتیب اجرا:** سلول‌ها را به ترتیب اجرا کنید. سلول ۴ (رمزگذار) را باید از نوتبوک استخراج قبلی خودتان پر کنید؛ این تنها جایی است که دست‌کاری لازم دارد. هر مرحله نتیجه‌اش را در پوشه خروجی روی گوگل‌درایو ذخیره می‌کند و اگر قطع شود، از همان‌جا ادامه می‌دهد.

**Runtime:** GPU (T4 کافی است).
""")

code(r"""
# 1) Install
!pip -q install decord scenedetect librosa openpyxl xlsxwriter
""")

code(r"""
# 2) Mount Drive and configure paths  >>> EDIT THESE <<<
from google.colab import drive
drive.mount('/content/drive')

from pathlib import Path
KPOP_DIR   = Path('/content/drive/MyDrive/KPOP/kpop100_extracted/kpop Corpus')   # the 105 .mp4 files (your Drive folder)
INDIE_DIR  = Path('/content/drive/MyDrive/KPOP/kindie_30')     # indie reference MVs (create later; can be empty for now)
OUT_DIR    = Path('/content/drive/MyDrive/KPOP/windows_out')   # all outputs go here
METADATA   = Path('/content/drive/MyDrive/KPOP/MV_metadata_105_verified_v2.xlsx')  # upload the v2 Excel here (sheet Metadata_105)

# Optional: previous video-level vectors, for the consistency check in cell 6
OLD_NPY    = Path('/content/drive/MyDrive/KPOP/old_run/video_vectors.npy')   # shape (105, 512)
OLD_ORDER  = Path('/content/drive/MyDrive/KPOP/old_run/video_vectors.csv')   # a table with a column 'file_name' in the same row order as OLD_NPY

WIN_SEC, STEP_SEC, N_FRAMES, SIZE = 8.0, 4.0, 8, 224
for d in ['windows/kpop', 'windows/indie', 'features', 'audio', 'contact_sheets', 'tables']:
    (OUT_DIR / d).mkdir(parents=True, exist_ok=True)
VIDEO_EXT = ('.mp4', '.mkv', '.webm', '.mov')
def list_videos(d):
    return sorted(p for p in Path(d).rglob('*') if p.suffix.lower() in VIDEO_EXT and not p.name.startswith('.'))
assert KPOP_DIR.exists(), f'Folder not found: {KPOP_DIR} (check the path in the Drive panel on the left)'
print('K-pop videos found:', len(list_videos(KPOP_DIR)))
""")

code(r"""
# 3) Video reading and windowing (same rule as the first run: window starts every 4 s, 8 s long, clipped at the end)
import numpy as np, hashlib, math, json, cv2
from decord import VideoReader, cpu

def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(chunk), b''):
            h.update(b)
    return h.hexdigest()

def window_bounds(duration):
    n = math.ceil(duration / STEP_SEC)
    starts = [i * STEP_SEC for i in range(n)]
    return [(s, min(s + WIN_SEC, duration)) for s in starts]

def sample_window_frames(vr, fps, n_total, start, end):
    # N_FRAMES frames spread uniformly inside [start, end)
    times = [start + (end - start) * (k + 0.5) / N_FRAMES for k in range(N_FRAMES)]
    idx = [min(n_total - 1, int(round(t * fps))) for t in times]
    frames = vr.get_batch(idx).asnumpy()  # [8, H, W, 3] RGB uint8
    return np.stack([cv2.resize(f, (SIZE, SIZE), interpolation=cv2.INTER_AREA) for f in frames])

def open_video(path):
    vr = VideoReader(str(path), ctx=cpu(0))
    fps = float(vr.get_avg_fps())
    n_total = len(vr)
    return vr, fps, n_total, n_total / fps
print('ok')
""")

md(r"""
### سلول ۴: رمزگذار InternVideo2 CLIP-S

تابع `encode_window` را **دقیقاً با همان کد و همان checkpoint اجرای قبلی** پر کنید: بارگذاری مدل، نرمال‌سازی رنگ (mean/std)، ترتیب ابعاد و هر پیش‌پردازش دیگر. ورودی: آرایه `uint8` با شکل `[8, 224, 224, 3]` (RGB). خروجی: بردار ۵۱۲‌بعدی.

اگر پیش‌پردازش اجرای قبلی چیز دیگری بوده (مثلاً crop مرکزی به‌جای resize)، تابع `sample_window_frames` در سلول ۳ را هم مطابق آن عوض کنید. سلول ۶ بلافاصله نشان می‌دهد که آیا همه‌چیز با اجرای قبلی یکی است یا نه.

برای آزمون خشک نوتبوک بدون مدل، `DRY_RUN = True` بگذارید (بردار تصادفی ولی تکرارپذیر).
""")

code(r"""
# 4) Encoder  >>> PASTE YOUR PREVIOUS EXTRACTION CODE HERE <<<
import torch
DRY_RUN = False

# Example skeleton (replace with your own loader from the first run):
# model = ...load InternVideo2 CLIP-S checkpoint... .cuda().eval()
# def encode_window(frames):
#     x = preprocess(frames)            # -> tensor [1, 8, 3, 224, 224] or whatever your code used
#     with torch.no_grad():
#         v = model.encode_vision(x)    # your previous call
#     return v.float().cpu().numpy().reshape(-1)

def encode_window(frames):
    if DRY_RUN:
        rng = np.random.default_rng(int(frames.mean() * 1000) % (2**32))
        return (frames.reshape(-1)[:512].astype(np.float32) / 255.0) + rng.normal(0, 0.05, 512).astype(np.float32)
    raise NotImplementedError('Paste your InternVideo2 CLIP-S encoder from the first extraction run here.')
""")

code(r"""
# 5) Extract and save per-window vectors (resumable)
import time, traceback

def l2n(x, axis=-1):
    return x / np.clip(np.linalg.norm(x, axis=axis, keepdims=True), 1e-12, None)

def extract_folder(src_dir, out_sub):
    files = list_videos(src_dir)
    log = []
    for i, p in enumerate(files):
        out = OUT_DIR / 'windows' / out_sub / (p.stem + '.npz')
        if out.exists():
            continue
        t0 = time.time()
        try:
            vr, fps, n_total, dur = open_video(p)
            bounds = window_bounds(dur)
            W = np.stack([encode_window(sample_window_frames(vr, fps, n_total, s, e)) for s, e in bounds]).astype(np.float32)
            Wn = l2n(W)
            np.savez_compressed(out, window_vecs=Wn, starts=np.array([b[0] for b in bounds]), ends=np.array([b[1] for b in bounds]),
                                fps=fps, duration=dur, sha256=sha256(p), file_name=p.name, video_vec=l2n(Wn.mean(0)))
            log.append((p.name, len(bounds), round(dur, 2), round(time.time() - t0, 1), 'ok'))
        except Exception as e:
            log.append((p.name, 0, 0, 0, repr(e)))
            traceback.print_exc()
        print(f'[{i+1}/{len(files)}] {p.name}: {log[-1][-1]}')
    return log

log_kpop = extract_folder(KPOP_DIR, 'kpop')
""")

code(r"""
# 6) Load everything and check consistency with the first run
import pandas as pd

def load_windows(out_sub):
    rows = {}
    for f in sorted((OUT_DIR / 'windows' / out_sub).glob('*.npz')):
        z = np.load(f, allow_pickle=True)
        rows[str(z['file_name'])] = dict(W=z['window_vecs'], starts=z['starts'], ends=z['ends'], dur=float(z['duration']),
                                        v=z['video_vec'], sha=str(z['sha256']))
    return rows

K = load_windows('kpop')
print('videos loaded:', len(K), '| windows per video: min', min(len(r['W']) for r in K.values()), 'max', max(len(r['W']) for r in K.values()))

if OLD_NPY.exists() and OLD_ORDER.exists():
    old = np.load(OLD_NPY)
    order = pd.read_csv(OLD_ORDER) if OLD_ORDER.suffix == '.csv' else pd.read_excel(OLD_ORDER)
    sims = []
    for i, fn in enumerate(order['file_name']):
        if fn in K:
            sims.append(float(l2n(old[i]) @ K[fn]['v']))
    sims = np.array(sims)
    print(f'consistency with first run: n={len(sims)}, min cos={sims.min():.4f}, median={np.median(sims):.4f}')
    print('OK: same pipeline' if sims.min() > 0.995 else 'WARNING: vectors differ from the first run -> check preprocessing / checkpoint in cells 3-4 before going on')
else:
    print('Old vectors not found; skipping consistency check (strongly recommended to run it).')
""")

code(r"""
# 7) Standardization indices: raw, balanced reference (primary), within-gender, knn10
meta = pd.read_excel(METADATA, sheet_name='Metadata_105')
meta = meta[meta['file_name'].isin(K.keys())].reset_index(drop=True)
names = list(meta['file_name'])
V = np.stack([K[n]['v'] for n in names])
S = V @ V.T
n = len(names)
np.fill_diagonal(S, np.nan)
female = (meta['gender'].str.lower() == 'female').to_numpy()

def zs(x):
    return (x - np.nanmean(x)) / np.nanstd(x, ddof=1)

raw = np.nanmean(S, axis=1)
mean_to_f = np.array([np.nanmean(S[i, female]) for i in range(n)])
mean_to_m = np.array([np.nanmean(S[i, ~female]) for i in range(n)])
balanced = 0.5 * mean_to_f + 0.5 * mean_to_m          # equal weight for both group types, self excluded
within = np.where(female, mean_to_f, mean_to_m)
within_z = np.empty(n)
within_z[female] = zs(within[female]); within_z[~female] = zs(within[~female])
knn10 = np.array([np.sort(S[i][~np.isnan(S[i])])[-10:].mean() for i in range(n)])

idx = meta[['file_name', 'artist', 'song', 'gender']].copy()
idx['index_raw'] = raw; idx['index_raw_z'] = zs(raw)
idx['index_balanced'] = balanced; idx['index_balanced_z'] = zs(balanced)      # PRIMARY
idx['index_within_gender_z'] = within_z
idx['index_knn10'] = knn10; idx['index_knn10_z'] = zs(knn10)
mean_vec_norm = np.linalg.norm(V.mean(0))
print(f'mean pairwise cos = {np.nanmean(S):.3f} | norm of mean vector = {mean_vec_norm:.3f} (squared = {mean_vec_norm**2:.3f})')
print(idx[['index_raw_z', 'index_balanced_z', 'index_within_gender_z', 'index_knn10_z']].corr(method='spearman').round(2))
""")

code(r"""
# 8) Window diagnostics: averaging check + visual repetition (RQ5)
from scipy.stats import spearmanr

coh, R, nwin = [], [], []
for nm in names:
    W = K[nm]['W']
    G = W @ W.T
    m = len(W)
    far = np.abs(np.subtract.outer(np.arange(m), np.arange(m))) >= 2   # skip self and the 50%-overlapping neighbour
    coh.append(G[far].mean())                      # within-video coherence = visual repetition index
    R.append(np.linalg.norm(W.mean(0)))            # resultant length of unit window vectors
    nwin.append(m)
idx['visual_repetition'] = coh
idx['resultant_R'] = R
idx['n_windows'] = nwin

# window-level typicality: mean similarity of every window to every window of all other videos (no renormalisation)
U = np.stack([K[nm]['W'].mean(0) for nm in names])
Sw = U @ U.T; np.fill_diagonal(Sw, np.nan)
idx['index_windowlevel'] = np.nanmean(Sw, axis=1)

for col in ['visual_repetition', 'resultant_R', 'n_windows', 'index_windowlevel']:
    r, p = spearmanr(idx[col], idx['index_balanced'])
    print(f'{col:22s} vs balanced index: rho = {r:+.2f}, p = {p:.3f}')
print('\nReading: if |rho| for visual_repetition / resultant_R is small (< .30), averaging does not drive the index.\n'
      'If more diverse videos (low repetition) get HIGHER index (negative rho), report index_windowlevel alongside the main index.')
idx.to_excel(OUT_DIR / 'tables' / 'indices_kpop.xlsx', index=False)
""")

code(r"""
# 8b) Recurrence plots for a few videos (visual self-similarity matrices)
import matplotlib.pyplot as plt
pick = list(idx.sort_values('index_balanced_z')['file_name'].iloc[[0, 1, -2, -1]])
fig, axes = plt.subplots(1, 4, figsize=(18, 4.5))
for ax, nm in zip(axes, pick):
    W = K[nm]['W']; ax.imshow(W @ W.T, vmin=0.5, vmax=1, cmap='magma'); ax.set_title(nm[:35], fontsize=8)
    ax.set_xlabel('window'); ax.set_ylabel('window')
plt.tight_layout(); plt.savefig(OUT_DIR / 'tables' / 'recurrence_examples.png', dpi=150); plt.show()
""")

code(r"""
# 9) Automatic low-level and formal features (H1b baseline, Model C, gender-type description)
from scenedetect import open_video as sd_open, SceneManager
from scenedetect.detectors import ContentDetector
import urllib.request

YUNET = OUT_DIR / 'features' / 'face_detection_yunet_2023mar.onnx'
if not YUNET.exists():
    try:
        urllib.request.urlretrieve('https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx', YUNET)
    except Exception as e:
        print('YuNet download failed, falling back to Haar cascade:', e)

def make_face_detector(w, h):
    if YUNET.exists():
        det = cv2.FaceDetectorYN.create(str(YUNET), '', (w, h), 0.6)
        def f(img):
            det.setInputSize((img.shape[1], img.shape[0]))
            _, faces = det.detect(img)
            return [] if faces is None else [tuple(map(float, fc[:4])) for fc in faces]
        return f
    try:
        haar = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        if haar.empty(): raise RuntimeError('empty cascade')
    except Exception as e:
        print('No face detector available; face features will be NaN:', e)
        return None
    return lambda img: [tuple(map(float, b)) for b in haar.detectMultiScale(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 1.1, 5)]

def colorfulness(img):
    b, g, r = [c.astype(np.float32) for c in cv2.split(img)]
    rg, yb = r - g, 0.5 * (r + g) - b
    return np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2)

CLOSEUP_AREA = 0.05   # largest face covers >= 5% of the frame -> close-up proxy (fixed before looking at gaze)

def video_features(path, sample_fps=2.0, small_w=320):
    cap = cv2.VideoCapture(str(path)); fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    step = max(1, int(round(fps / sample_fps)))
    lum, con, col, mot, nfaces, maxface, centre_off = [], [], [], [], [], [], []
    prev = None; k = 0; det = None; det_ready = False
    while True:
        ok, fr = cap.read()
        if not ok: break
        small = cv2.resize(fr, (small_w, int(fr.shape[0] * small_w / fr.shape[1])))
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
        if prev is not None:
            mot.append(np.abs(gray - prev).mean())
        prev = gray
        if k % step == 0:
            lum.append(gray.mean()); con.append(gray.std()); col.append(colorfulness(small))
            if not det_ready:
                det = make_face_detector(fr.shape[1], fr.shape[0]); det_ready = True
            if det is None:
                k += 1; continue
            faces = det(fr)
            nfaces.append(len(faces))
            H, Wd = fr.shape[:2]
            if faces:
                areas = [f[2] * f[3] / (H * Wd) for f in faces]
                j = int(np.argmax(areas)); x, y, w, h = faces[j]
                maxface.append(areas[j]); centre_off.append(np.hypot((x + w / 2) / Wd - 0.5, (y + h / 2) / H - 0.5))
            else:
                maxface.append(0.0)
        k += 1
    cap.release()
    sm = SceneManager(); sm.add_detector(ContentDetector(threshold=27.0))
    v = sd_open(str(path)); sm.detect_scenes(v)
    scenes = sm.get_scene_list(); dur = k / fps
    shot_len = [(e - s).get_seconds() for s, e in scenes] or [dur]
    return dict(duration_s=dur, luminance=np.mean(lum), contrast=np.mean(con), colorfulness=np.mean(col),
                motion=np.mean(mot), cuts_per_min=60 * max(len(scenes) - 1, 0) / dur, median_shot_s=float(np.median(shot_len)),
                faces_per_frame=np.mean(nfaces) if nfaces else np.nan,
                closeup_share=float(np.mean(np.array(maxface) >= CLOSEUP_AREA)) if maxface else np.nan,
                face_centre_offset=float(np.mean(centre_off)) if centre_off else np.nan)

def features_folder(src_dir, tag):
    out = OUT_DIR / 'features' / f'features_{tag}.csv'
    done = pd.read_csv(out) if out.exists() else pd.DataFrame()
    have = set(done['file_name']) if len(done) else set()
    rows = []
    for p in list_videos(src_dir):
        if p.name in have: continue
        try:
            rows.append(dict(file_name=p.name, **video_features(p))); print('features:', p.name)
        except Exception as e:
            print('FAILED', p.name, e)
        if len(rows) % 5 == 0:
            pd.concat([done, pd.DataFrame(rows)]).to_csv(out, index=False)
    res = pd.concat([done, pd.DataFrame(rows)]); res.to_csv(out, index=False); return res

feat_kpop = features_folder(KPOP_DIR, 'kpop')
""")

code(r"""
# 10) MIR: tempo, audio repetition index and chorus-start candidates (for manual verification)
import librosa, subprocess

def extract_audio(path):
    wav = OUT_DIR / 'audio' / (path.stem + '.wav')
    if not wav.exists():
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(path), '-ac', '1', '-ar', '22050', str(wav)], check=True)
    return wav

def mir_features(path, seg_sec=10.0, hop_sec=0.5, min_start=15.0):
    y, sr = librosa.load(extract_audio(path), sr=22050)
    hop = int(sr * hop_sec)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, hop_length=hop)
    F = np.vstack([chroma, (mfcc - mfcc.mean(1, keepdims=True)) / (mfcc.std(1, keepdims=True) + 1e-9)]).T
    F = F / (np.linalg.norm(F, axis=1, keepdims=True) + 1e-9)
    Sm = F @ F.T; n = len(F); L = int(seg_sec / hop_sec)
    # segment similarity: moving average along diagonals
    seg = np.full((n - L, n - L), np.nan)
    for lag in range(L, n - L):
        d = np.diagonal(Sm, lag); c = np.convolve(d, np.ones(L) / L, mode='valid')
        m = min(len(c), n - L - lag)
        seg[np.arange(m), np.arange(m) + lag] = c[:m]; seg[np.arange(m) + lag, np.arange(m)] = c[:m]
    thr = np.nanpercentile(seg, 90)
    reps = np.nansum(seg > thr, axis=1)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0][: n - L]
    energy = (rms - rms.mean()) / (rms.std() + 1e-9)
    score = reps / (reps.max() + 1e-9) + 0.25 * energy[: len(reps)]
    t = np.arange(len(score)) * hop_sec
    order = [i for i in np.argsort(-score) if t[i] >= min_start]
    cands = []
    for i in order:                                   # three candidates at least 20 s apart
        if all(abs(t[i] - c) >= 20 for c in cands): cands.append(float(t[i]))
        if len(cands) == 3: break
    tempo = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0])
    repetition_audio = float(np.mean(reps > 0))      # share of 10-s segments that recur elsewhere in the song
    return dict(tempo_bpm=tempo, audio_repetition=repetition_audio,
                chorus_cand_1=cands[0] if cands else np.nan, chorus_cand_2=cands[1] if len(cands) > 1 else np.nan,
                chorus_cand_3=cands[2] if len(cands) > 2 else np.nan)

mir_rows = []
for p in list_videos(KPOP_DIR):
    try:
        mir_rows.append(dict(file_name=p.name, **mir_features(p))); print('MIR:', p.name)
    except Exception as e:
        print('FAILED', p.name, e)
mir = pd.DataFrame(mir_rows)
chk = mir[['file_name', 'chorus_cand_1', 'chorus_cand_2', 'chorus_cand_3']].copy()
chk['chorus_start_verified'] = np.nan; chk['exclude_for_eyetracking'] = ''; chk['note'] = ''
mir.to_csv(OUT_DIR / 'features' / 'mir_kpop.csv', index=False)
if not (OUT_DIR / 'tables' / 'chorus_check.xlsx').exists():
    chk.to_excel(OUT_DIR / 'tables' / 'chorus_check.xlsx', index=False)
print('Now open tables/chorus_check.xlsx, watch each MV and type the true start (seconds) of the FIRST chorus in chorus_start_verified.')
""")

code(r"""
# 11) Contact sheets: one frame per non-overlapping 8-s segment, for human coding (and to share small images)
from PIL import Image, ImageDraw

def contact_sheet(path, seg=8.0, cols=6, thumb_w=320):
    vr, fps, n_total, dur = open_video(path)
    times = np.arange(seg / 2, dur, seg)
    idxs = [min(n_total - 1, int(t * fps)) for t in times]
    frames = vr.get_batch(idxs).asnumpy()
    th = int(frames.shape[1] * thumb_w / frames.shape[2])
    rows = math.ceil(len(frames) / cols)
    sheet = Image.new('RGB', (cols * thumb_w, rows * (th + 18)), 'white')
    dr = ImageDraw.Draw(sheet)
    for i, (f, t) in enumerate(zip(frames, times)):
        x, y = (i % cols) * thumb_w, (i // cols) * (th + 18)
        sheet.paste(Image.fromarray(f).resize((thumb_w, th)), (x, y + 18))
        dr.text((x + 4, y + 2), f'seg {i+1:02d}  {int(t - seg/2)//60}:{int(t - seg/2)%60:02d}', fill='black')
    out = OUT_DIR / 'contact_sheets' / (path.stem + '.jpg')
    sheet.save(out, quality=80); return out

for p in list_videos(KPOP_DIR):
    if not (OUT_DIR / 'contact_sheets' / (p.stem + '.jpg')).exists():
        contact_sheet(p)
print('contact sheets done')
""")

code(r"""
# 12) Two gender types: which automatic features differ? (descriptive; acts are clusters, so we bootstrap acts)
tab = idx.merge(feat_kpop, on='file_name', how='left').merge(mir, on='file_name', how='left')
cols = ['luminance', 'contrast', 'colorfulness', 'motion', 'cuts_per_min', 'median_shot_s', 'faces_per_frame',
        'closeup_share', 'face_centre_offset', 'tempo_bpm', 'audio_repetition', 'visual_repetition']
rng = np.random.default_rng(1)
acts = tab['artist'].unique()
out = []
for c in cols:
    f, m = tab.loc[tab.gender == 'Female', c], tab.loc[tab.gender == 'Male', c]
    sd = tab[c].std()
    d_obs = (f.mean() - m.mean()) / sd
    boots = []
    for _ in range(2000):                                    # cluster bootstrap over acts
        bs = pd.concat([tab[tab.artist == a] for a in rng.choice(acts, len(acts), replace=True)])
        bf, bm = bs.loc[bs.gender == 'Female', c], bs.loc[bs.gender == 'Male', c]
        if len(bf) and len(bm): boots.append((bf.mean() - bm.mean()) / sd)
    lo, hi = np.nanpercentile(boots, [2.5, 97.5])
    out.append(dict(feature=c, female_mean=f.mean(), male_mean=m.mean(), std_diff_F_minus_M=d_obs, ci_low=lo, ci_high=hi))
gender_types = pd.DataFrame(out).round(3)
gender_types.to_excel(OUT_DIR / 'tables' / 'gender_types_features.xlsx', index=False)
gender_types
""")

code(r"""
# 13) Reference corpus (Korean indie): extract with the SAME pipeline, then compare corpus coherence (descriptive)
log_indie = extract_folder(INDIE_DIR, 'indie')
I = load_windows('indie')
if len(I) >= 10:
    VI = np.stack([I[k]['v'] for k in sorted(I)])
    def coherence(X):
        G = X @ X.T; return G[np.triu_indices(len(X), 1)].mean()
    coh_indie = coherence(VI)
    # K-pop: 2000 random subsets of the same size, ONE video per act (artist clustering removed)
    rng = np.random.default_rng(7)
    by_act = meta.groupby('artist')['file_name'].apply(list)
    kk = []
    for _ in range(2000):
        acts_s = rng.choice(by_act.index, size=min(len(VI), len(by_act)), replace=False)
        pick = [rng.choice(by_act[a]) for a in acts_s]
        kk.append(coherence(np.stack([K[p]['v'] for p in pick])))
    kk = np.array(kk)
    boot_indie = [coherence(VI[rng.choice(len(VI), len(VI), replace=True)]) for _ in range(2000)]
    cross = (VI @ V.T).mean()
    print(f'Indie coherence = {coh_indie:.3f} (bootstrap 95% {np.percentile(boot_indie,2.5):.3f}-{np.percentile(boot_indie,97.5):.3f})')
    print(f'K-pop coherence, one per act, n={min(len(VI), len(by_act))}: median {np.median(kk):.3f} (95% {np.percentile(kk,2.5):.3f}-{np.percentile(kk,97.5):.3f})')
    print(f'Share of K-pop subsets more coherent than indie: {np.mean(kk > coh_indie):.3f} | mean K-pop x indie similarity: {cross:.3f}')
else:
    print('Indie folder has fewer than 10 videos; skip for now.')
""")

code(r"""
# 14) Chorus-excerpt index and selection of 8 excerpts for eye tracking (run AFTER filling chorus_check.xlsx)
EXC_SEC = 20.0
chk = pd.read_excel(OUT_DIR / 'tables' / 'chorus_check.xlsx')
chk = chk[chk['chorus_start_verified'].notna()]
exc_vec = {}
for _, r in chk.iterrows():
    nm, c = r['file_name'], float(r['chorus_start_verified'])
    if nm not in K: continue
    st, en, W = K[nm]['starts'], K[nm]['ends'], K[nm]['W']
    overlap = np.clip(np.minimum(en, c + EXC_SEC) - np.maximum(st, c), 0, None) / (en - st)
    sel = overlap >= 0.5
    if sel.sum(): exc_vec[nm] = l2n(W[sel].mean(0))
E_names = [n for n in names if n in exc_vec]
VE = np.stack([exc_vec[n] for n in E_names]); SE = VE @ VE.T; np.fill_diagonal(SE, np.nan)
fem_e = np.array([female[names.index(n)] for n in E_names])
exc_bal = 0.5 * np.nanmean(np.where(fem_e[None, :], SE, np.nan), 1) + 0.5 * np.nanmean(np.where(~fem_e[None, :], SE, np.nan), 1)
exc = pd.DataFrame({'file_name': E_names, 'excerpt_index_balanced_z': zs(exc_bal)}).merge(tab, on='file_name')
exc = exc.merge(chk[['file_name', 'chorus_start_verified', 'exclude_for_eyetracking']], on='file_name')
exc = exc[exc['exclude_for_eyetracking'].fillna('').astype(str).str.strip() == '']
exc.to_excel(OUT_DIR / 'tables' / 'excerpt_index.xlsx', index=False)

# Selection rule (pre-registered): per gender, 2 excerpts from the top quartile and 2 from the bottom quartile of the
# within-gender ranking of excerpt_index_balanced_z; at most one MV per act across all 8; among admissible sets choose the
# one that best matches high vs low on luminance, contrast, motion and cuts_per_min (smallest sum of |standardised differences|).
from itertools import combinations
MATCH = ['luminance', 'contrast', 'motion', 'cuts_per_min']
sdv = exc[MATCH].std()
best = None
pools = {}
for g in ['Female', 'Male']:
    sub = exc[exc.gender == g]
    q1, q3 = sub['excerpt_index_balanced_z'].quantile([0.25, 0.75])
    pools[g] = (sub[sub['excerpt_index_balanced_z'] >= q3], sub[sub['excerpt_index_balanced_z'] <= q1])
def sets(pool):
    return [c for c in combinations(pool.index, 2) if pool.loc[list(c), 'artist'].nunique() == 2]
for fh in sets(pools['Female'][0]):
    for fl in sets(pools['Female'][1]):
        for mh in sets(pools['Male'][0]):
            for ml in sets(pools['Male'][1]):
                chosen = list(fh) + list(fl) + list(mh) + list(ml)
                if exc.loc[chosen, 'artist'].nunique() < 8: continue
                hi, lo = exc.loc[list(fh) + list(mh)], exc.loc[list(fl) + list(ml)]
                cost = (np.abs(hi[MATCH].mean() - lo[MATCH].mean()) / sdv).sum()
                if best is None or cost < best[0]: best = (cost, chosen)
if best:
    sel = exc.loc[best[1], ['file_name', 'artist', 'gender', 'excerpt_index_balanced_z', 'chorus_start_verified'] + MATCH].copy()
    sel['level'] = ['high', 'high', 'low', 'low', 'high', 'high', 'low', 'low']
    sel.to_excel(OUT_DIR / 'tables' / 'eyetracking_selection.xlsx', index=False)
    print('matching cost =', round(best[0], 3)); display(sel)
else:
    print('No admissible set: relax the one-per-act rule or widen quartiles to tertiles (document the change before any gaze data).')
""")

code(r"""
# 15) One Excel file with everything for the thesis tables
with pd.ExcelWriter(OUT_DIR / 'tables' / 'product_side_all.xlsx', engine='xlsxwriter') as xw:
    tab.to_excel(xw, sheet_name='kpop_indices_features', index=False)
    gender_types.to_excel(xw, sheet_name='gender_types', index=False)
    if (OUT_DIR / 'tables' / 'excerpt_index.xlsx').exists():
        pd.read_excel(OUT_DIR / 'tables' / 'excerpt_index.xlsx').to_excel(xw, sheet_name='excerpt_index', index=False)
print('saved', OUT_DIR / 'tables' / 'product_side_all.xlsx')
""")

nb = nbf.v4.new_notebook(); nb['cells'] = cells
nb['metadata'] = {'accelerator': 'GPU', 'colab': {'provenance': []}, 'kernelspec': {'name': 'python3', 'display_name': 'Python 3'}}
nbf.write(nb, sys.argv[1])
print('written', sys.argv[1], len(cells), 'cells')
