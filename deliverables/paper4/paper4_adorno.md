# Can Adorno's standardization thesis be tested? Whole, part and reaction in K-pop

## Abstract

Adorno's thesis that popular music is standardized has been cited for eighty years, criticized for half as long, and almost never tested. The usual objection is that it cannot be: pseudo-individualization absorbs every difference, so similarity and difference both confirm the theory. This article argues that the thesis can be split into three observable consequences, each with explicit auxiliary assumptions, and that doing so changes what we learn from Adorno rather than reducing him to a questionnaire. The first consequence concerns the whole: standardized products resemble one another in their overall design. The second concerns the part: their components are interchangeable across products. The third concerns reaction: standardized structure produces standardized responses. The consequences are examined with evidence from K-pop, a case often described as the most industrial form of contemporary popular music, using a visual standardization index for 105 music videos built from three machine-learning models, independent human coding, a Korean indie reference corpus, an open-source audio analysis, and a preregistered webcam eye-tracking study. The result is divided. The whole and, at the level of short segments, the part are supported; standardization is not repetition, and a rich surface coexists with a fixed performance skeleton, as pseudo-individualization predicts. The reaction is indeterminate, and what accompanies standardization is a spatial concentration of gaze rather than synchronized response. We argue that this division tracks a tension inside Adorno's own texts, between the claim that the product hears for the listener and the claim that standardized listening is distracted, and that a falsifiable reconstruction is a way of taking critical theory seriously rather than abandoning it.

**Keywords:** Adorno; culture industry; standardization; pseudo-individualization; critical theory; K-pop; falsifiability

## 1. Introduction

"On Popular Music" (Adorno, 1941) is among the most cited and least tested texts in the sociology of culture. Its central claims are familiar: popular songs share a pre-given scheme; their parts can be exchanged without harm to the whole; their differences are ornamental, a pseudo-individualization that gives mass production the halo of free choice; and standardized structure produces standardized reactions. Critics have answered from many directions. Active-audience research showed that listeners make their own meanings; the production-of-culture tradition argued that homogenization varies with market structure and is a matter of degree (Peterson & Berger, 1975; DiMaggio, 1977); and Gendron (1986) argued that Adorno conflated the standardization of industrial artefacts with that of musical texts. What has rarely happened is the simplest thing: to ask whether the products and responses Adorno described look the way he said they do.

There is a reason for this. Adorno's concepts seem built to resist testing. If products are similar, they are standardized; if they differ, the difference is pseudo-individualization. Any observation confirms the theory, and a theory that every observation confirms says nothing. Adorno's own hostility to "vulgar empiricism", which treats art as "a battery of tests" applied to "human guinea pigs" (Adorno, 1962/1976a, p. 36), seems to settle the question from the other side.

This article argues that the question is not settled. The standardization thesis can be split into consequences that are observable and that could turn out otherwise, provided that the auxiliary assumptions linking concept to observation are named. The point is not to verify or refute Adorno as a whole, which no single study can do, but to find out which parts of his account of standardization describe a contemporary case and which do not. The case is K-pop, whose training system, integrated management and simultaneous production of sound, image and choreography make it look, at first sight, like the culture industry in its purest form (Lie, 2015; Jin, 2017). If the thesis fails here, it is in trouble; if it holds, we learn where.

Section 2 reconstructs the thesis as three consequences. Section 3 addresses Adorno's own objections to empirical research. Section 4 states the auxiliary assumptions. Section 5 summarizes the evidence, which is reported in detail elsewhere (Alimardani, in preparation-a, b, c). Section 6 discusses what the divided result means for reading Adorno.

## 2. Three consequences of the standardization thesis

### 2.1 The whole

