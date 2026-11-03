# Is the K-pop formula audible? Adorno's standardization in an open-source audio analysis of K-pop and Korean indie songs

## Abstract

The charge that K-pop is formulaic is usually made about its sound: catchy hooks, repetition and a fixed song structure. Adorno's theory of standardization offers a sharper version of the charge, but it has rarely been tested on audio. This article translates seven of Adorno's constructs into sixteen audio indicators extracted with the open-source library librosa and compares 105 K-pop songs with 33 Korean indie songs. It asks three questions: whether K-pop songs are more alike than indie songs, which of Adorno's constructs distinguish the two corpora, and whether repetition within a song goes with similarity across songs. In the selected feature space, K-pop songs were more homogeneous than indie songs in every resample, once the two corpora were weighted equally in standardization (mean pairwise distance 11.5 vs 14.3). Construct by construct, the picture was mixed. K-pop had stronger onsets (d = 0.69) and, by machine estimate, reached its first chorus earlier, but ear-checked indie chorus onsets halved this difference and made it indeterminate. Tempo, beat regularity and dynamic range did not differ. Contrary to a naive reading of Adorno, K-pop had more estimated chords, higher chord entropy and faster chord change, and indie songs were more internally uniform than K-pop songs (d = −0.58). Within K-pop, internal uniformity was unrelated to the audio standardization index (rho = −0.08). The results contradict the popular version of the formula charge, which equates standardization with repetition and harmonic poverty, but they do not confirm Adorno's own version: the indicators of a fixed scheme, such as common progressions and section structure, did not differ between the corpora, so a rich surface on a fixed scheme, the pattern pseudo-individualization predicts, was not shown. We also show how corpus weighting and chord estimation in dense electronic mixes can reverse substantive conclusions.

**Keywords:** music information retrieval; standardization; Adorno; K-pop; Korean indie; repetition; cultural sociology

## 1. Introduction

K-pop is often described as music made to a formula. Critics and scholars point to its trainee system, its international songwriting camps and the integration of production and management, and they see in these an assembly line that turns out homogeneous goods (G. Kim, 2019; Lie, 2022, p. 123; Parc & S. D. Kim, 2020, pp. 8–9). Others reply that commercial organization does not cancel creative value (Anderson, 2020), and that K-pop mixes genres within a single song, a habit fans regard as one of its distinctive features (K. Yoon, 2017). Both sides speak about the music. Neither side has measured it with open, inspectable features tied to Adorno's constructs.

Adorno's theory of standardization is the classic source of the formula charge. For Adorno, popular songs share a pre-given scheme in which key elements always occur in the same places. The scheme froze out of the imitation of successful hits, and surface details are varied to give each product the halo of individuality, a process he called pseudo-individualization (Adorno, 1941). He also described a regression of listening, in which the listener holds on to familiar, recognizable moments instead of following a whole (Adorno, 1938/2002). These are claims about the music itself, and as such they invite audio analysis.

Computational sociology of music has a clear tradition of measuring homogeneity and typicality from audio features. Dowd (2000) built a dissimilarity score from 29 musical features to measure the diversity of the American recording market. Askin and Mauskapf (2017) measured each Billboard song's typicality as its similarity to the songs of the previous year. Long-run studies have documented homogenization in Western popular music (Serrà et al., 2012; Mauch et al., 2015; Interiano et al., 2018). Nie (2025) reviews these tools for sociologists and warns that much of this work relies on proprietary high-level features, such as Spotify's danceability, whose computation is unknown. A measure whose workings cannot be inspected is a poor instrument for testing a theory.

This article brings that tradition to K-pop, using open-source features and explicit links to Adorno's constructs. It makes three contributions. First, it calibrates K-pop's homogeneity against Korean indie, a reference corpus that shares language, country and period but lies outside the idol system. Second, it tests, construct by construct, which of Adorno's claims are audible and which are not. Third, it exposes two methodological traps, corpus weighting and chord estimation in dense mixes, either of which can turn a finding upside down.

