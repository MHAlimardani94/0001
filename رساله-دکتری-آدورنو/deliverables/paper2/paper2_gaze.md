# Does visual standardization concentrate the gaze? A preregistered webcam eye-tracking proof of concept with K-pop music videos

## Abstract

Adorno argued that standardized popular music produces standardized reactions. This preregistered proof-of-concept study asks whether a measurable product property, a video's closeness to the shared visual template of a corpus of 105 K-pop music videos, is associated with how strongly viewers' gaze converges on the same parts of the screen. Twenty-nine Iranian adults watched twelve 20-second chorus excerpts online while their gaze was recorded with a webcam: four K-pop excerpts from the top and four from the bottom of a visual standardization index derived from a video foundation model, and four Korean indie excerpts. Net gaze convergence was defined as the similarity of each viewer's gaze to a leave-one-out consensus of the other viewers (normalized scanpath saliency), minus a chance level built from the same viewer's gaze on the other excerpts. Data quality was adequate at the start of sessions (mean accuracy 2.2°) but declined over the session. In 28 viewers, net convergence was higher for high- than for low-standardization K-pop excerpts by 0.24 (95% CI −0.03 to 0.54; 18 of 28 viewers positive); by the preregistered rule the primary hypothesis is indeterminate. The direction was positive in all 21 sensitivity analyses, and the lower bound exceeded zero in five; an unregistered exact permutation test with excerpts as units placed the observed split at the extreme of all gender-stratified assignments (one-sided p = 0.028). After control for brightness, contrast, motion and cutting the coefficient stayed positive, consistent with H1b by the registered rule, but became indeterminate once the dependence of observations within excerpts was modelled. Across all twelve excerpts, convergence rose with the excerpt index (slope 0.030, 95% CI 0.006 to 0.055; permutation p = 0.046 with excerpts as units), a fragile result that did not survive control for low-level features or familiarity. When chance was built from other seconds of the same excerpt, the association vanished: what accompanies the index is spatial concentration of gaze over an excerpt, not moment-to-moment synchrony beyond it. The study shows that a relational product measure can be linked to a behavioural measure with low-cost online tools, and provides estimates for designing a confirmatory study.

**Keywords:** attentional synchrony; webcam eye tracking; standardization; Adorno; K-pop; music video; preregistration

## 1. Introduction

Adorno's critique of popular music joins two claims. The first concerns the product: hits share a pre-given scheme, and their differences are ornamental details on that scheme (Adorno, 1941). The second concerns the listener: standardized structure produces standardized reactions, so that the scheme does the listening for the audience (Adorno, 1941). The first claim can be approached by measuring similarity between products. The second has rarely faced any empirical test, partly because "standardized reactions" is a broad notion that mixes perception, meaning and evaluation. Reception research answered Adorno at the level of meaning, arguing that audiences decode the same text in dominant, negotiated or oppositional ways (Hall, 1980), and at that level the dispute is hard to settle with data. Before the claim can be tested, it has to be narrowed to a level below meaning. Gaze is such a level: in edited film, where viewers look is governed largely by the form of the film and changes little with what they understand of it (Loschky et al., 2015). A test at this level does not decide the dispute about meaning; it asks whether form organizes attention at all, which is the precondition of Adorno's stronger claim.

This study narrows it to one observable consequence. If standardized products organize attention in a shared way, viewers of a more standardized music video should look at the same places on the screen more than viewers of a less standardized one. Convergence of gaze across viewers is well documented for edited moving images. In Hollywood film and other professionally edited material, viewers' gaze clusters tightly, a phenomenon known as attentional synchrony (Mital et al., 2011; Smith & Mital, 2013), and the degree of clustering depends on how strongly the material is edited and composed (Dorr et al., 2010; Hasson et al., 2008). Continuity editing keeps the centre of interest where the eye already is (Smith, 2012). K-pop music videos are made within a dense convention of group choreography, fast cutting and face-centred framing. They are therefore a plausible case in which form could organize gaze.

The product side of the study is a visual standardization index for 105 official K-pop music videos. The index is each video's gender-balanced mean similarity to the other videos in the representation space of a video foundation model (InternVideo2; Y. Wang et al., 2024). Its stability, its agreement across three models, its convergent validity against human coding and its contrast with a Korean indie reference corpus are reported separately (Alimardani, in preparation). Here the index serves to select stimuli and to define the predictor.

Three features distinguish the study. First, gaze convergence is measured with webcams in participants' homes, a choice that trades spatial accuracy for access to a larger and more ordinary viewing situation. Second, the outcome removes two known sources of spurious convergence, a viewer's own spatial habits and the general bias towards the screen centre, by building chance from the same viewer's gaze on other excerpts. Third, the design, outcome, decision rules and interpretation matrix were preregistered before data collection (OSF Registries, https://osf.io/hr6x5; Nosek et al., 2018). The study is explicitly a proof of concept. With eight K-pop excerpts and fewer than thirty viewers, it estimates direction and size together with their uncertainty and asks whether the chain from product index to gaze is feasible; it does not test Adorno's claim (Lakens, 2022; Leon et al., 2011).

Three hypotheses were registered. H1a (primary): within viewers, net gaze convergence is higher for high- than for low-standardization K-pop excerpts. H1b (secondary): the difference remains after controlling for brightness, contrast, motion and cutting. H1c (secondary): across all twelve excerpts, including four Korean indie excerpts, net convergence rises with the excerpt index. A descriptive comparison (D1) contrasts K-pop and indie excerpts.

One boundary needs to be drawn at the outset. Gaze convergence is not passivity. Viewers can look at the same place for many reasons, and convergence says nothing about meaning, evaluation or agency. The study treats convergence as an observable organization of attention and nothing more.

