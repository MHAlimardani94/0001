# Reviewer #2 stress test: four K-pop / Adorno manuscripts

Each paper was read in full against the five pillars. Comments are ranked by severity. "Done" marks fixes already made in the revised manuscripts; new numbers come from rerunning the archived data (results_v5, metadata) or from tables already in the papers. Where a fix needs data that are not in the repository (audio features, raw gaze), the required analysis is written as a ready notebook cell (`recompute/cell26_reviewer2.py`).

Pillars with no material flaw are stated at the end of each paper, so that effort is not spent where none is needed.

---

## Paper 1. Measuring standardization in K-pop music videos

**1. [Results – Validity]: The headline validity coefficient comes entirely from separating the three strata, not from ordering videos.**
- Evidence from text: "The main estimate, rho = 0.47 (bootstrap CI 0.12 to 0.75, p = 0.008), passes the 0.30 threshold (Table 5)".
- Reviewer's concern: The 30 videos were sampled from the top, middle and bottom thirds. Rerunning V1 within each third gives rho = 0.61, −0.26 and −0.55 (10 videos each); the pooled within-third correlation is −0.07. A reader who sees only 0.47 will assume the index orders videos the way humans do. It does not; it separates bands.
- Required action (Done): Report the within-stratum result and explain it. The coding cannot test order within a band: the index range is narrow there, there are ceiling effects and ties, and n = 10. So this is not evidence against the index. State the claim the coding licenses, extreme-groups validity, and note that fine ordering rests on model agreement and split-half reliability.

**2. [Methodology – Construct contamination]: The index may be a studio-versus-location detector.**
- Evidence from text: "In this case the index registers the absence of a studio set more than the absence of the performance template."
- Reviewer's concern: If studio staging drives the index, "standardization" is a set-design variable. The authors' own discordant case invites this reading, and the constructed-set share rises from 1.45 to 2.65 between the low and middle strata.
- Required action (Done): Two new analyses. V1 recomputed without the set-share code is 0.39 (bootstrap CI 0.02 to 0.70, p = 0.032). The partial correlation of template conformity with the index, controlling for set share, is 0.42 (CI −0.02 to 0.72). The index correlates only 0.33 with set share (p = 0.075). Studio staging is part of the template but does not carry the validity result.

**3. [Methodology – Sampling asymmetry]: The two corpora were selected on opposite criteria, and both selections favour the reported result.**
- Evidence from text: "roughly thirty million YouTube views or more" and "Most entries were chosen from nominees of the Korean Music Awards".
- Reviewer's concern: Selecting K-pop on commercial success can raise homogeneity, because hits may converge on what already worked. Selecting indie on critical recognition can lower homogeneity, because awards reward distinctiveness. The K-pop–indie gap, the paper's calibration anchor, is exposed in both directions.
- Required action (Done in text; analysis cell provided): State the direction of each bias and what it implies. Then run two checks: the correlation of the index with log view count within K-pop (public data), and indie coherence for award nominees versus non-nominees (cell 26, part A). If the index does not rise with views, selection on success cannot explain the convergence.

**4. [Results – Inference]: Several p values treat 105 videos as independent despite the paper's own clustering argument.**
- Evidence from text: "correlates 0.38 with the index (p < 0.001; 105 videos)".
- Reviewer's concern: Section 3.1 says inferential analyses treat the act as a cluster, but this headline test does not. A Q1 statistical reviewer will flag the inconsistency.
- Required action (Done): The act-level bootstrap interval is 0.19 to 0.54, and the correlation after centring both variables within act is 0.42. The interchangeability result survives clustering, and is now reported that way.

**5. [Methodology – Pre-specification]: "Fixed before the result was computed" is unverifiable for the product side.**
- Evidence from text: "For each analysis, the decision criterion was fixed in the coding protocol or the analysis notebook before the result was computed".
- Reviewer's concern: Only the gaze study was publicly registered. Without a time stamp, a reviewer must assume the criteria may be post hoc.
- Required action (Done): Say plainly that the product analyses were not publicly registered. Name the criteria that were written into the coding protocol or notebook beforehand (0.30 for V1 and the rival explanations, 0.60 for alternative versions, 0.90 for subsampling). Label the remaining analyses as descriptive: the classification, the map, the genericness check and the feature regression. Before submission, deposit the coding protocol with its version history on OSF.

