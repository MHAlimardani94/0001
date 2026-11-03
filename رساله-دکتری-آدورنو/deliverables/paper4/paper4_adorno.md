# Can Adorno's standardization thesis be tested? Whole, part and reaction in K-pop

## Abstract

For eighty years Adorno's thesis that popular music is standardized has been cited; for half as long it has been criticized; it has rarely been tested as Adorno stated it, as a relation of whole and part with consequences for reception. The usual excuse is that it cannot be. Pseudo-individualization absorbs every difference, so that similarity and difference alike confirm the theory. This article argues otherwise. The thesis can be divided into three observable consequences, each tied to explicit auxiliary assumptions, and dividing it in this way changes what we learn from Adorno rather than shrinking him to the size of a questionnaire. The first consequence concerns the whole: standardized products resemble one another in their overall design. The second concerns the part: their components are interchangeable across products. The third concerns the reaction: standardized structure produces standardized responses. We confront these consequences with evidence from K-pop, often described as the most industrial form of contemporary popular music. The evidence comprises a visual standardization index for 105 music videos built from three machine-learning models, independent human coding, a Korean indie reference corpus, an open-source audio analysis, and a preregistered webcam eye-tracking study. The result is divided. The comparative claim about the whole is supported, although the evidence cannot attribute it to the organization of production, and the part is supported at the level of short segments. Standardization turns out not to be repetition, and the most standardized videos share a fixed performance skeleton while differing in colour and setting, a pattern consistent with pseudo-individualization. The reaction is indeterminate: what accompanies standardization is a spatial concentration of gaze, not a synchronized response. We show that this pattern discriminates between two readings in Adorno's own texts, the product that hears for the listener and the listener who is distracted, and state the predictions a confirmatory study would need. A falsifiable reconstruction, on this view, is a way of taking critical theory seriously rather than abandoning it.

*This is primarily a theoretical article. The empirical studies on which it draws are reported in full elsewhere (Alimardani, in preparation-a, b, c); here they serve only to show what each consequence of the thesis looks like when it meets evidence.*

**Keywords:** Adorno; culture industry; standardization; pseudo-individualization; critical theory; K-pop; falsifiability

## 1. Introduction

Few texts in the sociology of culture are cited as often, or tested as rarely, as "On Popular Music" (Adorno, 1941). Its claims are familiar. Popular songs share a pre-given scheme. Their parts can be exchanged without harm to the whole. Their differences are ornamental, a pseudo-individualization that lends mass production the halo of free choice. And standardized structure produces standardized reactions. Critics have answered from many directions. Active-audience research showed that listeners decode the same text in different ways and make their own meanings (Hall, 1980). The production-of-culture tradition argued that homogenization varies with market structure and is a matter of degree (Peterson & Berger, 1975; DiMaggio, 1977). Gendron (1986) argued that Adorno conflated the standardization of industrial artefacts with that of musical texts, and Middleton (1990) questioned whether the details of popular songs are in fact interchangeable. Computational studies have measured homogenization in Western popular music over decades (Serrà et al., 2012; Mauch et al., 2015), but they measure the similarity of sound, not the relation of whole and part, and they do not reach reception. What has rarely been attempted is to ask, consequence by consequence, whether the products and responses Adorno described actually look the way he said they do. Middleton's objection, in particular, becomes an empirical question in Section 5.4.

The neglect has a reason. Adorno's concepts seem built to resist testing. If products are similar, they are standardized; if they differ, the difference is pseudo-individualization. Every observation confirms the theory, and a theory that every observation confirms says nothing. From the other side, Adorno's own hostility to "vulgar empiricism", which treats art as "a battery of tests" applied to "human guinea pigs" (Adorno, 1962/1976a, p. 36), appears to close the matter.

This article argues that the matter is not closed. The standardization thesis can be broken into consequences that are observable and that could turn out otherwise, provided that the auxiliary assumptions linking concept to observation are named. The aim is not to verify or refute Adorno as a whole; no single study could. It is to find out which parts of his account of standardization describe a contemporary case and which do not. The case is K-pop. Its trainee system, integrated management and simultaneous production of sound, image and choreography make it look, at first sight, like the culture industry in its purest form (Lie, 2015; Jin, 2017). If the thesis fails here, it is in trouble. If it holds, we learn where.