## 2. Method

### 2.1 Stimuli

From each candidate video a 20-second excerpt was cut from the start of the first complete chorus, verified by ear; choruses that opened a song and incomplete choruses were excluded. Excerpts with on-screen text or subtitles, abrupt cuts to non-musical scenes or lower technical quality were removed before ranking, because text attracts gaze and increases synchrony even in an unfamiliar language (Dwyer & Perkins, 2018, p. 122).

Each excerpt received an index computed in the same way as the video index: the mean vector of the 8-second clips falling at least half within the excerpt, compared with all 105 full videos (excluding its own video), with female and male acts weighted equally, and expressed on the z scale of the video-level index. Within each act gender, the two highest- and two lowest-scoring excerpts were taken, with one excerpt per act at each level. Excerpts were not matched on perceptual features, including cutting rate, because cutting is part of the form the index captures; the contribution of perceptual features was handled in analysis (H1b).

The eight K-pop excerpts were, at the high level, aespa "Supernova" and TWICE "SET ME FREE" (female acts) and Stray Kids "God's Menu" and ZEROBASEONE "GOOD SO BAD" (male acts); at the low level, BABYMONSTER "I LIKE IT" and KISS OF LIFE "Sticky" (female) and V "FRI(END)S" and BTS "Take Two" (male). The two levels were about 2.4 standard deviations apart on the excerpt index and did not overlap.

Four Korean indie excerpts were added, selected only by the similarity of their full video to the K-pop corpus: the most and least K-pop-like videos with a female and a male lead singer whose chorus met the same conditions. The selected excerpts were Meaningful Stone "Dancing in the rain" and Lee Seung-yoon "Waterfall" (high similarity) and Lang Lee "There is A Wolf" and Chang Kiha "부럽지가 않어" (low similarity). On a common scale the twelve excerpts ordered as follows: high K-pop (+0.09 to −1.23), high-similarity indie (−3.12, −4.74), low K-pop (−5.90 to −8.85) and low-similarity indie (−9.39, −12.54). Because two indie excerpts fall between the K-pop levels, index and corpus label are not identical in this set. All values are negative because a 20-second excerpt is always less similar to the corpus than a full video; only order and distances are interpreted.

Two rival explanations were registered before data collection. The two low-standardization female excerpts are shot entirely on real locations and frame the body in a sexualized way, and sexualized body regions attract gaze (Gervais et al., 2013). Chang Kiha's excerpt shows a single figure in a dark, empty space, which may concentrate gaze through figure–ground contrast alone. The design therefore reports the female and male pairs separately and analyses H1c with and without the Chang Kiha excerpt.

### 2.2 Participants

Participants were Iranian adults aged 18 or older with normal or contact-lens-corrected vision; participants who wear glasses were asked to remove them, because glasses reduce webcam accuracy. Recruitment was through Persian-language K-pop channels on Telegram, including one with about 65,000 members. The target was at least 30 participants with valid data, with recruitment allowed up to 45; a sample of at least 25 valid participants was registered as sufficient. Sample size was set by precision rather than power: for a within-person effect, the half-width of a 95% confidence interval is roughly 2/√N in dz units, about 0.37 at N = 30 (Lakens, 2022).

Thirty sessions were collected between 13 and 19 October 2026. The test page had excluded one session with a calibration-failure flag, although the participant had watched all twelve excerpts (initial accuracy 1.15°). One further participant had an effective sampling rate of about one sample per second and had no one-second bin with three valid samples, so no convergence score could be computed. The analysed sample is therefore 29 participants, and all convergence estimates rest on 28. No new recruitment was opened after analysis began. Participants (17 men, 12 women) were aged 18 to 42 (mean 28.7, SD 6.3). Most rarely or never followed K-pop (15 never, 7 rarely, 4 sometimes, 3 almost daily), and 20 of 29 rated themselves 1 on a five-point fan scale.

Participants gave informed consent online; the consent form explained that gaze was estimated in their own browser, that no camera image was stored or sent, and that the clips contain flashing light and fast editing. No individual results were returned to participants. An optional phone number for a prize draw was stored under a random key, without timestamp or participant identifier, and cannot be linked to gaze data.

### 2.3 Procedure and apparatus

The session ran on a custom web page (about ten minutes) on a laptop or desktop computer with Chrome or Edge. It comprised consent; basic questions (age, gender, vision, K-pop consumption and fandom); estimation of viewing geometry with the virtual chinrest method, which sizes an on-screen bank card and measures the blind spot (Li et al., 2020); headphone and volume setup; calibration and validation; the twelve excerpts; and a final open question. The instruction was the same for all excerpts: "Watch the clip as you normally watch music videos."

Gaze was recorded with the open-source RealEye Webcam EyeTracker Light (version 1.1.0), which runs in the participant's browser; the camera image never left the participant's computer. Calibration used 17 points and was validated immediately with three random points; it was repeated (up to three times) if the face was missing in more than 20 percent of frames or mean error exceeded 4°. Validation was repeated with five points after the sixth excerpt and with nine points at the end, with recalibration when mid-session error exceeded both 1.5 times the initial error and 200 pixels. Errors were converted to degrees of visual angle with the estimated viewing geometry (Duchowski, 2017, p. 178). Participants were retained if initial validation error was at most 4°, a criterion adapted to webcam accuracy, which is around 1.5° in the laboratory (Kaduk et al., 2024) and 2° or more online (Semmelmann & Weigelt, 2018).