For Adorno, standardization is the most basic feature of popular music and extends from overall structure to detail (Adorno, 1941). His examples are concrete, the thirty-two-bar chorus, the range of an octave and one note, the harmonic cornerstones at the beginning and end of each part, but his central argument is about the relation of whole and part. In serious music each detail takes its meaning from the concrete totality of the work; in popular music the whole is given and accepted in advance. He held this position in his later sociology of music, where the hit is the prototype of standardized music and any novelty is a calculated effect that seasons the ever-same without endangering it (Adorno, 1962/1976a, pp. 25–26).

Two features of this claim matter for measurement. First, standardization is relational. A product is standard because it resembles other products; what recurs is a general scheme that reappears across many works. A list of features a product has on its own cannot capture this. Second, Adorno insisted that the difference between serious and popular music is not one of simplicity versus complexity: the Viennese classics are rhythmically simpler than jazz, and the harmony of some hits is richer than that of classical works (Adorno, 1941). Similarity must not be confused with technical poverty.

Adorno also dated standardization historically. Standards arose competitively through imitation of successful hits and then "froze" under economic concentration into binding rules (Adorno, 1941). Standardization in this sense is not separate from genre convention; it is convention that has become obligatory. This matters for the most common objection to any test, that a measure of standardization merely measures genre.

**Consequence 1.** Products of a standardized field resemble one another more, in their overall design, than products of a comparable field outside the same organization of production, and this resemblance is not reducible to technical simplicity.

### 2.2 The part

The second half of Adorno's account concerns the part. In popular music "every detail is substitutable"; it functions like a cog in a machine and can be removed and exchanged without harm (Adorno, 1941). *Dialectic of Enlightenment* says the same: the details are "interchangeable", ready-made clichés defined only by their purpose in the overall plan (Horkheimer & Adorno, 1947/2002, p. 98). The key elements, moreover, occur in fixed places, for example at the start of the chorus (Adorno, 1941).

**Consequence 2.** In more standardized products, parts belong less to their own product and more to the stock of the field: a part of one product resembles parts of other products more than in less standardized products, and the recurring parts occupy fixed positions.

### 2.3 Pseudo-individualization and repetition

Pseudo-individualization is Adorno's answer to the obvious objection that hits differ. Differences occur at the level of ornamental detail, inside a frame that has fixed the range of variation in advance (Adorno, 1941); mechanically differentiated products turn out to be all alike (Horkheimer & Adorno, 1947/2002, p. 97). This is the concept that makes the theory look unfalsifiable. But it has a definite structure: it predicts a particular relation between levels, a fixed skeleton with a variable surface. It does not predict that products are simple, and it does not predict that they are repetitive.

The second point deserves emphasis, because it separates Adorno from the popular use of his ideas. Adorno distinguished standardization from repetition. "Plugging" referred to the repeated broadcasting of a song to establish it, not to repetition inside the piece (Adorno, 1941). The formula charge in public discussion equates formulaicness with repetition and the catchy hook; Adorno's thesis does not.

**Consequence 2a.** Within a standardized field, products that are closest to the shared scheme share its skeleton and differ at the surface. Standardization between products is distinct from repetition within them.

### 2.4 The reaction

The third consequence is the most ambitious. Structural standardization, Adorno writes, "aims at standard reactions" (Adorno, 1941). The composition "hears for the listener"; recognition replaces understanding; the moment of recognition is an "effortless" feeling that arouses attention and immediately lets it fall (Adorno, 1941). *Dialectic of Enlightenment* gives this a Kantian form: the culture industry takes from the subject the work of schematism, the joining of sensory manifold to concept, and "offers schematism as its first service to the customer" (Horkheimer & Adorno, 1947/2002, p. 98). The spectator should need no thought of their own; the product prescribes every reaction (Horkheimer & Adorno, 1947/2002, p. 109).

Read for its observable content, this is a claim about the distribution of responses across an audience, not about any single person. Adorno speaks of types and tendencies (Adorno, 1962/1976a, p. 14), not of laws holding for every listener. If standardized structure organizes reception in advance, responses to more standardized products should be closer to one another.