Section 2 reconstructs the thesis as three consequences. Section 3 takes up Adorno's own objections to empirical research. Section 4 states the auxiliary assumptions. Section 5 confronts each consequence with evidence; the studies themselves, with their methods and full results, are reported separately (Alimardani, in preparation-a, b, c), and only the points the argument needs are restated here. Section 6 asks what the divided result means for reading Adorno.

## 2. Three consequences of the standardization thesis

### 2.1 The whole

For Adorno, standardization is the most basic feature of popular music, reaching from overall structure down to detail (Adorno, 1941). His examples are concrete: the thirty-two-bar chorus, the range of an octave and one note, the harmonic cornerstones at the beginning and end of each part. His central argument, however, concerns the relation of whole and part. In a serious work each detail draws its sense from the totality it helps to build. The popular song presents its totality as already settled, so the detail adds nothing to it. Two decades later the *Introduction to the Sociology of Music* repeats the diagnosis almost unchanged: the hit is the model case, and novelty enters only as calculated effect, a spice for the ever-same that never threatens it (Adorno, 1962/1976a, pp. 25–26).

Two features of this claim matter for measurement. The first is that standardization is relational. A product is standard because it resembles other products; what recurs is a general scheme that reappears across many works. A list of features that a product has on its own cannot capture such a relation. The second is that Adorno's line between serious and popular music does not run between simple and complex. The Viennese classics are rhythmically simpler than jazz, and the harmony of some hits is richer than that of classical works (Adorno, 1941). Similarity must not be mistaken for technical poverty.

Adorno also gave standardization a history. Standards arose competitively, through imitation of successful hits, and then "froze" under economic concentration into binding rules (Adorno, 1941). Standardization in this sense is not separate from genre convention; it is convention that has become obligatory. The point matters because the most common objection to any test is that a measure of standardization merely measures genre.

**Consequence 1.** Products of a standardized field resemble one another more, in their overall design, than products of a comparable field outside the same organization of production, and this resemblance is not reducible to technical simplicity. The consequence has a comparative part, which a reference corpus can test, and an attributive part, that the difference is due to the organization of production, which requires a comparison varying that organization alone.

### 2.2 The part

The second half of Adorno's account turns to the part. In popular music "every detail is substitutable"; it works like a cog in a machine and can be removed and exchanged without harm (Adorno, 1941). *Dialectic of Enlightenment* says the same: the details are "interchangeable", ready-made clichés defined only by their purpose in the overall plan (Horkheimer & Adorno, 1947/2002, p. 98). The key elements, moreover, sit in fixed places, for example at the start of the chorus (Adorno, 1941).

**Consequence 2.** In more standardized products, parts belong less to their own product and more to the stock of the field: a part of one product resembles parts of other products more than in less standardized products, and the recurring parts occupy fixed positions.

### 2.3 Pseudo-individualization and repetition

Pseudo-individualization is Adorno's reply to the obvious objection that hits differ. What differs is ornament. The frame within which ornament may vary has been drawn in advance (Adorno, 1941), and products distinguished by mechanical means prove interchangeable in the end (Horkheimer & Adorno, 1947/2002, p. 97). This is the concept that makes the theory look unfalsifiable. Yet it has a definite structure. It predicts a particular relation between levels: a fixed skeleton beneath a variable surface. It does not predict that products are simple, and it does not predict that they are repetitive.

The second of these points separates Adorno from the popular use of his ideas, and it deserves emphasis. Adorno distinguished standardization from repetition. His term for repetition, "plugging", names a practice of circulation, the hammering of a song into the public through airplay, not a property of the song's internal structure (Adorno, 1941). When public debate speaks of a "formula", it usually means hooks and repetition. That is not what Adorno meant.

**Consequence 2a.** Within a standardized field, products that are closest to the shared scheme share its skeleton and differ at the surface. Standardization between products is distinct from repetition within them.

### 2.4 The reaction

The third consequence is the most ambitious. Structural standardization, Adorno writes, "aims at standard reactions" (Adorno, 1941). The composition "hears for the listener"; recognition takes the place of understanding; the moment of recognition is an "effortless" feeling that arouses attention and at once lets it fall (Adorno, 1941). *Dialectic of Enlightenment* gives the idea a Kantian form. The culture industry takes from the subject the work of schematism, the joining of the sensory manifold to the concept, and "offers schematism as its first service to the customer" (Horkheimer & Adorno, 1947/2002, p. 98). The spectator should need no thought of their own; the product prescribes every reaction (Horkheimer & Adorno, 1947/2002, p. 109).