Excerpts were shown in their original aspect ratio at 1080p, with loudness normalized and neutral file names, after a two-second central fixation cross. Order followed a balanced Williams Latin square (Williams, 1949), with indie excerpts interleaved among K-pop excerpts. Sound was on, through headphones, because a music video without sound is a different product; the outcome is therefore gaze convergence in ordinary audiovisual viewing. Display time of every frame was logged with requestVideoFrameCallback so that each gaze sample could be assigned to the frame actually on screen. After each excerpt participants rated familiarity with the song and with the act, and liking (1 to 5), by mouse click only. At the end they could write one sentence per excerpt about what it was about, with three stills as cues; they knew in advance that this would be asked. The viewing condition is thus free viewing with an announced short report (Duchowski, 2017, p. 221).

### 2.4 Preprocessing

The fixation cross served to correct the constant part of webcam error: the median gaze offset from the screen centre in the last 1,200 ms of the cross was subtracted from all samples of the following excerpt. Samples outside the video frame were discarded. Analyses used raw gaze samples rather than detected fixations, as is common for dynamic scenes (Batten & Smith, 2018, p. 92); a fixation-based version was a sensitivity analysis. An excerpt was excluded for a participant if fewer than 70 percent of samples were valid, if the participant left full screen or switched tabs, or if playback stalled; a participant was excluded if validation failed or more than half of the excerpts were excluded. One-second bins with fewer than three valid samples were dropped for that participant.

### 2.5 Outcome: net gaze convergence

Each excerpt was divided into one-second bins, and the first second, still influenced by the fixation cross, was dropped. In each bin, each viewer's gaze samples were turned into a density map with a Gaussian kernel of 4° (SD), a width no smaller than the accepted measurement error, and normalized to sum to one so that a webcam with more samples did not weigh more. For each viewer, a consensus map was built from all other viewers in the same bin (leave-one-out). Similarity was measured with normalized scanpath saliency (NSS): the consensus map is z-scored and its values are averaged at the points where the viewer looked (Peters et al., 2005; Le Meur & Baccino, 2013). Zero means chance-level agreement and positive values mean that the viewer looked where others looked.

Raw NSS is positive even when gaze does not respond to content, because viewers favour the screen centre and so does the consensus (Tatler, 2007). Chance was therefore built from the same viewer: their gaze in 500 bins drawn with replacement from the other eleven excerpts was scored against the target consensus and averaged. This gaze did not respond to the target image but carries the viewer's spatial habits, including central bias. Using gaze from other images as a baseline is standard in scene and video viewing research (Tatler et al., 2005; Dorr et al., 2010; Bylinskii et al., 2019); drawing it from the same viewer is stricter, because it also removes individual habits. Net gaze convergence for a viewer and excerpt is the mean difference between observed and chance NSS across bins. The linear correlation coefficient between maps (CC) was a sensitivity measure.

### 2.6 Analysis

**H1a.** For each viewer, mean net convergence on the four high excerpts minus the mean on the four low excerpts. The mean difference was reported with a 95% bootstrap interval that resampled participants and excerpts simultaneously (2,000 draws), together with the number of positive differences. The registered decision rule was: consistent if the mean is positive and the interval lies above zero; inconsistent if the estimate is zero or negative; indeterminate if the mean is positive and the interval includes zero. Five adequacy conditions had to hold before any verdict: at least 25 valid participants; validation error within the accepted range; split-half reliability of the outcome of at least 0.50; at least one standard deviation between the two levels of the excerpt index; and observed similarity clearly above chance at both levels without a ceiling.

**H1b.** A linear mixed model on one-second bins of the eight K-pop excerpts regressed net convergence on standardization level, act gender, brightness, contrast, motion energy and number of cuts (standardized), with random intercepts for participant and excerpt (Judd et al., 2012; Barr et al., 2013); half a second after each cut was removed, because a cut pulls gaze back to the centre (Atkinson, 2018, p. 39). Collinearity was reported with variance inflation factors. A positive coefficient whose interval excludes zero was to be read as "not explained by these controls", not as removal of rival explanations.

**H1c.** A mixed model regressed each viewer's net convergence per excerpt on the excerpt index (common scale) and singer or act gender, with random intercepts for participant and excerpt. Registered sensitivity analyses used only the eight K-pop excerpts, added perceptual features, dropped the Chang Kiha excerpt, and dropped excerpts one at a time.

**D1.** For each viewer, mean net convergence on the eight K-pop excerpts minus the mean on the four indie excerpts, reported descriptively, since the two corpora differ at once in production, genre and editing.

Leave-one-out analyses over participants and over excerpts, eleven registered sensitivity versions, and a subsampling analysis of stability with fewer viewers were also specified. Analyses added after registration are labelled as such. Code for the test page and the analysis notebooks is available at https://github.com/MHAlimardani94/kpop-adorno-eyetracking.

## 3. Results

### 3.1 Data quality

Mean accuracy at the initial validation was 2.22° (range 0.71 to 3.68) and mean precision 1.89° (0.53 to 5.01); mean maximum error was 3.41°, with mean horizontal and vertical errors of 1.63° and 1.20°. The median effective sampling rate was 18.2 Hz (range 1.1 to 20.9). The median gap between a gaze sample's timestamp and the frame on screen was 12 ms, small relative to one-second bins. No excerpt was excluded for invalid samples, leaving full screen or stalled playback (348 participant-excerpts).

Accuracy declined over the session (Table 1). Median validation error was 5.59° after the sixth excerpt and 4.34° at the end, and the offset of gaze from the fixation cross grew from 4.2° on the first excerpt to 8.3° on the twelfth (0.20° per excerpt, 95% CI 0.06 to 0.35). This pattern is consistent with gradual head and body movement relative to the camera. Because the order of excerpts followed a balanced Williams Latin square, every excerpt appeared equally often early and late in a session, so drift adds noise to both standardization levels and cannot favour one of them. The per-excerpt drift correction was designed for this, but it removes only the constant part of the error. The drift mattered for the outcome: viewers with larger offsets on the fixation cross had lower net convergence (rho = −0.81 across 28 viewers). Measurement error therefore works against finding convergence rather than creating it.

