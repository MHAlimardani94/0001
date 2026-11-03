# Measuring standardization in K-pop music videos: A visual index checked across three models, human coding, and a Korean indie reference corpus

## Abstract

Adorno's claim that popular music is standardized is a claim about relations between products: a standardized work resembles other works in its overall design, while its surface details vary. This article turns that claim into a measurement. A corpus of 105 official K-pop music videos (77 by female acts, 28 by male acts, 35 acts, 2018 to 2026) was embedded with a video foundation model (InternVideo2). Each video received a visual standardization index, defined as its mean similarity to the other videos with female and male videos weighted equally. The ranking was robust to alternative definitions of the index, to subsampling, to split halves and to excluding a video's own act, and two differently trained image models, CLIP and DINOv2, largely reproduced it (Cronbach's alpha 0.93). Against independent content coding of 30 videos by four coders, using a codebook whose relevance to Adorno's concept was rated by an expert panel, the index showed moderate convergent validity (rho = 0.47, 95% CI 0.12 to 0.75), and the top and bottom thirds differed clearly in the number of template elements (Cliff's delta 0.62). This agreement comes from separating the ends and the middle of the distribution, which is what a present/absent coding by eye can test, and it does not depend on studio staging. The coded features suggest that the index tracks an idol "performance skeleton" of group dance and studio staging, while videos at the top differ mainly in colour, space and mood. This pattern is consistent with pseudo-individualization; it does not prove it. At the level of 8-second segments, parts of more standardized videos were more often closest to a segment of another act's video (rho = 0.38), and K-pop segments belonged less to their own video than indie segments did. Against 33 Korean indie videos, K-pop was clearly more coherent (0.846 vs 0.734), and about two thirds of this gap remained when the comparison was restricted to indie videos showing performers. The findings show how a critical concept can be operationalized without being reduced to a feature checklist, and where such a measure stops.

**Keywords:** standardization; pseudo-individualization; K-pop; music video; foundation models; culture industry

## 1. Introduction

That popular culture is formulaic is an old charge, and in the case of K-pop it has become almost a commonplace. Critics and scholars describe idol production as an assembly line and K-pop as a hegemonic pattern that turns out quick-profit, homogeneous goods (G. Kim, 2019, pp. 127, 133; Z. Wang, 2022). Lie (2022, p. 123) calls K-pop, at bottom, a form of culture industry, and Jin (2017, p. 60) sees the cultural industries of the New Korean Wave as deeply involved in standardization. Others reject the factory metaphor as a residue of Adorno and insist that commercial organization does not cancel creative value (Anderson, 2020, p. 10), while fans stress the variety of genres and styles within K-pop (K. Yoon, 2017).

One thing is missing from this debate: a measurement of the formula itself. Predictability and sameness are described or asserted, but seldom quantified at the level of the product. The industrial reading rests mostly on the organization of production, on trainee systems, songwriting camps and the integration of production, distribution and management (Lie, 2022, p. 123; Parc & S. D. Kim, 2020, pp. 8–9; Anderson, 2020, p. 17). Computational studies of K-pop videos have measured form (Broadwell & Tangherlini, 2021; M. H. Lee, 2025), but they have not connected their measures to Adorno's concept. Three things are missing from this work, and each matters for the formula debate. First, its measures are attributes of single videos (shot types, poses), whereas Adorno's standardization is a relation between products. Second, no study has checked a computational measure of K-pop form against independent human judgement of the template. Third, without a reference corpus processed in the same way, similarity values cannot say whether K-pop is unusually uniform or whether all music videos look alike to a model. Studies of musical homogeneity (Serrà et al., 2012; Mauch et al., 2015) are relational, but they work on sound and over decades. The charge and the countercharge, in other words, have rarely been confronted with the products they are about, and no existing measure combines a relational definition, human validation and calibration against a reference.

This article takes up that gap. It builds a relational index of visual standardization from a video foundation model, examines how stable and how model-dependent the index is, asks what it captures by comparing it with human content coding and simple visual features, and calibrates it against a reference corpus of Korean indie music videos. The article stays on the product side: it asks what the videos share, not how viewers respond to them.

The contribution is threefold. Substantively, the article shows that in this corpus K-pop videos share a visual convention that sets them apart from Korean indie videos, that the index rises with an idol performance skeleton, that the parts of more standardized videos are more interchangeable across videos, and that standardization here is not a matter of repetition within a video. Methodologically, it shows one way of turning a critical concept into an observable and falsifiable quantity while keeping track of everything that quantity does not establish. Theoretically, it argues that a model trained on mass imagery is itself a schematized observer: well suited to detecting standardized form, and for that very reason blind to the plan behind it and to the difference it permits.

## 2. Standardization after Adorno

### 2.1 Standardization as a relation

Adorno called standardization the most basic feature of popular music and extended it from overall structure down to detail (Adorno, 1941). His examples are concrete, but his central argument concerns the relation between whole and part. In serious music each detail takes its meaning from the concrete totality of the work. In popular music the whole is given and accepted in advance, and the parts can be removed and exchanged without harm. In his own summary, every detail is substitutable and functions like a cog in a machine (Adorno, 1941). He held to this position in his later sociology of music, where the hit song is the prototype of standardized music and any novelty is a calculated effect that seasons the ever-same without endangering it (Adorno, 1962/1976a).

Two consequences follow for measurement. First, standardization is a relation, not an attribute a product has on its own. A product is standard because it resembles other products; what recurs is a general structure that reappears across many works. For this reason the index used here is a relative similarity measure rather than a list of features. Second, Adorno insisted that the difference between serious and popular music is not one of simplicity versus complexity (Adorno, 1941). Similarity should therefore not be mistaken for technical poverty.

Adorno also kept standardization apart from repetition. "Plugging" referred to the repeated broadcasting of a song to establish it, not to repetition inside the piece; standardization belonged to the scheme shared across songs (Adorno, 1941). A measure of standardization should therefore be separable from a measure of internal repetition, and the analysis below keeps the two apart.

### 2.2 Pseudo-individualization

Had the theory stopped at standardization, it would have invited an easy objection. Cultural products look very varied, and every hit has something that distinguishes it. Adorno anticipated the objection with the concept of pseudo-individualization, through which mass production based on standardization is endowed with the halo of free choice (Adorno, 1941). Differences occur at the level of ornamental detail, inside a frame that has fixed the range of variation in advance. *Dialectic of Enlightenment* puts it more sharply: products that are mechanically differentiated turn out to be all alike (Horkheimer & Adorno, 1947/2002).

For an index the implication is clear. If Adorno is right, structural similarity should persist beneath visible differences of faces, colours or concepts, so the measure must be structural rather than superficial. The concept is also a methodological warning. Because pseudo-individualization can absorb any difference, the critique risks becoming unfalsifiable, counting both similarity and difference as evidence for itself. The study answers this risk in two ways: it fixes the index and its decision criteria before examining any validity evidence, and it restricts its claims to specific observable consequences.

### 2.3 The production-of-culture critique

The production-of-culture tradition does not simply confirm Adorno. DiMaggio (1977) argued that mass-culture theory is weak where it explains by ideology, and that mechanisms should be sought in market structure and organizations; large firms can rationalize creative work and homogenize output, but how far they do so depends on market structure. Peterson and Berger (1975) found that diversity in American popular music rose and fell with industrial concentration in a cyclical way. Hirsch (1972) treated cultural industries as organization sets that manage demand uncertainty through overproduction and gatekeeping, and Lopes (1992) linked a shift from closed to open systems to more innovation and diversity. Hesmondhalgh (2013) argues for an assessment of the cultural industries that is neither purely critical nor celebratory.

This literature makes homogenization conditional and historical, and it implies that similarity is a matter of degree. Askin and Mauskapf (2017) showed that songs that are neither too similar to nor too different from their contemporaries do best, which argues for reading a similarity index as a continuum rather than a binary. The degree reading, however, is not Adorno's. For him all hits are standardized, and their apparent differences are the work of pseudo-individualization. A low index score can therefore be read in two ways: as less standardization, or as more pseudo-individualization within the same system. The data used here cannot decide between these readings, and the point returns in the discussion. Computational studies of homogeneity in music (Serrà et al., 2012; Mauch et al., 2015; Interiano et al., 2018) show that measuring homogeneity is an established path in the sociology of culture (see also Bail, 2014; Manovich, 2020). They work, however, on sound and over decades, not on visual form.

### 2.4 K-pop as a test case

K-pop is an obvious case for this question. Its trainee system, integrated management and simultaneous production of sound, image and performance make it look, at first sight, like the most industrial form of contemporary popular music (Lie, 2015). Armstrong (2022) suggests that here the culture industry has become an industrial culture. The industry moved from music for listening to music for listening and watching, with firms concentrating on group dance (Parc & S. D. Kim, 2020, p. 10; Messerlin & Shin, 2017), and in the K-pop video neither image nor music can be treated as primary (K. H. Kim, 2022, p. 112). Yet the formula is also revised over time. The success of BTS pushed the three large agencies to rethink their earlier formula (Lie, 2022, p. 128), so standardization has to be understood relative to a period.

The closest computational work is M. H. Lee (2025), who classified key frames from K-pop videos with CLIP and found that close-ups, bust shots and group dance dominate, with gender differences between girl and boy groups. Broadwell and Tangherlini (2021) compared choreography across videos with pose estimation and identified the gender split among groups as one of the most salient structural factors. Qualitative work describes distinct gender formulas: enforced cuteness and assertive femininity in girl groups (Oh, 2014; Garza, 2021; G. Kim, 2019), and soft or overlapping masculinities in boy groups (Jung, 2011; Anderson, 2014; Oh, 2017). M. H. Lee (2025) also warns that embeddings reflect the composition of the whole dataset. A relational index must therefore expect gender to be entangled with standardization.

Three levels that the K-pop literature often merges are kept apart here: the organization of production; the media form, meaning the visual and performative conventions shared across videos; and circulation and reception. The measurements work only at the second level. Industrial mechanisms are taken from the literature and were not measured.

## 3. Data and methods

### 3.1 Corpus

The sampling unit was the official music video released by the artist, label or rights holder; live performances, dance practice videos, lyric videos and fan edits were excluded. Sampling was purposive, because no complete list of K-pop videos exists to sample from. Three guidelines steered collection: a well-known act, roughly thirty million YouTube views or more, and recent release. These were guidelines rather than thresholds checked against a reference date, so a few older videos remained to cover acts. The corpus was fixed before the index was built, and no video was added or removed after seeing results.

The final corpus contains 105 videos from 35 groups or artists released between 2018 and 2026, most of them (81 videos) from 2022 to 2024 (Table 1). Seventy-seven videos are by female acts and 28 by male acts. Durations range from 149 to 393 seconds. Videos from the same act are more alike (mean similarity 0.892 within act versus 0.854 between acts), so the 105 videos are not independent observations; inferential analyses treat the act as a cluster (mixed models with an act random effect, act-level bootstrap or block permutation).

*Table 1. Corpus summary*

| | K-pop corpus | Korean indie reference |
| Videos | 105 | 33 |
| Acts / artists | 35 | 30 |
| Release years | 2018–2026 (81 videos 2022–2024) | 2021–2026 |
| Female / male acts | 77 / 28 | not used as a design variable |
| Duration | 149–393 s | — |
| Role | main corpus; index computed within it | descriptive reference, processed separately |

### 3.2 From video to vector

Each video was cut into 8-second clips starting every four seconds, so that clips overlap. From each clip eight evenly spaced frames were taken at 224 × 224 pixels and passed to the CLIP-S variant of InternVideo2 (Y. Wang et al., 2024), checkpoint OpenGVLab/InternVideo2_CLIP_S on Hugging Face. Each clip yields a 512-dimensional vector normalized to unit length; the video vector is the mean of its clip vectors, normalized again. Similarity between two videos is the cosine of the angle between their vectors.

A pretrained model was used instead of researcher-defined features because Adorno's concept refers to a structural whole rather than to any single feature. The model summarizes composition, movement, setting and bodies together. The price is that it does not say what similarity is made of, which is why the study adds simple features and human coding. Averaging clip vectors also discards temporal order: two videos may have close mean vectors while their shot sequences differ. The index therefore measures the overall visual profile rather than temporal structure; the interchangeability of parts is examined with a separate segment-level test (Section 3.8). Until it is checked against human coding, it only shows how close each video lies to the centre of the corpus in the model space (relative centrality).

The absolute value of similarity is not interpreted. Vectors from such models cluster in a narrow cone, so that any two items appear highly similar (Liang et al., 2022). In this corpus the mean pairwise similarity is 0.853 and the length of the mean vector is 0.925; its square (0.855) is almost equal to the mean similarity. The value 0.85 is thus not in itself evidence of K-pop uniformity. What is reported and interpreted is the rank and standard score of each video, and corpus-level uniformity is judged only against a reference corpus processed in the same way (Section 3.5).

### 3.3 The index and the gender-balanced reference

For video *m*, S_F(m) is its mean similarity with all female-act videos other than itself and S_M(m) its mean similarity with all male-act videos other than itself. The visual standardization index is the average of the two, converted to a z-score across the corpus. Female and male videos thus carry equal weight. The raw index, by contrast, is the mean similarity with all 104 other videos. Because 73 percent of the corpus is female, a female video is compared mostly with its peers and a male video mostly with the other type, and the majority group looks more typical simply because it is more numerous.

Four alternative versions were defined only as sensitivity checks: the raw index; a within-gender index, scored only against same-gender videos and standardized within gender; the mean similarity with the ten nearest neighbours; and a clip-level index, the mean similarity of every clip of a video with every clip of the other videos. The main index was chosen in advance and all versions are reported regardless of outcome.

Three simpler rival explanations were identified in advance. A video that repeats itself might get a mean vector closer to the centre purely through averaging; longer videos have more clips and perhaps more stable vectors; and videos whose clips differ a great deal have shorter mean vectors. Visual repetition was measured as the mean similarity of all clip pairs whose starts are at least eight seconds apart (adjacent, overlapping pairs excluded). The prespecified rule was that an absolute Spearman correlation below 0.30 between the index and each of these quantities would indicate that averaging does not drive the index.

### 3.4 Three representation models

All checks above use one model. To see whether the ranking is an artefact of InternVideo2, the same index was built with two other models, using the same 8-second clips, four-second overlap, eight frames per clip and gender-balanced weighting. CLIP ViT-B/16 (Radford et al., 2021) was trained contrastively on roughly 400 million image–text pairs from the internet; it sees still frames, so in this study the eight frames were embedded separately and averaged, and it does not see motion between frames. DINOv2 (Oquab et al., 2023) was trained without any text, on about 142 million curated images, through self-distillation and masked reconstruction, so its representation is more sensitive to visual form: composition, the arrangement of bodies, light, colour and texture. All three rest on the vision transformer architecture (Dosovitskiy et al., 2021). InternVideo2, the only video model, sees the eight frames of a clip as a temporal sequence and is therefore sensitive to the movement of bodies and camera within the clip. None of the three receives the soundtrack.

If a model that has never seen language ranks videos like the text-trained models, the index measures visual form at least in part and not only linguistic categories such as "girl group dancing in a studio". The main index remains the InternVideo2 index; the mean of the three is used only as a stability check.

### 3.5 Korean indie reference corpus

Because absolute similarity is uninterpretable, a reference corpus was built: 33 official Korean indie music videos from 30 artists, released between 2021 and 2026; three artists have two videos each. "Indie" here means non-idol artists outside the trainee system, on independent or small labels; it is a position in the structure of production and not a sound. Most entries were chosen from nominees of the Korean Music Awards in the modern rock, pop, folk and R&B categories, to keep selection apart from the researcher's taste, which may tilt the corpus towards better-known and critically noticed artists. The two selections pull in opposite directions, and both favour the expected result: selecting K-pop videos on commercial success may raise their homogeneity if hits converge on what has worked, while selecting indie on critical recognition may lower its homogeneity if awards reward distinctiveness. The K-pop–indie contrast below is therefore an upper estimate of the difference between the two fields, and Section 4.6 reports the checks that bear on it. Korean indie holds language, country and period constant while changing the organization of production; within the Korean field itself indie is regarded as outside K-pop (Lie, 2022, p. 123). It is still not outside the culture industry in any absolute sense (Hesmondhalgh, 2022).

The reference corpus was processed with the same notebook and settings and was not merged with the 105 videos, since merging would change the meaning of each K-pop score. Coherence was measured as mean pairwise similarity within a corpus, compared using subsets of 30 videos with one video per act or artist, which removes both the size difference and the higher similarity of videos by the same act. The comparison is descriptive. Budget, genre, gender composition and production organization all differ at once, and the indie corpus is a reference point, not a control group.

### 3.6 Simple visual features

Ten simple features were extracted at two frames per second, resized to 320 pixels wide: brightness and contrast (mean and standard deviation of grey intensity), colourfulness (Hasler & Süsstrunk, 2003), motion energy (mean absolute difference of successive frames), camera movement, cuts per minute and median shot length (PySceneDetect content detector), number of faces (YuNet detector; Wu et al., 2023), close-up share (frames in which the largest face covers at least five percent of the frame) and the offset of the largest face from the frame centre. None of the features enters the index.

### 3.7 Human content coding

Content coding was used to check and interpret the index, not to build it. Thirty videos were drawn by stratified sampling: ten each from the top, middle and bottom thirds of the index, with equal gender shares in each stratum and at most two videos per act. Because the sample comes from the two ends and the middle, any correlation with the index will be larger than in the whole corpus; the sample serves to inspect the content of the ends and to find discordant cases, not to estimate a corpus-wide correlation. The unit was the whole video, watched once with sound (about ten to twelve minutes per video).

The codebook contained nine template elements coded present or absent (synchronized group dance in the chorus, the same choreography repeated in every chorus, signature move, dance break, group formation pose, solo close-up with gaze to camera, multiple outfits, narrative interlude, title card); three approximate shares (synchronized dance, direct address to camera, constructed or studio set), each on a 0 to 3 scale with numeric thresholds (none, under a quarter, a quarter to a half, over a half); an overall typicality judgement from 1 to 5 with anchors and a reason, recorded after all other codes; performers' gender and sexualized framing; and a free description of concept and distinguishing features. Each element was derived from one of three facets of standardization in Adorno: the fixed whole with parts in fixed places (Adorno, 1941, paras. 5, 14, 18), pseudo-individualization (para. 23), and the link between product and advertising (paras. 17, 24; Horkheimer & Adorno, 2002); the translation to idol videos drew on the K-pop literature (Oh, 2017; G. Kim, 2019; Lie, 2022). Coders did not know a video's index score or stratum, but they were not blind to group and song identity, since K-pop videos are recognizable. Prior knowledge of an act could shape the overall typicality judgement more than the present/absent elements, which are factual and reached alpha 1.00 where they vary; typicality is therefore used only as a secondary check. A bias in coding could create agreement with the index only if coders could guess the index, which they did not see.

Before coding, content validity was assessed in a one-round expert panel using the content validity index (Lynn, 1986; Polit & Beck, 2006; Polit et al., 2007). Four experts (philosophy of social science, sociology of culture, critical theory and the Frankfurt School, sociology of art) rated each code for relevance to its assigned Adorno facet and for clarity, both on a 1 to 4 scale. A single rating round was appropriate because the codes were already defined from theory and the experts' task was to rate them, not to generate them. The item-level index (I-CVI) is the share of experts rating relevance 3 or 4. No code received a rating of 1 from any expert. Five codes had I-CVI 1.00 (chorus group dance, signature move, solo close-up, title card, synchronized dance share) and seven had 0.75, all at least 'good' after correction for chance agreement (modified kappa 0.67; Polit et al., 2007); six of the seven ratings below 3 came from one expert. The scale-level average (S-CVI/Ave) was 0.85, below the 0.90 benchmark (Polit & Beck, 2006). The experts' comments led to numeric thresholds for the shares and boundary rules for each element, and two experts proposed the repeated-chorus-choreography element, the most direct translation of Adorno's 'part in a fixed place'.

All 30 videos were then coded independently by four trained coders who did not consult one another. Reliability was assessed with Krippendorff's alpha for four coders (nominal for binary elements and gender, ordinal for shares, typicality and framing; Hayes & Krippendorff, 2007), with a minimum of 0.67 and a target of 0.80. Because alpha collapses for codes that are present in nearly every video (Feinstein & Cicchetti, 1990), the share of videos on which all four coders agreed is also reported.

For validity (V1), each video's profile of nine elements and three shares (each the mean of four coders) was turned into a template-conformity score in the same way as the index: mean similarity to the profiles of the other sampled videos, with equal weight for female and male videos. The prediction, set in the coding protocol beforehand, was a positive rank correlation of at least 0.30 with the index. Two sensitivity versions kept only the five codes all experts rated relevant, or only the seven codes with alpha of at least 0.67. Because most elements are near-universal and many videos tie on the number of elements, three complementary tests were added: Kendall's tau-b, a comparison of the top and bottom thirds with Cliff's delta, and element-by-element comparisons for the elements that vary. Free notes were analysed thematically with open and then axial coding (Braun & Clarke, 2006).

### 3.8 Interchangeable parts

Adorno's standardization has two sides: a pre-given whole and parts that are interchangeable. The index measures the whole. For the parts, a separate test works on the 8-second segments. For each segment, its nearest segment in the whole corpus was found, excluding overlapping and adjacent segments of the same video. For each video, the share of segments whose nearest neighbour lies in a video by another act was computed; if parts are interchangeable, this share should be larger in more standardized videos. A second measure, belonging, compares the two corpora: the mean similarity of a video's segments to the non-adjacent segments of the same video minus their mean similarity to segments of other acts' videos. Low belonging means a segment could as well sit in another video. It was also computed after adjusting for within-video visual variety (scenes and outfits). Finally, choruses identified by ear (16 in K-pop, 10 in indie) were compared as structural positions.

### 3.9 Analysis decisions

Unlike the gaze study that used these videos (Alimardani, in preparation), the product analyses were not registered on a public platform. The following criteria were written into the coding protocol or the analysis notebook before the corresponding result was computed: the 0.30 threshold for V1 and for the three rival explanations, the 0.60 criterion for alternative versions, and the 0.90 criterion for subsampling. The classification of corpora, the principal component map, the genericness check and the feature regression had no decision criterion and are descriptive. All results are reported whether favourable or not. Inferential analyses account for the clustering of videos within acts, as described in Section 3.1.

Unless stated otherwise, correlations are Spearman's rho and effect sizes Cohen's d or Cliff's delta. Where several tests were run together, p values were Holm-corrected.

## 4. Results

### 4.1 Distribution and robustness

Using the gender-balanced similarity, the first quartile is 0.831, the median 0.853 and the third quartile 0.862; the interquartile range in raw similarity is only 0.031. Differences between the two ends of the distribution are small in raw terms, and distinctions among videos in the middle should be read with caution. The distribution is skewed to the left: most videos cluster near the median and a few lie far below (Figure 1).

![Figure 1. Distribution of the visual standardization index (gender-balanced reference, z) by gender of act. Each dot is a video; black bars mark the medians (male acts n = 28, female acts n = 77).](/home/user/0001/deliverables/ch4_figures/fig1_index_distribution.png)

The top of the distribution is dominated by fourth- and fifth-generation groups with performance and dance-centred videos: aespa "Supernova" (z = 1.45), BABYMONSTER "CHOOM" (1.38), NMIXX "O.O" (1.23), aespa "Armageddon" (1.23) and NMIXX "DASH" (1.22). The bottom combines solo projects, narrative or cinematic videos, and videos by groups whose other entries sit in the upper half: BABYMONSTER "I LIKE IT" (−2.28), BTS "Take Two" (−2.38), V "FRI(END)S" (−2.87), NewJeans "Super Shy" (−3.01) and KISS OF LIFE "Sticky" (−3.06). The same group can have one video very close to the pattern and one far from it (BABYMONSTER at ranks 2 and 101). The index therefore describes a video, not a stable trait of the artist, which fits Lie's (2022, p. 128) account of agencies continually revising the formula.

None of the three rival explanations was related to the index (Table 2). The correlation with visual repetition is effectively zero, which matters theoretically: the index preserves Adorno's distinction between repetition within a piece and a scheme shared across pieces. All four sensitivity versions passed the 0.60 criterion, but the clip-level version (0.603) sits right at the boundary and should not be called strongly stable; it compares individual clips rather than whole videos and was expected in advance to agree least.

*Table 2. Validity and robustness checks of the visual standardization index*

| Check | Statistic | Criterion | Result |
| Visual repetition within video | rho = 0.001, p = 0.992 | absolute value below 0.30 | passed |
| Video length (number of clips) | rho = −0.018, p = 0.855 | absolute value below 0.30 | passed |
| Mean vector length (clip diversity) | rho = −0.006, p = 0.954 | absolute value below 0.30 | passed |
| Raw reference version | rho = 0.835 | 0.60 or more | stable |
| Within-gender version | rho = 0.872 | 0.60 or more | stable |
| k nearest neighbours (k = 10) | rho = 0.703 | 0.60 or more | stable |
| Clip-level version | rho = 0.603 | 0.60 or more | stable (borderline) |
| Split-half (odd vs even clips) | 0.98 (Spearman–Brown 0.99) | — | high |
| Same-act videos excluded from reference | rho = 0.999 | — | practically unchanged |
| Act-level subsampling, 15 of 35 acts | median 0.97 (5th percentile 0.91) | — | stable |
| Act-level subsampling, 25 of 35 acts | median 0.99 (5th percentile 0.98) | — | stable |

To ask whether a larger corpus would have changed the ranking, random subsamples of 30, 50, 70 and 90 videos were drawn 500 times each and the index rebuilt each time (Table 3, Figure 2). The prespecified criterion was the smallest size at which the 2.5th percentile of the rank correlation with the full index reaches 0.90. On this basis the ranking is stable from about 50 videos; at 30 videos the percentile (0.897) is just below the line. Even with a third of the corpus, the median correlation is 0.96. Retention at the two ends is high (88 and 92 percent at size 50). This shows internal stability under these selection criteria. It does not show that a larger corpus with new videos would leave the ranking unchanged, and because subsampling drew videos independently while the videos belong to 35 acts, the figure of 50 is not a general threshold. A corpus built on other criteria, such as low-view videos or small groups, might move the centre of the template. The act-level subsampling in Table 2 addresses the clustering: stability does not depend on one or a few acts. Excluding a video's own act from its reference barely changes the index (rho = 0.999), so the similarity of an act's videos to one another does not create the index.

*Table 3. Stability of the index in random subsamples (500 draws per size)*

| Subsample size | Reference rho, median | Reference rho, 2.5th pct | Subsample rho, median | Subsample rho, 2.5th pct | Kept in top ten | Kept in bottom ten |
| 30 | 0.969 | 0.897 | 0.961 | 0.842 | 80% | 88% |
| 50 | 0.985 | 0.947 | 0.983 | 0.932 | 88% | 92% |
| 70 | 0.992 | 0.975 | 0.991 | 0.973 | 93% | 94% |
| 90 | 0.997 | 0.990 | 0.997 | 0.989 | 95% | 95% |

![Figure 2. Rank stability of the index as subsample size increases. Line B scores all 105 videos against the subsample; line A compares the subsample only with itself. Bands show the central 95 percent of 500 draws; the dashed line marks the 0.90 criterion.](/home/user/0001/deliverables/ch4_figures/figB_saturation.png)

### 4.2 Agreement across three models

The ranking does not depend on one model (Table 4, Figure 3). Pairwise rank correlations range from 0.70 to 0.82. Treating the three models as three coders, Cronbach's alpha for the three indices is 0.93 and Krippendorff's alpha at the interval level is 0.81, agreement that would count as reliable among human coders. The main index correlates 0.94 with the mean of the three. Agreement is higher at the two ends than in the middle: the index can be relied on to separate highly standardized from weakly standardized videos, but the exact order of videos close to each other should be read with caution. Correlations within male videos were consistently higher than within female videos.

*Table 4. Agreement of the standardization index across three representation models (105 videos)*

| Model pair | rho | 95% CI | Female | Male | Shared top ten | Shared bottom ten |
| InternVideo2 and CLIP | 0.76 | 0.64 to 0.85 | 0.70 | 0.87 | 6 | 7 |
| InternVideo2 and DINOv2 | 0.82 | 0.71 to 0.88 | 0.83 | 0.90 | 7 | 8 |
| CLIP and DINOv2 | 0.70 | 0.57 to 0.79 | 0.70 | 0.86 | 5 | 7 |
| All three models | Cronbach's alpha 0.93; Krippendorff's alpha (interval) 0.81; main index vs three-model mean 0.94 | | | | | |

![Figure 3. The standardization index in three representation models. Each dot is a video (red: female acts; blue: male acts); The dashed line marks perfect agreement. Correlations are given in Table 4 (the panel label for InternVideo2 and DINOv2 shows a rounded value of 0.81).](/home/user/0001/deliverables/ch4_figures/fig0a_three_models_noring.png)


### 4.3 What the index captures: human coding

**Reliability.** Ten of fifteen codes reached the 0.67 threshold, including repeated chorus choreography (1.00), synchronized group dance in the chorus (1.00), synchronized dance share (0.90), sexualized framing (0.81), narrative interlude (0.74), constructed set share (0.70), overall typicality (0.70) and dance break (0.68, borderline) (Table 5a). Three elements, title card, solo close-up and multiple outfits, are present in 99, 96 and 93 percent of videos; their alphas (0.00, 0.24, 0.40) collapse even though all four coders agreed on 97, 90 and 87 percent of videos. This is the kappa paradox (Feinstein & Cicchetti, 1990): in this corpus these elements are effectively constant, and percentage agreement is the appropriate measure. Two codes are weak: signature move (0.65), where the boundary of a 'distinctive, nameable move' is partly subjective, and direct address share (0.59), where it is hard to tell whether a performer looks into the lens as themself or in a story role. Both stay in the analyses and are read with that caveat.

*Table 5a. Reliability across four coders (30 videos)*

| Code | Alpha | All four agree | Prevalence |
| Synchronized group dance in chorus | 1.00 | 1.00 | 0.90 |
| Same choreography in every chorus | 1.00 | 1.00 | 0.79 |
| Group formation pose | 1.00 | 1.00 | 0.97 |
| Performer gender | 1.00 | 1.00 | — |
| Synchronized dance share | 0.90 | 0.77 | — |
| Sexualized framing | 0.81 | 0.83 | — |
| Narrative interlude | 0.74 | 0.90 | 0.85 |
| Constructed set share | 0.70 | 0.53 | — |
| Overall typicality | 0.70 | 0.47 | — |
| Dance break | 0.68 | 0.86 | 0.88 |
| Signature move | 0.65 | 0.77 | 0.75 |
| Direct address share | 0.59 | 0.47 | — |
| Multiple outfits | 0.40 | 0.87 | 0.93 |
| Solo close-up with gaze to camera | 0.24 | 0.90 | 0.96 |
| Title card | 0.00 | 0.97 | 0.99 |

**Convergent validity (V1).** The main estimate, rho = 0.47 (bootstrap CI 0.12 to 0.75, p = 0.008), passes the 0.30 threshold (Table 5): videos the index reads as more standardized are, in human coding, closer to the idol performance template. With only the five codes all experts rated relevant, the estimate is 0.43 (0.07 to 0.71), so it does not depend on the more conditional codes. With only the seven reliable codes it is 0.37 (−0.01 to 0.67): fewer codes produce more ties and less discrimination between videos. The stratified design inflates correlations, so these values are not generalized to the corpus.

The inflation can be located. Within each of the three strata, the correlation between template conformity and the index was 0.61 (top), −0.26 (middle) and −0.55 (bottom), ten videos each, and the pooled within-stratum correlation was −0.07. V1 therefore rests on the separation of the three bands. Within a band, the human coding cannot test the index's order, for reasons that lie in the coding rather than the index: within a third the index varies over a narrow range, five of the nine elements are present in at least 90 percent of videos, many videos tie on the number of elements, and ten videos per band give intervals too wide to read. A present/absent codebook applied by eye is built to tell a dance-centred studio video from a narrative location video, not to rank two dance-centred studio videos. The validity evidence is therefore extreme-groups validity: the index places videos at the top, middle or bottom as the coders do. The finer order is supported by the agreement of three models and by split-half reliability (Section 4.1 and 4.2), which show that it is stable, but not by an independent human check. The gaze study needed only the extreme-groups property, since its stimuli were taken from the two ends (Alimardani, in preparation).

One discordant case (below) raises the possibility that the index mainly detects studio staging. Studio staging is part of the idol template, but if it carried the validity result, "standardization" would reduce to set design. It does not. V1 computed without the constructed-set share was 0.39 (bootstrap CI 0.02 to 0.70, p = 0.032); the partial correlation between template conformity and the index, controlling for constructed-set share, was 0.42 (CI −0.02 to 0.72); and the index itself correlated only 0.33 with constructed-set share (p = 0.075). These checks were added after the main analysis.

The complementary tests deal with the ceiling: five of nine elements are present in at least 90 percent of videos, and a third of the videos share the modal count. Kendall's tau-b between the number of elements and the index is 0.29 (p = 0.038); it is 0.56 within male videos (p = 0.006) and close to zero within female videos (0.06, p = 0.76). Overall typicality (tau-b 0.33, p = 0.013) and synchronized dance share (0.28, p = 0.039) also go with the index. The top and bottom thirds of the index (cut within gender) differ clearly in the number of elements: 8.7 against 7.15 of nine, Cliff's delta 0.62 (0.20 to 0.94; Mann–Whitney p = 0.017). Of the elements that vary across videos, both are related to the index: videos that repeat the same choreography in every chorus score higher (delta 0.61, Holm p = 0.021), as do videos with a signature move (0.71, Holm p = 0.012). Both are 'parts in a fixed place' in Adorno's sense (Adorno, 1941, para. 5).

*Table 5. Convergent validity of the visual index against human coding (30 videos, mean of four coders)*

| Human measure | Statistic | 95% CI | p |
| V1, all twelve codes (main; Spearman) | 0.47 | 0.12 to 0.75 | 0.008 |
| V1, five codes all experts rated relevant | 0.43 | 0.07 to 0.71 | 0.018 |
| V1, seven codes with alpha ≥ 0.67 | 0.37 | −0.01 to 0.67 | 0.047 |
| Number of elements (Kendall tau-b) | 0.29 | −0.01 to 0.56 | 0.038 |
| Overall typicality (tau-b) | 0.33 | — | 0.013 |
| Top vs bottom third, number of elements (Cliff's delta) | 0.62 | 0.20 to 0.94 | 0.017 |
| Same choreography in every chorus, with vs without (Cliff's delta) | 0.61 | — | 0.021 (Holm) |
| Signature move, with vs without (Cliff's delta) | 0.71 | — | 0.012 (Holm) |

The precise statement is that the visual index measures part of the idol template that people see, but is not the same thing; agreement is clear among male videos and weak among female videos.

**The two ends of the index.** Table 6 gives mean codes for the ten high, ten middle and ten low videos in the coding sample. The performance skeleton (dance, group performance and its relation to narrative) becomes stronger step by step with the index. All ten high videos have chorus group dance, the same choreography in every chorus and a dance break, and nearly all a signature move (0.95); their synchronized dance share is higher than at the other two levels, and overall typicality is lowest at the bottom (3.12 against 4.18). Narrative interludes are more frequent at the low end. Low-index videos are not template-free (7.15 of 9 elements on average). The difference lies in the weight of elements: less dance, more story and more real locations.

*Table 6. Human codes at three levels of the index (means; elements as share of videos with the element)*

| Code | Low | Middle | High |
| Synchronized group dance in chorus | 0.70 | 1.00 | 1.00 |
| Same choreography in every chorus | 0.60 | 0.80 | 1.00 |
| Signature move | 0.48 | 0.82 | 0.95 |
| Dance break | 0.78 | 0.88 | 1.00 |
| Narrative interlude | 0.95 | 0.85 | 0.75 |
| Synchronized dance share (0–3) | 1.42 | 2.00 | 2.40 |
| Direct address share (0–3) | 2.08 | 2.58 | 2.68 |
| Constructed set share (0–3) | 1.45 | 2.65 | 2.58 |
| Number of template elements (of 9) | 7.15 | 8.22 | 8.70 |
| Overall typicality (1–5) | 3.12 | 4.05 | 4.18 |
| Sexualized framing (0–2) | 0.45 | 0.25 | 0.10 |

The coders' free notes show the same pattern from another angle. At the top, coders almost always begin explaining typicality with group dance and locate a video's difference in colour and atmosphere: "a cold, white office space", "dark and black-and-white", "post-apocalyptic and technological", "a lot of rap". About one of the most standardized videos, a coder wrote that it "has no distinguishing feature". The skeleton seems fixed and the difference lies at the surface. This is a descriptive pattern consistent with Adorno's pseudo-individualization (Adorno, 1941), not evidence for it. Coding was done at the level of the whole video and does not compare structural positions such as chorus, verse and interlude, and differences in colour or mood do not by themselves establish Adorno's concept. The fixity of the skeleton at the top is also partly a ceiling effect: five of the nine elements have a prevalence of 0.9 or more, and the codebook itself directs coders' attention to these elements. At the low end the difference lies in the skeleton itself: "no dance", "mostly a story, a fight", "dance has been replaced by sport, running and martial arts", "as if it isn't K-pop at all".

Two discordant cases stand out. One high-index video by a female act was described as "mostly narrative, no dance and no looking at the camera". BABYMONSTER's "I LIKE IT", with the lowest index among the coded female videos, had all nine template elements according to the coders (typicality 4 of 5); it has full dance but was shot entirely on real locations. In this case the index registers the absence of a studio set more than the absence of the performance template.

Sexualized framing, reliable with four coders (alpha 0.81), ran the other way: highest at the low end (0.45) and lowest at the top (0.10). The pattern comes from female videos (mean 0.43 against 0.10 in male videos); within female videos tau-b with the index is −0.31 (p = 0.14, 15 videos), negative but not significant. The two coded female videos with the lowest index have the highest framing scores (2.00 and 1.75 of 2), and one of them has all nine elements. One reading consistent with the data is that a female video that moves away from the studio group-performance template draws attention through the body instead, so that the body substitutes for the template rather than belonging to it. With fifteen videos this remains a hypothesis, but it may explain why element counts and the index do not go together among female videos.

### 4.4 Interchangeable parts

The share of a video's segments whose nearest neighbour lies in another act's video correlates 0.38 with the index (p < 0.001; 105 videos), 0.32 within female videos (p = 0.004) and 0.52 within male videos (p = 0.004). In more standardized videos, an 8-second segment is more often closest to a segment of another group's video than to the rest of its own video (Figure 4): the parts are more interchangeable, measured directly at segment level. Because videos are nested in acts, the association was also estimated with an act-level bootstrap (5,000 resamples of acts; CI 0.19 to 0.54) and after centring both variables within act (rho = 0.42), so it does not come from differences between acts. Within K-pop this test does not control within-video variety of scenes and outfits.

The comparison with indie does. Belonging is 0.123 in K-pop and 0.175 in indie; the difference is −0.052 (act-level bootstrap CI −0.076 to −0.029; Cliff's delta −0.45; p < 0.001), and after adjusting for within-video variety −0.063 (−0.076 to −0.051; Cliff's delta −0.94). Internal unity alone, the similarity of segments to the rest of their own video, is almost equal in the two corpora (0.730 vs 0.714). Indie and K-pop videos are equally unified, but indie segments belong more to their own video; a K-pop segment is easier to imagine in another video.

At the level of structural position the result is indeterminate. Chorus belonging does not differ between the corpora (−0.014; CI −0.052 to 0.029; p = 0.54), although K-pop choruses are much more similar to other K-pop choruses than indie choruses are to other indie choruses (0.655 vs 0.527; Cliff's delta 0.93). No chorus in either corpus had another act's chorus as its nearest neighbour (0 of 16 and 0 of 10). With 26 choruses this test is exploratory.

![Figure 4. Visual standardization index (z, horizontal) and the share of a video's 8-second segments whose nearest segment lies in another act's video (vertical); each dot is a K-pop video (105), the orange line a linear trend.](/home/user/0001/deliverables/ch4_figures_v5/figP_parts.png)

### 4.5 Simple features, typicality and genericness

Correlations between the index and the values of the ten features are all weak (absolute values below 0.24); the largest concern median shot length (−0.23) and brightness (−0.22). The more relevant question is whether the index tracks the typicality of features, that is, closeness to the corpus mean on each feature. The correlation with overall feature typicality is 0.296 (p = 0.002). Among single features only the typicality of face count survived Holm correction (rho = 0.298, Holm p = 0.026), with close-up share typicality in the same direction (rho = 0.253, Holm p = 0.112). More standardized videos have a typical number of faces and share of close-ups: neither solo nor crowded, neither all close-up nor none.

This association is moderate. It is limited evidence for convergent validity and also shows that the index cannot be reduced to simple features. A sharper test of that point regressed the index on the ten features. In-sample R² was 0.32 (adjusted 0.25), but when the model was fitted on some acts and tested on acts it had not seen (seven folds, each holding out all videos of several acts), R² fell to 0.02, and a random forest also reached 0.02. Adding act gender raised this to 0.07, and gender alone predicted nothing (−0.01). In the full-data model, four features had clear associations per standard deviation, with act-clustered standard errors: brightness −0.53, within-frame motion +0.46, camera movement −0.22 and log median shot length −0.45. This does not prove validity, since the index might track something absent from the ten features such as faces, costume or setting; it only shows that the index is not brightness, cutting rhythm and motion under another name. As Stuhler et al. (2025, pp. 641–642) note, a similarity measure can register proximity without our knowing exactly what it is made of.

A related worry is that the index measures only how generic an image is for the model, closeness to any ordinary music video rather than to the K-pop template. To check this, each K-pop video's similarity to the centroid of the indie corpus was computed. It correlates moderately with the index (rho = 0.34), but when its contribution is partialled out of the index ranks, the ranking is almost unchanged (rho = 0.95). Part of the index goes with genericness, but most of it reflects closeness to the K-pop corpus itself.

### 4.6 K-pop versus Korean indie

With one video per act or artist in subsets of 30, K-pop coherence was 0.846 (95% range 0.834 to 0.858) and indie coherence 0.734 (0.727 to 0.740); the act- and artist-level bootstrap difference was 0.119 (0.082 to 0.144) (Table 7). The ranges do not overlap, and K-pop was more coherent in every subset. With the same model and pipeline, two indie videos are on average 0.73 similar and two K-pop videos 0.85; the gap of about 0.11 is large given that even very different videos score fairly high in this model. Indie videos are as similar to K-pop (0.734) as to each other. Indie is a scattered corpus without a common centre, whereas K-pop videos gather around one (Figure 5). None of the 33 indie videos is as close to the K-pop pattern as the median K-pop video (Figure 6).

*Table 7. Visual coherence of K-pop and Korean indie (InternVideo2)*

| Measure | Value |
| K-pop coherence, 30 videos, one per act (median and 95% range) | 0.846 (0.834 to 0.858) |
| Indie coherence, 30 videos, one per artist | 0.734 (0.727 to 0.740) |
| Difference, act/artist-level bootstrap (95% range) | 0.119 (0.082 to 0.144) |
| Mean K-pop–indie similarity | 0.734 |
| Median similarity of indie videos to K-pop (gender-balanced) | 0.754 |
| Share of indie videos more K-pop-like than the median K-pop video | 0 |
| K-pop 2021 or later only (103 videos, 35 acts): median coherence | 0.845 vs 0.734 |

Because the K-pop corpus starts in 2018 and the indie corpus in 2021, the comparison was also computed with K-pop videos from 2021 on; this removes almost nothing (103 videos from 35 acts remain) and gives the same result. Both results also held in CLIP and DINOv2: no indie video was above the median K-pop video (the closest indie video at −1.47 and −2.17 on the K-pop z scale, against 0.25 for the K-pop median), and with one video per artist and two thousand resamples, K-pop was more coherent in every sample.

![Figure 5. Distribution of pairwise cosine similarity (InternVideo2): within K-pop (blue), within indie (orange) and between K-pop and indie (green).](/home/user/0001/deliverables/ch4_figures/figC_pairwise.png)

![Figure 6. Gender-balanced similarity to the K-pop corpus for K-pop videos (purple) and Korean indie videos (green). No indie video is as K-pop-like as the median K-pop video.](/home/user/0001/deliverables/ch4_figures/fig7_kpop_likeness.png)

The two corpora separate, but asymmetrically. A leave-one-out classification reached 0.77 accuracy against a chance level of 0.50 (permutation p = 0.01, the smallest attainable with 100 permutations), yet all indie videos were classified as indie while only 53 percent of K-pop videos were classified as K-pop. A principal component map (Figure 7) shows the same pattern. The first component mostly separates female K-pop videos (right) from male K-pop and indie videos (left); female videos form a compact region, while male videos sit near indie. The map shows only two components and much of the variation is not visible in it. Still, its message agrees with the classification: the K-pop visual convention is not a closed, exclusive boundary but a region towards which videos gather. Indie never reaches its centre, but part of K-pop, especially videos by male acts, approaches a margin where indie is also scattered. In the vocabulary of complexity approaches (Byrne & Callaghan, 2023), K-pop behaves more like an attractor than a cage; the metaphor summarizes, rather than extends, the descriptive pattern.

![Figure 7. Two-dimensional map of the model space (principal component analysis of the 512-dimensional video vectors). Horizontal axis: first principal component; vertical axis: second. Red: K-pop female acts; blue: K-pop male acts; green: Korean indie. Axes have arbitrary units and distances only approximate those in the full space.](/home/user/0001/deliverables/ch4_figures/fig4_map.png)

A simpler explanation had to be checked: 19 of the 33 indie videos show no performer and 3 are animated, and the models weigh human bodies and faces heavily. Comparing K-pop with indie videos that do show performers (one video per act or artist, 12 on each side), coherence was 0.845 against 0.783; the median difference across resamples was 0.066 (act-level bootstrap CI 0.038 to 0.095), against 0.111 with all indie videos at the same size. About two thirds of the gap remains when both sides show people, so most of the difference seems to come from the kind of performance and its conventions (dancing versus playing), not from the mere presence of bodies.

Simple features show what the convention consists of (Table 8). The largest difference is editing speed: K-pop has more than twice as many cuts per minute as indie, and its median shot length is less than an eighth of indie's. Next is face count, with more than two faces per frame on average in K-pop and fewer than one in indie. K-pop is also more mobile, higher in contrast, more colourful and more close-up oriented. This fits earlier accounts of K-pop as music for listening and watching built on visual performance (Parc & S. D. Kim, 2020, p. 10; Messerlin & Shin, 2017). Visual repetition within videos does not differ reliably between the corpora: what sets K-pop apart is not repetition but a pattern shared across videos.

*Table 8. Simple visual features in K-pop and Korean indie*

| Feature | K-pop | Indie | d | Holm p |
| Cuts per minute | 34.3 | 14.6 | 2.49 | < 0.001 |
| Median shot length (s) | 1.4 | 12.0 | −0.40 (log scale −1.41; Cliff's delta −0.88) | < 0.001 |
| Faces per frame | 2.17 | 0.98 | 1.27 | < 0.001 |
| Camera movement | 0.030 | 0.017 | 0.48 | < 0.001 |
| Within-frame motion | 0.064 | 0.050 | 0.69 | 0.011 |
| Contrast | 0.193 | 0.166 | 0.70 | 0.023 |
| Colourfulness | 35.8 | 30.0 | 0.30 | 0.037 |
| Close-up share | 0.156 | 0.124 | 0.33 | 0.037 |
| Brightness | 0.321 | 0.284 | 0.29 | 0.100 |
| Visual repetition within video | 0.734 | 0.717 | 0.29 | 0.076 |

### 4.7 Gender

Gender is a secondary result here, and its interpretation is fragile. Without equal weighting, female videos appeared more standardized than male videos with an effect size of d = 1.27; with equal weighting the gap shrank to d = 0.28 (Figure 8). Most of the raw gap thus came from corpus composition. Had the raw index been used, selecting highly standardized videos would in practice have meant selecting female videos, and gender would have been confounded with standardization. Rank order within each gender is almost unchanged by the weighting.

![Figure 8. Left: distribution of the gender-balanced index (z; vertical axis: number of videos). Right: raw index (horizontal) against the gender-balanced index (vertical); red: female acts, blue: male acts. Equal weighting lifts male videos to the level of female videos while leaving rank order within gender almost unchanged.](/home/user/0001/deliverables/ch4_figures/figA_raw_vs_balanced.png)

As the model sees them, female and male videos form two types. Mean similarity within female videos is 0.881 and within male videos 0.868, against 0.814 between the groups. In a leave-one-out test, act gender was guessed from similarity alone with 0.99 balanced accuracy (female 0.97, male 1.00; chance 0.50; permutation p = 0.01, the smallest attainable with 100 permutations), and the accuracy was unchanged when all videos of an act were held out and labels permuted at the act level (0.99, against a mean of 0.49 across 200 act-level permutations). The internal coherence of the two types does not differ (permutation p = 0.304; 0.37 with act-level permutation). Of the ten simple features, only camera movement had a confidence interval excluding zero (d = 0.28 in favour of female videos, CI 0.08 to 0.54); cutting rate (34.3 versus 34.6 cuts per minute), face count, close-up share and brightness were nearly equal. The model separates the types, but not through editing, light or simple framing. The separation may partly reflect the appearance, costume and bodies of performers rather than production form, which is why the study keeps act gender, performers' gender and the gendering of representation apart. Performer gender (alpha 1.00) and sexualized framing (0.81) were both coded reliably.

Gender also bears on V1. Within male videos the number of template elements and the index go together clearly (Kendall tau-b 0.56, p = 0.006); within female videos the relation is close to zero (0.06, p = 0.76). Agreement between the index and human judgement thus comes mainly from male videos, though with fifteen videos per group neither estimate is precise. This fits the observation in Section 4.3 that among female videos sexualized framing mixes with the index.

## 5. Discussion

The first finding concerns where standardization sits. In this corpus it lives mainly in the performance skeleton: chorus group dance, the same choreography in every chorus, the dance break and the share of synchronized dance. Why this skeleton, and not, say, a narrative or a colour scheme? The industry moved from music for listening to music for listening and watching and concentrated its effort on group dance (Parc & S. D. Kim, 2020, p. 10; Messerlin & Shin, 2017). A choreography that returns in every chorus, with a signature move on the hook, is the part of a release that can be carried unchanged across formats: the music video, live stage performances and fans' imitations. On this interpretation the skeleton is standardized because it is the unit of promotion, which echoes Adorno's remark that the distribution and promotion of hits is the most industrial part of the process (Adorno, 1941, para. 17). The interpretation is testable with the present index: title tracks promoted with a full choreography should score higher than concept films and solo videos by the same acts, and the bottom of the distribution (Section 4.1) is consistent with this. This skeleton strengthens step by step with the index and stays fixed at the top. Highly standardized videos share it and are told apart by colour, space and mood; one coder wrote that a top video "has no distinguishing feature", a remark that testifies to sameness rather than distinction. The two elements that vary and still go with the index, repeated chorus choreography and the signature move, are exactly Adorno's parts in fixed places. What comes closest to his pseudo-individualization, distinction in detail on a scheme that has fixed the range of variation in advance (Adorno, 1941), is the separation of videos by colour and atmosphere. We describe this as a pattern consistent with pseudo-individualization, not as a demonstration of it. The stability at the top is partly a ceiling effect, the videos at the ends were chosen by the index itself, the codebook directs attention to the skeleton, and the industrial mechanism behind the pattern was not measured.

The segment-level results supply the second side of Adorno's concept. In more standardized videos, parts are more often closest to parts of other acts' videos, and K-pop segments belong less to their own video than indie segments do, although the two corpora are equally unified internally. Interchangeability is thus supported, with moderate strength, at the level of segments. At the level of structural position, chorus against chorus, the result remains indeterminate.

The low end raised a sharper question. A low index does not mean an autonomous work. For Adorno, pseudo-individualization is not only surface ornament; difference itself can become a commodity through which a product finds its place in the market (Adorno, 1941). The story-driven concept film, the emotional solo video and the video shot on location are recognized genres that the same agencies release alongside the main dance video. Low-index videos might therefore form a second template, in which case the index would underestimate standardization at the low end. The data do not support this reading. The fifteen lowest-index videos are less similar to one another than random sets of fifteen from the same corpus (0.766 against a random median of 0.853), and no random set was more heterogeneous, while the fifteen highest are very coherent (0.914). K-pop has one dominant visual template, and the videos that leave it do so each in its own direction. The conclusion holds only for the visual layer: a video outside the visual template is not thereby free of standardization in sound or elsewhere.

The second finding corrects a common reading of the "K-pop formula". Public discussion equates formulaicness with repetition and the catchy hook. The data do not support the equation. The correlation between visual repetition and the index is 0.001, and repetition does not distinguish K-pop from indie. Standardization in this corpus is not a matter of repetition: a video can be internally varied and still conform closely to the shared template. This is closer to a careful reading of Adorno, for whom the standard is the ready-made whole, than to the popular one.

The third finding concerns calibration. A raw similarity of 0.85 says nothing on its own. It acquires meaning only against indie videos processed identically, which cohere at 0.73. K-pop's convention rests on fast editing, group performance and a focus on faces. This gives the industrial readings of K-pop, so far built mostly on the organization of production (Lie, 2022; Jin, 2017; Armstrong, 2022), a descriptive quantitative counterpart at the level of form. It does not supply the cause. Budget, genre, gender composition and production organization differ together, and the industrial mechanism comes from the literature, not from these data. The asymmetric classification and the map suggest that the convention is a region around which videos gather rather than a closed boundary. That picture is compatible with fans' emphasis on diversity within K-pop (K. Yoon, 2017): the diversity is there, but it is arranged around a centre.

Methodologically, the study shows that one link of a critical theory can be turned into an observable and falsifiable consequence without reducing the theory to a questionnaire, provided that the auxiliary assumptions are named and that support for a consequence is not taken as proof of the theory (Meehl, 1990). Three choices made this possible. Standardization was operationalized as a relation between products rather than as a feature list; the index was checked from three directions, namely computational stability, agreement across representation models and human judgement; and decision rules were fixed in advance. Of the three checks, only human judgement is evidence independent of the models. It gave moderate support (rho = 0.47), resting on a codebook whose link to Adorno was rated by experts and on four independent coders. Model agreement shows that the ranking is not an artefact of one architecture. It does not show that the ranking is Adorno's standardization.

### What a model can see of Adorno's whole

A measure built from a machine-learning model raises a question that critical theory cannot leave to a technical appendix: what kind of observer is the model, and what does it make of the object it is asked to judge? Three points follow from the analyses above.

First, the model's "whole" is not Adorno's. For Adorno the whole of a popular song is a plan, an order of positions fixed before any particular song is written, in which the chorus begins where it must and every detail is defined by its place (Adorno, 1941). The video vector is something else. It is the average of a video's clip vectors, a profile of everything that appears in the video, with temporal order discarded. Two videos can share that profile while arranging their material differently, and a video can follow the plan while its profile is unusual. BABYMONSTER's "I LIKE IT" shows the second case: it keeps the full performance skeleton and falls to the bottom of the index through location shooting alone. The index therefore registers the typicality of the totality of appearances, not the pre-given plan itself. The segment-level test (Section 4.4) moves part of the way from the first to the second, because it asks where a part belongs rather than how a whole looks; the chorus-level test, which would compare positions in the plan, remained indeterminate. The distance between profile and plan is the main reason the index is read as a reconstruction of one aspect of standardization and not as its measure.

Second, the instrument is not outside its object. CLIP learned what images are like from hundreds of millions of image–text pairs collected from the internet, and InternVideo2 from comparable collections of video. Much of this material is itself produced by the cultural industries, and the categories under which it is described are those of advertising, platforms and everyday captioning. Horkheimer and Adorno argued that the culture industry takes over the work of schematism, the subsumption of the sensory manifold under concepts, and hands it to the consumer ready-made (Horkheimer & Adorno, 1947/2002, p. 98). A model trained on industrial imagery is, in a precise sense, a machine that has learned such a schematism: it sorts the visible according to the regularities that mass imagery has made frequent. This is a reason for caution, and it is also the reason the measure works. A schematized observer is well placed to detect schematized form, because it is sensitive to exactly the regularities that recur across products; it is badly placed to recognize what escapes the schema. The agreement of DINOv2, which never saw language, limits the first worry, since the ranking does not depend on verbal categories. It does not remove the second, since DINOv2 too learned from curated mass imagery. The sharp separation of female and male videos in all models, with no corresponding difference in editing, light or simple framing, suggests where the models' attention lies: on bodies, faces and costume, the very features the industry stages most deliberately. This is an inference, not an attribution analysis; recomputing the index on frames with detected faces and bodies masked would test it, since gender separation should then collapse.

Third, something always drops out. A similarity score turns a video into a position among other positions, and whatever cannot be expressed as a position, the sense a particular performance makes or the relation between a song and its images, is lost. Adorno's insistence that objects do not go into their concepts without remainder (Adorno, 1966/1973) applies to measures with particular force. In this study the remainder was not ignored; it was assigned to other instruments. Human coders described what distinguishes videos that the model places close together, and their notes ("a cold, white office space", "post-apocalyptic", "no distinguishing feature") are where pseudo-individualization becomes visible at all. The model, which registers sameness, cannot see difference on a shared scheme as such. The division of labour between model and coders is therefore not a validation routine added to a computational measure. It follows from the concept: standardization is visible to an averaging observer, pseudo-individualization only to a reading one.

Taken together, these points define what such measures can do in critical sociology. A learned representation is not a neutral window onto form. It is a historically specific observer, trained on the products of the field it is asked to judge. It can make one aspect of that field visible, the convergence of its products, with a precision no reader could achieve. And it remains blind to the aspects critical theory cares about most: the plan behind the convergence, the difference it permits, and what the products might have been otherwise.

## 6. Limitations

The main limitation is the gap between measure and concept. Adorno defines standardization as a pre-given whole with interchangeable parts. The index measures the whole, that is, how similar one video is to the others. Interchangeable parts were tested separately and were supported at segment level, but not at the level of structural positions, where 26 choruses gave an indeterminate result. Part of the index is simply resemblance to an ordinary music video (rho = 0.34 with similarity to the indie centroid), although after removing that share the ranks still correlate 0.95 with the main index.

The validity evidence is moderate, not strong. The confidence interval of V1 is wide (0.12 to 0.75); the version restricted to reliable codes is weaker (0.37), with a lower bound just below zero; and the stratified sample inflates correlations. Agreement comes mostly from male videos. The expert panel's scale-level index (0.85) fell below the 0.90 benchmark, with seven codes supported by three of four experts. Two codes (signature move, direct address share) remained below the reliability threshold, three elements are near-constant in this corpus, and coders were not blind to group and song identity. Interpretations built on the codes are limited accordingly.

The simple visual features rely on automatic shot and face detectors, and their errors on stylized music videos carry over into face count, close-up share and cut counts. Pretrained models also bring their training data with them, and K-pop videos are a small part of the data of general video models (McLevey, 2022; H. Zhang, 2025).

The corpus is purposive, mainstream and concentrated in a few years (81 of 105 videos from 2022 to 2024), and its stability holds only for this corpus and its selection criteria. The index is relative and cannot say whether K-pop is more standardized than Western pop. The indie comparison is descriptive and cannot attribute differences to industrial organization alone. The gender analyses are secondary: the two "types" are differences in what the model sees, not established formal templates, and they may partly reflect performers' appearance. Finally, carrying Adorno's critique of popular music over to visual form is itself a reconstruction; Adorno offered no theory of close-ups, camera movement or K-pop choreography.

## 7. Conclusion

A relational index built from a video foundation model ranks K-pop music videos in a way that is stable across definitions, subsamples and three differently trained models. The index is unrelated to internal repetition, and it separates K-pop clearly from Korean indie, including when only indie videos with performers are compared. Against independent coding by four coders it shows moderate convergent validity and captures an idol performance skeleton. Within the top of the distribution, videos differ mainly in colour, space and mood, a pattern consistent with pseudo-individualization. Parts of more standardized videos are more interchangeable across videos, and low-index videos do not share a second template. The formula, in short, is real at the level of form, but it is not the formula of repetition that public debate imagines. Future work should code more videos, and more female videos in particular, compare structural positions within videos using more choruses, and use reference corpora that vary one factor at a time.

## Data availability statement

The analysis notebooks and code are available at https://github.com/MHAlimardani94/kpop-adorno-eyetracking (MIT licence). The music videos are copyrighted and are not redistributed. Metadata, hashed file identifiers, representation vectors, the codebook, scripts and aggregated data are archived.

## References

Adorno, T. W. (1941). On popular music (with the assistance of G. Simpson). *Studies in Philosophy and Social Science, 9*(1), 17–48.

Adorno, T. W. (1973). *Negative dialectics* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1966)

Adorno, T. W. (1976a). *Introduction to the sociology of music* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1962)

Alimardani, M. H. (in preparation). Does visual standardization concentrate the gaze? A preregistered webcam eye-tracking proof of concept with K-pop music videos.

Anderson, C. S. (2014). That's my man! Overlapping masculinities in Korean popular music. In Y. Kuwahara (Ed.), *The Korean Wave: Korean popular culture in global context* (pp. 117–131). Palgrave Macmillan.

Anderson, C. S. (2020). *Soul in Seoul: African American popular music and K-pop*. University Press of Mississippi.

Armstrong, C. K. (2022). Parasite and the global arrival of Korean cinema: Notes from the underground. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 54–66). Routledge.

Askin, N., & Mauskapf, M. (2017). What makes popular culture popular? Product features and optimal differentiation in music. *American Sociological Review, 82*(5), 910–944. https://doi.org/10.1177/0003122417728662

Bail, C. A. (2014). The cultural environment: Measuring culture with big data. *Theory and Society, 43*(3–4), 465–482. https://doi.org/10.1007/s11186-014-9216-5

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101. https://doi.org/10.1191/1478088706qp063oa

Broadwell, P., & Tangherlini, T. R. (2021). Comparative K-pop choreography analysis through deep-learning pose estimation across a large video corpus. *Digital Humanities Quarterly, 15*(1). http://www.digitalhumanities.org/dhq/vol/15/1/000506/000506.html

Byrne, D., & Callaghan, G. (2023). *Complexity theory and the social sciences: The state of the art* (2nd ed.). Routledge. https://doi.org/10.4324/9781003213574

DiMaggio, P. (1977). Market structure, the creative process, and popular culture: Toward an organizational reinterpretation of mass-culture theory. *Journal of Popular Culture, 11*(2), 436–452. https://doi.org/10.1111/j.0022-3840.1977.00436.x

Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn, D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer, M., Heigold, G., Gelly, S., Uszkoreit, J., & Houlsby, N. (2021). An image is worth 16x16 words: Transformers for image recognition at scale. In *International Conference on Learning Representations*. https://openreview.net/forum?id=YicbFdNTTy

Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology, 43*(6), 543–549. https://doi.org/10.1016/0895-4356(90)90158-L

Garza, J. Y. (2021). 'Where all my bad girls at?': Cosmopolitan femininity through racialised appropriations in K-pop. *Gender and Language, 15*(1). https://doi.org/10.1558/genl.18565

Hasler, D., & Süsstrunk, S. (2003). Measuring colourfulness in natural images. In *Proceedings of SPIE 5007, Human Vision and Electronic Imaging VIII* (pp. 87–95). https://doi.org/10.1117/12.477378

Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89. https://doi.org/10.1080/19312450709336664

Hesmondhalgh, D. (2013). *The cultural industries* (3rd ed.). SAGE.

Hesmondhalgh, D. (2022). Streaming's effects on music culture: Old anxieties and new simplifications. *Cultural Sociology, 16*(1), 3–24. https://doi.org/10.1177/17499755211019974

Hirsch, P. M. (1972). Processing fads and fashions: An organization-set analysis of cultural industry systems. *American Journal of Sociology, 77*(4), 639–659. https://doi.org/10.1086/225192

Horkheimer, M., & Adorno, T. W. (2002). *Dialectic of enlightenment: Philosophical fragments* (G. Schmid Noerr, Ed.; E. Jephcott, Trans.). Stanford University Press. (Original work published 1947)

Interiano, M., Kazemi, K., Wang, L., Yang, J., Yu, Z., & Komarova, N. L. (2018). Musical trends and predictability of success in contemporary songs in and out of the top charts. *Royal Society Open Science, 5*(5), Article 171274. https://doi.org/10.1098/rsos.171274

Jin, D. Y. (2017). A critical interpretation of the cultural industries in the era of the New Korean Wave. In T.-J. Yoon & D. Y. Jin (Eds.), *The Korean Wave: Evolution, fandom, and transnationality* (pp. 43–64). Lexington Books.

Jung, S. (2011). *Korean masculinities and transcultural consumption: Yonsama, Rain, Oldboy, K-pop idols*. Hong Kong University Press.

Kim, G. (2019). From hybridity of cultural production to hyperreality of post-feminism in K-pop: A theoretical reconsideration for critical approaches to cultural assemblages in neoliberal culture industry. *European Journal of Korean Studies, 19*(1), 125–159.

Kim, K. H. (2022). BTS and the world music industry. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 107–117). Routledge.

Lee, M. H. (2025). Visual feature analysis through image typology of K-pop music videos: Clustering through embedding vector extraction (CLIP) and similarity search (FAISS). *Journal of Communication Research, 62*(2), 53–115. https://doi.org/10.22174/jcr.2025.62.2.53

Liang, W., Zhang, Y., Kwon, Y., Yeung, S., & Zou, J. (2022). Mind the gap: Understanding the modality gap in multi-modal contrastive representation learning. In *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*.

Lie, J. (2015). *K-pop: Popular music, cultural amnesia, and economic innovation in South Korea*. University of California Press.

Lie, J. (2022). BTS, the highest stage of K-pop. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 118–128). Routledge.

Lopes, P. D. (1992). Innovation and diversity in the popular music industry, 1969 to 1990. *American Sociological Review, 57*(1), 56–71. https://doi.org/10.2307/2096144

Lynn, M. R. (1986). Determination and quantification of content validity. *Nursing Research, 35*(6), 382–385. https://doi.org/10.1097/00006199-198611000-00017

Manovich, L. (2020). *Cultural analytics*. MIT Press.

Mauch, M., MacCallum, R. M., Levy, M., & Leroi, A. M. (2015). The evolution of popular music: USA 1960–2010. *Royal Society Open Science, 2*(5), Article 150081. https://doi.org/10.1098/rsos.150081

McLevey, J. (2022). *Doing computational social science: A practical introduction*. SAGE.

Meehl, P. E. (1990). Appraising and amending theories: The strategy of Lakatosian defense and two principles that warrant it. *Psychological Inquiry, 1*(2), 108–141. https://doi.org/10.1207/s15327965pli0102_1

Messerlin, P. A., & Shin, W. (2017). The success of K-pop: How big and why so fast? *Asian Journal of Social Science, 45*(4–5), 409–439. https://doi.org/10.1163/15685314-04504003

Oh, C. (2014). The politics of the dancing body: Racialized and gendered femininity in Korean pop. In Y. Kuwahara (Ed.), *The Korean Wave: Korean popular culture in global context* (pp. 53–81). Palgrave Macmillan.

Oh, C. (2017). "Cinderella" in reverse: Eroticizing bodily labor of sympathetic men in K-pop dance practice video. In X. Lin, C. Haywood, & M. Mac an Ghaill (Eds.), *East Asian men: Masculinity, sexuality and desire* (pp. 123–142). Palgrave Macmillan. https://doi.org/10.1057/978-1-137-55634-9_8

Oquab, M., Darcet, T., Moutakanni, T., Vo, H., Szafraniec, M., Khalidov, V., Fernandez, P., Haziza, D., Massa, F., El-Nouby, A., Assran, M., Ballas, N., Galuba, W., Howes, R., Huang, P.-Y., Li, S.-W., Misra, I., Rabbat, M., Sharma, V., … Bojanowski, P. (2023). DINOv2: Learning robust visual features without supervision. *arXiv*. https://doi.org/10.48550/arXiv.2304.07193

Parc, J., & Kim, S. D. (2020). The digital transformation of the Korean music industry and the global emergence of K-pop. *Sustainability, 12*(18), Article 7790. https://doi.org/10.3390/su12187790

Peterson, R. A., & Berger, D. G. (1975). Cycles in symbol production: The case of popular music. *American Sociological Review, 40*(2), 158–173. https://doi.org/10.2307/2094343

Polit, D. F., & Beck, C. T. (2006). The content validity index: Are you sure you know what's being reported? Critique and recommendations. *Research in Nursing & Health, 29*(5), 489–497. https://doi.org/10.1002/nur.20147

Polit, D. F., Beck, C. T., & Owen, S. V. (2007). Is the CVI an acceptable indicator of content validity? Appraisal and recommendations. *Research in Nursing & Health, 30*(4), 459–467. https://doi.org/10.1002/nur.20199

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., & Sutskever, I. (2021). Learning transferable visual models from natural language supervision. In M. Meila & T. Zhang (Eds.), *Proceedings of the 38th International Conference on Machine Learning* (Vol. 139, pp. 8748–8763). PMLR. https://proceedings.mlr.press/v139/radford21a.html

Serrà, J., Corral, Á., Boguñá, M., Haro, M., & Arcos, J. L. (2012). Measuring the evolution of contemporary western popular music. *Scientific Reports, 2*, Article 521. https://doi.org/10.1038/srep00521

Stuhler, O., Stoltz, D. S., & Martin, J. L. (2025). Meaning and machines. In C. Borch & J. P. Pardo-Guerra (Eds.), *The Oxford handbook of the sociology of machine learning* (pp. 633–648). Oxford University Press.

Wang, Y., Li, K., Li, X., Yu, J., He, Y., Chen, G., Pei, B., Zheng, R., Wang, Z., Shi, Y., Jiang, T., Li, S., Xu, J., Zhang, H., Huang, Y., Qiao, Y., Wang, Y., & Wang, L. (2024). InternVideo2: Scaling foundation models for multimodal video understanding. In A. Leonardis et al. (Eds.), *Computer Vision – ECCV 2024* (Lecture Notes in Computer Science, Vol. 15143, pp. 396–416). Springer. https://doi.org/10.1007/978-3-031-73013-9_23

Wang, Z. (2022). Research on Korean idol-making industry based on culture industry theory. In G. Ali et al. (Eds.), *Proceedings of ISEMSS 2022* (Advances in Social Science, Education and Humanities Research, Vol. 687, pp. 3365–3372). Atlantis Press. https://doi.org/10.2991/978-2-494069-31-2_395

Wu, W., Peng, H., & Yu, S. (2023). YuNet: A tiny millisecond-level face detector. *Machine Intelligence Research, 20*(5), 656–665. https://doi.org/10.1007/s11633-023-1423-y

Yoon, K. (2017). Global imagination of K-pop: Pop music fans' lived experiences of cultural hybridity. *Popular Music and Society*. Advance online publication. https://doi.org/10.1080/03007766.2017.1292819

Zhang, H. (2025). Analyzing image data with machine learning. In C. Borch & J. P. Pardo-Guerra (Eds.), *The Oxford handbook of the sociology of machine learning* (pp. 141–154). Oxford University Press.