But the direction of the prediction is not unique. Adorno also describes standardized listening as distracted and inattentive, and says that the industry must arouse attention through novelty while attention is the death of the product (Adorno, 1941). From this one could derive the opposite expectation: a less standardized, newer product draws viewers' attention to the same point more strongly. We adopt the first reading, on which distraction means handing perceptual guidance over to the product, so that the distracted viewer sees where the product shows. But this is a reading, and the tension is a property of the texts, not of the reconstruction.

**Consequence 3.** Within a field, responses of different viewers to more standardized products converge more than responses to less standardized products.

## 3. Adorno against measurement?

Anyone who tests a claim of Adorno's must answer the objection that Adorno himself rejected such tests. The objection is serious but rests on an incomplete picture. "On Popular Music" was itself a product of an empirical project, the Princeton Radio Research Project, in which Adorno worked with Lazarsfeld from 1938 to 1941. Lazarsfeld's distinction between administrative research, which answers the questions of industry, and critical research, which questions the institution itself, appeared in the same issue of the journal (Lazarsfeld, 1941). Adorno later described how the demand to formulate his questions in measurable form both constrained and instructed him (Adorno, 1969/1998), and *The Authoritarian Personality* combined questionnaires with clinical interviews and worked with scales that were unavoidably quantitative (Adorno et al., 1950).

His objection, stated in "Sociology and Empirical Research" (Adorno, 1969/1976b), was to method that dictates its object, to data gathered without a theory of the society that produces them, which reduces reality to what can be measured and hides what matters. In the *Introduction to the Sociology of Music*, the same book that attacks vulgar empiricism imagines a sociology of music that analyses the structure of hits musically and also includes surveys of listeners, and calls this a "tempting challenge" (Adorno, 1962/1976a, p. 35). Adorno even proposes an experiment: musical experts unaware of the charts would listen to current hits and guess which will succeed, and his hypothesis is that they "would mostly guess right" (Adorno, 1962/1976a, p. 37).

Three conditions follow for a test that does not fall into vulgar empiricism. The measure must come from the theory, not from whatever the available tools offer: here, from the relation of whole and part and from the relational definition of standardization. The work must not be reduced to a bundle of stimuli: here, the unit is the whole music video, represented as a whole before any of its features are isolated. And the claim must stay as small as nonidentity requires: concepts never exhaust their objects without remainder (Adorno, 1966/1973, p. 5), and a measure captures one aspect of form, not everything Adorno means by standardization. Standardization in his work is also a critical concept with a hidden norm, the work in which part and whole stand in a living relation (Adorno, 1970/1997). Measurement does not deliver this norm and should not pretend to.

## 4. Auxiliary assumptions

A theory has testable consequences only through bridge principles that connect theoretical terms to observational ones (Hempel, 1966). Each bridge principle is an auxiliary assumption whose failure invalidates the test rather than the theory (Meehl, 1990), and the meaning of a construct is built from its network of relations to other constructs and observations (Cronbach & Meehl, 1955). Validity is a property of an interpretation, not of an instrument (Messick, 1995). The reconstruction rests on four auxiliary assumptions.

**A1. Similarity in a learned representation tracks overall design.** Machine-learning models trained on large image or video collections summarize composition, movement, setting and bodies together. If videos close to one another in such a space also share an overall design, and if different models trained in different ways agree, the space can stand in for Adorno's "whole". This assumption is checked, not presupposed: against human coding of template elements whose relevance to Adorno was rated by experts, and across three models, one of which has never seen language.

**A2. A reference field outside the idol system can calibrate similarity.** Raw similarity values are uninterpretable, since such models place any two items close together. Korean indie music videos, made in the same country, language and period by artists outside the trainee system, serve as a reference: if K-pop's similarity merely reflects "being a music video", indie should be as homogeneous. Indie is not outside the culture industry in any absolute sense (Hesmondhalgh, 2022); it is outside the idol system.