*Table 1. Data quality of analysed participants (n = 29)*

| Measure | Value | Range |
| Effective sampling rate (Hz) | median 18.2 | 1.1 to 20.9 |
| Accuracy, initial validation (°) | mean 2.22 | 0.71 to 3.68 |
| Precision, initial validation (°) | mean 1.89 | 0.53 to 5.01 |
| Validation error after sixth excerpt and at end (°) | median 5.59 and 4.34 | 1.77 to 17.32 and 1.52 to 24.70 |
| Offset on the fixation cross (°) | mean 4.98 | 1.46 to 16.78 |
| Gaze-to-frame timing gap (ms) | median 12 | 10 to 38 |
| Dropped frames per excerpt | mean 2.4; no stalls | 0 to 68 |

### 3.2 Net gaze convergence by excerpt

Split-half reliability of net convergence was 0.96 for odd versus even bins and 0.82 for first versus second half of each excerpt. Net convergence ranged from about zero (BTS, V, Lang Lee) to 0.73 (Meaningful Stone) (Table 2). Observed NSS ranged from 0.40 to 1.67 and separated the excerpts, so there was no ceiling.

*Table 2. Gaze convergence per excerpt*

| Excerpt | Corpus and level | Excerpt index | Observed NSS | Chance | Net convergence | CC |
| aespa, Supernova | K-pop, high | +0.09 | 1.30 | 0.94 | 0.36 | 0.57 |
| TWICE, SET ME FREE | K-pop, high | +0.05 | 1.63 | 0.99 | 0.64 | 0.66 |
| Stray Kids, God's Menu | K-pop, high | −0.89 | 1.26 | 0.97 | 0.30 | 0.58 |
| ZEROBASEONE, GOOD SO BAD | K-pop, high | −1.23 | 1.29 | 0.97 | 0.32 | 0.56 |
| Meaningful Stone, Dancing in the rain | indie, high similarity | −3.12 | 1.67 | 0.93 | 0.73 | 0.65 |
| Lee Seung-yoon, Waterfall | indie, high similarity | −4.74 | 1.22 | 0.95 | 0.27 | 0.54 |
| BTS, Take Two | K-pop, low | −5.90 | 0.90 | 0.89 | 0.01 | 0.45 |
| KISS OF LIFE, Sticky | K-pop, low | −5.99 | 1.25 | 0.97 | 0.28 | 0.54 |
| BABYMONSTER, I LIKE IT | K-pop, low | −6.83 | 1.33 | 0.99 | 0.34 | 0.59 |
| V, FRI(END)S | K-pop, low | −8.85 | 0.77 | 0.77 | 0.01 | 0.37 |
| Chang Kiha, 부럽지가 않어 | indie, low similarity | −9.39 | 1.27 | 0.91 | 0.35 | 0.55 |
| Lang Lee, There is A Wolf | indie, low similarity | −12.54 | 0.40 | 0.34 | 0.06 | 0.24 |

### 3.3 H1a

All five adequacy conditions held: 29 valid participants (28 with convergence scores); initial validation error within 4° for all; split-half reliability 0.96; a 2.4 SD gap between levels; and observed NSS above chance at both levels (differences of 0.45 and 0.18). At the low level the condition held for the level mean but not for each excerpt, since the two low male excerpts were at chance.

In 28 viewers, net convergence was 0.241 higher for high- than for low-standardization excerpts (95% CI −0.026 to 0.538), and 18 of 28 viewers had positive differences. By the registered rule, H1a is indeterminate. The median difference was 0.40; of the ten negative differences, seven were small (−0.03 to −0.29) and three were large (−0.67 to −0.74) (Figure 1). The positive mean is thus shared by most viewers, while three viewers with a clearly reversed pattern widen the interval.

![Figure 1. Within-person difference in net gaze convergence (high minus low standardization K-pop excerpts) for 28 viewers, sorted by size.](/home/user/0001/deliverables/ch5_figures/H1a_individual_differences.png)

Dropping participants one at a time kept the estimate between 0.216 and 0.279 and never changed the verdict. Dropping excerpts one at a time gave estimates between 0.167 and 0.308; dropping either low female excerpt (BABYMONSTER or KISS OF LIFE) moved the lower bound above zero with 200 bootstrap draws, and with 2,000 draws only dropping BABYMONSTER did so (lower bound 0.03). The indeterminate verdict therefore depends on the two excerpts in which the index cannot be separated from real locations and sexualized framing. With five other bootstrap seeds the lower bound ranged from −0.07 to −0.04, so the verdict does not depend on the seed.

With four excerpts per level, a bootstrap distribution has few distinct values, and the stimuli rather than the viewers set the precision (Westfall et al., 2014). An unregistered exact permutation test therefore treated the excerpts as units, using the excerpt means of Table 2 (high minus low 0.245). Across all 70 ways of splitting the eight excerpts into two groups of four, 4 gave a difference at least as large (one-sided p = 0.057; two-sided p = 0.11). Restricted to the 36 splits that keep the design's balance of two female and two male excerpts per level, the observed split was the most extreme (one-sided p = 0.028, the smallest value this design can produce). The test does not change the registered verdict. It shows that the indeterminacy reflects the number of products more than inconsistency among them.

### 3.4 Sensitivity analyses