**6. [Introduction – Gap]: The gap is asserted, and prior work is listed rather than synthesized.**
- Evidence from text: "One thing is missing from this debate: a measurement of the formula itself."
- Reviewer's concern: Lee (2025) and Broadwell and Tangherlini (2021) did measure K-pop visual form. The gap is therefore not "no measurement" but something more specific, and the paper must say what.
- Required action (Done): Add a synthesis paragraph naming what each prior study lacks: a relational definition, external human validation, or a reference corpus. The novelty claim becomes the combination of the three.

**7. [Discussion – Why]: The discussion describes where standardization sits but never explains why K-pop converges on a dance-centred skeleton.**
- Evidence from text: "In this corpus it lives mainly in the performance skeleton".
- Reviewer's concern: A Q1 discussion must offer a mechanism, even a provisional one.
- Required action (Done): Add a grounded account from literature already cited. The industry moved to music for watching and concentrated on group dance (Parc & S. D. Kim, 2020; Messerlin & Shin, 2017). A shared choreographic skeleton is the part that travels across promotion formats. Mark this as interpretation and name the test: the index should be higher for title tracks promoted on broadcast music shows than for B-side or solo-concept videos.

**8. [Discussion – Overreach]: The claim about where the models' attention lies is inferred, not measured.**
- Evidence from text: "shows where the models' attention lies: on bodies, faces and costume".
- Reviewer's concern: Gender separability does not identify which pixels drive the embedding. This is an attribution claim made without an attribution analysis.
- Required action (Done): Soften to "suggests", and name the decisive test: recompute the index with faces and bodies masked (face boxes are already detected). If separation by gender collapses, the claim holds.

**9. [Results – Reporting precision]: Permutation p values are reported below their attainable floor.**
- Evidence from text: "permutation p below 0.01 with 100 permutations".
- Reviewer's concern: With 100 permutations the smallest attainable p is 1/101, about 0.0099. "Below 0.01" is formally correct but signals unfamiliarity with resolution.
- Required action (Done): Report "p = 0.01, the smallest attainable with 100 permutations".

**10. [Structure – Title]: The title promises a multi-model index, but the index is single-model.**
- Evidence from text: "The main index remains the InternVideo2 index; the mean of the three is used only as a stability check."
- Reviewer's concern: The title oversells.
- Required action (Done): Retitle: "…: A visual index checked across three models, human coding, and a Korean indie reference corpus".

**11. [Methodology – Coder blinding]: Coders knew act and song identity.**
- Evidence from text: "they were not blind to group and song identity".
- Reviewer's concern: Prior knowledge of an act's image can shape the typicality judgement.
- Required action (Done): State which codes are exposed. Present/absent elements with alpha 1.00 are factual. Typicality (alpha 0.70) is the most exposed and is used only as a secondary convergent check. Coders did not know the index, which is the variable a bias would need to track.

**No material flaw:** calibration of absolute cosine values (anisotropy is handled with a reference corpus); the robustness battery (Tables 2–3); gender weighting (the within-gender version correlates 0.87); and the transparency of the limitations.

---

## Paper 2. Does visual standardization concentrate the gaze?

**1. [Methodology – Inference with few stimuli]: A bootstrap over four excerpts per level is unreliable, and the paper offers no exact test.**
- Evidence from text: "a 95% bootstrap interval that resampled participants and excerpts simultaneously (2,000 draws)".
- Reviewer's concern: With four excerpts per cell, the bootstrap distribution has very few distinct values, so its interval is poorly calibrated. With stimuli as the true unit (Westfall et al., 2014), the natural test is an exact permutation of excerpt labels.
- Required action (Done, labelled unregistered): An exact permutation over all 70 splits of the eight K-pop excerpts gives one-sided p = 0.057 (two-sided 0.11). Restricting splits to within act gender, as the design did (36 assignments), the observed split is the most extreme possible: one-sided p = 0.028, the smallest attainable. This does not overturn the registered verdict, but it shows that the indeterminacy is mostly a matter of how few stimuli there are.

**2. [Methodology – Construct overlap]: The outcome may measure image layout rather than reception.**
- Evidence from text: "controlling for concentration brought the H1c slope to zero".
- Reviewer's concern: If net convergence is fully carried by how compact the gaze map is, and compactness follows from centred framing, then index and outcome may share one stimulus property. The "reaction" would then be the image.
- Required action (Done in text; next step named): State that the claim is "the product narrows where gaze can go", not "viewers respond alike". This is still Adorno's "hears for the listener" in perceptual form. For the confirmatory study, add a stimulus-only baseline, a saliency model's prediction per frame. Gaze convergence beyond that baseline is the part attributable to viewers.