Read for its observable content, this is a claim about how responses are distributed across an audience, not about any single person. Adorno speaks of types and tendencies (Adorno, 1962/1976a, p. 14), not of laws that hold for every listener. If standardized structure organizes reception in advance, responses to more standardized products should lie closer to one another.

The direction of the prediction, however, is not unique. Adorno also describes standardized listening as distracted and inattentive, and he says that the industry must arouse attention through novelty even though attention is the death of the product (Adorno, 1941). From this one could derive the opposite expectation: a less standardized, newer product might draw viewers' attention to the same point more strongly. We adopt the first reading, and the choice was made before any data were collected: the preregistered primary hypothesis was directional (Alimardani, in preparation-b). On this reading, distraction means handing perceptual guidance over to the product, so that the distracted viewer sees where the product shows. This is a reading, and the tension belongs to the texts, not to the reconstruction; Section 6.1 returns to what would separate the two readings.

**Consequence 3.** Within a field, responses of different viewers to more standardized products converge more than responses to less standardized products.

## 3. Adorno against measurement?

Whoever tests a claim of Adorno's must face the objection that Adorno himself rejected such tests. The objection is serious, but it rests on an incomplete picture. "On Popular Music" was itself the product of an empirical project, the Princeton Radio Research Project, in which Adorno worked with Lazarsfeld from 1938 to 1941. Lazarsfeld's distinction between administrative research, which answers the questions of industry, and critical research, which questions the institution itself, appeared in the same issue of the journal (Lazarsfeld, 1941). Adorno later described how the demand to cast his questions in measurable form both constrained and instructed him (Adorno, 1969/1998). *The Authoritarian Personality* combined questionnaires with clinical interviews and worked with scales that were unavoidably quantitative (Adorno et al., 1950).

What Adorno objected to, in "Sociology and Empirical Research" (Adorno, 1957/1976b), was method that dictates its object: data gathered without a theory of the society that produces them, a procedure that reduces reality to what can be measured and hides what matters. The *Introduction to the Sociology of Music*, the very book that attacks vulgar empiricism, imagines a sociology of music that would analyse the structure of hits musically and also survey listeners, and it calls this a "tempting challenge" (Adorno, 1962/1976a, p. 35). Adorno even proposes an experiment. Musical experts unaware of the charts would listen to current hits and guess which will succeed; his hypothesis is that they "would mostly guess right" (Adorno, 1962/1976a, p. 37).

Three conditions follow for a test that does not fall into vulgar empiricism. First, the measure must come from the theory, not from whatever the available tools happen to offer; here it comes from the relation of whole and part and from the relational definition of standardization. Second, the work must not be dissolved into a bundle of stimuli; here the unit is the whole music video, represented as a whole before any of its features are isolated. Third, the claim must stay as small as nonidentity requires. Concepts never exhaust their objects without remainder (Adorno, 1966/1973, p. 5), and a measure captures one aspect of form, not everything Adorno means by standardization. In his work standardization is also a critical concept with a hidden norm: the work in which part and whole stand in a living relation (Adorno, 1970/1997). Measurement does not deliver this norm, and it should not pretend to.

## 4. Auxiliary assumptions

A theory has testable consequences only through bridge principles that connect theoretical terms to observational ones (Hempel, 1966). Each bridge principle is an auxiliary assumption, and its failure invalidates the test rather than the theory (Meehl, 1990). The meaning of a construct is built from its network of relations to other constructs and observations (Cronbach & Meehl, 1955), and validity belongs to an interpretation, not to an instrument (Messick, 1995). The reconstruction rests on four such assumptions, and each can fail in its own way.

**A1. Similarity in a learned representation tracks overall design.** Machine-learning models trained on large image or video collections summarize composition, movement, setting and bodies together. If videos that lie close to one another in such a space also share an overall design, and if models trained in different ways agree, the space can stand in for Adorno's "whole". This assumption is checked, not presupposed: against human coding of template elements whose relevance to Adorno was rated by experts, and across three models, one of which has never seen language.

