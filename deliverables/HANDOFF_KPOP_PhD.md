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

### Other chapters of the same Handbook (Borch & Pardo-Guerra, Eds., 2025) for the "metaphorical / arbitrary" defence
- **Ch. 4 Stoltz, Combs & Taylor (pp. 59–78), meaning spaces as metaphor and method:** "be content to use meaning spaces as a pragmatic merging of metaphor and method" (p. 63); validation = "agreement rather than accuracy" (p. 66); the corpus shapes the space (p. 68); default to pretrained models (p. 68); warnings: curse of dimensionality (p. 63), forking paths, "epistemic humility" (p. 72).
- **Ch. 8 Zhang (pp. 141–154), image data:** pretrained vector representations (pp. 145–146); validation of unsupervised measures "arguably more important" (p. 147); Krippendorff transfers to images (p. 144); treating video as still images loses information (p. 151).
- **Ch. 15 Brandt (pp. 273–293), abduction:** Peirce's abduction as surprising findings leading to new hypotheses (p. 277); iterating between formal measures and concrete activities (p. 281); Shwed & Bearman's contrast cases → our indie corpus (p. 281); hand-code then scale (p. 282).
- **Ch. 30 Santana & Nelson (pp. 569–588):** "Data … are themselves models of a social system" (p. 569); operationalization "in reverse" (p. 579); theory as validation when ground truth is lacking (p. 580); a proxy is a social indicator, not the thing itself (p. 575).
- **Ch. 31 Yung, Colyvas & Hwang (pp. 589–611), quality control for computational concepts:** **main defence chapter.**
  - Concept quality = cognitive adequacy, communicability, improvability (p. 590); Table 31.2 (p. 595), after Stinchcombe.
  - "all concepts are … a hypothesis" (p. 591); avoid conceptual stretching (Sartori) (p. 592).
  - Askin & Mauskapf cosine-similarity typicality as a "cognitive shorthand" (p. 597).
  - Robustness by "weaving multiple analytic lenses onto the same data" (p. 602), plus sensitivity checks.
- **Ch. 33 Stuhler, Stoltz & Martin (pp. 633–648), meaning and machines:** one can compare whether x is closer to y than to z "even if we do not know what these meanings are!" (p. 641); compare subcorpora (p. 645); warnings: opacity (pp. 639, 643), not reducible to one dimension (p. 642), surprisal is meaningful (pp. 645–646).
- **Ch. 34 Mützel & Ollion (pp. 649–671), ML and culture:** new tools operationalize existing concepts within "a long tradition of measuring culture" (p. 649); Banerjee et al. 2023 measure painters' CNN distance from the canon (p. 657); models do not "understand" meaning (p. 659); DiMaggio 2015 on interpretive uncertainty (p. 662).
- **Ch. 27 Dzhimova (pp. 509–526), arts and creative industries:** recommender logic of "statistical similarities" (p. 516); "technologically managed form of homology" (Wright 2015, p. 517); "computational mannerism" (Arielli 2021).
- **Ch. 12 Shin:** correlation is not causality; report subgroups separately (pp. 221–222).
- **Note:** page numbers come from the running headers of the PDF; check them against the printed book before submission.

### Byrne, D., & Callaghan, G. (2023). *Complexity Theory and the Social Sciences: The State of the Art* (2nd ed.). Routledge.
For the epistemological chapter: complex realism, metaphor, interdisciplinarity. Quotes were verified verbatim; page numbers come from the PDF running headers.
- **Metaphor:**
  - "metaphors are what we live by" (pp. 12–13).
  - "A model is a metaphor. Any description of reality is metaphorical." (p. 13)
  - "Structure is of course a metaphor ... but that there is something real which we are describing." (p. 25)
  - On phase space and attractors: "It is a metaphor ... We make no apologies" (p. 29).
  - "Scientism always seeks to render its abstractions, its metaphors as real." (p. 32)
  - Crutchfield's two values of a model: the engineering mode (prediction) vs the mode of science (isomorphism with reality) (p. 13).
- **Ontology:**
  - Complex realism (Reed & Harvey 1992) = Bhaskar's critical realism + complexity (p. 14).
  - Science is "both constructed and real" (p. 7).
  - Cilliers: "we have to reduce the complexity in order to be able to say something about the system at all" (p. 30), and must take responsibility for the distortions.
  - "To deploy real data constructed from the world is to allow reality a voice." (p. 31)