## 2. From Adorno's constructs to audio indicators

Several of Adorno's constructs leave traces in audio, and Table 1 maps each of them to indicators. The mapping is not exhaustive. Each indicator captures one trace of a construct, and how it can be read depends on the caveat in the last column. Operationalization here means specifying what must be done to produce an observation for each dimension (McLevey, 2022, sec. 8.4), not equating the indicator with the construct.

*Table 1. Adorno's constructs and audio indicators*

| Construct | Indicator | More standardized | Caveat |
| Rhythmic standardization | tempo; beat regularity (one minus the coefficient of variation of inter-beat intervals); onset strength | more regular beats, tempo nearer the corpus centre, stronger onsets | speed, regularity and salience of beats are distinct, and none measures syncopation or groove; beat trackers can double or halve tempo |
| Production standardization | dynamic range (95th minus 10th percentile of loudness); loudness variation | more compression | describes the released file, not the production process |
| Harmonic schematism | key clarity (Krumhansl, 1990); share of major mode; chord estimation with 24 major and minor triad templates (Fujishima, 1999); chord entropy; chord changes per minute | lower entropy, fewer chords | template chord estimation is error-prone, and estimated chord counts can rise with dense textures; read only relatively |
| Progression formulas | entropy of chord progressions; share of the four most frequent progressions | lower entropy, larger share of common progressions | same as above |
| Fixed form and interchangeable sections | section boundaries from a novelty curve (Foote, 2000); sections per minute; regularity of section length | more regular section lengths | verse–chorus form is partly a genre convention |
| Repetition | share of segments that recur elsewhere in the song in a self-similarity matrix (Foote, 1999) | more repetition | repetition within a song is not similarity between songs |
| Structure: time to first chorus | onset of the first machine chorus candidate | earlier chorus | a structural property of the song, not a measure of regressive listening or of plugging |
| Pseudo-individualization | typicality of skeleton (harmony and form) minus typicality of surface (timbre) | typical skeleton with distinctive surface | exploratory; timbre may be part of a song's identity rather than ornament |

Two distinctions from Adorno guide the reading. The first is that standardization is a relation between products, a scheme shared across songs, not a property a song has on its own. The second is that Adorno separated standardization from repetition: "plugging" referred to the repeated broadcasting of a song, not to repetition inside it (Adorno, 1941). A test of the formula charge must therefore keep within-song repetition and between-song similarity apart; conflating them is precisely the mistake the popular charge makes.

Nie (2025, p. 182) distinguishes two senses of convention: convention as the average of a set of works and convention as what distinguishes one set from others. The audio standardization index used here follows the first sense, because Adorno's criterion is a shared scheme; the comparison with indie approaches the second.

## 3. Data and methods

### 3.1 Corpora

The K-pop corpus contains 105 songs by 35 groups and soloists, released with official music videos between 2018 and 2026, most (81) between 2022 and 2024; 77 are by female acts and 28 by male acts. Selection was purposive and guided by three criteria: a well-known act, roughly thirty million or more YouTube views for the official release, and recent release. The audio of each song was taken from its official release.

The reference corpus contains 33 Korean indie songs by 30 artists released between 2021 and 2026. We use "indie" for acts that did not come through an agency trainee system and release on independent or small labels; the term marks a place in the field of production rather than a musical style. To keep the choice independent of personal taste, most entries were taken from Korean Music Awards nominees in the modern rock, pop, folk and R&B categories, which may favour artists who have received critical attention. Two consequences of this choice favour the expected result and are stated in advance. Drawing from four genre categories builds heterogeneity into the reference corpus, and selecting on critical recognition may favour distinctive songs, while the K-pop corpus was selected on commercial success. The homogeneity contrast is therefore an upper estimate. The comparison thus varies the organization of production while language, country and period stay roughly the same; Korean commentators place indie outside K-pop (Lie, 2022, p. 123), even though indie, too, belongs to the commercial music economy (Hesmondhalgh, 2022). The comparison is descriptive: genre, instrumentation, budget and production organization differ at once.