**A2. A reference field outside the idol system can calibrate similarity.** Raw similarity values cannot be interpreted on their own, since such models place any two items fairly close together. Korean indie music videos, made in the same country, language and period by artists outside the trainee system, serve as a reference. If K-pop's similarity merely reflected "being a music video", indie should be as homogeneous. Indie stands outside the idol system, not outside the culture industry (Hesmondhalgh, 2022).

**A3. Segment-level substitutability can stand in for part-level interchangeability.** If a short segment of a video is closer to a segment of another act's video than to the rest of its own, it "belongs" less to its own product. This notion is weaker than Adorno's, which concerns structural positions in a song, and a separate chorus-level comparison addresses the gap.

**A4. Convergence of gaze is an observable trace of organized reception.** This is the weakest link. The chain from standardized form to gaze runs through statistical learning of a style (Pearce, 2018), expectation (Huron, 2006), processing fluency (Reber et al., 2004) and anticipatory attention. Only the last step meets the eye, and none of the steps was measured. The resemblance between Adorno's "effortless recognition" and processing fluency is an analogy, not an identity: the cognitive model is descriptive, Adorno's concept normative. Convergent gaze is also compatible with many processes. From where people look one cannot infer why (Poldrack, 2006); viewers can attend to the same targets for different reasons (Orth, 2018); and gaze synchrony is a general property of edited moving images (Smith, 2012; Loschky et al., 2015). No inference to passivity, false consciousness or shared meaning is drawn from it. Passivity in Adorno is comparative, regressive listening set against structural listening (Adorno, 1938/2002), and gaze data contain no such comparison. The assumption also concerns whose reactions are observed. Most viewers in the study rarely or never watched K-pop, so the test concerns whether form organizes perception independently of learned taste, the strict sense of a composition that hears for the listener, and not whether habituation strengthens that organization.

## 5. Evidence from K-pop

### 5.1 The whole

A visual standardization index was computed for 105 official K-pop music videos by 35 acts (2018 to 2026). Each video was cut into overlapping 8-second clips, embedded with a video foundation model (InternVideo2), and scored as its mean similarity to the other videos, with female and male acts weighted equally so that the majority group would not look typical merely by being more numerous (Alimardani, in preparation-a). The ranking was stable under alternative definitions, subsampling, split halves and exclusion of a video's own act. It was largely reproduced by two differently trained image models, CLIP, trained on image–text pairs, and DINOv2, trained without any text (Cronbach's alpha 0.93 across the three). Agreement with a model that has never seen language indicates that the index captures visual form, not only verbal categories such as "girl group dancing in a studio".

Against independent coding of 30 videos by four coders, using a codebook whose relevance to Adorno's facets of standardization was rated by an expert panel, template conformity correlated 0.47 with the index (95% CI 0.12 to 0.75). The agreement comes from placing videos at the top, middle or bottom of the distribution as the coders did; a present/absent coding by eye cannot rank videos that are close to one another, so the finer order rests on the agreement of the three models rather than on human judgement. It did not depend on studio staging: without the constructed-set code the correlation was 0.39. Measured against Korean indie videos processed identically, K-pop formed a markedly tighter cluster, and most of that difference persisted when the comparison was restricted to indie videos in which performers appear (Alimardani, in preparation-a). Removing each video's similarity to the indie centroid, its "ordinary music video" component, left the ranking almost unchanged (rho = 0.95). The index thus captures a convention specific to K-pop rather than the genre of the music video in general.

This bears directly on the genre objection. If the index captures the conventions of idol video, that is part of the claim, not an objection to it: for Adorno, standardization is convention frozen into obligation. The real question is whether the convention belongs to every music video or to a particular organization of production. The indie comparison answers the first half: the convention does not belong to every music video. It cannot answer the second half, because budget, genre and gender composition differ together with the organization of production. The comparative part of Consequence 1 is supported; its attributive part is not tested by these data.

### 5.2 Skeleton and surface

The coding allows the relation between levels to be inspected. Template elements were derived from Adorno's three facets: the fixed whole with parts in fixed places (synchronized group dance in the chorus, the same choreography repeated in every chorus, the dance break, formation poses), pseudo-individualization (solo close-ups to camera, narrative interludes), and the link between product and advertising (title cards, signature moves, multiple outfits). The higher a video stood on the index, the more complete its performance skeleton; at the very top the skeleton was present without exception, and the upper and lower thirds were clearly separated by how many template elements they contained. The elements that tracked the index most clearly, a choreography that returns with every chorus and a signature move tied to the hook, are precisely the kind of part that recurs at a fixed place in Adorno's account.