Across 21 sensitivity versions the estimate was positive in every case, and its lower bound exceeded zero in five (Figure 2). Among registered versions, 3° smoothing restricted to viewers with error at most 3° (0.40, CI 0.07 to 0.74, n = 22) and removing half a second after each cut (0.29, CI 0.02 to 0.58) had intervals above zero. The largest reduction came from omitting drift correction (0.10, CI −0.18 to 0.39), in line with the drift reported above. Among unregistered versions, the twelve viewers whose mean error across all three validations stayed within 4° showed a larger estimate (0.37, CI 0.03 to 0.74), and a bootstrap that kept one female and one male pair in every draw narrowed the interval (0.24, CI 0.02 to 0.46). Shifting gaze 100 or 200 ms earlier to allow for unknown tracker latency left the estimate unchanged, as did adjusting for the small difference in familiarity between levels (0.07 on a five-point scale). The direction of the effect is stable; its certainty is not.

![Figure 2. H1a estimates in the main analysis (orange) and all sensitivity versions (green: lower bound above zero; blue: indeterminate). Points are mean differences in net convergence between high and low excerpts; lines are 95% confidence intervals; NR marks versions added after registration.](/home/user/0001/deliverables/figs_extra/fig5_h1a_sensitivity.png)

### 3.5 Where, not when

The registered chance level compares a viewer's gaze with others' maps on other excerpts. Net convergence therefore rises if, over the whole excerpt, all viewers keep looking at a small, stable region of the frame, even if their gaze does not move together from moment to moment. To separate the two, an unregistered chance level used the same viewer's gaze on other seconds of the same excerpt, at least three seconds away. With this baseline the H1a estimate fell to 0.02 (CI −0.09 to 0.14) and the H1c slope to 0.005 (CI −0.007 to 0.017). Across the twelve excerpts, net convergence correlated strongly with the concentration of the pooled gaze map (rho = −0.73 with entropy), and controlling for concentration brought the H1c slope to zero (0.003, CI −0.025 to 0.031).

What goes with the index is therefore the spatial concentration of gaze over an excerpt: in excerpts closer to the template, viewers' gaze stays in a smaller region of the frame. There was no evidence that these excerpts synchronize gaze moment by moment beyond that concentration. A simple account lies in how K-pop is framed: despite fast cutting, each shot places the performer or the centre of group performance in the middle of the frame, so that after a cut what is worth seeing is where the eye already was. This is the logic of continuity editing (Smith, 2012), and it aligns with the general central bias of gaze (Tatler, 2007). Mean distance of gaze from the screen centre was 7.7° on high and 8.8° on low excerpts, a descriptive value affected by webcam error.

Moment heatmaps illustrate the pattern (Figures 3 and 4). Each map pools gaze within half a second of the 5th, 10th or 15th second; the last column shows where viewers looked more than on the average of the twelve excerpts. In the two high K-pop excerpts, gaze at each moment forms one tight spot on a face, which moves with the face from long shot to close-up. In V's crowded café scene, gaze is split among several figures. In Lang Lee's detailed animation it is the most dispersed and reaches the frame edges. These maps are for illustration only and were not tested.

![Figure 3. Gaze heatmaps for two high (C7 aespa, C8 TWICE) and two low (C3 V, C6 BABYMONSTER) K-pop excerpts at 5, 10 and 15 s (one-second window); last column: regions looked at more than the twelve-excerpt average. Illustration only.](/home/user/0001/deliverables/ch5_figures/heatmaps_moments_kpop.png)

![Figure 4. The same display for two high-similarity (C11 Meaningful Stone, C12 Lee Seung-yoon) and two low-similarity (C9 Chang Kiha, C10 Lang Lee) Korean indie excerpts.](/home/user/0001/deliverables/ch5_figures/heatmaps_moments_indie.png)

### 3.6 Female and male pairs

The two act-gender pairs are not equivalent. In the male pair, the low excerpts depart from the performance template itself (no synchronized dance) and sexualized framing is low throughout. In the female pair, the low excerpts have full synchronized dance but are shot entirely on real locations with the strongest sexualized framing, so the index partly registers studio versus location. In the male pair the estimate was 0.29 (CI 0.08 to 0.52), and in the female pair 0.19 (CI −0.16 to 0.51). Both pairs pointed in the direction of the overall estimate, so the result does not come from one gender. The registered rival pattern, a reversal in the female pair with gaze concentrated below the face, did not occur. At excerpt level, the difference lies in the low excerpts: the two low male excerpts were at chance (0.01 and 0.01), while the two low female excerpts converged almost as much as the high male excerpts (0.28 and 0.34 against 0.30 and 0.32). Each pair rests on two excerpts against two.

A geometric region below each detected face (YuNet detector, five frames per second) was used descriptively. Its share of gaze was higher in the two low female excerpts (0.14 and 0.25) than in the two high female excerpts (0.08 and 0.10), but it was also high in the male V excerpt with its crowded scene (0.35), so a high share is not specific to sexualized framing. The two high female excerpts had the largest share of gaze on faces (0.23 and 0.27), consistent with their face-centred close-ups. In an unregistered analysis, gaze maps of female and male viewers on the two low female excerpts differed at no second more than random splits of viewers (smallest corrected p = 0.93).

### 3.7 H1b

In the registered bin-level model (4,026 bins, 28 viewers, eight excerpts), the standardization coefficient remained positive after controls (0.32, CI 0.10 to 0.55), collinearity was low (largest VIF 2.34), and of the controls only brightness was clearly related to convergence (−0.11). By the registered rule this pattern is consistent with H1b. However, the excerpt-level version, which removes the dependence between bins, gave a larger but very uncertain estimate (0.62, CI −0.21 to 1.45), and an unregistered model adding a random component for each viewer on each excerpt kept the coefficient (0.32) while its interval included zero (−0.36 to 1.00). The registered model thus overstates precision, and H1b is read here as indeterminate: the positive estimate survives the controls, but with eight excerpts it cannot be separated from zero. Adding audio onset strength per bin left the coefficient unchanged (0.32, CI 0.08 to 0.55), and audio itself had no clear relation to convergence.

