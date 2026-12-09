# I'd like / I would like / would like — printed wording (round 1)

Access date for every source below: 2026-12-09.

Scope kept to this run: British Council LearnEnglish grammar pages, Cambridge Grammar at dictionary.cambridge.org/grammar, and the EAQUALS–British Council Core Inventory PDF plus the A1 poster. No coursebook. No Council of Europe page was opened. No lesson file in the workspace was opened.

Apostrophe: in the two PDFs, the contraction in I’d is U+2019 (right single quotation mark). Quotes below use that character when it was in the PDF. Web-page quotes are copied as the fetched text returned them.

Italic check: `pdftotext -layout` does not mark italic versus upright. For the PDFs, upright versus italic is the embedded font name on the text span (`BritishCouncilSans-Light` versus `BritishCouncilSans-LightItalic`). Item numbers in Appendix E are arabic, not roman numerals.

## Sources opened

1. Publisher: Cambridge University Press, Cambridge Dictionary. Title: Would like (Grammar). URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like. Publication date: none printed on the page fetched. Accessed: 2026-12-09.

2. Publisher: British Council, LearnEnglish. Title: 'will' and 'would'. URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/will-would. Publication date: none printed on the grammar explanation. Comment timestamps under the explanation were not treated as the page’s publication date. Accessed: 2026-12-09.

3. Publisher: British Council, LearnEnglish. Title: 'to'-infinitives. URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/infinitives. Publication date: none printed on the page fetched. Accessed: 2026-12-09.

4. Publisher: British Council / EAQUALS. Title printed on page 1: “British Council – EAQUALS Core Inventory for General English”. Title printed on page 2: “A Core Inventory for General English”. Authors printed: Brian North, Angeles Ortega and Susan Sheehan. ISBN printed: 978-086355-653-1. URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf. Local file: `imports/EAQUALS_British_Council_Core_Curriculum_April2011.pdf`, with `pdftotext -layout` output `EAQUALS_British_Council_Core_Curriculum_April2011.txt`. The title page that was extracted prints no calendar date. PDF document info CreationDate: D:20101103110438Z. The publisher URL filename contains April2011. Accessed: 2026-12-09.

5. Publisher: British Council / EAQUALS. File name: Core-Inventory-Posters-2018-update.pdf. Printed header on page 1 of the extract: “level A1”. URL: https://www.eaquals.org/wp-content/uploads/Core-Inventory-Posters-2018-update.pdf. Local file: `imports/Core-Inventory-Posters-2018-update.pdf`, with `pdftotext -layout` output `Core-Inventory-Posters-2018-update.txt`. PDF document info CreationDate: D:20110401154608+01'00'. PDF document info ModDate: D:20180831101148+01'00'. The words “2018 update” are in the filename. They were not found as a printed line on the A1 poster page. Accessed: 2026-12-09.

What was not opened, or not used as evidence:

- No Council of Europe / CEFR page was opened, so none is cited.
- These Cambridge URLs appeared only as search snippets and were not fetched: https://dictionary.cambridge.org/grammar/british-grammar/like and https://dictionary.cambridge.org/us/grammar/british-grammar/word-patterns-would-like. They are leads, not sources.
- The Cambridge English Dictionary entry https://dictionary.cambridge.org/us/dictionary/english/would-like is not under `/grammar`. It was not opened. A search snippet showed A1 labels there. Those labels are not used below.
- The first download attempt to eaquals.org returned HTTP 403. A second download of both PDFs succeeded. `pdftotext` was not on PATH at the start of the run. After poppler was installed, `pdftotext -layout` was run on both files.
- LearnEnglish A1–A2 grammar index search results did not return a lesson whose title was I’d like or would like. The LearnEnglish pages that do print the forms are the two grammar-reference pages above.

## Findings

### Cambridge Grammar, Would like

