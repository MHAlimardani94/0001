# Handoff: K-pop / Adorno PhD thesis (paste into a new chat), updated 2026-10-11

## Who / how to work
- Persian-speaking sociology PhD student; not a programmer: exact click-by-click steps, paste-ready cells. Answer in Persian, concise. The user HATES wasted tokens: do NOT run long tests in the sandbox; give the file, the user runs it and reports errors. Never claim something works without saying it is untested.
- Style (Style_Glossary.docx): موزیک‌ویدئو, ویدئو, شبه‌فردیت‌سازی, section numbers with hyphens, یافته ۱ to ۷.
- Security: clip_key.xlsx / rate_key.xlsx stay private (never uploaded, never sent). Contact data separate from gaze data (the interview opt-in was removed from the site).
- Git push to MHAlimardani94/0001 always fails with 403: commits are local only; send files in chat.

## Thesis in one paragraph
Limited test of Adorno's standardization on 105 official K-pop MVs (35 acts, 77 F / 28 M, 2018-2026): visual index = InternVideo2-CLIP-S (commit 1f9fca1), 8 s windows / 4 s stride, gender-balanced similarity, z (operational label until V1); MIR audio side; Korean indie reference corpus (33/30, descriptive); human content analysis (V1 validity + qualitative); online webcam eye-tracking proof of concept.