### 3.8 H1c and D1

Across the twelve excerpts, the index slope was positive with an interval above zero (0.030, CI 0.006 to 0.055; Table 3, Figure 5), consistent with H1c. From the least to the most standardized excerpt, the model predicts an increase of about 0.38 in net convergence. The slope held with only the eight K-pop excerpts (0.035) and without Chang Kiha (0.039), so figure–ground simplicity does not create it. It included zero when perceptual features were added (0.030, CI −0.013 to 0.073), when familiarity was added (0.026, CI −0.001 to 0.054), and when Lang Lee or TWICE was dropped. With the twelve excerpts as units, the slope was 0.032, with a permutation p of 0.046 (two-sided, 20,000 permutations); dropping excerpts one at a time kept the slope between 0.026 and 0.038 but raised p above 0.05 in six of twelve cases. H1c is therefore consistent but fragile, and familiarity remains an unexcluded rival explanation.

*Table 3. Index slope in the H1c models*

| Model | Status | Slope | 95% CI | Observations |
| Twelve excerpts | main | 0.030 | 0.006 to 0.055 | 335 |
| Eight K-pop excerpts only | sensitivity | 0.035 | 0.013 to 0.058 | 223 |
| With brightness, contrast, motion and cuts | sensitivity | 0.030 | −0.013 to 0.073 | 335 |
| Without Chang Kiha | registered sensitivity | 0.039 | 0.017 to 0.061 | 307 |
| Excerpts dropped one at a time | sensitivity | 0.021 to 0.039 | above zero in 10 of 12 | — |
| With familiarity with song and act | supplementary | 0.026 | −0.001 to 0.054 | 335 |

![Figure 5. Net gaze convergence for the twelve excerpts against the excerpt index on the common scale (z units of the video-level index); bars are 95% intervals across viewers. Green: high K-pop; red: low K-pop; blue: high-similarity indie; orange: low-similarity indie.](/home/user/0001/deliverables/ch5_figures/H1c_index_vs_surplus.png)

The four cells followed the index only in part. Both upper cells (high K-pop 0.40; high-similarity indie 0.50) converged more than both lower cells (low K-pop 0.16; low-similarity indie 0.21), but within each pair the order was reversed, and the high indie mean was raised by one excerpt (Meaningful Stone 0.73, Lee Seung-yoon 0.27). D1 was −0.075 (CI −0.40 to 0.25; 13 of 28 positive): K-pop excerpts did not converge more than indie excerpts. Because the indie excerpts were deliberately drawn from both ends of the indie distribution, this says nothing about indie as a whole.

### 3.9 Stability with fewer viewers and exploratory analyses

In subsamples of 10 to 25 viewers (40 draws each, consensus rebuilt each time), the H1a estimate stayed near 0.23 and only its spread decreased; the 10th percentile of the correlation between the twelve-excerpt convergence profile in a subsample and in the full sample reached 0.84 at 25 viewers, short of the registered 0.90 criterion. The excerpt profile is therefore not yet stable at this sample size.

Around cuts, gaze dispersion rose slightly at the cut and fell below the excerpt mean about 0.4 s later, a change of about one percent of frame width over 78 to 86 cuts; around musical beats there was no clear pattern. Liking was unrelated to the index (0.03, CI −0.02 to 0.08), lower for K-pop than indie (−0.42), and higher with familiarity. Only 58 of 348 viewings received a written sentence, too few to relate semantic to gaze convergence.

## 4. Discussion

The study asked whether a product-level measure of visual standardization goes with more convergent gaze. The primary answer is indeterminate. The estimate is positive, shared by most viewers and positive in every sensitivity version, yet its interval touches zero in the registered analysis. The continuous test across twelve excerpts is consistent but fragile, and the controlled test becomes indeterminate once the dependence of observations is modelled. None of this supports or refutes Adorno's claim about standardized reactions. What the results provide is a direction, a size and the uncertainty around both.

The most informative result concerns the kind of convergence involved. Net convergence followed the index because gaze on more standardized excerpts stayed in a smaller region of the frame, not because viewers' gaze moved together moment by moment beyond that. The finding separates two senses of attentional synchrony that are often merged: spatial concentration over a scene, and temporal co-movement (Smith & Mital, 2013). For K-pop, the first sense fits what the product analysis and the coding of the stimuli suggest. Centred performers, face-centred close-ups and group formations keep the centre of interest in place across fast cuts (Smith, 2012). Standardization, on this reading, organizes where people look rather than when. The same reading carries a warning: a concentrated layout that is not specific to K-pop, such as a single central face, could produce the same effect. The data already point this way. K-pop excerpts did not converge more than indie excerpts (D1), and the most convergent excerpt of all was indie (Meaningful Stone, 0.73). This fits the account of edited film in which gaze follows framing whatever the genre (Loschky et al., 2015). The claim that survives is therefore narrower than "K-pop concentrates gaze": excerpts closer to a template of centred framing concentrate gaze, and K-pop uses that template more consistently. Stated as a claim about the product, standardized form narrows where the eye can go; it does not show that viewers respond alike in any further sense. A confirmatory study can separate the product's share from the viewers' by adding a stimulus-only baseline, the gaze map predicted by a saliency model for each frame, and testing convergence beyond it.

Two further questions bear on whose reactions were measured. Most viewers rarely or never watched K-pop. This makes the study a test of whether form organizes gaze independently of learned taste, which is the stricter version of Adorno's claim that the composition hears for the listener; it cannot show whether habituation strengthens the effect, which needs a sample stratified by exposure. Familiarity, the other rival, was low and almost equal across levels (21 and 16 percent of responses for high and low K-pop excerpts had heard the song or seen it often) and left the H1a estimate unchanged when adjusted for; it bears only on H1c, which is already read as fragile.