{claim: The Cambridge Grammar page “Would like” says would like or ’d like is used to say politely what we want, especially for offers and requests., exact quote: "We use would like or ’ d like to say politely what we want, especially when making offers and requests:", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

The fetched markdown has a space in “’ d like”. Example sentences on the same fetch are returned without a space inside the contraction (I’d, She’d).

{claim: The same page prints a Would you like + noun example., exact quote: "Would you like a biscuit with your coffee?", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same page prints She’d like + a noun phrase, with please. It does not print the words “I would like”., exact quote: "Can you order for Ellie? She’d like the Margarita pizza, please.", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same page states that verbs after would like are in the to-infinitive, and prints two examples., exact quote: "Verbs that follow would like are in the to-infinitive form:" / "Would you like to listen to that again?" / "I’d like to get a return ticket for tomorrow.", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same page contrasts Do you like with Would you like for general preference versus an offer, and Do you like dancing with Would you like to dance as an invitation. No CEFR level is printed beside these lines., exact quote: "We use Do you like …? to ask about preferences in general. We don’t use Do you like …? to make offers or requests." Table cells: "Do you like rice?" / "Would you like some rice?" / "Do you like dancing?" / "Would you like to dance?" and the glosses "asks about likes and dislikes in general" / "offers some rice" / "asks about likes and dislikes in general" / "invites you to dance", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same page prints I’d like to have + -ed for a missed past., exact quote: "We use would like to have + -ed form when talking about things in the past that we have missed:" / "I’d like to have watched the football but I had to go out. (I wanted to watch the football, but I didn’t.)", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same page prints I’d like to as a short answer to an offer or invitation., exact quote: "We can use I’d like to as a short answer to an offer or invitation:" / "A:" / "You must have dinner with us." / "B:" / "Yes, I’d like to." / "A:" / "Good. Is Sunday night any good?", source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: No CEFR level label is printed on this Cambridge Grammar page., exact quote: none. The fetched page has no A1, beginner, or other level label., source URL: https://dictionary.cambridge.org/grammar/british-grammar/would-like, publisher: Cambridge University Press / Cambridge Dictionary, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: level-label}

### British Council LearnEnglish, 'will' and 'would'

{claim: The page labels the opening will/would section beginner, and says would is used for politeness among other uses., exact quote: "Level: beginner" / "would is the past tense form of will. Because it is a past tense, it is used:" / "for politeness.", source URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/will-would, publisher: British Council LearnEnglish, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: level-label}

{claim: Later on the same page, a section is again labelled beginner and prints would you like for offers and invitations., exact quote: "Level: beginner" / "Expressions with would" / "would you like ..., would you like to ... for offers and invitations:" / "Would you like another drink? Would you like to come round tomorrow?", source URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/will-would, publisher: British Council LearnEnglish, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: Under that same beginner heading, the page prints the full form I would like beside I’d like, then two example sentences., exact quote: "I would like …, I'd like … (you)(to) ... to say what we want or what we want to do:" / "I'd like that one, please. I'd like to go home now.", source URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/will-would, publisher: British Council LearnEnglish, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

The level label “Level: intermediate” also appears on this page, above “Hypotheses and conditionals”, before the second “Level: beginner” that introduces “Expressions with would”. The I’d like examples sit under the second beginner label, not under the intermediate label.

### British Council LearnEnglish, 'to'-infinitives

{claim: Under a beginner label, would like/love is listed among verbs followed by a to-infinitive. The example sentences printed in that section are not I’d like sentences., exact quote: "Level: beginner" / "Verbs with to- infinitives" / "We use the to-infinitive after certain verbs (verbs followed by to- infinitive), particularly verbs of thinking and feeling:" / table cell "would like/love" / "They decided to start a business together. Remember to turn the lights off.", source URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/infinitives, publisher: British Council LearnEnglish, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: The same beginner section lists would like/love and would prefer among verbs that take a direct object and then a to-infinitive., exact quote: "Some verbs are followed by a direct object and then the to- infinitive:" / table cell "would like/love would prefer" / "He encouraged his friends to vote for him. Remind me to give Julia a call.", source URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/infinitives, publisher: British Council LearnEnglish, pub_date: not printed, accessed: 2026-12-09, confidence: high, class: printed-wording}

### Core Inventory PDF — A1 header

Page header that governs item 85: in Appendix E the extract prints “Appendix E Exponents for Language Content”, then “Content given in italics was considered less “core” in the analysis”, then “A1”. Item 85 is in that A1 block. The next level word, “A2”, begins a later block. `pdftotext -layout` places “A1” at the appendix opening and places item 85 on the following spread (printed pages 44 and 45 in the reading-order extract). Font evidence below is from the text spans on that A1 block.

{claim: Appendix E, still under the A1 label, item 85 is “I’d like”, and the two example sentences are upright, not the italic face., exact quote: "85 I’d like" / "I’d like a cup of coffee." / "I’d like to go home." Nearby next item: "86 Verb + -ing like/hate/love" / "I love swimming." / "I don’t like waiting for buses." / "I hate being late." / "I like sitting in the sun and doing nothing.", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z; URL filename April2011, accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on “85 I’d like”: BritishCouncilSans-Regular. Font on “I’d like a cup of coffee.” and “I’d like to go home.”: BritishCouncilSans-Light. That is upright, not BritishCouncilSans-LightItalic. `pdftotext` reproduces the wording and does not show the font.

{claim: The same file says less-core exponents in Appendix E are printed in italics. This note is in the same PDF as item 85., exact quote: "Other points common to different sources that were considered significant were retained as “less core;” these points are shown in italics in the lists of exponents in Appendix E." Also: "In Appendix E, less core points are given in italics." Also, immediately before the A1 label in Appendix E: "Content given in italics was considered less “core” in the analysis", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: printed-wording}

{claim: Under the same A1 appendix label, but under other item numbers, two I’d like sentences are in the italic face., exact quote: "134 Articles" / "135 Definite, indefinite" / "I’d like an apple juice, please." / "140 Determiners" / "141 Basic (e.g. any, some, a lot of)" / "I’d like some vegetables, please.", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on the spans “I’d like an apple juice, please” and “I’d like some vegetables, please”: BritishCouncilSans-LightItalic. These are not item 85. The page header is still A1. The following block is headed A2.

{claim: In the inventory grid, the A1 column contains the label “I’d like”. The A2 column contains a would like label. Column was checked by horizontal position: the “A1” header and the “I’d like” line share the same x position; “A2” and “want-would like” share a different x position., exact quote: "A1" / "I’d like" / "A2" / "Verb + ing/infinitive: like/" / "want-would like", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: level-label}

{claim: The A1 holiday scenario prints the two item-85 sentences joined by a slash, under the competence label I’d like., exact quote: "SCENARIO: ON HOLIDAY A1" / "LEVEL A1 COMPETENCES" / "I’d like a cup of coffee/I’d like to go home" / competence cell "I’d like", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on “I’d like a cup of coffee/I’d like to go home”: BritishCouncilSans-Light (upright). The line has a slash and, in the extract, no full stops.

### Core Inventory PDF — other page headers (not the A1 item)

These are in the same download. The page or section header is not A1. They are recorded so they are not read as the A1 item.

{claim: Under the A2 header, item 15 Invitations prints a Would you like to-infinitive sentence in the italic face., exact quote: "A2" / "15 Invitations" / "Would you like to come to my party?" / "Do you fancy going to the club tonight?", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on “Would you like to come to my party?”: BritishCouncilSans-LightItalic.

{claim: Still before the B1 header, A2 item 86b prints Would you like + to-infinitive in the upright face, and item 122 prints Would you like + noun., exact quote: "86b Verb + -ing/infinitive" / "(like / want - would like" / "Would you like to go to the cinema?" / "122Countable and uncountable," / "much and many" / "Would you like a piece of cake/cup" / "of tea?", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on the spans “Would you like to go to the cinema?” and “Would you like a piece of cake/cup”: BritishCouncilSans-Light (upright). The cake sentence is broken across lines in the extract as “Would you like a piece of cake/cup” then “of tea?”.

{claim: “I would like milk in my tea.” is printed in Appendix E after the section label B1 and before the section label B2. The top of that PDF page shows printed page numbers 57 and 56, not the word B1. Item heading above the sentence is articles, not I’d like., exact quote: "134 Articles" / "138 With countable and uncountable" / "nouns" / "I would like milk in my tea.", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high for the sentence, medium for calling the page header B1, class: printed-wording}

Font: BritishCouncilSans-Light (upright).

{claim: Two further “I would like” sentences are printed after the section label B2 and before the section label C1., exact quote: "I would like to tell you more. However," / "that is as much as I am allowed to reveal" / "at this time." and "53 Discourse markers to structure formal" / "speech" / "To begin, I would like to introduce" / "my colleagues.", source URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf, publisher: British Council / EAQUALS, pub_date: no calendar date printed on the title page; PDF CreationDate D:20101103110438Z, accessed: 2026-12-09, confidence: high for the sentences, medium for calling the page header B2, class: printed-wording}

Font on both “I would like” spans: BritishCouncilSans-Light (upright).

The acknowledgement line “The British Council and EAQUALS would like to thank the following” is on an early page of the same PDF. It is not an exponent of the grammar item.

### A1 poster

{claim: The poster page headed “level A1” lists I’d like as a grammar objective and prints one example sentence in upright type., exact quote: "level A1" / "be able to do by the end of your A1 level course." / "I’d like" / "I’d like a cup of coffee." / also on that page "I like sitting in the sun and doing nothing." and "I don’t like fish.", source URL: https://www.eaquals.org/wp-content/uploads/Core-Inventory-Posters-2018-update.pdf, publisher: British Council / EAQUALS, pub_date: printed header “level A1”; PDF CreationDate D:20110401154608+01'00'; PDF ModDate D:20180831101148+01'00', accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on “I’d like” and “I’d like a cup of coffee.”: BritishCouncilSans-Light (upright). “I don’t like fish.” is on the same A1 page. It is I don’t like, not a negative of I’d like.

{claim: The next poster page is headed level A2 and prints a Would you like example. It is not the A1 page., exact quote: "level A2" / "Verb + ing/infinitive: like/want-would like" / "Would you like a piece of cake / cup of tea?", source URL: https://www.eaquals.org/wp-content/uploads/Core-Inventory-Posters-2018-update.pdf, publisher: British Council / EAQUALS, pub_date: PDF CreationDate D:20110401154608+01'00'; PDF ModDate D:20180831101148+01'00', accessed: 2026-12-09, confidence: high, class: printed-wording}

Font on “Would you like a piece of cake / cup of tea?”: BritishCouncilSans-Light (upright). The A2 line has spaces around the slash. The inventory A2 line is “Would you like a piece of cake/cup of tea?” without those spaces.

## Target sentences

Checked only on the pages opened above.

- I’d like a cup of coffee. FOUND verbatim on the Core Inventory A1 appendix, item 85, upright (BritishCouncilSans-Light), and on the poster page headed “level A1”, upright. FOUND with this difference on the inventory scenario page headed “SCENARIO: ON HOLIDAY A1”: “I’d like a cup of coffee/I’d like to go home” (slash, no full stop in the extract). NOT FOUND on the Cambridge “Would like” page. NOT FOUND on the LearnEnglish pages “'will' and 'would'” and “'to'-infinitives”.

- I’d like to go home. FOUND verbatim on the Core Inventory A1 appendix, item 85, upright, immediately after “I’d like a cup of coffee.” FOUND with this difference on the A1 scenario page, joined by a slash as above. NOT FOUND on the A1 poster (that page has “I’d like a cup of coffee.” and does not have “I’d like to go home.”). NOT FOUND on the Cambridge page. NOT FOUND on the two LearnEnglish pages.

- I’d like to go home now. FOUND verbatim on LearnEnglish “'will' and 'would'”, under the second “Level: beginner” heading: “I'd like that one, please. I'd like to go home now.” NOT FOUND on the Cambridge page. NOT FOUND on the A1 inventory item 85 (that item stops at “I’d like to go home.”). NOT FOUND on the A1 poster.

- I’d like that one, please. FOUND verbatim on LearnEnglish “'will' and 'would'”, same beginner example line as above. NOT FOUND on the Cambridge page. NOT FOUND in the A1 inventory item 85. NOT FOUND on the A1 poster.

- I would like (the full form beside the contraction). FOUND on LearnEnglish “'will' and 'would'”: “I would like …, I'd like … (you)(to) ... to say what we want or what we want to do:”. FOUND with this difference on Cambridge: the page prints “would like or ’ d like”, not the three words “I would like”. FOUND with this difference in the Core Inventory, not under the A1 header: “I would like milk in my tea.”, “I would like to tell you more. However,”, and “To begin, I would like to introduce my colleagues.” The A1 item 85 lines use I’d like, not I would like. NOT FOUND as “I would like” on the A1 poster.

- would like + to-infinitive. FOUND on Cambridge as a stated pattern: “Verbs that follow would like are in the to-infinitive form:” with “I’d like to get a return ticket for tomorrow.” FOUND on LearnEnglish “'to'-infinitives”, level beginner, as the table entry “would like/love” under verbs followed by a to-infinitive, without an I’d like example sentence. FOUND on LearnEnglish “'will' and 'would'” as “would you like to ...” and “I'd like to go home now.” FOUND under the inventory A2 header, not the A1 item: “86b Verb + -ing/infinitive (like / want - would like” and “Would you like to go to the cinema?”. The A1 item 85 sentence “I’d like to go home.” is a to-infinitive example, and the item label printed there is “I’d like”, not “would like + to-infinitive”.

- I’d like + a noun. NOT FOUND as that pattern label on any page opened. Sentences that were printed: “I’d like a cup of coffee.” (inventory A1 item 85; A1 poster); “I'd like that one, please.” (LearnEnglish, beginner); “Would you like a biscuit with your coffee?” and “She’d like the Margarita pizza, please.” (Cambridge); “I’d like an apple juice, please.” and “I’d like some vegetables, please.” (inventory A1 appendix, items 135 and 141, italic face).

- Politeness / requests / invitations wording. FOUND on Cambridge: “to say politely what we want, especially when making offers and requests”. FOUND on LearnEnglish “'will' and 'would'”: would is listed “for politeness” under the first beginner heading; under the later beginner heading, “would you like ..., would you like to ... for offers and invitations”. The I’d like bullet on that page says “to say what we want or what we want to do”, not the word polite. FOUND under the inventory A2 header, item 15: “Invitations” / “Would you like to come to my party?”. The A1 item 85 block does not print the words polite, request, or invitation next to I’d like. Inventory A2 item 12 “Requests” prints “Can you give me that book, please?” and “Could I have a glass of milk, please?”. It does not print I’d like.

- Would you like … examples the same pages print. Cambridge, no level printed: “Would you like a biscuit with your coffee?”; “Would you like to listen to that again?”; “Would you like some rice?”; “Would you like to dance?”. LearnEnglish “'will' and 'would'”, under “Level: beginner”: “Would you like another drink? Would you like to come round tomorrow?”. A1 inventory item 85 and the A1 poster: NOT FOUND. Other headers in the same inventory PDF: A2 “Would you like to come to my party?” (italic face); A2 “Would you like to go to the cinema?” (upright); A2 “Would you like a piece of cake/cup of tea?” (upright). A2 poster, header “level A2”: “Would you like a piece of cake / cup of tea?” (upright).

- Any negative of I’d like. NOT FOUND on the pages opened. No “I wouldn’t like”, “I would not like”, or “I wouldn’t like to” was found. Nearby negatives that are not negatives of I’d like: LearnEnglish, same beginner section, under I’d rather: “I don't want another drink. I'd rather go home.” Inventory A1 item 86: “I don’t like waiting for buses.” A1 poster: “I don’t like fish.”

- Short answer I’d like to. FOUND on Cambridge: “We can use I’d like to as a short answer to an offer or invitation:” and “Yes, I’d like to.” NOT FOUND on the two LearnEnglish pages opened. NOT FOUND under inventory A1 item 85. NOT FOUND on the A1 poster.

## Leads worth a second round

- Fetch https://dictionary.cambridge.org/grammar/british-grammar/like. A search snippet showed a section “Would like in offers and requests” with “Would you like another coffee?”, “Would you like to watch a DVD?”, and “I’d like a cheese burger and fries please.” The page was not opened, so those sentences are not findings.
- Fetch https://dictionary.cambridge.org/grammar/british-grammar/word-patterns-would-like. A snippet showed “I would like to recommend a restaurant for our meeting.” The page was not opened.
- The Cambridge dictionary entry for “would like” (not the /grammar path) showed A1 in a snippet, including “I'd like to go to Moscow.” and “I'd like one of the round loaves, please.” It was not opened, and it is not the grammar section named in the brief.
- LearnEnglish Teens grammar was not opened. A dedicated beginner lesson titled I’d like was not found in the LearnEnglish grammar-index search results this run.
- https://www.teachingenglish.org.uk/sites/teacheng/files/core_inventory_posters_2.pdf appeared in search results and was not downloaded. The poster actually read is the eaquals.org 2018-update file.
- The eaquals.org HTML page https://www.eaquals.org/resources/the-core-inventory-for-general-english/ was not opened. A search snippet gave “Last updated on July 1st, 2024” and file-modified dates. Those dates are not treated as printed in the PDFs.

## What was looked for and not found

- A Council of Europe page that prints I’d like or would like. None was opened.
- A printed calendar publication date on the Cambridge Grammar page or on the two LearnEnglish grammar pages.
- A calendar date printed on the Core Inventory title page. The PDF info dictionary has CreationDate D:20101103110438Z. The URL filename contains April2011.
- The exact strings “I’d like a cup of coffee.”, “I’d like to go home.”, and “I’d like to go home now.” all three together on one publisher page. Item 85 has the first two, without “now”. LearnEnglish beginner has “I'd like to go home now.” and “I'd like that one, please.”, and does not have the coffee sentence.
- A negative form of I’d like on any page opened.
- The short answer “I’d like to” on any page except the Cambridge “Would like” grammar page.
- A CEFR level printed on the Cambridge “Would like” grammar page.
- “I would like” under the Core Inventory A1 header. The full form appears later in the same PDF, after the B1 and B2 section labels, in other items.