**3. [Methodology – Measurement drift]: Gaze drift correlates −0.81 with the outcome, yet the paper never shows that drift is unconfounded with standardization level.**
- Evidence from text: "viewers with larger offsets on the fixation cross had lower net convergence (rho = −0.81 across 28 viewers)".
- Reviewer's concern: If high excerpts tended to appear early in sessions, drift alone would create the effect.
- Required action (Done): The order was a balanced Williams Latin square, so each excerpt appeared equally often in each position. The text now says so explicitly and draws the consequence: drift adds noise to both levels and cannot favour one.

**4. [Structure – Abstract omits a registered hypothesis]: H1b does not appear in the abstract.**
- Evidence from text: The abstract reports H1a and H1c only.
- Reviewer's concern: Omitting a registered secondary hypothesis whose reading was revised looks selective.
- Required action (Done): Add one sentence: consistent by the registered rule, indeterminate once bin dependence is modelled.

**5. [Introduction – Gap]: "Rarely faced any empirical test" is asserted, without the reception literature it must answer.**
- Evidence from text: "The second has rarely faced any empirical test".
- Reviewer's concern: Active-audience research (Hall, 1980) is the obvious counterposition and is not cited. The film-gaze literature showing that comprehension barely changes gaze is not used either, although it is the strongest justification for gaze as the measure.
- Required action (Done): Cite Hall (1980) as the counterposition. Cite Loschky et al. (2015): gaze in edited film is governed by form largely regardless of comprehension. Gaze is therefore the level at which "form organizes reception" can be tested without first settling the dispute about meaning.

**6. [Discussion – Contradictory literature]: The discussion does not confront the possibility that any edited video concentrates gaze.**
- Evidence from text: "a concentrated layout that is not specific to K-pop, such as a single central face, could produce the same effect".
- Reviewer's concern: This is named but not discussed against the evidence already in hand.
- Required action (Done): Use D1. K-pop excerpts did not converge more than indie ones, and the most convergent excerpt was indie. This fits the "tyranny of film" account (Loschky et al., 2015), in which concentration follows framing whatever the genre. The paper's claim narrows accordingly: what predicts convergence is closeness to a template of centred framing, which K-pop uses more consistently, not membership of K-pop as such.

**7. [Methodology – Sample]: Most viewers were not K-pop listeners, yet the theory concerns an audience shaped by exposure.**
- Evidence from text: "Most rarely or never followed K-pop (15 never, 7 rarely, 4 sometimes, 3 almost daily)".
- Reviewer's concern: A reviewer will ask whether the test addressed the right population.
- Required action (Done): Argue the direction explicitly. Non-fans make this a test of form-driven organization of gaze that does not depend on learned taste, which is the stricter version of "the composition hears for the listener". Habituation effects need an exposure-stratified sample in the confirmatory study.

**8. [Results – Familiarity rival]: Familiarity weakens H1c, and the paper only lists it.**
- Evidence from text: "familiarity remains an unexcluded rival explanation".
- Reviewer's concern: The direction matters.
- Required action (Done): Report that familiarity was low and almost equal across levels (21 vs 16 percent of responses), and that the H1a estimate was unchanged after adjustment. Familiarity bears on H1c only, which is already labelled fragile.

**No material flaw:** preregistration and the deviations table; the adequacy conditions; reporting of the sensitivity analyses (5 of 21 above zero is reported, not hidden); the gaze-not-passivity boundary.

---

## Paper 3. Is the K-pop formula audible?

**1. [Interpretation – Unfalsifiability]: Contrary harmonic results are recast as support for pseudo-individualization.**
- Evidence from text: "surface richness is what pseudo-individualization predicts".
- Reviewer's concern: This is the exact move critics say makes Adorno untestable. Pseudo-individualization predicts a rich surface on a *fixed scheme*. The paper's own scheme indicators show no K-pop–indie difference, so the fixed scheme was not shown. The harmonic result is therefore uninformative, not supportive.
- Required action (Done): Rewrite the abstract, discussion and conclusion. Harmonic richness neither supports nor refutes pseudo-individualization in these data, because the scheme indicators did not differ. State what would count as support: lower progression entropy or a larger share of common progressions in K-pop, alongside richer timbre.