### 3.2 Feature extraction

Audio was converted to mono at 22,050 Hz. With a hop of half a second, the following were computed with librosa (McFee et al., 2015; Müller, 2015): chroma from the constant-Q transform, mel-frequency cepstral coefficients (MFCC) for timbre, root-mean-square energy for loudness, onset strength, and tempo and beat times from librosa's beat tracker. Keys were estimated with the Krumhansl–Kessler profiles (Krumhansl, 1990), and chords by matching chroma to 24 major and minor triad templates (Fujishima, 1999). A self-similarity matrix from chroma and MFCC (Foote, 1999) gave section boundaries through a novelty curve (Foote, 2000) and a repetition score: the share of ten-second segments that recur at least once elsewhere in the song with similarity above the song's own 90th percentile. This score measures how uniformly the segments of a song resemble one another, a relative quantity, not an absolute count of repeats.

The same similarity matrix proposed candidates for the first chorus: segments that recur most, carry higher energy and begin after the fifteenth second. For a shortlist of twelve K-pop songs, and for ten randomly selected indie songs, the actual onset of the first chorus was also determined by listening.

### 3.3 The audio standardization index

Each song was represented by a vector with three components: timbre statistics (mean and standard deviation of MFCC), a key-independent harmonic profile (chroma transposed to the estimated key, with the chord distribution), and the rhythm, dynamics and form indicators of Table 1. All components were standardized at corpus level and the vector normalized. The audio standardization index of a song is its cosine similarity to the other songs, computed with equal weight for female and male acts: half the mean similarity to female-act songs and half to male-act songs. Equal weighting prevents the majority group (73 percent female) from appearing more typical simply because it is more numerous. Cosine similarity was used because it compares the direction of feature vectors rather than their length (McLevey, 2022, sec. 12.3). Two partial indices were built in the same way, one for the skeleton (harmonic profile, form and repetition) and one for the surface (timbre), and their difference served as an exploratory pseudo-individualization score.

### 3.4 Comparing the two corpora

For homogeneity, the key question is how features are standardized before similarity is computed. Three procedures were used, each with one song per artist (31 songs on each side) and 2,000 resamples: mean pairwise Euclidean distance, which does not depend on where zero lies; cosine similarity after standardizing with the two corpora weighted equally, so that the mean and spread of the reference come equally from both; and, for comparison, cosine similarity after standardizing on the pooled set without weighting.

For each indicator, the corpora were compared with Cohen's d and Welch tests, with Holm correction across the sixteen indicators. Because tempo estimates can be doubled or halved, tempo was also examined through its distribution and after folding all tempi into the range 80 to 160 beats per minute. All analyses are exploratory and descriptive; no causal claim is drawn from them (Nie, 2025, pp. 182–183).

## 4. Results

### 4.1 Homogeneity

The answer depends on how features are standardized, and the dependence is instructive. When all 138 songs were standardized together without weighting, K-pop appeared less homogeneous than indie (median within-corpus cosine similarity 0.022 vs 0.126). This result is an artefact. Seventy-six percent of the pooled set is K-pop, so the zero point of each standardized feature is almost the K-pop mean. Songs of the larger group then spread in all directions around zero and their mean cosine similarity falls towards zero, while songs of the smaller group all lie on one side and appear similar to one another.

With the two procedures that avoid this bias, K-pop was more homogeneous in every case (Table 2). Mean pairwise distance was 12.1 among K-pop songs and 15.6 among indie songs (11.5 vs 14.3 with equal-weight standardization); cosine similarity with equal-weight standardization was 0.076 vs 0.036; and K-pop was more homogeneous in all 2,000 resamples. In the selected feature space, then, K-pop songs lie closer to one another than indie songs do. This holds only for these features, which do not cover melody, lyrics, arrangement or vocal style, and part of it may reflect the genre variety of the indie corpus.

