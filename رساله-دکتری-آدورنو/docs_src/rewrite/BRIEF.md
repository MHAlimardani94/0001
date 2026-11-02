# Update brief: latest results and progress (as of 2026-10-17 / ۲۵ مهر ۱۴۰۵)

These facts are verified. Use ONLY these and what is already in the chapter files. Never invent numbers, results, references or participant counts.

## Status
- Product side (Chapter 4) is COMPLETE. All product analyses ran, including human coding, V1, saturation and the description of the eight stimuli.
- Preregistration: OSF Registries, registered 21 Mehr 1405 (2026-10-13), project https://osf.io/hr6x5; clip key embargoed.
- Eye-tracking study: online webcam study (site version 1.8.3), ~10-minute session, 12 excerpts (8 K-pop: 4 high, 4 low; 4 Korean indie). Data collection STARTED and is ongoing. Stop rule: 30 valid participants, or 45 recruited, or 3 months. Adequacy: at least 25 valid participants. NO gaze results exist yet.
- Optional lottery: on the final page, participants may leave a mobile number for a gift lottery. It is stored separately, under a random key with no time stamp and no participant code, so it cannot be linked to gaze data. It is deleted after the lottery.

## Corpus selection (new, Ch3 §3-2)
- Purposive sampling: there is no complete list of all K-pop MVs to sample randomly from.
- Guiding criteria: well-known acts; roughly 30 million or more YouTube views; recent years. These were guides at collection time, not thresholds verified per video. A few older videos were kept to cover groups.
- 81 of the 105 videos are from 2022–2024; the full range is 2018–2026.
- The corpus was fixed before the index was built. Nothing was added or removed after results were seen.

## Saturation of the corpus (Ch4 §4-3-1)
Random subsets of 30, 50, 70 and 90 videos, 500 draws each. "rho reference" = all 105 videos scored against the subset as reference corpus.

| size | reference median | reference p2.5 | subset median | subset p2.5 | top-10 kept | bottom-10 kept |
|---|---|---|---|---|---|---|
| 30 | .969 | .897 | .961 | .842 | 80% | 88% |
| 50 | .985 | .947 | .983 | .932 | 88% | 92% |
| 70 | .992 | .975 | .991 | .973 | 93% | 94% |
| 90 | .997 | .990 | .997 | .989 | 95% | 95% |

- Rule fixed in advance: saturated from the smallest size whose p2.5 is at least .90. Result: saturated from about 50 videos.
- Answer to "why 105": the ranking is stable from about 50 videos, so adding videos with the same selection criteria would not change it.

## Human coding (manual v4) (Ch4 §4-3-2 to 4-3-4)
- Two independent coders coded 30 videos; 6 were coded by both.
- The planned training step (3 practice videos and a discussion of definitions) was NOT done; this deviation is reported.
- Krippendorff alpha on the 6 shared videos (threshold .67):
  - group dance 1.00; narrative 1.00; sync-dance share 1.00; performer gender 1.00; built-set share .94; camera-address share .81; typicality .79 (exact agreement 33%); dance break .69.
  - Below threshold: sexualized framing .40; signature move .39; solo close-ups −.22.
  - Outfits and title card: alpha 0 with 83% agreement (very high prevalence). Formation pose: not computable (all coded present).
- V1 (registered threshold rho ≥ .30), 30 videos:
  - template conformity rho .36, bootstrap 95% CI .00–.65, p = .051. Meets the threshold, but weakly.
  - Sensitivity using only reliable categories: .28 (−.13 to .63).
  - Element count .26 (p .17); typicality rating .19 (p .30).
  - Caveat: the coding sample came from the two ends and the middle of the distribution, which inflates the correlation.
  - Wording: "the index measures part of the template that humans see, but is not identical to it."
- Two ends (low / mid / high tertile means):
  - group dance .70 / 1.00 / 1.00; signature move .65 / .85 / 1.00; dance break .70 / .75 / 1.00; narrative 1.00 / .80 / .70.
  - sync share 1.50 / 1.80 / 2.40; built-set share 1.50 / 2.25 / 2.20; elements 6.75 / 7.15 / 7.70.
  - typicality 3.20 / 3.90 / 3.80; sexualized framing .55 / .30 / .10.
- High end: the performance skeleton is constant and distinction happens at the surface (colour, mood). Coders wrote "no distinction" about one of the most standardized videos. This is pseudo-individualization.
- Low end: the difference lies in the skeleton itself ("no dance", "more narrative", "as if not K-pop at all").
- Sexualized framing correlates negatively with the index: rho −.37, p .047. It is concentrated in female videos (low female .9 vs high .2).
  - Reading: the body works as a substitute for the template, not as part of it.
  - This is a hypothesis only, because the category's alpha is .40.

## Eight stimuli described with the coding manual (Ch4 §4-12-5)
- The four high excerpts all have the full idol performance skeleton.
- The two male low excerpts (V FRI(END)S, BTS Take Two) have no synchronized dance and typicality 1. Index and human judgment agree.
- The two female low excerpts (BABYMONSTER I LIKE IT, KISS OF LIFE Sticky):
  - They have full dance, but were shot entirely on real locations (built-set share 0) and have the highest sexualized framing (2).
  - The index in this pair partly measures "studio vs real location".
  - Index level and body framing fully overlap in the female pair. There are two readings: substantive (the body as an alternative attention strategy) and methodological (confounded, so the effects cannot be separated).
- The male pair is the cleaner contrast, because sexualized framing is low in both levels. This is how the registered rival explanation is examined.

## Participant sample size (Ch3, behavioural study)
- N is justified by resource constraints (Lakens, 2022, already cited). This is a proof-of-concept and estimation study, not a confirmatory one. Power depends on both viewers and stimuli (Westfall et al., 2014, already cited).
- Precision: the 95% CI half-width of the within-person effect is about 2/sqrt(N) in dz units:

| N | half-width |
|---|---|
| 15 | ~.52 |
| 25 | ~.40 |
| 30 | ~.37 |
| 45 | ~.30 |
| 100 | ~.20 |

  Going from 30 to 45 gains little; below 25 even the direction is unclear.
- Participant saturation analysis was added to the gaze notebook (cell 6b):
  - Subsets of k = 10, 15, 20, … participants, 40 draws each. Consensus maps and the surplus are rebuilt from each subset.
  - Measures: stability of the 12-excerpt surplus profile (Spearman with the full sample), plus the H1a estimate and its precision.
  - Rule fixed in advance: stable from the smallest k whose 10th percentile of rho is at least .90.
  - Results are pending.

## Style
Follow STYLE_GUIDE.md strictly. In particular:
- No explicit kasra.
- No en/em dash or tatweel inside sentences: use parentheses or a semicolon. Dashes inside proper names or song titles in tables may stay, but prefer a comma (for example «BTS، Take Two»). Keep the minus sign in numbers.
- Guillemets only for direct quotes, a technical term on its first use, or a word used as a word.
- Correct ZWNJ, Persian plurals and hamza.
- Avoid triplet-padding, repetition, heavy hedging and bolding.
- Vary paragraph openings.
- Methods sections are spare; findings are controlled; discussion is the most analytic.