Within the top, the skeleton was fixed and videos were distinguished by colour, space and mood: coders wrote "a cold, white office space", "dark and black-and-white", "post-apocalyptic". One coder's verdict on a video near the very top was simply that nothing set it apart. The pattern fits pseudo-individualization without demonstrating it; near-universal elements create a ceiling, and the coders were looking for the skeleton because the codebook asked them to.

The low end posed a sharper question. For Adorno, difference itself can become a commodity; the story-driven concept film, the emotional solo video and the location shoot are recognized genres that agencies release alongside the main dance video. If low-index videos formed a second template, the index would underestimate standardization there, and pseudo-individualization would have absorbed the difference. The data did not support this: the fifteen lowest-index videos were less similar to one another than random sets of fifteen (0.766 against a random median of 0.853), while the fifteen highest were very coherent (0.914). The margin of the field is dispersed, not organized: there is one dominant template, and the videos that leave it do so in different directions. Here the theory could have absorbed the evidence, and it did not need to.

### 5.3 Standardization is not repetition

Within-product repetition was unrelated to between-product standardization in both image (rho = 0.001) and sound (rho = −0.08). In an open-source audio analysis of the same songs, Korean indie songs were more internally uniform than K-pop songs, while K-pop songs were more homogeneous as a corpus once the two corpora were weighted equally (Alimardani, in preparation-c). K-pop also had more estimated chords and faster chord change than indie, a result that would count against standardization only if standardization meant harmonic poverty, which for Adorno it does not; part of it may also be an artefact of chord estimation in dense electronic mixes. The harmonic result therefore neither supports nor refutes the thesis: the audio indicators of a fixed scheme did not differ between the corpora. Consequence 2a is supported in its distinction between standardization and repetition, and, in the visual data, in the fixed skeleton at the top; the audio data do not show a fixed harmonic scheme beneath the richer surface.

### 5.4 The part

For each 8-second segment, its nearest segment in the corpus was found, excluding adjacent segments of the same video. The more standardized a video, the larger the share of its segments whose closest match lay in some other act's video (rho = 0.38), and this held separately for female and male acts. Compared with indie, K-pop segments belonged less to their own video (difference in belonging −0.052, act-level CI −0.076 to −0.029; −0.063 after adjusting for within-video variety of scenes and outfits), while the two corpora were equally unified internally. In Adorno's terms, the K-pop part is more readily detached from its whole. Whether whole choruses, the positions Adorno actually had in mind, are exchangeable remains undecided: K-pop choruses form a much tighter family than indie choruses, yet each of the 26 choruses examined was still closest to material from its own video. Consequence 2 is supported at segment level with moderate strength, also when videos are resampled by act, and remains open at the level of structural positions. Middleton's (1990) doubt about the interchangeability of details is thus answered in part: short segments of standardized K-pop videos are more interchangeable than those of indie videos, but whether choruses, the positions on which Adorno's claim rests, can be exchanged is not yet shown.


### 5.5 The reaction

In a preregistered webcam eye-tracking study, 29 Iranian adults watched twelve 20-second chorus excerpts: four K-pop excerpts from the top and four from the bottom of the index, and four Korean indie excerpts (Alimardani, in preparation-b). Net gaze convergence measured how much each viewer looked where the others looked, beyond a chance level built from the same viewer's gaze on other excerpts, which removes individual habits and the bias towards the screen centre.

Viewers converged more on the high- than on the low-standardization excerpts, but the interval for the difference included zero (0.24, 95% CI −0.03 to 0.54). By the preregistered rule the primary test is indeterminate. The estimate was positive in all 21 sensitivity analyses, but its lower bound exceeded zero in only five. A continuous association across all twelve excerpts was present but did not withstand adjustment for low-level image features or for familiarity. When chance was built from other seconds of the same excerpt, the association disappeared: what accompanies standardization is that gaze stays in a smaller region of the frame over the excerpt, not that viewers' gaze moves together moment by moment. The convention of centred framing offers a likely mechanism: however fast the cutting, the performer stays where the eye already rests, as continuity editing intends (Smith, 2012). Consequence 3 is not supported and not refuted; it is indeterminate, and the form of convergence found is spatial rather than temporal.


