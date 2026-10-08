# Handoff: K-pop / Adorno PhD thesis (to paste into a new chat)

## Who / what
- Persian-speaking PhD student in sociology; **not a programmer**: give exact click-by-click steps, and paste-ready cells.
- Thesis: a limited test of Adorno's standardization (culture-industry critique) with K-pop MVs: **visual standardization (InternVideo2 similarity) → gaze convergence (eye tracking)**.
- Persian writing style guide applies to all thesis text (no kasra, no dashes, minimal guillemets, ZWNJ rules, etc.).

## Documents (latest versions, made in the previous chat)
- `Plan_16_PhD_Adorno_Kpop.docx`: overall plan v16 (replaces 15.5; opens with a table of changes).
- `Chapter1_Introduction_v2.docx`, `Chapter2_Theory_v2.docx`, `Chapter3_Method_v2.docx`.
- `MV_metadata_105_verified_v2.xlsx`: metadata of the 105 MVs (35 acts, 77 female / 28 male, 2018–2026; web-verified dates).
- `KIndie_30_reference_corpus.xlsx`: 30 Korean indie MVs (reference corpus, **not yet downloaded**; "low" rows must be checked on YouTube).
- `Codebook_ContentAnalysis_30MV.xlsx`: codebook for the human coding.
- Notebooks: `KPOP_Product_Analysis_v2_0_LOCAL.ipynb` (laptop, the one in use) and `KPOP_Product_Analysis_v2_0.ipynb` (Colab).

## Locked design decisions (v16)
- **Primary index:** InternVideo2-CLIP-S, 8 s windows, 4 s stride (window starts every 4 s up to the end of the video, `ceil(dur/4)` windows), 8 frames, official preprocessing (224, ImageNet mean/std). **Balanced reference**: ½·(mean similarity to female videos) + ½·(mean similarity to male videos), self excluded, then z. Sensitivity versions: raw, within-gender, knn10, window-level.
- Absolute similarity is not interpreted (narrow cone; Liang et al. 2022); only ranks and z.
- Gender: two distinct types (between 0.816 < within 0.882 / 0.868); the raw gender gap is a composition artifact (d 1.59 → 0.33 with balanced reference).
- Human content analysis = **validation** of the index (V1: rho(template conformity, index) ≥ .30), plus qualitative work (pseudo-individualization, gender types). 30 MVs, tertiles × gender, at most 2 per act, coders blind, 8-s segments, Krippendorff alpha ≥ .67.
- Korean indie: 30 MVs, descriptive calibration only (not pooled with the K-pop corpus).
- Eye tracking = **proof of concept**: about 10 participants, 8 chorus excerpts of 20 s (about 3 min of viewing); 2 high + 2 low per gender, one per act, matched on luminance / contrast / motion / cuts. Main analysis: within-person high minus low convergence surplus, with CI, judged consistent / inconsistent / indeterminate. No passivity claim.
- RQ5 (repetition) is now at the product level: visual repetition + audio repetition.

## Pipeline status (laptop: Windows, Miniconda env `kpop`, Python 3.11, CPU)
- Every evening: `conda activate kpop` → `cd C:\Users\10\KPOP` → `python -m notebook`.
- Smoke test PASSED (cos with first run 0.9954, window count 46 = 46).
- **Cell 8 finished: all 105 MVs processed, 0 errors.** Outputs are in `C:\Users\10\KPOP\analysis_v2_0\per_video\kpop\<video>\`: embeddings.npz (window vectors), visual.npz, shots.json, audio.wav + audio.npz, contact_sheet.jpg.
- **Cell 9 (analysis) failed: `No module named 'matplotlib'`.** Fix: `%pip install matplotlib scipy statsmodels xlsxwriter`, then run cells 1–6 again, the ffmpeg cell, then cell 9.
- Cell 9 builds, in `analysis_v2_0\tables\`: `kpop_product_analysis.xlsx` (sheets summary, per_video, gender_types, index_vs_features, time_trend, coding_sample_KEY), `coding_sheet_BLIND.xlsx`, `contact_sheets_for_coding\`, `chorus_check.xlsx`, `similarity_matrix_kpop.csv`, and `figures\index_distribution.png`. **These files are the results of the 105**; send them to the new chat.
- The laptop notebook needs an ffmpeg cell after every restart (imageio-ffmpeg copied to `KPOP\ffmpeg_bin\ffmpeg.exe` and added to PATH).

## Next steps
1. Fix and run cell 9; review the results (averaging check, gender types, time trend) and write chapter 4 (product findings).
2. Human coding of the 30 videos (coding_sheet_BLIND), then cell 10 (reliability + V1).
3. Verify the chorus start times in `chorus_check.xlsx` (by ear).
4. Download the 30 indie MVs → folder `kindie_30` → cell 11.
5. Cell 12: excerpt index + selection of the 8 eye-tracking clips. Later, a separate notebook for the gaze data (depends on the device's export format).
6. Optional: manual check of cuts/faces on 10 videos (precision), and a paragraph for chapter 3.

## Open items
- Adorno 1938/2002 page reference in chapter 1 is still `??`.
- Check the InternVideo2 author order against the paper; NMIXX "Heavy Serenade" and TWICE "Strategy" rows: check the generation labels against the user's original file.
- Previous GitHub push failed (no access to the repo); all files were delivered directly.

## Literature notes to cite in the chapter rewrites
### Nie, K. (2025). Machine learning of sound and music for sociological research. In Borch & Pardo-Guerra (Eds.), *Oxford Handbook of the Sociology of Machine Learning*, ch. 10, pp. 173–188.
- Two conceptions of "convention" (p. 182): (a) average of a collection's features (Askin & Mauskapf 2017) → our balanced similarity / typicality index; (b) what distinguishes a collection from others, via classifier probability (Nie 2021; Negro et al. 2022) → possible "K-pop-ness" classifier vs the indie corpus.
- Choice of the reference group (benchmark) is "largely arbitrary, depending on the research question"; conventions are contextual and move over time (p. 182) → justifies balanced reference + sensitivity versions + time trend.
- Black-box APIs (Spotify / Echo Nest) and culturally biased training sets (pp. 181–182) → we use open-source librosa (as Nie 2023 did for Chinese pop not on Spotify).
- Genre is a social construct (Lena & Peterson 2008, p. 698); formal features alone do not capture it (p. 182) → K-pop vs indie comparison is descriptive, not essentialist.
- Precedents: Dowd (2000) dissimilarity score from 29 music features of 100+ hits; Askin & Mauskapf (2017) similarity of ~27,000 Billboard songs; Cerulo (1995) hand-coded anthems (pp. 178–179).
- ML = "analytical system for formal comparison, not a deterministic mechanism" (pp. 182–183) → no causal claims from features.