The pattern across pairs and corpora adds two cautions. The overall estimate is not driven by one act gender. But the cleaner male contrast, where the low excerpts leave the performance template, is the one whose interval lies above zero, while the female contrast mixes the index with location shooting and body-centred framing. And although convergence followed the index more closely than the corpus label in point estimates, this rests on four indie excerpts, one of which converged most of all.

The proof-of-concept aims were met. Webcam gaze collected in participants' homes, with a fixation-cross drift correction and a chance level built from each viewer's own gaze, gave a reliable outcome (split-half 0.96) and separated excerpts without a ceiling. The main threat was a decline of accuracy over the session, and the evidence suggests that this decline weakens convergence rather than creating it: the estimate was larger in viewers whose accuracy held, and smaller without drift correction. Three design changes follow for a confirmatory study. Sessions should be shorter, or every viewer should be recalibrated mid-session. Each level needs more excerpts, since the uncertainty comes mainly from the number of products (Westfall et al., 2014). And the stimuli should vary the index while holding framing type, location and sexualized display constant.

### Limitations

Eight K-pop excerpts, and twelve in total, cannot support generalization to the corpus, whatever the number of viewers. In these excerpts the index level co-varies with cutting rate, synchronized dance, location and sexualized framing, so any positive result is an association, not a cause. The sample is small, mostly unfamiliar with K-pop, and adult; Iranian nationality describes the context of exposure, not an explanatory variable. Webcam accuracy declined during sessions, and viewing geometry fell back to nominal values for 12 of 29 viewers. Excerpts were seen with sound, so the contributions of music and image to convergence cannot be separated. Several analyses that change the reading of the registered results, notably the within-excerpt chance level and the viewer-by-excerpt random component, were added after registration and are labelled accordingly. Finally, gaze convergence is not passivity, shared meaning or reduced agency; it is an observable organization of attention.

### Deviations from the preregistration

| Registered | What happened | Consequence |
| 30 participants with valid data | 30 sessions collected; validity is only known when exclusion rules run in the notebook, which left 29 (28 with convergence scores) | Above the registered sufficiency threshold of 25 |
| Exclusions by registered rules only | One session excluded by the test page's calibration flag | Including it changes nothing (0.246, CI −0.032 to 0.532) |
| Validation error criterion unspecified for mid- and end-session validations | Initial validation used | Versions using all three validations reported (Section 3.4) |
| Fallback without excerpt random effect if a model fails | Specified in the notebook, not in the registration; not needed | None |
| Four sensitivity versions | Added to the notebook during data collection | Labelled as such |
| Exploratory window-by-window analysis | Not built | Not reported |

## 5. Conclusion

In a preregistered webcam study, K-pop chorus excerpts closer to the shared visual template of their corpus tended to concentrate viewers' gaze in a smaller region of the frame. The primary estimate, however, was indeterminate, and the continuous association was fragile. Whatever convergence goes with standardization is spatial, not temporal: the template shapes where the eye rests, not the moment at which it moves. Linking a relational product measure to a behavioural measure is feasible with low-cost online tools, and the estimates reported here can be used to size a confirmatory test with more products and better-matched stimuli.

## Data availability statement

The preregistration is available at https://osf.io/hr6x5 (DOI 10.17605/OSF.IO/HR6X5). Code for the test page and the analysis notebooks is available at https://github.com/MHAlimardani94/kpop-adorno-eyetracking (MIT licence). Raw gaze data and the copyrighted videos are not shared; aggregated data are available from the author.

## References

Adorno, T. W. (1941). On popular music (with the assistance of G. Simpson). *Studies in Philosophy and Social Science, 9*(1), 17–48.

Alimardani, M. H. (in preparation). Measuring standardization in K-pop music videos: A visual index checked across three models, human coding, and a Korean indie reference corpus.

Atkinson, P. (2018). Invisible rhythms: Tracking aesthetic perception in film and the visual arts. In T. Dwyer, C. Perkins, S. Redmond, & J. Sita (Eds.), *Seeing into screens: Eye tracking and the moving image* (pp. 28–45). Bloomsbury Academic.

Barr, D. J., Levy, R., Scheepers, C., & Tily, H. J. (2013). Random effects structure for confirmatory hypothesis testing: Keep it maximal. *Journal of Memory and Language, 68*(3), 255–278. https://doi.org/10.1016/j.jml.2012.11.001

Batten, J. P., & Smith, T. J. (2018). Looking at sound: Sound design and the audiovisual influences on gaze. In T. Dwyer, C. Perkins, S. Redmond, & J. Sita (Eds.), *Seeing into screens: Eye tracking and the moving image* (pp. 85–102). Bloomsbury Academic.

Bylinskii, Z., Judd, T., Oliva, A., Torralba, A., & Durand, F. (2019). What do different evaluation metrics tell us about saliency models? *IEEE Transactions on Pattern Analysis and Machine Intelligence, 41*(3), 740–757. https://doi.org/10.1109/TPAMI.2018.2815601

Dorr, M., Martinetz, T., Gegenfurtner, K. R., & Barth, E. (2010). Variability of eye movements when viewing dynamic natural scenes. *Journal of Vision, 10*(10), Article 28. https://doi.org/10.1167/10.10.28

Duchowski, A. T. (2017). *Eye tracking methodology: Theory and practice* (3rd ed.). Springer.