*Table 2. Audio homogeneity of K-pop and Korean indie (one song per artist, 31 per side, 2,000 resamples)*

| Procedure | K-pop | Indie | K-pop more homogeneous in |
| Mean pairwise Euclidean distance (pooled standardization) | 12.1 | 15.6 | all resamples |
| Mean pairwise Euclidean distance (equal-weight standardization) | 11.5 | 14.3 | all resamples |
| Mean cosine similarity (equal-weight standardization) | 0.076 | 0.036 | all resamples |
| Mean cosine similarity (unweighted pooled standardization; biased) | 0.022 | 0.126 | — |

Within K-pop, audio similarity divided weakly by act gender: mean similarity was 0.084 among male-act songs and 0.002 among female-act songs, against −0.040 between the groups. The audio index was sensitive to the choice of reference: the raw index (mean similarity to all other songs) and the gender-balanced index correlated only 0.35, below the 0.60 that would indicate a stable ranking. Rankings of individual songs on the audio index should therefore be read with caution, and the analysis relies mainly on corpus-level comparisons and on individual constructs.

### 4.2 Adorno's constructs in K-pop and indie

Table 3 and Figure 1 compare the sixteen indicators. The results fall into three groups.

*Table 3. Audio indicators in K-pop (n = 105) and Korean indie (n = 33) by Adorno construct*

| Construct | Indicator | K-pop | Indie | d | Holm p | Direction relative to Adorno |
| Rhythmic standardization | Tempo (BPM) | 118.8 | 118.8 | 0.00 | 1.00 | none |
| Rhythmic standardization | Beat regularity | 0.964 | 0.963 | 0.08 | 1.00 | none |
| Rhythmic standardization | Onset strength | 4.00 | 3.51 | 0.69 | 0.001 | consistent |
| Production standardization | Dynamic range (dB) | 17.6 | 19.3 | −0.17 | 1.00 | none |
| Production standardization | Loudness variation | 4.02 | 4.32 | −0.14 | 1.00 | none |
| Harmonic schematism | Key clarity | 0.676 | 0.740 | −0.43 | 0.32 | none |
| Harmonic schematism | Share of major mode | 0.39 | 0.88 | −1.17 | < 0.001 | requires interpretation |
| Harmonic schematism | Distinct estimated chords | 13.7 | 10.9 | 1.14 | < 0.001 | apparently contrary |
| Harmonic schematism | Chord entropy | 3.88 | 3.56 | 0.91 | 0.001 | apparently contrary |
| Harmonic rhythm | Chord changes per minute | 93.9 | 81.6 | 0.91 | 0.008 | requires interpretation |
| Progression formulas | Progression entropy | 6.85 | 6.46 | 0.68 | 0.095 | none |
| Progression formulas | Share of four most common progressions | 0.133 | 0.169 | −0.58 | 0.166 | none |
| Interchangeable sections | Sections per minute | 4.34 | 4.15 | 0.25 | 0.94 | none |
| Fixed form | Regularity of section length | 0.652 | 0.594 | 0.61 | 0.12 | consistent, not significant |
| Repetition | Uniformity of section similarity | 0.933 | 0.970 | −0.58 | 0.012 | contrary (indie more uniform) |
| Structure | First chorus, machine estimate (s) | 60.8 | 104.2 | −0.93 | 0.001 | consistent (indie estimate invalid) |
| Structure | First chorus, indie by ear (10 songs; s) | 60.8 | 83.4 | −0.60 | 0.136 | consistent, indeterminate |
| Structure | First chorus, both by ear (12 K-pop, 10 indie; s) | 58.7 | 83.4 | — | — | consistent, descriptive |