**A3. Segment-level substitutability can stand in for part-level interchangeability.** If a short segment of a video is closer to a segment of another act's video than to the rest of its own, it "belongs" less to its own product. This is a weaker notion than Adorno's, which concerns structural positions in a song, and the gap is addressed by a separate chorus-level comparison.

**A4. Convergence of gaze is an observable trace of organized reception.** This is the weakest link. The chain from standardized form to gaze runs through statistical learning of a style (Pearce, 2018), expectation (Huron, 2006), processing fluency (Reber et al., 2004) and anticipatory attention; only the last step meets the eye, and none of the steps was measured. The structural similarity between Adorno's "effortless recognition" and processing fluency is an analogy, not an identity: the cognitive model is descriptive, Adorno's concept normative. Convergence of gaze is also compatible with many processes: from where people look one cannot infer why (Poldrack, 2006), viewers can attend to the same targets for different reasons (Orth, 2018), and gaze synchrony is a general property of edited moving images (Smith, 2012; Loschky et al., 2015). No inference to passivity, false consciousness or shared meaning is drawn from it. Passivity in Adorno is comparative, regressive listening against structural listening (Adorno, 1938/2002), and gaze data contain no such comparison.

## 5. Evidence from K-pop

### 5.1 The whole

A visual standardization index was computed for 105 official K-pop music videos by 35 acts (2018 to 2026). Each video was cut into overlapping 8-second clips, embedded with a video foundation model (InternVideo2), and scored as its mean similarity to the other videos, with female and male acts weighted equally so that the majority group would not look typical merely by being more numerous (Alimardani, in preparation-a). The ranking was stable under alternative definitions, subsampling, split halves and exclusion of a video's own act. It was largely reproduced by two differently trained image models, CLIP, trained on image–text pairs, and DINOv2, trained without any text (Cronbach's alpha 0.93 across the three). Agreement with a model that has never seen language indicates that the index captures visual form, not only verbal categories such as "girl group dancing in a studio".

Against independent coding of 30 videos by four coders, using a codebook whose relevance to Adorno's facets of standardization was rated by an expert panel, template conformity correlated 0.47 with the index (95% CI 0.12 to 0.75). Against 33 Korean indie videos, K-pop was clearly more coherent (0.846 vs 0.734 in subsets with one video per act), and about two thirds of the gap remained when only indie videos showing performers were compared. Removing each video's similarity to the indie centroid, its "ordinary music video" component, left the ranking almost unchanged (rho = 0.95). The index thus captures a convention specific to K-pop rather than the genre of the music video in general.

This bears directly on the genre objection. If the index captures the conventions of idol video, that is part of the claim, not an objection to it: for Adorno, standardization is convention frozen into obligation. The real question is whether the convention belongs to every music video or to a particular organization of production, and the indie comparison answers it for this case. Consequence 1 is supported.

### 5.2 Skeleton and surface

The coding allows the relation between levels to be inspected. Template elements were derived from Adorno's three facets: the fixed whole with parts in fixed places (synchronized group dance in the chorus, the same choreography repeated in every chorus, the dance break, formation poses), pseudo-individualization (solo close-ups to camera, narrative interludes), and the link between product and advertising (title cards, signature moves, multiple outfits). Across the index, the performance skeleton strengthened step by step: all ten videos at the top had chorus group dance, the same choreography in every chorus and a dance break, and the top and bottom thirds differed clearly in the number of elements (Cliff's delta 0.62). The two elements that vary across videos and still go with the index, repeated chorus choreography and the signature move, are exactly parts in fixed places in Adorno's sense.

Within the top, the skeleton was fixed and videos were distinguished by colour, space and mood: coders wrote "a cold, white office space", "dark and black-and-white", "post-apocalyptic". About one of the most standardized videos a coder wrote that it "has no distinguishing feature". This is a descriptive pattern consistent with pseudo-individualization, not proof of it: the stability at the top is partly a ceiling effect, and the codebook directs attention to the skeleton.

