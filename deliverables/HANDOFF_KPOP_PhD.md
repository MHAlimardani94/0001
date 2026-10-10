# Handoff: K-pop / Adorno PhD thesis (paste into a new chat), updated 2026-10-10

## Who / how to work
- Persian-speaking sociology PhD student; **not a programmer**. Give exact click-by-click steps and paste-ready cells. Answer in Persian, **concise**; the user hates wasted tokens and errors and checks everything. Do not pre-test all code just to save tokens, but never claim something works without saying it was untested.
- Persian thesis style (see `Style_Glossary.docx`): موزیک‌ویدئو (not نماهنگ / ویدیو), ویدئو, شبه‌فردیت‌سازی, section numbers with hyphens (۱-۲-۳), findings numbered یافته ۱ to ۷; no kasra, no dashes, minimal guillemets, ZWNJ rules.
- **Security:** `clip_key.xlsx` and `rate_key.xlsx` (which clip is high/low) stay private: never uploaded to Cloudflare, never sent to Claude. Interview contact data stay separate from gaze data.
- Git push to `MHAlimardani94/0001` fails with 403; commits are local only. Always send files directly in the chat.

## The thesis in one paragraph
A limited test of Adorno's standardization on **105 official K-pop MVs** (35 acts, 77 female / 28 male, 2018–2026): (1) a **visual standardization index**, InternVideo2-CLIP-S (`OpenGVLab/InternVideo2_CLIP_S`), 8 s windows with a 4 s stride, mean pooling, gender-balanced reference (½ mean similarity to female + ½ to male videos, self excluded, z); "standardization" is an **operational label** (relative centrality in model space) until validated by human coding (V1); (2) **MIR** audio side (librosa); (3) a **Korean indie reference corpus** (33 collected / 30 used, descriptive reference, not a control group); (4) **human content analysis** (validation V1 plus qualitative work); (5) an **online webcam eye-tracking proof of concept** (H1a/H1b).

## Documents (latest; sources are editable text in `docs_src/`, build with `python3 build_docx.py X.txt out.docx`)
- `Plan_18_PhD_Adorno_Kpop.docx` (revised after the six reviews; changes table at the start).
- `Chapter1_Introduction_v5.docx`, `Chapter2_Theory_v5.docx`, `Chapter3_Method_v5.docx`, `Chapter4_Product_Findings_v3.docx`.
- `OSF_Preregistration_v2.docx` (author and university fields still empty; register **before** recruitment).
- `Coding_Manual_v3.docx` (for coders), `Coding_Protocol_Researcher_v3.docx` (researcher only), `Style_Glossary.docx`.
- `coding_coder1.xlsx` (user: V01–V18 for V1, plus V31–V35 only to describe the 8 eye-tracking clips), `coding_coder2.xlsx` (second coder: V01–V06 shared with coder 1, plus V19–V30). Both have 4 new Video_level columns: `performers_gender` (1 female only, 2 male only, 3 mixed, 4 no dominant performer), `sexualized_framing` (0/1/2), `typicality_1to5`, `typicality_reason`.
- Notebooks: `KPOP_Product_Analysis_v2_0_LOCAL.ipynb` (laptop, in use) and the Colab twin; sources in `notebook_src/`.
- Site: `deliverables/site/index.html` (eye tracker, version **kpop-video-et-1.3**), `rate.html` (human rating page), `save_worker.js` (Cloudflare worker).
- `eyetracking_selection.xlsx`, `chorus_shortlist.xlsx`, `KIndie_reference_corpus_FINAL.xlsx`, `Codebook_ContentAnalysis_30MV.xlsx`, `Expert_review.xlsx`.

## Product-side findings (chapter 4, wording already softened after review)
- یافته ۱: index not correlated with three simple rival explanations; robust across reference/construction versions (computational robustness only; V1 pending).
- یافته ۲: female and male groups form two well-separated visual types (raw gap d 1.27 → 0.28 with balanced reference); separation under **leave-one-act-out** pending (cell 11c).
- یافته ۳: no clear increase of standardization 2018–2026 (not "stable").
- یافته ۴: index goes with feature typicality (face/framing) but is not reducible to it.
- یافته ۵: K-pop more homogeneous than the indie reference; a concentrated region, not an exclusive boundary (descriptive). K-pop 2021+ sensitivity pending (cell 11c).
- یافته ۶: within-product repetition and between-product standardization show no clear correlation (visual and audio): "standardization without repetition".
- یافته ۷ / audio: indie more homogeneous in sound; K-pop varies sound and standardizes image (pseudo-individualization reading, one of two explanations). Tempo octave-folding check pending (cell 11c).
- **Three placeholders** in `ch4_new.txt`: «[نتیجه پس از اجرای سلول 11c نوتبوک افزوده می‌شود]» (gender 4-5, indie 2021+ in 4-8, tempo footnote of table 4-7). Fill them from `reviewer_checks.xlsx`, then rebuild chapter 4.