Dwyer, T., & Perkins, C. (2018). Passing time: Eye tracking slow cinema. In T. Dwyer, C. Perkins, S. Redmond, & J. Sita (Eds.), *Seeing into screens: Eye tracking and the moving image* (pp. 103–125). Bloomsbury Academic.

Gervais, S. J., Holland, A. M., & Dodd, M. D. (2013). My eyes are up here: The nature of the objectifying gaze toward women. *Sex Roles, 69*(11–12), 557–570. https://doi.org/10.1007/s11199-013-0316-x

Hall, S. (1980). Encoding/decoding. In S. Hall, D. Hobson, A. Lowe, & P. Willis (Eds.), *Culture, media, language* (pp. 128–138). Hutchinson.

Hasson, U., Landesman, O., Knappmeyer, B., Vallines, I., Rubin, N., & Heeger, D. J. (2008). Neurocinematics: The neuroscience of film. *Projections, 2*(1), 1–26. https://doi.org/10.3167/proj.2008.020102

Judd, C. M., Westfall, J., & Kenny, D. A. (2012). Treating stimuli as a random factor in social psychology: A new and comprehensive solution to a pervasive but largely ignored problem. *Journal of Personality and Social Psychology, 103*(1), 54–69. https://doi.org/10.1037/a0028347

Kaduk, T., Goeke, C., Finger, H., & König, P. (2024). Webcam eye tracking close to laboratory standards: Comparing a new webcam-based system and the EyeLink 1000. *Behavior Research Methods, 56*(5). https://doi.org/10.3758/s13428-023-02237-8

Lakens, D. (2022). Sample size justification. *Collabra: Psychology, 8*(1), 33267. https://doi.org/10.1525/collabra.33267

Le Meur, O., & Baccino, T. (2013). Methods for comparing scanpaths and saliency maps: Strengths and weaknesses. *Behavior Research Methods, 45*(1), 251–266. https://doi.org/10.3758/s13428-012-0226-9

Leon, A. C., Davis, L. L., & Kraemer, H. C. (2011). The role and interpretation of pilot studies in clinical research. *Journal of Psychiatric Research, 45*(5), 626–629. https://doi.org/10.1016/j.jpsychires.2010.10.008

Li, Q., Joo, S. J., Yeatman, J. D., & Reinecke, K. (2020). Controlling for participants' viewing distance in large-scale, psychophysical online experiments using a virtual chinrest. *Scientific Reports, 10*, 904. https://doi.org/10.1038/s41598-019-57204-1

Loschky, L. C., Larson, A. M., Magliano, J. P., & Smith, T. J. (2015). What would Jaws do? The tyranny of film and the relationship between gaze and higher-level narrative film comprehension. *PLOS ONE, 10*(11), Article e0142474. https://doi.org/10.1371/journal.pone.0142474

Mital, P. K., Smith, T. J., Hill, R. L., & Henderson, J. M. (2011). Clustering of gaze during dynamic scene viewing is predicted by motion. *Cognitive Computation, 3*(1), 5–24. https://doi.org/10.1007/s12559-010-9074-z

Murray, N. P., Trotter, B. M., Sandri Heidner, G., Herman, C., & Hunfalvay, M. (2022). Eye tracker outcomes from static, mobile, virtual reality eye tracking devices. In S. Stuart (Ed.), *Eye tracking: Background, methods, and applications* (Neuromethods, Vol. 183, pp. 113–130). Humana. https://doi.org/10.1007/978-1-0716-2391-6

Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences, 115*(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114

Peters, R. J., Iyer, A., Itti, L., & Koch, C. (2005). Components of bottom-up gaze allocation in natural images. *Vision Research, 45*(18), 2397–2416. https://doi.org/10.1016/j.visres.2005.03.019

Semmelmann, K., & Weigelt, S. (2018). Online webcam-based eye tracking in cognitive science: A first look. *Behavior Research Methods, 50*(2), 451–465. https://doi.org/10.3758/s13428-017-0913-7

Smith, T. J. (2012). The attentional theory of cinematic continuity. *Projections, 6*(1), 1–27. https://doi.org/10.3167/proj.2012.060102

Smith, T. J., & Mital, P. K. (2013). Attentional synchrony and the influence of viewing task on gaze behavior in static and dynamic scenes. *Journal of Vision, 13*(8), Article 16. https://doi.org/10.1167/13.8.16

Tatler, B. W. (2007). The central fixation bias in scene viewing: Selecting an optimal viewing position independently of motor biases and image feature distributions. *Journal of Vision, 7*(14), 4. https://doi.org/10.1167/7.14.4

Tatler, B. W., Baddeley, R. J., & Gilchrist, I. D. (2005). Visual correlates of fixation selection: Effects of scale and time. *Vision Research, 45*, 643–659.

Wang, Y., Li, K., Li, X., Yu, J., He, Y., Chen, G., Pei, B., Zheng, R., Wang, Z., Shi, Y., Jiang, T., Li, S., Xu, J., Zhang, H., Huang, Y., Qiao, Y., Wang, Y., & Wang, L. (2024). InternVideo2: Scaling foundation models for multimodal video understanding. In A. Leonardis et al. (Eds.), *Computer Vision – ECCV 2024* (Lecture Notes in Computer Science, Vol. 15143, pp. 396–416). Springer. https://doi.org/10.1007/978-3-031-73013-9_23

Westfall, J., Kenny, D. A., & Judd, C. M. (2014). Statistical power and optimal design in experiments in which samples of participants respond to samples of stimuli. *Journal of Experimental Psychology: General, 143*(5), 2020–2045. https://doi.org/10.1037/xge0000014

Williams, E. J. (1949). Experimental designs balanced for the estimation of residual effects of treatments. *Australian Journal of Scientific Research, Series A, 2*(2), 149–168. https://doi.org/10.1071/CH9490149