The low end posed a sharper question. For Adorno, difference itself can become a commodity; the story-driven concept film, the emotional solo video and the location shoot are recognized genres that agencies release alongside the main dance video. If low-index videos formed a second template, the index would underestimate standardization there, and pseudo-individualization would have absorbed the difference. The data did not support this: the fifteen lowest-index videos were less similar to one another than random sets of fifteen (0.766 against a random median of 0.853), while the fifteen highest were very coherent (0.914). K-pop has one dominant visual template, and low-index videos lie outside it, each in its own way. Here the theory could have absorbed the evidence, and it did not need to.

### 5.3 Standardization is not repetition

Within-product repetition was unrelated to between-product standardization in both image (rho = 0.001) and sound (rho = −0.08). In an open-source audio analysis of the same songs, Korean indie songs were more internally uniform than K-pop songs, while K-pop songs were more homogeneous as a corpus once the two corpora were weighted equally (Alimardani, in preparation-c). K-pop also had more estimated chords and faster chord change than indie, a result that looks like evidence against standardization only if standardization means harmonic poverty, which for Adorno it does not; part of it is also an artefact of chord estimation in dense electronic mixes. Consequence 2a, in its distinction between standardization and repetition and in its prediction of a rich surface on a shared scheme, fits the data better than the popular version of the formula charge.

### 5.4 The part

For each 8-second segment, its nearest segment in the corpus was found, excluding adjacent segments of the same video. The share of a video's segments whose nearest neighbour lies in another act's video correlated 0.38 with the index (p < 0.001), within both female (0.32) and male (0.52) acts (Figure 1). Compared with indie, K-pop segments belonged less to their own video (difference in belonging −0.052, act-level CI −0.076 to −0.029; −0.063 after adjusting for within-video variety of scenes and outfits), while the two corpora were equally unified internally. A K-pop segment is easier to imagine in another video. At the level of structural position the result is indeterminate: K-pop choruses resembled other K-pop choruses much more than indie choruses resembled each other, but no chorus in either corpus had another act's chorus as its nearest neighbour (26 choruses). Consequence 2 is supported at segment level with moderate strength and remains open at the level of structural positions.

![Figure 1. Visual standardization index (z, horizontal) and the share of a video's 8-second segments whose nearest segment lies in another act's video (vertical); each dot is one of 105 K-pop videos, the line a linear trend.](/home/user/0001/deliverables/ch4_figures_v5/figP_parts.png)

### 5.5 The reaction

In a preregistered webcam eye-tracking study, 29 Iranian adults watched twelve 20-second chorus excerpts: four K-pop excerpts from the top and four from the bottom of the index, and four Korean indie excerpts (Alimardani, in preparation-b). Net gaze convergence measured how much each viewer looked where the others looked, beyond a chance level built from the same viewer's gaze on other excerpts, which removes individual habits and the bias towards the screen centre.

Net convergence was higher for high- than for low-standardization K-pop excerpts by 0.24 (95% CI −0.03 to 0.54; 18 of 28 viewers positive). By the preregistered rule the primary test is indeterminate. The estimate was positive in all 21 sensitivity analyses, but its lower bound exceeded zero in only five. Across all twelve excerpts convergence rose with the excerpt index, a fragile result that did not survive control for perceptual features or familiarity. When chance was built from other seconds of the same excerpt, the association disappeared: what accompanies standardization is that gaze stays in a smaller region of the frame over the excerpt, not that viewers' gaze moves together moment by moment (Figure 2). A plausible account lies in framing: despite fast cutting, each shot of a highly standardized K-pop video places the performer or the centre of group performance in the middle of the frame, so that after a cut what is worth seeing is where the eye already was, the logic of continuity editing (Smith, 2012). Consequence 3 is not supported and not refuted; it is indeterminate, and the form of convergence found is spatial rather than temporal.