*Table 1. Three consequences of the standardization thesis and the evidence from K-pop*

| Consequence | Observable | Result |
| 1. The whole | Index stable across three models; agreement with expert-validated human coding; contrast with indie | Comparative part supported (rho with coding 0.47, from separating the ends and middle of the distribution; K-pop 0.846 vs indie 0.734); attribution to production organization not tested |
| 2. The part | Segment-level substitutability; belonging compared with indie; chorus positions | Supported at segment level (rho 0.38); indeterminate at chorus level |
| 2a. Skeleton and surface; not repetition | Codes at three index levels; second template at the low end; repetition vs index | Fixed skeleton at the top, consistent with pseudo-individualization; no second template; standardization unrelated to repetition; audio scheme indicators did not differ |
| 3. The reaction | Net gaze convergence, high vs low standardization | Indeterminate (0.24, CI −0.03 to 0.54); spatial concentration, not synchrony |

## 6. Discussion

### 6.1 A divided result

In this case the product side of the thesis holds and the reception side remains open. The division is not an accident of measurement. The product side concerns relations between objects that can be represented at scale and checked from several directions. The reception side passes through the weakest auxiliary assumption, the link between organized reception and gaze, and through a small number of products. A null or indeterminate result on the reception side therefore says little about Adorno's claim, in a way that a null result on the product side would not have.

The two readings of Adorno's reception claim (Section 2.4) can be turned into predictions that separate them. If the product hears for the listener, a standardized product should guide gaze both in space and in time: viewers should look at the same region and move their eyes together when the product changes. If standardized listening is distracted, attention should rest where the product places its centre without following the product moment by moment: gaze should be spatially concentrated but not more synchronized in time. The study found the second pattern. Convergence followed the index only as spatial concentration over an excerpt; with a chance level built from other seconds of the same excerpt, the association vanished. With eight K-pop excerpts and an indeterminate primary test, this cannot settle the question, but it shows that the tension in Adorno's texts is not a reason the thesis cannot be tested. It is a contrast a confirmatory study can test directly, with spatial and temporal convergence as separate registered outcomes. The spatial finding also sharpens the first reading. Read perceptually, the schematism passage suggests that in a product whose form is closer to the shared scheme, part of "where to look" is fixed in the product before any personal interpretation begins, and the frame keeps viewers' gaze within a smaller region. This is a claim about how an image is explored. It is not a claim about understanding, evaluation or passivity, and it is all the data allow.

### 6.2 What pseudo-individualization does in an empirical reconstruction

Pseudo-individualization is usually cited as the reason Adorno cannot be tested. In this reconstruction it does the opposite: it generates specific predictions that could have failed. It predicts a fixed skeleton with a variable surface at the top of the distribution, and the coding found one; the prediction would have failed if the most standardized videos had differed in their performance skeleton. In its strongest form, difference as a commodity, it predicts a second template at the low end, and the data did not find one. The audio results, by contrast, do not test it, because the indicators of a fixed scheme did not separate K-pop from indie; a rich surface is compatible with pseudo-individualization, but compatibility is not a prediction that could have failed. A concept that predicts a relation between levels, and that a second template could have embarrassed, is not unfalsifiable. It becomes unfalsifiable only when it is used after the fact to explain away whatever has been observed.

### 6.3 Standardization without repetition

The clearest substantive lesson is that the popular version of the formula charge, with its emphasis on repetition and the catchy hook, misdescribes both K-pop and Adorno. Standardization in this corpus lies in a shared performance skeleton and a shared visual convention, not in repetition within products. A video can be internally varied and still close to the template, and indie songs are more internally uniform than K-pop songs. This is closer to Adorno's own concept, for which the standard is the ready-made whole, than to the uses of his name in public debate.

### 6.4 The industry and the field

Adorno insisted that "industry" refers to the standardization of the thing itself and to the rationalization of distribution, not necessarily to the production process, which may remain partly artisanal (Adorno, 1967/2001, p. 100). The analysis here measures the first of these and leaves the second to the literature on K-pop's trainee system, songwriting camps and integrated management (Lie, 2022; Parc & S. D. Kim, 2020). It cannot attribute the convention to industrial organization, because budget, genre, gender composition and the organization of production all differ together between K-pop and indie. What it does show is narrower. The idol convention is not a property of every music video, and it is a region around which videos gather rather than a closed boundary. Such a picture leaves room for Adorno's diagnosis and for the variety that fans insist on (K. Yoon, 2017): the variety is real, but it orbits a fixed point.