![Figure 1. Effect sizes of the differences between K-pop and Korean indie on the audio indicators (Cohen's d, K-pop minus indie; purple and green: Holm p < 0.05). The first-chorus row (first_hook_s) uses machine estimates for indie, which listening showed to be invalid; with ear-checked indie onsets d is −0.60 and indeterminate. Chord indicators rest on template chord estimation and are read with caution.](/home/user/0001/deliverables/ch4_figures/fig5_mir_features.png)

**Consistent with Adorno.** The largest machine-detected difference was the time to the first chorus: around the 61st second in K-pop and the 104th in indie (d = −0.93). Listening showed the indie figure to be invalid. In ten randomly chosen indie songs checked by ear, the median machine error was 45 seconds, and only one song was within ten seconds; indie songs often lack a clear chorus or have only a short refrain, and the algorithm tended to pick an instrumental climax or a later section. With ear-checked onsets the indie first chorus came at the 83rd second on average (median 75). The direction stayed the same, but the difference roughly halved and, with ten songs, was not distinguishable from zero (d = −0.60, p = 0.136). This contrast still sets machine estimates for K-pop against ear-checked onsets for indie. Comparing like with like, the twelve ear-checked K-pop songs of Table 4 reached the chorus at the 59th second on average (mean 58.7, median 59) against the 83rd for indie; because the twelve K-pop songs were the shortlist for the eye-tracking excerpts and not a random sample, this comparison is descriptive. In K-pop the machine was more accurate: in eight of twelve ear-checked songs the earliest candidate lay within ten seconds of the actual onset, usually a few seconds after it, and large errors occurred mainly in songs with unusual form (Table 4). An earlier chorus is a structural property. One can argue that a song that offers its familiar moment sooner fits the listening Adorno called regressive, but this is an interpretation: an earlier chorus measures neither effortless recognition nor plugging. Onset strength was also higher in K-pop (d = 0.69). This may come from arrangement, percussion or mixing, and without further analysis it cannot be equated with Adorno's "pounding beat". Section-length regularity was higher in K-pop (d = 0.61) but not significant after Holm correction.

*Table 4. Machine chorus candidates and ear-checked onsets of the first chorus in twelve K-pop songs (seconds)*

| Song | Ear-checked | Earliest candidate | Difference |
| aespa, Supernova | 41 | 48 | 7 |
| NMIXX, O.O | 63 | 68 | 5 |
| KISS OF LIFE, Sticky (raw opening chorus) | 25 | 25 | 0 |
| BABYMONSTER, I LIKE IT | 60 | 63.5 | 3.5 |
| Stray Kids, God's Menu | 53 | 57 | 4 |
| ZEROBASEONE, GOOD SO BAD | 58 | 66 | 8 |
| BTS, Take Two | 67 | 71.5 | 4.5 |
| SEVENTEEN, 손오공 | 70 | 75.5 | 5.5 |
| BABYMONSTER, CHOOM | 67 | 81 | 14 |
| SHINee, HARD | 53 | 75 | 22 |
| V, FRI(END)S | 93 | 119.5 | 26 |
| NewJeans, Super Shy (first chorus) | 54 | 96 | 42 |

**No difference.** Beat regularity, dynamic range and loudness variation were nearly equal. Mean raw tempo was identical (118.8 BPM), but this equality hides a difference in spread and an artefact. Both medians were 117.5 BPM, but indie tempi were more dispersed (SD 27.8 vs 19.5; interquartile range 95.7 to 129.2 vs 103.4 to 129.2). Folding tempi into 80 to 160 BPM changed 24 percent of indie tempi and 4 percent of K-pop tempi; after folding, indie was somewhat slower (108.4 vs 117.2; Mann–Whitney p = 0.033, against 0.731 before folding). K-pop tempi thus cluster in a narrower band. The absence of a difference in compression should not be read as a refutation of Adorno. Contemporary Korean indie is recorded and mastered with the same technologies and distributed on the same platforms, which normalize loudness. In the technical layer of sound production, standardization may be a property of recorded music today rather than of K-pop in particular, a point that echoes Hesmondhalgh's (2022) caution about homogenization claims in the streaming era.

**Apparently contrary.** K-pop had more distinct estimated chords (13.7 vs 10.9), higher chord entropy, faster chord change and a much smaller share of major mode. Read at face value, K-pop is harmonically richer than indie, and the hypothesis of a "limited harmonic vocabulary" fails. But the number of estimated chords, harmonic variety, harmonic complexity and harmonic schematism are four different things, and the data speak only to the first. Three considerations limit the face-value reading.

The first is methodological. Template chord estimation reads chords from the chroma profile. In dense electronic mixes, with harmonically rich synthesizers, effects and processed vocals, energy spreads across more pitch classes, so the algorithm counts more spurious chords and estimates faster chord change. The indie corpus is more guitar-based and acoustic and gives clearer profiles; its higher key clarity (0.740 vs 0.676) fits this explanation. MIR outputs should not be taken for the music itself, and the tools carry stylistic assumptions (Nie, 2025, pp. 174, 177, 182). Part of K-pop's larger chord count is possibly an effect of texture rather than harmony. The claim can be tested with the present features: if it holds, the chord count should rise with the flatness of the chroma profile within each corpus, and the K-pop–indie difference in chords should shrink once chroma flatness is held constant. Until that test is run, the chord results are read as uninformative about harmony rather than as evidence for or against standardization.

The second is theoretical. Adorno never claimed that standardized music sounds simple or poor. Pseudo-individualization says precisely that ornament, colour and surface variety are added to a fixed scheme so that the product appears distinctive (Adorno, 1941). A larger chord count is therefore not in itself evidence against standardization. But it is not evidence for it either. Pseudo-individualization predicts two things together: a scheme more fixed than in the comparison corpus and a surface at least as varied. Only the second can be seen here. The scheme indicators (share of common progressions, sections per minute, section-length regularity) show no difference, or a difference in Adorno's direction that does not survive correction. Support would have required K-pop to show a larger share of common progressions or more regular sections alongside its richer surface; the data do not show this.

The third concerns production. K-pop's division of labour, with international composers, songwriting camps and networks of hundreds of writers (Lie, 2022, p. 123; Parc & S. D. Kim, 2020, pp. 8–9; Anderson, 2020, p. 17), and the deliberate mixing of genres within a song (K. Yoon, 2017), yields songs that move from one genre to another. Such genre mixing can explain both more distinct chords and more minor mode.

### 4.3 Repetition and standardization

If the formula were a matter of repetition, more repetitive songs would be more standardized, and K-pop would be more repetitive than indie. Neither holds. Within K-pop, the repetition score was unrelated to the audio standardization index (rho = −0.077, p = 0.434). Between corpora, indie songs were more uniform in the similarity of their sections than K-pop songs (0.970 vs 0.933; d = −0.58, Holm p = 0.012). The score measures how evenly a song's segments resemble one another, not how many literal repeats a song contains; K-pop's lower value fits the genre switching within songs described above, and the result is read as "indie is more internally uniform", not "indie repeats more". The between-corpus contrast carries the argument; the within-K-pop correlation rests on an index whose ranking depends on the reference (Section 4.1) and is a secondary check.

The pseudo-individualization score, the typicality of the skeleton minus the typicality of the timbral surface, was explored but has no decision criterion and is not interpreted further here; its construction is sensitive to how the two partial indices are scaled.

## 5. Discussion

Is the K-pop formula audible? In part, and not where it is usually sought. Relative to Korean indie, K-pop songs lie closer together in the space of the selected features, have stronger onsets and tempi clustered in a narrower band, and probably reach the chorus earlier, although the ear-checked difference is indeterminate. They are not more repetitive, not more compressed and, by the measures available, not harmonically poorer. Within K-pop, repetition and standardization are unrelated.

These results correct the popular reading of the formula. Public discussion equates formulaicness with repetition and the catchy hook. In this corpus, standardization is not repetition. A song can be internally varied and still lie close to the shared centre, and it is the indie songs, not the K-pop songs, that are more internally uniform. Adorno's own concept, in which the standard element is the prefabricated whole rather than repetition, is compatible with this pattern; the popular formula charge is not. The result also matches his own distinction between plugging and standardization (Adorno, 1941).

The harmonic results show how easily a measure can be read against the theory it is meant to test. Read naively, more chords and more chord change mean that K-pop is complex and therefore not standardized. Read through Adorno, a rich surface is compatible with standardization, and the relevant question is whether the scheme beneath it is fixed; in these data the scheme indicators did not differ, so the reading through Adorno is left open rather than confirmed. Read through the tool, part of the richness is an artefact of dense electronic textures. Template chord estimation alone cannot separate these three readings; that would require symbolic transcription or expert analysis of a subsample.

The homogeneity result carries a methodological lesson of its own. When features were standardized on an unbalanced pooled set, the larger corpus looked less homogeneous, the opposite of what distance-based and equal-weight procedures showed. The choice looks technical; it decides the substantive answer. Any comparison of homogeneity between corpora of different sizes, a common design in cultural sociology, should therefore report a measure that does not depend on the zero point, or weight the corpora equally.

Finally, the absence of differences in loudness and dynamics points to a level of standardization that a K-pop–indie comparison cannot see. If mastering conventions and platform loudness normalization are shared by all recorded music, standardization in the technical layer is a property of the field, not of the idol system. Testing this would require a reference corpus from outside contemporary platform production.

### Limitations

The corpora are purposive and small, especially indie (33 songs), and they differ at once in genre, instrumentation, budget and production organization, so differences cannot be attributed to industrial organization alone. The features cover timbre, harmony, rhythm, dynamics and form, but not melody, lyrics, vocal style or arrangement in detail. Chroma and key profiles assume twelve-tone equal temperament and Western major–minor tonality; the assumption is compatible with the tonal language of both corpora, but it remains an assumption. Chord indicators rest on template estimation and are read only relatively. Machine chorus detection was adequate for most K-pop songs but not for indie, and the ear-checked indie sample is ten songs. The audio standardization index is sensitive to the choice of reference, which limits the interpretation of individual song rankings. The homogeneity analysis uses one song per artist, but the indicator tests in Table 3 treat the 105 K-pop songs as independent although they come from 35 acts, so their p values are likely too small; a version on act means is the necessary next check. All analyses are exploratory.

## 6. Conclusion

An open-source audio analysis of 105 K-pop and 33 Korean indie songs finds that K-pop is more homogeneous in the selected feature space, has stronger onsets and a narrower tempo band, and may reach its chorus earlier. It is neither more repetitive, nor more compressed, nor, by template estimates, harmonically poorer. Repetition within songs is unrelated to standardization between songs. So far as audio features can show it, the K-pop formula is not the formula of repetition and simple harmony that public debate imagines. Whether it is the fixed scheme beneath a varied surface that Adorno described could not be shown, because the scheme indicators available here did not separate K-pop from indie. Testing the scheme directly will require symbolic or expert analysis of harmony and form, together with reference corpora that vary one factor at a time.

## Data availability statement

The analysis code is available at https://github.com/MHAlimardani94/kpop-adorno-eyetracking (MIT licence), and the table of extracted features, which contains no copyrighted material, will be deposited there before publication. The recordings are copyrighted and are not redistributed; song metadata, extracted features and aggregated results are archived.

## References

Adorno, T. W. (1941). On popular music (with the assistance of G. Simpson). *Studies in Philosophy and Social Science, 9*(1), 17–48.

Adorno, T. W. (2002). On the fetish-character in music and the regression of listening (S. H. Gillespie, Trans.). In R. Leppert (Ed.), *Essays on music* (pp. 288–317). University of California Press. (Original work published 1938)

Anderson, C. S. (2020). *Soul in Seoul: African American popular music and K-pop*. University Press of Mississippi.

Askin, N., & Mauskapf, M. (2017). What makes popular culture popular? Product features and optimal differentiation in music. *American Sociological Review, 82*(5), 910–944. https://doi.org/10.1177/0003122417728662

Dowd, T. J. (2000). Musical diversity and the U.S. mainstream recording market, 1955–1990. *Rassegna Italiana di Sociologia, 41*(2), 223–263.

Foote, J. (1999). Visualizing music and audio using self-similarity. In *Proceedings of the 7th ACM International Conference on Multimedia (Part 1)* (pp. 77–80). ACM. https://doi.org/10.1145/319463.319472

Foote, J. (2000). Automatic audio segmentation using a measure of audio novelty. In *Proceedings of the IEEE International Conference on Multimedia and Expo* (Vol. 1, pp. 452–455). IEEE. https://doi.org/10.1109/ICME.2000.869637

Fujishima, T. (1999). Realtime chord recognition of musical sound: A system using Common Lisp Music. In *Proceedings of the International Computer Music Conference* (pp. 464–467). International Computer Music Association.

Hesmondhalgh, D. (2022). Streaming's effects on music culture: Old anxieties and new simplifications. *Cultural Sociology, 16*(1), 3–24. https://doi.org/10.1177/17499755211019974

Interiano, M., Kazemi, K., Wang, L., Yang, J., Yu, Z., & Komarova, N. L. (2018). Musical trends and predictability of success in contemporary songs in and out of the top charts. *Royal Society Open Science, 5*(5), Article 171274. https://doi.org/10.1098/rsos.171274

Kim, G. (2019). From hybridity of cultural production to hyperreality of post-feminism in K-pop: A theoretical reconsideration for critical approaches to cultural assemblages in neoliberal culture industry. *European Journal of Korean Studies, 19*(1), 125–159.

Krumhansl, C. L. (1990). *Cognitive foundations of musical pitch*. Oxford University Press.

Lie, J. (2022). BTS, the highest stage of K-pop. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 118–128). Routledge.

Mauch, M., MacCallum, R. M., Levy, M., & Leroi, A. M. (2015). The evolution of popular music: USA 1960–2010. *Royal Society Open Science, 2*(5), Article 150081. https://doi.org/10.1098/rsos.150081

McFee, B., Raffel, C., Liang, D., Ellis, D. P. W., McVicar, M., Battenberg, E., & Nieto, O. (2015). librosa: Audio and music signal analysis in Python. In *Proceedings of the 14th Python in Science Conference* (pp. 18–24). https://doi.org/10.25080/Majora-7b98e3ed-003

McLevey, J. (2022). *Doing computational social science: A practical introduction*. SAGE.

Müller, M. (2015). *Fundamentals of music processing: Audio, analysis, algorithms, applications*. Springer. https://doi.org/10.1007/978-3-319-21945-5

Nie, K. (2025). The machine learning of sound and music in sociological research. In C. Borch & J. P. Pardo-Guerra (Eds.), *The Oxford handbook of the sociology of machine learning* (pp. 173–188). Oxford University Press.

Parc, J., & Kim, S. D. (2020). The digital transformation of the Korean music industry and the global emergence of K-pop. *Sustainability, 12*(18), Article 7790. https://doi.org/10.3390/su12187790

Serrà, J., Corral, Á., Boguñá, M., Haro, M., & Arcos, J. L. (2012). Measuring the evolution of contemporary western popular music. *Scientific Reports, 2*, Article 521. https://doi.org/10.1038/srep00521

Yoon, K. (2017). Global imagination of K-pop: Pop music fans' lived experiences of cultural hybridity. *Popular Music and Society*. Advance online publication. https://doi.org/10.1080/03007766.2017.1292819