![Figure 2. Gaze of all viewers at three moments of two high-standardization (top rows) and two low-standardization (bottom rows) K-pop excerpts, one-second window; last column: regions viewed more than the average of twelve excerpts. Illustration only.](/home/user/0001/deliverables/ch5_figures/heatmaps_moments_kpop.png)

*Table 1. Three consequences of the standardization thesis and the evidence from K-pop*

| Consequence | Observable | Result |
| 1. The whole | Index stable across three models; agreement with expert-validated human coding; contrast with indie | Supported (rho with coding 0.47; K-pop 0.846 vs indie 0.734) |
| 2. The part | Segment-level substitutability; belonging compared with indie; chorus positions | Supported at segment level (rho 0.38); indeterminate at chorus level |
| 2a. Skeleton and surface; not repetition | Codes at three index levels; second template at the low end; repetition vs index | Consistent with pseudo-individualization; no second template; standardization unrelated to repetition |
| 3. The reaction | Net gaze convergence, high vs low standardization | Indeterminate (0.24, CI −0.03 to 0.54); spatial concentration, not synchrony |

## 6. Discussion

### 6.1 A divided result

The product side of the thesis holds in this case; the reception side remains open. This division is not an accident of measurement. The product side concerns relations between objects that can be represented at scale and checked from several directions; the reception side passes through the weakest auxiliary assumption, the link between organized reception and gaze, and through a small number of products. A null or indeterminate result on the reception side is therefore uninformative about Adorno's claim in a way that a null result on the product side would not have been.

The divided result also tracks a tension inside Adorno. If the product hears for the listener, standardized products should organize reception more strongly; if standardized listening is distracted and inattentive, they might organize it less. The estimates point in the first direction but do not exclude the second. The finding that convergence is spatial rather than temporal sharpens what the first reading could mean. On a perceptual reading of the schematism passage, in a product whose form is closer to the shared scheme, part of "where to look" is fixed in the product before any personal interpretation, and the frame keeps viewers' gaze in a smaller region. That is a claim about the exploration of an image, not about understanding, evaluation or passivity, and it is all the data allow.

### 6.2 What pseudo-individualization does in an empirical reconstruction

Pseudo-individualization is usually cited as the reason Adorno cannot be tested. In this reconstruction it does the opposite: it generates specific predictions that could have failed. It predicts a fixed skeleton with a variable surface at the top of the distribution, which the coding found. It predicts that a rich surface is compatible with standardization, which the harmonic results illustrate. And in its strongest form, difference as a commodity, it predicts a second template at the low end, which the data did not find. A concept that predicts a relation between levels, and that could have been embarrassed by a second template, is not unfalsifiable. It becomes so only when it is used after the fact to explain away whatever is observed.

### 6.3 Standardization without repetition

The clearest substantive lesson is that the popular version of the formula charge, repetition and the catchy hook, misdescribes both K-pop and Adorno. Standardization in this corpus lies in a shared performance skeleton and a shared visual convention, not in repetition within products; a video can be internally varied and still close to the template, and indie songs are more internally uniform than K-pop songs. This is closer to Adorno's own concept, for which what is standard is the ready-made whole, than to the uses of his name in public debate.

### 6.4 The industry and the field

Adorno insisted that "industry" refers to the standardization of the thing itself and the rationalization of distribution, not necessarily to the production process, which may remain partly artisanal (Adorno, 1967/2001, p. 100). The analysis here measures the first of these and leaves the second to the literature on K-pop's training system, songwriting camps and integrated management (Lie, 2022; Parc & S. D. Kim, 2020). It cannot attribute the convention to industrial organization: budget, genre, gender composition and production organization differ together between K-pop and indie. What it shows is that the idol convention is not a property of every music video, and that it is a region videos gather around rather than a closed boundary, which is compatible both with Adorno and with fans' emphasis on diversity within K-pop (K. Yoon, 2017): there is diversity, but around a centre.