**2. [Methodology – Clustering]: The indicator tests ignore that songs are nested in acts.**
- Evidence from text: "the corpora were compared with Cohen's d and Welch tests, with Holm correction across the sixteen indicators".
- Reviewer's concern: There are 105 songs from 35 acts. Welch tests overstate precision, and some Holm-significant results may not survive. The homogeneity analysis already uses one song per artist, so the paper is internally inconsistent.
- Required action (Analysis cell provided, cell 26 part B): Repeat each indicator test on act means (35 vs 30) and with an act-level bootstrap of d. Replace Table 3's p values with the clustered ones. The audio features are not in the repository, so this must be run where the features are stored. The text has not been changed for this item, so no numbers were invented.

**3. [Results – Mismatched comparison]: The first-chorus row compares machine K-pop values with ear-checked indie values.**
- Evidence from text: "First chorus, indie by ear (10 songs; s) | 60.8 | 83.4".
- Reviewer's concern: Two measurement methods are mixed in one contrast.
- Required action (Done): Add the like-for-like contrast from Table 4. The ear-checked first chorus in 12 K-pop songs had a mean of 58.7 s (median 59), against 83.4 s (median 75) for indie. State that the 12 K-pop songs were the excerpt shortlist, not a random sample.

**4. [Methodology – Genre heterogeneity of the reference]: Indie heterogeneity may be built in by sampling four award categories.**
- Evidence from text: "nominees in the modern rock, pop, folk and R&B categories".
- Reviewer's concern: A reference corpus drawn from four genres will be heterogeneous by construction. This is the strongest alternative explanation of the homogeneity result.
- Required action (Done in text; cell 26 part C): Name the bias and its direction. Then compute indie homogeneity within the largest single category, and the K-pop–indie gap after removing the between-genre component. If K-pop remains tighter than a single indie genre, the result stands.

**5. [Methodology – Untested artefact claim]: The chord-estimation artefact is asserted, not tested.**
- Evidence from text: "Part of K-pop's larger chord count is probably an effect of texture rather than harmony".
- Reviewer's concern: The paper's main methodological contribution rests on an untested mechanism.
- Required action (Done in text; cell 26 part D): Change "probably" to "possibly" and specify the test. Correlate the chord count with chroma flatness, a texture measure, within each corpus. Then compare the K-pop–indie chord difference after adjusting for it. If the difference shrinks substantially, the artefact claim is supported.

**6. [Results – Construct label]: "More repetitive" overstates what a relative uniformity score measures.**
- Evidence from text: "indie songs were more internally repetitive than K-pop songs (d = −0.58)".
- Reviewer's concern: The score is uniformity of similarity among a song's sections, as the methods themselves say. Genre-switching lowers it without fewer literal repeats.
- Required action (Done): Use "more internally uniform" throughout and keep "repetition" only for the construct.

**7. [Introduction – Gap overclaim]: "Neither has measured it."**
- Evidence from text: "Both sides speak about the music. Neither has measured it."
- Reviewer's concern: Absolute negatives invite a reviewer to find one counterexample.
- Required action (Done): "Neither side has measured it with open, inspectable features tied to Adorno's constructs."

**8. [Results – Unstable within-K-pop index]: The repetition-versus-index null rests on an index with reference reliability 0.35.**
- Evidence from text: "correlated only 0.35, below the 0.60 that would indicate a stable ranking".
- Reviewer's concern: A null correlation with an unreliable variable is weak evidence.
- Required action (Done in text; cell 26 part E): Lead with the between-corpus contrast, which does not depend on the within-K-pop index. Report the repetition correlation with both index versions.

**9. [Data availability]: "Available from the author" will not pass Q1 data policies.**
- Evidence from text: "The analysis code is available from the author".
- Required action (Done in text): The extracted features are not copyrighted. Name the repository already used for papers 1 and 2. Before submission, upload the feature table there.