### 6.5 Limits of the reconstruction

The reconstruction tests three consequences, not the theory. It sets aside the normative core of the concept, the work in which part and whole stand in a living relation, and the historical claim about how standards froze. It carries over to visual form a critique that Adorno developed for music; he wrote nothing about close-ups, camera movement or K-pop choreography, and the visual reconstruction is ours. The evidence comes from one purposive corpus, a small coded sample and eight K-pop excerpts in the behavioural study. Finally, the audio analysis found no association between audio and visual standardization within K-pop. The "unity of the culture industry" across the layers of a product was therefore not observed, at least in this simple form.

## 7. Conclusion

Adorno's standardization thesis can be tested once it is broken into consequences and its auxiliary assumptions are stated. Tested in this way, K-pop presents a divided picture. A shared whole and interchangeable parts are visible in the products; the relation between skeleton and surface fits pseudo-individualization; and standardization turns out not to be repetition. Standardized reaction remains indeterminate and appears, if at all, as a spatial organization of where viewers look. A reconstruction of this kind does not domesticate critical theory. It locates the points at which its claims about the culture industry describe a contemporary case, the points at which they remain open, and the points at which their popular versions are simply wrong.

## References

Adorno, T. W. (1941). On popular music (with the assistance of G. Simpson). *Studies in Philosophy and Social Science, 9*(1), 17–48.

Adorno, T. W. (1973). *Negative dialectics* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1966)

Adorno, T. W. (1976a). *Introduction to the sociology of music* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1962)

Adorno, T. W. (1976b). Sociology and empirical research. In T. W. Adorno, H. Albert, R. Dahrendorf, J. Habermas, H. Pilot, & K. R. Popper, *The positivist dispute in German sociology* (G. Adey & D. Frisby, Trans., pp. 68–86). Heinemann. (Original work published 1957)

Adorno, T. W. (1997). *Aesthetic theory* (R. Hullot-Kentor, Trans.). University of Minnesota Press. (Original work published 1970)

Adorno, T. W. (1998). Scientific experiences of a European scholar in America. In *Critical models: Interventions and catchwords* (H. W. Pickford, Trans.; pp. 215–242). Columbia University Press. (Original work published 1969)

Adorno, T. W. (2001). Culture industry reconsidered (A. G. Rabinbach, Trans.). In J. M. Bernstein (Ed.), *The culture industry: Selected essays on mass culture* (pp. 98–106). Routledge. (Original work published 1967)

Adorno, T. W. (2002). On the fetish-character in music and the regression of listening (S. H. Gillespie, Trans.). In R. Leppert (Ed.), *Essays on music* (pp. 288–317). University of California Press. (Original work published 1938)

Adorno, T. W., Frenkel-Brunswik, E., Levinson, D. J., & Sanford, R. N. (1950). *The authoritarian personality*. Harper & Brothers.

Alimardani, M. H. (in preparation-a). Measuring standardization in K-pop music videos: A visual index checked across three models, human coding, and a Korean indie reference corpus.

Alimardani, M. H. (in preparation-b). Does visual standardization concentrate the gaze? A preregistered webcam eye-tracking proof of concept with K-pop music videos.

Alimardani, M. H. (in preparation-c). Is the K-pop formula audible? Adorno's standardization in an open-source audio analysis of K-pop and Korean indie songs.

Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin, 52*(4), 281–302. https://doi.org/10.1037/h0040957

DiMaggio, P. (1977). Market structure, the creative process, and popular culture: Toward an organizational reinterpretation of mass-culture theory. *Journal of Popular Culture, 11*(2), 436–452. https://doi.org/10.1111/j.0022-3840.1977.00436.x

Gendron, B. (1986). Theodor Adorno meets the Cadillacs. In T. Modleski (Ed.), *Studies in entertainment: Critical approaches to mass culture* (pp. 18–36). Indiana University Press.

Hall, S. (1980). Encoding/decoding. In S. Hall, D. Hobson, A. Lowe, & P. Willis (Eds.), *Culture, media, language* (pp. 128–138). Hutchinson.