### 6.5 Limits of the reconstruction

The reconstruction tests three consequences, not the theory. It leaves aside the normative core of the concept, the work in which part and whole stand in a living relation, and the historical claim about how standards froze. It transfers to visual form a critique that Adorno developed for music; he wrote nothing about close-ups, camera movement or K-pop choreography, and the visual reconstruction is ours. The evidence comes from one purposive corpus, a small coded sample and eight K-pop excerpts in the behavioural study. The audio analysis found no association between audio and visual standardization within K-pop, so the "unity of the culture industry" across the layers of a product, at least in this simple form, was not observed.

## 7. Conclusion

Adorno's standardization thesis can be tested if it is broken into consequences and its auxiliary assumptions are stated. Doing so shows a divided picture in K-pop: a shared whole and interchangeable parts are visible in the products, the relation between skeleton and surface fits pseudo-individualization, and standardization turns out not to be repetition; standardized reaction remains indeterminate and appears, if at all, as a spatial organization of where viewers look. A reconstruction of this kind does not domesticate critical theory. It locates the points at which its claims about the culture industry describe a contemporary case, the points at which they remain open, and the points at which their popular versions are wrong.

## References

Adorno, T. W. (1941). On popular music (with the assistance of G. Simpson). *Studies in Philosophy and Social Science, 9*(1), 17–48.

Adorno, T. W. (1973). *Negative dialectics* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1966)

Adorno, T. W. (1976a). *Introduction to the sociology of music* (E. B. Ashton, Trans.). Seabury Press. (Original work published 1962)

Adorno, T. W. (1976b). Sociology and empirical research. In T. W. Adorno, H. Albert, R. Dahrendorf, J. Habermas, H. Pilot, & K. R. Popper, *The positivist dispute in German sociology* (G. Adey & D. Frisby, Trans., pp. 68–86). Heinemann. (Original work published 1969)

Adorno, T. W. (1997). *Aesthetic theory* (R. Hullot-Kentor, Trans.). University of Minnesota Press. (Original work published 1970)

Adorno, T. W. (1998). Scientific experiences of a European scholar in America. In *Critical models: Interventions and catchwords* (H. W. Pickford, Trans.; pp. 215–242). Columbia University Press. (Original work published 1969)

Adorno, T. W. (2001). Culture industry reconsidered (A. G. Rabinbach, Trans.). In J. M. Bernstein (Ed.), *The culture industry: Selected essays on mass culture* (pp. 98–106). Routledge. (Original work published 1967)

Adorno, T. W. (2002). On the fetish-character in music and the regression of listening (S. H. Gillespie, Trans.). In R. Leppert (Ed.), *Essays on music* (pp. 288–317). University of California Press. (Original work published 1938)

Adorno, T. W., Frenkel-Brunswik, E., Levinson, D. J., & Sanford, R. N. (1950). *The authoritarian personality*. Harper & Brothers.

Alimardani, M. H. (in preparation-a). Measuring standardization in K-pop music videos: A multi-model visual index, human coding, and a Korean indie reference corpus.

Alimardani, M. H. (in preparation-b). Does visual standardization concentrate the gaze? A preregistered webcam eye-tracking proof of concept with K-pop music videos.

Alimardani, M. H. (in preparation-c). Is the K-pop formula audible? Adorno's standardization in an open-source audio analysis of K-pop and Korean indie songs.

Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin, 52*(4), 281–302. https://doi.org/10.1037/h0040957

DiMaggio, P. (1977). Market structure, the creative process, and popular culture: Toward an organizational reinterpretation of mass-culture theory. *Journal of Popular Culture, 11*(2), 436–452. https://doi.org/10.1111/j.0022-3840.1977.00436.x

Gendron, B. (1986). Theodor Adorno meets the Cadillacs. In T. Modleski (Ed.), *Studies in entertainment: Critical approaches to mass culture* (pp. 18–36). Indiana University Press.