**No material flaw:** the weighting-artefact demonstration (Section 4.1 is the paper's strongest point); the ear-check transparency for chorus onsets; the construct-to-indicator table with caveats.

---

## Paper 4. Can Adorno's standardization thesis be tested?

**1. [Argument – Consequence 1 is causal, the evidence is not]: The consequence names organization of production as the cause, but the evidence cannot isolate it.**
- Evidence from text: "than products of a comparable field outside the same organization of production" and "Consequence 1 is supported."
- Reviewer's concern: Section 6.4 concedes that budget, genre and gender composition differ together. "Supported" is therefore an overclaim against the paper's own wording of the consequence.
- Required action (Done): Split the consequence into a comparative claim (tested and supported) and an attribution to organization (not tested). Revise Table 1 accordingly.

**2. [Argument – Post hoc use of pseudo-individualization]: Section 6.2 counts the harmonic results as confirming a prediction.**
- Evidence from text: "It predicts that a rich surface is compatible with standardization, and the harmonic results illustrate this."
- Reviewer's concern: "Compatible with" is not a prediction that could fail. This sentence undermines the section's own argument against unfalsifiability.
- Required action (Done): Delete it. Keep only the predictions that could have failed and are stated as such: a skeleton fixed at the top, no second template at the low end, and standardization unrelated to repetition.

**3. [Argument – Direction of consequence 3]: "We adopt the first reading" looks like a choice made after seeing data.**
- Evidence from text: "We adopt the first reading."
- Reviewer's concern: With two opposite readings available, a reviewer will suspect the one chosen fits the result.
- Required action (Done): State that the direction was fixed in the preregistration before data collection (H1a, directional).

**4. [Discussion – Overreach from an indeterminate result]: A textual tension in Adorno is inferred from eight excerpts.**
- Evidence from text: "The divided result also follows a tension inside Adorno."
- Reviewer's concern: An indeterminate estimate cannot arbitrate between readings of Adorno.
- Required action (Done): Turn the tension into discriminating predictions. "Hearing for the listener" predicts both spatial and temporal convergence. "Distracted listening" predicts spatial concentration without moment-to-moment coupling. The observed pattern is spatial without temporal, which is closer to the second, and the paper now says so as a hypothesis for the confirmatory study.

**5. [Introduction – Gap]: "It has almost never been tested" ignores computational homogeneity research.**
- Evidence from text: "for half as long it has been criticized; it has almost never been tested."
- Reviewer's concern: Serrà et al. (2012) and Mauch et al. (2015) are partial tests of homogenization. A reviewer from that field will object.
- Required action (Done): Acknowledge them as tests of homogeneity that were not tied to the whole–part structure or to reception. Novelty becomes the decomposition into consequences.

**6. [Literature – Missing critiques]: The main musicological critiques of interchangeability are not engaged.**
- Evidence from text: Section 1 cites Gendron (1986) only.
- Reviewer's concern: Middleton (1990) questioned the interchangeability of details, and active-audience research (Hall, 1980) is invoked without citation.
- Required action (Done): Add both, and connect the critique of interchangeability to Consequence 2, which tests exactly that claim.

**7. [Evidence – Missing qualification of the validity result]: Table 1 reports rho 0.47 without what it does and does not show.**
- Required action (Done): Add the within-stratum finding (Paper 1, comment 1): the index separates the ends of the distribution as humans do, not the order within them.

**8. [Bridge assumption A4 – Population]: The assumption omits whose reactions are at issue.**
- Required action (Done): Add that most viewers were unfamiliar with K-pop. That makes this a test of form-driven organization independent of learned taste, not of habituated listening.

**9. [Verification – Dependence on unpublished work]: All evidence is cited as "in preparation".**
- Reviewer's concern: Reviewers cannot verify any number.
- Required action (Before submission, author): Post papers 1–3 as preprints (e.g., SocArXiv or OSF Preprints) and replace "in preparation" with DOIs. Submit them as confidential supplementary files for review.

**No material flaw:** Section 3 on Adorno against measurement (well sourced and balanced); the auxiliary-assumptions structure; the low-end second-template test, which is a genuine falsification opportunity.

---

## Predicted decisions

| Paper | Current state (before revision) | After the revisions made here |
|---|---|---|
| 1. Visual index | Major Revision: the validity claim was read as fine-grained ordering, and the index was exposed to a studio-set confound. | Minor Revision: both are now tested and stated precisely; remaining requests (views, award subsets) are quick to run. |
| 2. Gaze | Major Revision: inference rests on four stimuli per level, and the outcome–layout overlap was not confronted. | Major-to-Minor: the exact test and narrowed claim help, but an editor may still ask for the saliency baseline before acceptance. |
| 3. MIR | Major Revision: the act clustering is ignored and the harmonic reinterpretation is unfalsifiable. | Major Revision until cell 26 parts B–D are run and Table 3 is replaced; the text fixes alone do not clear it. |
| 4. Theory | Major Revision: Consequence 1 is overclaimed and pseudo-individualization is used post hoc in one place. | Minor Revision, provided papers 1–3 are available as preprints. |