Hempel, C. G. (1966). *Philosophy of natural science*. Prentice-Hall.

Hesmondhalgh, D. (2022). Streaming's effects on music culture: Old anxieties and new simplifications. *Cultural Sociology, 16*(1), 3–24. https://doi.org/10.1177/17499755211019974

Horkheimer, M., & Adorno, T. W. (2002). *Dialectic of enlightenment: Philosophical fragments* (G. Schmid Noerr, Ed.; E. Jephcott, Trans.). Stanford University Press. (Original work published 1947)

Huron, D. (2006). *Sweet anticipation: Music and the psychology of expectation*. MIT Press.

Jin, D. Y. (2017). A critical interpretation of the cultural industries in the era of the New Korean Wave. In T.-J. Yoon & D. Y. Jin (Eds.), *The Korean Wave: Evolution, fandom, and transnationality* (pp. 43–64). Lexington Books.

Lazarsfeld, P. F. (1941). Remarks on administrative and critical communications research. *Studies in Philosophy and Social Science, 9*(1), 2–16.

Lie, J. (2015). *K-pop: Popular music, cultural amnesia, and economic innovation in South Korea*. University of California Press.

Lie, J. (2022). BTS, the highest stage of K-pop. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 118–128). Routledge.

Loschky, L. C., Larson, A. M., Magliano, J. P., & Smith, T. J. (2015). What would Jaws do? The tyranny of film and the relationship between gaze and higher-level narrative film comprehension. *PLOS ONE, 10*(11), Article e0142474. https://doi.org/10.1371/journal.pone.0142474

Mauch, M., MacCallum, R. M., Levy, M., & Leroi, A. M. (2015). The evolution of popular music: USA 1960–2010. *Royal Society Open Science, 2*(5), Article 150081. https://doi.org/10.1098/rsos.150081

Meehl, P. E. (1990). Appraising and amending theories: The strategy of Lakatosian defense and two principles that warrant it. *Psychological Inquiry, 1*(2), 108–141. https://doi.org/10.1207/s15327965pli0102_1

Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist, 50*(9), 741–749. https://doi.org/10.1037/0003-066X.50.9.741

Middleton, R. (1990). *Studying popular music*. Open University Press.

Orth, J. (2018). Audiences as detectives: Eye tracking and problem solving in screen mysteries. In T. Dwyer, C. Perkins, S. Redmond, & J. Sita (Eds.), *Seeing into screens: Eye tracking and the moving image* (pp. 154–172). Bloomsbury Academic.

Parc, J., & Kim, S. D. (2020). The digital transformation of the Korean music industry and the global emergence of K-pop. *Sustainability, 12*(18), Article 7790. https://doi.org/10.3390/su12187790

Pearce, M. T. (2018). Statistical learning and probabilistic prediction in music cognition: Mechanisms of stylistic enculturation. *Annals of the New York Academy of Sciences, 1423*(1), 378–395. https://doi.org/10.1111/nyas.13654

Peterson, R. A., & Berger, D. G. (1975). Cycles in symbol production: The case of popular music. *American Sociological Review, 40*(2), 158–173. https://doi.org/10.2307/2094343

Poldrack, R. A. (2006). Can cognitive processes be inferred from neuroimaging data? *Trends in Cognitive Sciences, 10*(2), 59–63. https://doi.org/10.1016/j.tics.2005.12.004

Reber, R., Schwarz, N., & Winkielman, P. (2004). Processing fluency and aesthetic pleasure: Is beauty in the perceiver's processing experience? *Personality and Social Psychology Review, 8*(4), 364–382. https://doi.org/10.1207/s15327957pspr0804_3

Serrà, J., Corral, Á., Boguñá, M., Haro, M., & Arcos, J. L. (2012). Measuring the evolution of contemporary western popular music. *Scientific Reports, 2*, Article 521. https://doi.org/10.1038/srep00521

Smith, T. J. (2012). The attentional theory of cinematic continuity. *Projections, 6*(1), 1–27. https://doi.org/10.3167/proj.2012.060102

Yoon, K. (2017). Global imagination of K-pop: Pop music fans' lived experiences of cultural hybridity. *Popular Music and Society*. Advance online publication. https://doi.org/10.1080/03007766.2017.1292819