- **Interdisciplinarity:**
  - Manifesto based on the Gulbenkian Report (Wallerstein et al. 1996).
  - "no single discipline is equal to the task of understanding" (p. 8).
  - Reconciles "warring practitioners of quantitative and qualitative methods" (p. 18).
  - Transcends quantity vs quality and the 'hard' vs the 'human' sciences (p. 29).
- **Measurement:**
  - "Numbers measuring complex systems are attributes of the systems, not things with causal powers" (p. 129).
  - The purpose of measurement is to describe "the whole character of our cases" (p. 129).
  - Learning algorithms are for "sorting things out" (p. 129).
  - Sets of cases are "ensembles of systems. The sets represent attractors" (p. 129).
  - An effect = "the position of the system within an attractor" (p. 24).
  - "variable-based analysis undermines any understanding of complex social processes" (p. 121).
  - Sequence: quantitative typology → qualitative work within clusters → quantitative again (p. 132).
  - "Any model is a metaphor"; data-based models can be calibrated (p. 134).
- **Mixed methods:** quantitative and qualitative data are both "traces of the state of the system"; "interpretation is everything" (p. 146).
- **Determination:** in Raymond Williams's sense, as the setting of limits to a possibility space. This matches Adorno's account of the culture industry.
- **Warnings to acknowledge:**
  - Do not treat indices as causal variables.
  - Do not reify embeddings.
  - The aim is description and retroduction, not prediction.
  - A cross-section cannot show trajectories (use the release-date trend cautiously).
  - Data volume is not understanding (Crutchfield).
- **Cite:**
  - Reed & Harvey 1992; Bhaskar 1979; Byrne 1998, 2002, 2011; Byrne & Ragin 2009.
  - Cilliers 1998, 2001, 2010; Morin 2006, 2008; Prigogine & Stengers 1984; Castellani & Hafferty 2009.
  - Lakoff & Johnson 2003; Cohen & Stewart 1995; Crutchfield 1992; Hayles 1999.
  - Wallerstein et al. 1996; Longino 1990; Abbott 1998; Ragin 2000; Raymond Williams 1980.

## Chapter versions (latest)
- Chapter1_Introduction_v3.docx: section 1.10 expanded (epistemology: metaphor, complexity, interdisciplinarity, inference, validity).
- Chapter2_Theory_v3.docx:
  - 2.5 expanded with K-pop literature: culture-industry readings and critiques, production system, platform, MV form, gender types.
  - New 2.5.4 on the state and nation branding; Iranian audiences moved to 2.5.5.
  - 2.6.4 and 2.7 expanded from Seeing into Screens, Hessels et al. (2025), Duchowski and the Neuromethods volume.
- Chapter3_Method_v3.docx:
  - 3-4 rewritten for MIR: Adorno constructs mapped to indicators, audio standardization index, pseudo-individualization, typicality, PCA dimensions, indie comparison.
  - 3-9 revised from the eye-tracking literature: raw-sample analysis, 2° kernel sensitivity, 4 data-quality components, drift check, cuts sensitivity, recruit about 12, jackknife, ceiling adequacy check.
  - McLevey (2022) added in 3-1-3, 3-3-1, 3-6-1, 3-10 and 3-12.
- Sources live as editable text in docs_src/ch*_new.txt; build with `python3 build_docx.py ch2_new.txt out.docx`.
- Dal Yong Jin (2016), *New Korean Wave*: the archive was corrupted and needs to be resent.

## Decisions (human coding, latest)
- The first coder's 4 videos (V01–V04) were discarded: the codes look rule-derived from contact sheets or AI (song-map boundaries all multiples of 8 s; memos asking for "human listening review"). The plan is still 2 coders and 30 videos: training on T1–T3 first, then the main coding.
- **Must do in chapter 4 / the qualitative part:** a descriptive comparison of the two ends of the index (top vs bottom tertile) for pseudo-individualization, in addition to the near-pair matrix.
- Chorus verification only for a 12-video shortlist (`chorus_shortlist.xlsx`: 3 high + 3 low per gender, one per act). Cell 12 reads this file if it is in `tables/`. The eye-tracking selection is 8 excerpts × 20 s.