## Eye-tracking design (locked; see OSF v2)
- 8 chorus excerpts × 20 s, 1080p H.264, EBU R128 −16 LUFS, blind names C1–C8; 2 high + 2 low per gender, one per act; level gap about 2.4 SD; excerpt index vs whole-video index rho = 0.81. Williams Latin square order (row from `/row` on the worker).
- Outcome named **"audiovisual viewing"** (with sound). H1a: high > low in gaze-convergence surplus (extreme-groups contrast of 8 stimuli, no generalization; Westfall 2014). H1b: survives statistical control (luminance, contrast, motion, cuts; 0.5 s after cuts excluded); not causal; exploratory audio onset-strength control.
- **Convergence surplus** = NSS of a participant's gaze on the leave-one-out consensus map minus a **person-based shuffled baseline** (same person, 500 random 1 s bins of the other 7 clips, any time position; Tatler 2005, 2007; Dorr 2010). Same-relative-second baseline = sensitivity only. Central bias reported per clip; CC as sensitivity metric (Bylinskii 2019). The user once objected that this "treats clips as the same"; it does not: it is the chance reference. They accepted this.
- σ = 4° (main, equal to the 4° acceptance), σ = 3° sensitivity for participants with error ≤ 3°; individual maps normalized to sum 1. First second excluded (fixation cross). Accuracy and precision reported separately (px and deg). Split-half reliability ≥ .50 (odd/even and first/second half). Leave-one-participant-out and leave-one-excerpt-out. N target 30 valid (stop at 30 valid or 45 recruited). Conditional interpretation table (OSF 5.8) depends on V1.
- Technical pilot 3–5 people with `?pilot=1` (flagged, never analyzed): checks sampling rate, frame alignment (requestVideoFrameCallback log), dropped frames, exclusions.

## Cloudflare
- Study site: `https://phd-kpop-study.m-h-alimardani94.workers.dev` → upload `index.html` + folder `clips/` (C1.mp4 … C8.mp4 only). **Never** upload rate.html, save_worker.js, clip_key.xlsx.
- Save worker: `https://phd-kpop-save.m-h-alimardani94.workers.dev` (KV bound as `DATA`, secret `READ_KEY`). Endpoints `/row`, `/save`, `/contact`, `/count`, `/all`, `/contacts` (the last three need `?key=READ_KEY`). The worker exists (screenshot); KV/secret configuration **not yet confirmed**: test `/count?key=…`.

## index.html changes in 1.3 (this chat, last step; JS syntax checked, not run in a browser)
- Clips download in the background as soon as consent is given (during the questions, card and blind-spot tests), up to 3 attempts per clip; the setup page only says «در حال آماده‌سازی…» then «✓ آماده است»; Start stays disabled until clips and camera are ready. Download time saved in `env.preload_ms`.
- Mobile/tablet detection (separate classic script, so it works even if the tracker library fails): consent is hidden and a page says to open the link on a laptop/desktop with Chrome or Edge, with a copy-link button.
- Consent page: VPN is not needed; please switch it off.
- Card page: checkbox «کارت بانکی یا کارت هم‌اندازه در دسترسم نیست». If checked: `geometry.no_card = true`, `px_per_mm = null`, no distance estimate from the blind spot, nominal fallback (96 px/inch, 600 mm) in `px_per_deg_fallback`; degree errors then use the fallback (flag these participants in the analysis).
- Earlier (1.2): `precision_deg`, frame log, pilot flag, API URL set.

## Qualitative work (unchanged design + review additions)
- Same 30-video sample. V01–V18 (coder 1) and V19–V30 (coder 2), V01–V06 double-coded for Krippendorff alpha (≥ .67); V31–V35 coded only to describe the eye-tracking clips. Coders blind to scores; 8 s coding unit aligned with every other model window. Coding can run in parallel with gaze collection.
- Deviant cases: coders give `typicality_1to5` + reason; the researcher later pairs it with the index (high index / non-template, low index / template).
- Three gender levels kept separate: group gender (metadata), performer gender in frame (`performers_gender`), gendered representation (`sexualized_framing` + free-text `gender_display`).
- Descriptive comparison of top vs bottom tertile for pseudo-individualization is still required in chapter 4 / qualitative part.

## Next steps
**User:**
1. Notebook: run cells 1–6, 9, 11, 11b, **11c**, **12b** (not 12) with `eyetracking_selection.xlsx` in `analysis_v2_0\tables`. The 1080p versions of the MVs are already downloaded to the usual folder.
2. Send `reviewer_checks.xlsx` and the 12b output listing.
3. Open `…save…workers.dev/count?key=READ_KEY` and send the answer.
4. Upload `index.html` (1.3) + `clips/` to phd-kpop-study.
5. Pilot with `?pilot=1`, without VPN, 3–5 people, at least one with the no-card option and one on a phone (should be blocked); send the `/all` JSON.
6. Fill the OSF author/university fields and register before recruitment.
7. Check Benjamin pp. 19–55 against the user's copy.
8. Coding: coder 1 uses `coding_coder1.xlsx`; give coder 2 only `coding_coder2.xlsx` + `Coding_Manual_v3.docx`. If old files were already coded, send them so the data can be moved.

**Claude, when files arrive:**
- `reviewer_checks.xlsx` → fill the three ch4 placeholders (leave-one-act-out separability with act-level permutation null; K-pop 2021+ coherence vs indie; folded tempo Mann-Whitney), update یافته ۲ / ۵ / audio wording if needed, rebuild Chapter 4 (and plan rows if a finding changes).
- 12b output → check durations, names, resolution, loudness.
- Pilot JSON → effective sampling rate, gaze/frame alignment from `frame_log`, dropped frames, calibration accuracy/precision, preload time, exclusions, no-card fallback. Only technical settings may change after the pilot (dated).
- After gaze data: write the analysis notebook for H1a/H1b exactly as in OSF v2. After coding: cell 10 (alpha, V1 with CI, per-category alpha).

## Open items / cautions
- Benjamin page range unverified; Tatler 2005 and Peters DOI not verified (dropped from OSF; ch3 keeps Peters 45(18)). Lee & Kim 2024: second author Kim Jiyoon. Patterson 2025 not found, not cited.
- Handbook page numbers (Borch & Pardo-Guerra 2025) come from PDF running headers; check against print.
- Dal Yong Jin (2016) archive was corrupted; needs resending if used.
- Old notes: chapter 1 section 1-10 was compressed to 6 paragraphs; the full earlier text is in `docs_src/ch1_sec110_full_before_review.txt`.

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

