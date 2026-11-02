# Translation brief: English edition of «اگر نان نبود»

## The job

You are translating one part of a Persian academic book into English. The book (about 43,000 words) is a scholarly monograph and textbook. It was built from an MA thesis (University of Tehran, 2024) and studies poverty, justice and social responsibility in the thought of Mohammad-Reza Hakimi, mainly as presented in the hadith compendium *al-Hayat*. Several translators work on different files at the same time. This brief and `LEXICON.md` keep the files consistent, so follow both exactly.

**Readers.** The readers are academically literate English speakers: graduate students and scholars in sociology of religion, political theory, development studies, Islamic studies and social ethics. They are not specialists in Shiʿi Islam. Islamic and Iranian terms, persons, texts and institutions they would not know must be explained in footnotes (see "Explanatory footnotes" below).

**Prose.** Write academic, precise, rigorous, firm and clear English. The authorial voice is assertive and argued, not hedging. Write as a careful English-speaking scholar would write the book, not as a word-for-word rendering of the Persian. Restructure Persian sentences into natural English syntax: split long chains, make subjects explicit, and resolve Persian parataxis into clear logical connectives. Do not inflate the register or turn plain statements into ornate ones.

## Fidelity rules (non-negotiable)

1. Translate everything. Do not drop, summarize or merge any paragraph, sentence, example, list item, table row, case study, box, question or footnote.
2. Add nothing to the argument. The only additions allowed are the explanatory footnotes defined below and, where unavoidable, a few words of clarification inside square brackets.
3. Keep every number, date, volume and page reference, verse reference, statistic and count exactly as it is. Convert Persian digits to Western digits.
4. Keep every `[Insert Reference: ...]` placeholder. Translate its content into English, keep the `[Insert Reference: ...]` wrapper exactly, and transliterate Persian author names in it (e.g. `[Insert Reference: Mojibian, 1390 SH; ...]`).
5. Keep the editorial notes and flags that are in the text, such as notes that a point is the thesis author's rather than Hakimi's, or that a source is missing from the thesis bibliography.
6. Keep the separation the book draws between Hakimi's views and the author's own analysis. Where the Persian says "Hakimi holds" or "in this book's reading", keep the same attribution.
7. If you think the source has an error, do not correct it silently. Translate it as it stands and list the issue in your final report.
8. Do not invent citations, sources, dates or facts, in the text or in footnotes.
9. Do not reproduce any published English translation of the Quran or of hadith. Make your own translation of every verse and report.

## Format

- **Input and output.** The input is Pandoc Markdown. Write the output as Pandoc Markdown with the same structure: the same headings and levels, block quotes, lists, bold, tables and footnotes.
- **YAML header.** Replace the Persian YAML header with:
  ```
  ---
  lang: en
  ---
  ```
- **Tables.** Keep pipe tables, and keep the relative lengths of the dashes in the separator row, because they set the column widths.
- **Footnote labels.** Keep every existing footnote label exactly, e.g. `[^f1-3]` or `[^nan]`. Keep the footnote definitions where they are in the file.
- **Fixed headings.** Use the headings fixed in `LEXICON.md` for parts, chapters and recurring sections, such as "Conceptual Context", "Case Study 1.1", "Analytical Box 1.1", "Chapter Summary", "Questions for Reflection" and "Summing Up".

## Quotations from the Quran and hadith

The Persian text usually gives the Arabic original, followed by a Persian translation. The English edition does the following:

- **Quran.** Give only your own English translation in double quotation marks, followed by the reference in the form (Q 35:15). Convert sura names to numbers using the table in `LEXICON.md`, and double-check every number. Do not reproduce the Arabic.
- **Hadith and other Arabic sayings.** Give only your own English translation in double quotation marks. Do not reproduce the Arabic script.
  - Translate from the Arabic, but follow the reading that the Persian translation and the surrounding argument give it. Where the Persian rendering is interpretive and the argument leans on it, follow the Persian sense.
  - Do not add or remove the ellipses that mark omissions.
- **Wording under discussion.** Where the text analyses a specific Arabic word or phrase (for example *qawam*, *faqr* versus *faqd*, or "hatta yulhiqahum bi'l-nas"), give it in italic transliteration with an English gloss.
- **Arabic script.** No Arabic or Persian script may remain anywhere in your output. The only exceptions are the transliterations described here, which are in Latin script.

## Citations and source footnotes