## Latest files (sources in docs_src/*.txt, build with build_docx.py)
- Plan_19_PhD_Adorno_Kpop.docx; Chapter1_Introduction_v6, Chapter2_Theory_v6, Chapter3_Method_v9, Chapter4_Product_Findings_v7, Chapter5_Gaze_Findings_v1 (skeleton), Plan_19_v2 (.docx); OSF_Preregistration_v2.docx — REGISTERED 2026-10-13 on OSF Registries (project https://osf.io/hr6x5), clip_key embargoed.
- Coding: Coding_Manual_v3, Coding_Protocol_Researcher_v3, coding_coder1.xlsx (V01-V18 + V31-V35), coding_coder2.xlsx (V01-V06 shared + V19-V30); 4 new columns performers_gender, sexualized_framing, typicality_1to5, typicality_reason.
- Notebooks: KPOP_Product_Analysis_v2_0_LOCAL.ipynb (product side; cells 11c reviewer checks, 12b K-pop clips, 12d indie clips C9-C12 + one-scale index -> tables/eyetracking_selection_12.xlsx); KPOP_Gaze_Analysis_v1.ipynb (gaze analysis, 13 cells, run by the user once in test mode on pilot data up to cell 13 without errors).
- Site: deliverables/site/index.html version kpop-video-et-1.8 (save_worker.js unchanged, rate.html = blind rating page). indie_chorus.xlsx (indie candidates).

## Product-side findings (ch4 v4; reviewer checks filled)
- یافته ۲: gender types separable 0.99 also leave-one-ACT-out (act-level permutation null 0.49).
- K-pop 2021+ (103 videos/35 acts) still more coherent than indie (0.845 vs 0.734).
- Tempo: raw means equal; after octave folding indie slower (108 vs 117, p=.033) and more dispersed.
- 4-12-4 new: 12-clip table on one scale.

## Eye-tracking design (locked in OSF v2)
- 12 x 20 s excerpts, 1080p, -16 LUFS, names C1-C12 (shuffled):
  K-pop high: aespa Supernova +0.09, TWICE SET ME FREE +0.05, Stray Kids God's Menu -0.89, ZEROBASEONE GOOD SO BAD -1.23;
  indie high-similarity: Meaningful Stone (F) -3.12, Lee Seung-yoon Waterfall (M) -4.74;
  K-pop low: BTS Take Two -5.90, KISS OF LIFE Sticky -5.99, BABYMONSTER I LIKE IT -6.83, V FRI(END)S -8.85;
  indie low-similarity: Chang Kiha 부럽지가 않어 (M, dark single-dancer shot, lum 0.02) -9.39, Lang Lee There is A Wolf (F) -12.54.
  (whole-video z units; all negative by construction). Chun Yongsung skipped (chorus sung by female guest). Indie chosen ONLY by similarity (user rejected cut-rate matching).
- Hypotheses: H1a K-pop high > low (primary); H1b after perceptual controls; H1c slope of surplus on index across 12 (secondary); D1 K-pop vs indie descriptive. Rival explanations registered: sexualized bodies (BABYMONSTER, KISS OF LIFE) and figure-ground salience of C9 (C9 stays in; H1c/D1 also reported without it; no post-hoc removal).
- Outcome: convergence surplus = NSS on leave-one-out consensus minus person-based shuffled baseline (500 random 1 s bins of the other 11 clips); sigma 4 deg (3 deg sensitivity); first second excluded; acceptance <= 4 deg on the post-calibration 3-point check; Williams 12x12 Latin square with symbol->clip map SYM so indie clips are spread; mid validation after clip 6.
- Session flow (1.8): mobile blocked; VPN note; glasses screening (blurry without glasses -> thank-you exit); card (85.60 x 53.98 mm) or "no card" option; blind spot (Space or click, retry once); background preload after consent; calibration gate -> 17 blue points -> 3 random red points, explanation and retry up to 3 times (face lost >20% or error >4 deg); only mouse ratings after each clip (familiarity song/group, liking); at the end 3 stills per clip (4, 10, 16 s) with OPTIONAL sentences (RQ6); note 5 on setup page (clips chosen by algorithm, researcher had no role, underlined).
- Pilot 1.7 result: blind spot ok (556 mm), calibration 1.5 deg, mid 4.0, end 2.5, drift <=170 px (typing removal worked), 0 dropped frames, ~20 Hz (tracker limit), preload 35 s.

## Gaze notebook notes
- Visual heatmaps use VIS_SIGMA_DEG = 1.5 (statistics keep 4 deg). Test switches USE_PILOT / TEST_CLONES must be False / 0 for the real analysis.
- Outputs in analysis_v2_0/gaze: gaze_results.xlsx, figures/, heatmap_videos/ (rainbow overlay with sound).

## Cloudflare
- Study: https://phd-kpop-study.m-h-alimardani94.workers.dev (index.html + C1-C12.mp4 at site root, no clips/ folder).
- Save worker: https://phd-kpop-save.m-h-alimardani94.workers.dev (KV DATA, secret READ_KEY); /row (counter), /save, /count, /all?key=.
- Pilot sessions carry pilot=true and are excluded automatically; they can also be deleted in Cloudflare dashboard -> Storage & Databases -> KV -> namespace -> keys.

## Next steps
User: one quick pilot of 1.8 (indie spread, 3 stills); fill and register OSF; share the main link (without ?pilot=1); collect >= 30 valid (stop at 30 valid or 45 recruited); coding by 2 coders in parallel; check Benjamin pp. 19-55.
Claude: when data arrive, help run KPOP_Gaze_Analysis_v1 and write chapter 5 (gaze results); after coding, cell 10 (alpha, V1) and the qualitative comparison of index ends and deviant cases.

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


## Update 2026-10-13
- OSF preregistration registered (https://osf.io/hr6x5); form answers added: stop after 30 valid / 45 recruited / 3 months; mixed-model fallback (drop excerpt component if non-convergent, implemented in gaze notebook cell 7); covariates z-scored.
- Site: title "آزمون ردیابی چشم پایان‌نامه‌ی «بازسازی شناختی نقد صنعت فرهنگ آدرنو»"; GitHub link on consent page ("کد کامل این صفحه").
- save_worker.js has optional Telegram notice (inactive without TG_TOKEN/TG_CHAT secrets; user declined, harmless).
- Ch3 v6 and Plan 19: OSF link, 12 clips, ~10 min session.
- Next: delete pilot KV keys + meta_counter, recruit, run gaze notebook with USE_PILOT=False, TEST_CLONES=0.
- 2026-10-16: Coding simplified to manual v4 (one row per video: 8 template elements, 3 coarse shares, typicality 1-5, performers_gender, sexualized_framing, concept, distinctive). Segment coding and Detector_check removed. V1 profile = elements + shares/3, gender-balanced cosine (product notebook cell 18). Ch3 v7. New coding_coder1/2.xlsx in deliverables (same video assignment).

## 2026-10-16: saturation / corpus size
- Corpus selection described honestly in ch3 §3-2 as purposive: well-known acts, ~30M+ YouTube views, recent years; criteria were guides, not verified per-video thresholds. Corpus NOT to be expanded (index is relative; stimuli registered).
- New product-notebook cell 9b (after 9; build_notebook_v2.py + documented + github copy): subsets 30/50/70/90 × 500, seed 2026; rho_reference (all 105 vs subset reference), rho_subset, top/bottom-10 kept. Rule: saturated from smallest size with 2.5th pct rho_reference >= .90. Output tables/saturation_curve.xlsx, figures/saturation_curve.png. Ch4 numbers to be added after the user runs it.
- Chapter3_Method_v8.docx: new §3-2-1 «اشباع و اندازه پیکره».

## 2026-10-17: lottery phone (site 1.8.3)
- Thanks page (only after successful /save) shows optional phone field; sent alone as {phone} to POST /contact, never added to D. Worker now stores contacts as c_<uuid> (no time stamp) so they can't be matched to p_ records by time. Download with /contacts?key=READ_KEY; keep separate. Worker must be redeployed.

## 2026-10-17: coding received
- Both coders returned Video_level complete (coder1 23 rows + a note row; coder2 18). Training sheets EMPTY (training step skipped). Approx alpha on V01-V06: group_dance 1, narrative 1, sync 1, gender 1, built_set .95, camera .85, typicality .82, dance_break .69, signature .39, sexualized .44, outfits 0, title_card 0, solo_closeups -.22, formation undefined (all 1). n=6 only.
- Cell 18 now drops non-V## rows and coerces codes to numeric.

## 2026-10-17: results integrated (Ch4 v6)
- Saturation: rho_reference p2.5 = .897 (30), .947 (50) → saturated at ~50. §4-3-1.
- Reliability §4-3-2; V1 rho=.36 [.00,.65] p=.051 (meets .30); reliable-only sensitivity .28 [−.13,.63]; typicality .19; elements .26. §4-3-3.
- Tertile comparison + qualitative notes §4-3-4; sexualized_framing vs index rho=−.37 p=.047 (alpha .40, hypothesis only). §4-14 pending section removed.
- 2026-10-17: gaze notebook cell 6b participant saturation (k=10,15,..,N × 40 draws; rule 10th pct rho_clips >= .90; output gaze/participant_saturation.xlsx).
- 2026-10-17: full style rewrite of plan and ch1-4 per user's Persian style guide (docs_src/rewrite/STYLE_GUIDE.md); ch5 skeleton with [در انتظار داده] placeholders. Fidelity checked with rewrite/check.py (no numbers/citations lost).
