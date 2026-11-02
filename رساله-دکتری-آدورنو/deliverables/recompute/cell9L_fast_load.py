# 9L) FAST LOAD for cells 18, 18c, 24 and 25 (replaces the slow cells 9, 9b, 10 and 11 when you only need the new checks).
#     Run after cells 1-4. Loads the saved K-pop and indie embeddings and rebuilds the index exactly as cell 9 does
#     (same functions, same order). No figures, no bootstraps, no MIR.
from scipy.stats import spearmanr, mannwhitneyu
import unicodedata, re, json

def load_corpus(corpus):
    rows = {}
    for d in sorted((OUT / 'per_video' / corpus).iterdir()):
        if not ((d / 'info.json').exists() and (d / 'embeddings.npz').exists()): continue
        info = json.loads((d / 'info.json').read_text(encoding='utf-8')); e = np.load(d / 'embeddings.npz', allow_pickle=True)
        W = l2n(e['clip_embeddings'].astype(np.float64))
        rows[info['file_name']] = dict(dir=d, W=W, starts=e['clip_starts'], ends=e['clip_ends'], dur=float(e['duration_sec']), v=l2n(W.mean(0)), u=W.mean(0))
    return rows

K = load_corpus('kpop'); Ii = load_corpus('kindie')
meta = pd.read_excel(METADATA, sheet_name='Metadata_105')
def _key(x): return re.sub(r'[^0-9a-z가-힣]+', '', unicodedata.normalize('NFC', str(x)).lower())
_kmap = {_key(k): k for k in K}
meta['file_name'] = [_kmap.get(_key(x), x) for x in meta['file_name']]
meta = meta[meta['file_name'].isin(K)].reset_index(drop=True)
names = list(meta['file_name']); fem = (meta['gender'].str.lower() == 'female').to_numpy()
V = np.stack([K[x]['v'] for x in names]); S = V @ V.T; np.fill_diagonal(S, np.nan)
zs = lambda x: (x - np.nanmean(x)) / np.nanstd(x, ddof=1)
def balanced(Smat, f):
    return 0.5 * np.nanmean(np.where(f[None, :], Smat, np.nan), 1) + 0.5 * np.nanmean(np.where(~f[None, :], Smat, np.nan), 1)
T = meta[['file_name', 'artist', 'song', 'gender', 'release_year']].copy()
T['index_balanced'] = balanced(S, fem); T['index_balanced_z'] = zs(T['index_balanced'])
print('K-pop videos:', len(names), '| indie videos:', len(Ii))