- **In-text citation of Hakimi.** `(حکیمی، ۱۳۹۵: ج ۴، ۶۱۵)` becomes `(Hakimi 1395 SH, 4:615)`. A range `۶۱۵ تا ۶۱۶` becomes `615–616`. Treat other in-text citations the same way, e.g. `(Javid 1391 SH, 85)`. Keep years in the Iranian solar calendar with "SH"; do not convert them.
- **Classical sources in footnotes.**
  - `«كافى»، ج ۸، ص ۲۱` becomes `*al-Kafi*, vol. 8, p. 21`.
  - `«نهج البلاغه»، ۱۱۶۶؛ «عبده»، ج ۳، ص ۱۹۲` becomes `*Nahj al-Balagha*, 1166; ʿAbduh ed., vol. 3, p. 192`.
  - `«بحار الانوار»، ۴۷: ۷۲` becomes `*Bihar al-Anwar*, 47:72`.
  - `«غرر الحكم»، ۳۳` becomes `*Ghurar al-Hikam*, 33`.
  - For any title not listed in `LEXICON.md`, use the same simplified transliteration.
- **Persian book titles in the text.** Give the transliteration in italics, with an English translation in parentheses on first mention, e.g. *Baray-e zendegi* (For Life).
- **Dates in running text.** Give the solar date with its Gregorian equivalent: "September 2024 (Shahrivar 1403 SH)".

## Transliteration

- Use one simplified system throughout: ʿ (U+02BF) for ʿayn and ʾ (U+02BE) for hamza, with no macrons and no underdots.
  - Arabic: *muwasat*, *takathur*, *ʿadl*, *mustadʿafun*, *Wasaʾil al-Shiʿa*.
  - Persian phrases follow Persian pronunciation: *jameʿe-ye menha-ye faqr*.
- Italicize technical terms and book titles. Do not italicize personal names, or terms that standard English treats as naturalized: Quran, hadith (plural hadiths), imam/Imam, zakat, hajj, sharia, ulama, Shiʿi, Shiʿism, Sunni, mosque.
- After its first explained occurrence, a term may appear either as its English rendering or as italic transliteration, but follow `LEXICON.md` for which one is primary.

## Punctuation and style

- **Spelling and register.** Use American spelling and Chicago-style conventions.
- **Quotation marks.**
  - Use double curly quotes “ ” for quotations, single curly quotes inside them, and ’ as the apostrophe.
  - Persian « » marks one of three things:
    - a direct quotation: use “ ”;
    - a special term on first use: use italics for a transliterated term, or “ ” for an English coinage;
    - a book title: use italics.
- **Dashes.** Never use an em dash (—) or an en dash (–) as sentence punctuation. Use commas, colons, semicolons or parentheses instead. The en dash is allowed only in number ranges (615–616). Do not hyphenate inside sentences to join clauses.
- **Bold.** Keep the bold that is in the source and add none. Do not over-use quotation marks.
- **Words and phrases to avoid.** Avoid these AI-sounding clichés and fillers:
  - delve, tapestry, intricate, multifaceted, nuanced, landscape, navigate, underscore, pivotal, crucial, robust, holistic;
  - "it is worth noting", "it is important to note", "in today's world", "plays a vital role", "a testament to", "not only ... but also" as a reflex;
  - stacked "moreover" or "furthermore".
- **Padding and hedging.** Avoid rule-of-three padding and excessive hedging. Where the Persian is assertive, the English is assertive.
- **Pronouns.** Translate Hakimi's "انسان" as "human beings", "people" or "a person", choosing as English requires. Use gender-neutral English where the source is gender-neutral. Keep "brotherhood" (*ukhuwwa*) as the established rendering of the religious concept.

## Explanatory footnotes (glosses)

**What gets a gloss.** Explain an Islamic, Arabic, Shiʿi or Iranian term, person, text, institution or event at its first occurrence in the whole book. Each item is glossed once in the book.

`LEXICON.md` lists the items and the file where each first appears.

- Gloss only the items whose "Gloss in" file is the file you are translating.
- Do not gloss items assigned to other files. Use their fixed rendering without a note.
- If your file contains an unfamiliar item that is not in the lexicon, gloss it at its first occurrence in your file and list it in your report, so duplicates can be removed later.

**Label.** Use `[^g-slug]`, with a lowercase ASCII slug (`[^g-zakat]`, `[^g-nahj-al-balagha]`). Place the definition right after the paragraph in which it is first referenced.

**If the first occurrence is inside a source footnote** (for example *al-Kafi* in a reference), do not create a note on a note. Append a short explanatory sentence to that footnote instead.

**Content.** One to three sentences, neutral and scholarly. Say:

- what the term means;
- its form in Arabic or Persian, transliterated;
- its standing in Islamic thought or law;
- where relevant, how this book uses it.

Use only uncontested general knowledge. Do not attribute positions to Hakimi beyond what the book itself says. Do not cite sources in glosses.

**Example.** `[^g-zakat]: The obligatory alms prescribed in Islamic law, levied at fixed rates on specified kinds of wealth above a minimum threshold (*nisab*) and paid to the categories of recipients named in Q 9:60. It is one of the core ritual obligations of Islam.`

## Your final report (in your reply, not in the file)

Return a short report with:

1. the output file path(s);
2. the glosses you added that are not in `LEXICON.md`;
3. any suspected errors or problems in the source;
4. any place where you were unsure of the meaning.