Hempel, C. G. (1966). *Philosophy of natural science*. Prentice-Hall.

Hesmondhalgh, D. (2022). Streaming's effects on music culture: Old anxieties and new simplifications. *Cultural Sociology, 16*(1), 3–24. https://doi.org/10.1177/17499755211019974

Horkheimer, M., & Adorno, T. W. (2002). *Dialectic of enlightenment: Philosophical fragments* (G. Schmid Noerr, Ed.; E. Jephcott, Trans.). Stanford University Press. (Original work published 1947)

Huron, D. (2006). *Sweet anticipation: Music and the psychology of expectation*. MIT Press.

Jin, D. Y. (2017). A critical interpretation of the cultural industries in the era of the New Korean Wave. In T.-J. Yoon & D. Y. Jin (Eds.), *The Korean Wave: Evolution, fandom, and transnationality* (pp. 43–64). Lexington Books.

Lazarsfeld, P. F. (1941). Remarks on administrative and critical communications research. *Studies in Philosophy and Social Science, 9*(1), 2–16.

Lie, J. (2015). *K-pop: Popular music, cultural amnesia, and economic innovation in South Korea*. University of California Press.

Lie, J. (2022). BTS, the highest stage of K-pop. In Y. Kim (Ed.), *The soft power of the Korean Wave: Parasite, BTS and drama* (pp. 118–128). Routledge.

Loschky, L. C., Larson, A. M., Magliano, J. P., & Smith, T. J. (2015). What would Jaws do? The tyranny of film and the relationship between gaze and higher-level narrative film comprehension. *PLOS ONE, 10*(11), Article e0142474. https://doi.org/10.1371/journal.pone.0142474

Meehl, P. E. (1990). Appraising and amending theories: The strategy of Lakatosian defense and two principles that warrant it. *Psychological Inquiry, 1*(2), 108–141. https://doi.org/10.1207/s15327965pli0102_1

Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist, 50*(9), 741–749. https://doi.org/10.1037/0003-066X.50.9.741

Orth, J. (2018). Audiences as detectives: Eye tracking and problem solving in screen mysteries. In T. Dwyer, C. Perkins, S. Redmond, & J. Sita (Eds.), *Seeing into screens: Eye tracking and the moving image* (pp. 154–172). Bloomsbury Academic.

Parc, J., & Kim, S. D. (2020). The digital transformation of the Korean music industry and the global emergence of K-pop. *Sustainability, 12*(18), Article 7790. https://doi.org/10.3390/su12187790

Pearce, M. T. (2018). Statistical learning and probabilistic prediction in music cognition: Mechanisms of stylistic enculturation. *Annals of the New York Academy of Sciences, 1423*(1), 378–395. https://doi.org/10.1111/nyas.13654

Peterson, R. A., & Berger, D. G. (1975). Cycles in symbol production: The case of popular music. *American Sociological Review, 40*(2), 158–173. https://doi.org/10.2307/2094343

Poldrack, R. A. (2006). Can cognitive processes be inferred from neuroimaging data? *Trends in Cognitive Sciences, 10*(2), 59–63. https://doi.org/10.1016/j.tics.2005.12.004

Reber, R., Schwarz, N., & Winkielman, P. (2004). Processing fluency and aesthetic pleasure: Is beauty in the perceiver's processing experience? *Personality and Social Psychology Review, 8*(4), 364–382. https://doi.org/10.1207/s15327957pspr0804_3

Smith, T. J. (2012). The attentional theory of cinematic continuity. *Projections, 6*(1), 1–27. https://doi.org/10.3167/proj.2012.060102

Yoon, K. (2017). Global imagination of K-pop: Pop music fans' lived experiences of cultural hybridity. *Popular Music and Society*. Advance online publication. https://doi.org/10.1080/03007766.2017.1292819
