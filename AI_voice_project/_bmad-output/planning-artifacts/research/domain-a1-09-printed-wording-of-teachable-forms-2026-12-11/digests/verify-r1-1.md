# Verify r1-1 — printed wording of teachable forms

Access date: 2026-12-11.
Verifier opened the publisher pages in this run. No local lesson files were opened.
Every quote below was taken from a page fetched on 2026-12-11.

## 1. EAQUALS / British Council Core Inventory

URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf

HTTP: 200. Content-Type: application/pdf. Size: 814995 bytes. 37 pages.

The line “They lived there for ten years.” is on PDF page 23 of 37 (a landscape two-page spread). Printed folio 44 is the left page and printed folio 45 is the right page. The line is at the top of the right-hand column of printed page 45. Its text span is roman BritishCouncilSans-Light, not italic. Apostrophes elsewhere on that column are U+2019; this sentence has no apostrophe.

### pdftotext -layout: 25 lines before and 15 after

`pdftotext -layout` interleaves the four columns of the spread, so these lines are not one column. Line 1461 is the match. Lines 1436–1458 are the end of the previous spread (printed pages 42–43).

```
  1436|                                                   n Go to the end of the street and                              n We are from South America.
  1437|     Leisure activities
  1438|     Education
  1439|                                                       turn right.                                                n No I’m not tired.
  1440|     Film                                          n Where is the supermarket?                                    n France is a wonderful country.
  1441|     Books and literature                              It’s straight ahead.
  1442|                                                                                                                  n I am a psychology student.
  1443|     News, lifestyles and current affairs
  1444|                                                   7 Greetings
  1445|     Media                                                                                                        n Are you French? No I’m not.
  1446|                                                   n Hi John, how are you today?
  1447|     Arts
  1448|                                                                                                                  57 Have got (British)
  1449|     Scientific development                        n Good evening, Mr Jones.
  1450|                                                                                                                  n Have you got any money?
  1451|     Technical and legal language
  1452|                                                   n This is Mary. Pleased to meet you.                           n I’ve got all of his CDs
  1453|                                                                                                                  n We’ve got lots of time.
  1454|
  1455|
  1456|
  1457|
  1458|42                                                                                                                                                                 43
  1459|
  1460|     58 Imperatives (+/-)                        73 Future                                        124 Pronouns                                   n It starts at 6 o’clock.
>>1461|     n Sit down, please.                         74 Going to                                      125 Simple personal                            n They lived there for ten years.
  1462|     n Go away!                                  n We are going to make a pizza this              n I bought a dictionary.                       n My sister is coming on Tuesday.
  1463|                                                    evening.                                      n They live in Newcastle.
  1464|     n Don’t talk to the driver.
  1465|                                                                                                                                                 134 Articles
  1466|                                                 n They’re going to visit London tomorrow.        n Sorry, I dropped it..
  1467|     n Don’t spend too much money.
  1468|                                                                                                                                                 135 Definite, indefinite
  1469|                                                 n Are you going to study this weekend?           126 Possessives
  1470|     59 Questions                                                                                                                                n She has a dog, but I don’t have a pet.
  1471|                                                 85 I’d like                                      127 Possessive adjectives
  1472|     60 Questions                                                                                                                                n I’d like an apple juice, please.
  1473|                                                 n I’d like a cup of coffee.                      n This is my seat.
  1474|     n Is she from Egypt?                                                                                                                        n Your jacket is on the chair.
  1475|                                                 n I’d like to go home.                           n Is this your pen?
  1476|     n Do you like dancing?                                                                                                                      n I live by the sea.
```

### Same column

In the same column, the only line above “They lived there for ten years.” is an example, not a heading:

- It starts at 6 o’clock.

There is no section heading above that line in the same column. The next heading in the same column is below the line: **134 Articles** (bold). The example between the ten-years line and that heading is “My sister is coming on Tuesday.”

### Is the ten-years line under 133a?

Reading order on printed page 45 goes down the left column, then continues at the top of the right column. The left column ends with section 133a for time, and the right column continues its examples. The ten-years line is under **133a Prepositions of time, including in/on/at**. It is not under **133a Prepositions of place**, and it is not under **134 Articles**.

Two different headings are numbered 133a. Both are roman.

133a Prepositions of place

- Our shop is on the High Street.
- They live in Reading.

133a Prepositions of time, including
in/on/at

- I’ll see you in December.
- It starts at 6 o’clock.
- They lived there for ten years.
- My sister is coming on Tuesday.

“I’ll” and “o’clock” use U+2019. The heading span is “133a Prepositions of time, including” with the words “in/on/at” on the next line.

### A1 section 60 Questions

Level check: PDF page 22 ends with the Appendix E legend and the heading “A1”. PDF page 24 begins with the heading “A2”. PDF page 23, which holds these sections, is inside A1. Each example is preceded by a ZapfDingbatsITC bullet whose character code extracts as “n”.

The group heading “59 Questions” sits immediately above section 60 and has no examples of its own. Section 60 ends before “63 Present”.

60 Questions

- Is she from Egypt?
- Do you like dancing?
- What is your name?
- Why are we waiting?
- What time is it?
- How much does it cost?
- When did you arrive?

### A1 section 67 Past simple

The group heading “66 Past” sits immediately above section 67. The example “It’s raining again.” belongs to the previous present-continuous section, not to 67. Section 67 ends before “68 Past simple (to be)”.

67 Past simple

- After the meal we went to a club.
- She fell and broke her leg.
- I lived in Paris for 6 months.

These headings and examples are roman, not italic.

A later spread reuses numbers at other levels. PDF page 25, after A2 has begun, has its own “60 Questions”. PDF page 28, under B1, has “67 Simple past”, not “67 Past simple”. The quotes above are the A1 sections.

### Italics legend

The legend printed on the exponent list, PDF page 22, immediately before the A1 heading:

> Content given in italics was considered less “core” in the analysis

The quotation marks around “core” are U+201C and U+201D.

Two earlier sentences state the same convention:

PDF page 5:

> Other points common to different sources that were considered significant were retained as “less core;” these points are shown in italics in the lists of exponents in Appendix E.

PDF page 10:

> In Appendix E, less core points are given in italics.

A different italics sentence, on PDF page 12, does not govern the exponent lists:

> Italics in the text below represents direct citation of CEFR descriptors.

What matched: the ten-years sentence; two 133a headings; the ten-years line continues 133a Prepositions of time, including in/on/at; A1 “60 Questions” and A1 “67 Past simple” with the examples above; the Appendix E italics legend.

What did not: no section heading sits above the ten-years line in the same column. The line is not under 133a Prepositions of place. The line is not italic. The page-12 italics sentence is a CEFR-descriptor citation note, not the core/less-core legend.

## 2. Cambridge past simple

URL: https://dictionary.cambridge.org/grammar/british-grammar/past-simple

Opened in the browser on 2026-12-11. Title: “Past simple ( I worked ) - Grammar - Cambridge Dictionary”. Quotes are DOM innerText. A direct curl from this environment received HTTP 403 from Cloudflare; the browser page loaded.

### Regular form

Heading: Past simple: form

> For regular verbs, we add -ed to the base form of the verb (work–worked) or -d if the verb already ends in e (move–moved).

The hyphens in “-ed” and “-d” are U+002D. The dashes in “work–worked” and “move–moved” are U+2013, with no spaces. “ed”, “work”, “worked”, “d”, “move”, and “moved” are italic in the HTML; “(full form)” / “(short form)” labels below are not.

### Form table, cell by cell

HTML cells that exist. A rowspan cell is listed on the row where it starts and is not repeated as an empty cell.

Row 1:

- “+” (rowspan 1, colspan 1)
- “I, she, he, it, you, we, they” (rowspan 1, colspan 1)
- “worked.” (rowspan 1, colspan 2)

Row 2:

- “−” U+2212 MINUS SIGN (rowspan 2, colspan 1)
- “I, she, he, it, you, we, they” (rowspan 1, colspan 1)
- “(full form) did not” (rowspan 1, colspan 1). In the HTML, “(full form)” is one paragraph and italic “did not” is the next paragraph, in the same cell.
- “work.” (rowspan 2, colspan 1)

Row 3, the short-form didn’t row. It has no cell of its own for “work.” That word is the rowspan from row 2.

- “I, she, he, it, you, we, they” (rowspan 1, colspan 1)
- “(short form) didn’t” (rowspan 1, colspan 1). Apostrophe is U+2019.

Row 4:

- “? +” (rowspan 1, colspan 1)
- “Did I, she, he, it, you, we, they” (rowspan 1, colspan 2)
- “work?” (rowspan 1, colspan 1)

Row 5:

- “? –” (rowspan 2, colspan 1). The dash is U+2013 EN DASH.
- “(full form) Did I, she, he, it, you, we, they not” (rowspan 1, colspan 2)
- “work?” (rowspan 2, colspan 1)

Row 6, the Didn’t question row. It has no cell of its own for “work?” That word is the rowspan from row 5.

- “(short form) Didn’t I, she, he, it, you, we, they” (rowspan 1, colspan 2). Apostrophe is U+2019.

### Does any sentence say the past does not add -s?

No. A search of the page text for “add -s”, “adds -s”, “does not add”, “do not add”, “don’t add”, “no -s”, “-s to”, and “third person” found no matches, and no line matched “-s” or “third person singular”.

### “He fell off his bike”

Present, but not as a sentence by itself. Heading (h3): Single or habitual events or states. That heading is under h2 “Past simple: uses”. The row label is “Events that happened once”. The sentence in that row is:

> He fell off his bike and his friends took him to a doctor.

The same row also contains “She ran out and she phoned my brother.”

### “I read that book last year”

Present. Heading (h2): Past simple: irregular verbs. It is the example cell of the irregular-verb row whose first cell is “read”:

> I read that book last year. (/red/)

The pronunciation note is “(/red/)” in that same cell. No non-ASCII characters in that cell.

### “Did you watch that film yesterday?”

Present. Heading (h3): Definite time in the past. The time-marker sentence immediately above the example is:

> We use the past simple to talk about definite time in the past (often we specify when something happened, e.g. yesterday, three weeks ago, last year, when I was young):

Then:

> Did you watch that film yesterday?

The next examples under the same heading are “He left at the end of November.” and “When they were young, they hated meat.”

### Irregular table

The irregular table’s verb column is: be, begin, come, do, eat, fly, have, know, read, sing, tell, wake, write.

In that table: go no, went no, break no, broke no, take no, took no, fall no, fell no, read yes.

“fell” and “took” occur only in the uses example “He fell off his bike and his friends took him to a doctor.”, which is not the irregular table.

What matched: the work/move regular-form sentence; the full form table, including the short-form didn’t row and the Didn’t question row; “He fell off his bike…” under Single or habitual events or states; “I read that book last year. (/red/)” in the irregular table; “Did you watch that film yesterday?” under Definite time in the past, with the time-marker list above it; read in the irregular table.

What did not: no sentence says the past does not add -s. go/went, break/broke, take/took, and fall/fell are not in the irregular table. The short-form didn’t row and the Didn’t question row do not contain their own “work.” / “work?” cells; those words are rowspans from the full-form rows.

## 3. British Council questions and negatives

URL: https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/questions-negatives

Opened in the browser on 2026-12-11. Title: “Questions and negatives | LearnEnglish”. Apostrophes in these lines are U+0027.

Heading: Present simple and past simple questions and negatives

The sentence above the negative table:

> For all verbs except be and have, we use do/does + not or did + not to make negatives in the present simple and past simple:

The past-simple negative row, cell by cell:

- “They worked hard.”
- “>”
- “They did not (didn't) work hard.”

Have is treated in the next paragraphs. Do-support questions and negatives come first:

> Do you have plenty of time? Does she have enough money? Did they have any useful advice?

> I don't have much time. She doesn't have any money. They didn't have any advice to offer.

Have-inversion questions:

> but we can also make questions by putting have/has or had in front of the subject:

> Have you plenty of time? Has she enough money? Had they any useful advice?

Have-inversion negatives:

> and make negatives by putting not or n't after have/has or had:

> I haven't much time. She hasn't any money. He hadn't any advice to offer.

What matched: the past-simple negative line “They did not (didn't) work hard.” The have-inversion negative that contains advice is “He hadn't any advice to offer.”

What did not: the have-inversion negative line does not contain “plenty of time”. “plenty of time” is in the do-support question “Do you have plenty of time?” and in the have-inversion question “Have you plenty of time?” The do-support negative “They didn't have any advice to offer.” is not the have-inversion negative.

## 4. Council of Europe

### First URL

URL: https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=09000016802faa6e

Direct curl on 2026-12-11, with and without a browser user-agent: HTTP 403. Content-Type: text/html; charset=UTF-8. Body title: “Attention Required! | Cloudflare”. Size about 5236 bytes. The final URL was unchanged.

The browser then opened the same URL. In-page fetch: HTTP 200. Content-Type: application/pdf. Size: 378122 bytes. PDF header: %PDF-1.5. Tab title: “Workshop activities to introduce the CEFR and the ELP”.

It failed for the HTTP client (403) and opened in the browser (200). This file is not the assessment grid, so the A1 Writing cell was not taken from it.

### Second URL

URL: https://rm.coe.int/168045bb52

Direct curl: HTTP 403, same Cloudflare HTML challenge.

The browser opened it. In-page fetch: HTTP 200. Content-Type: application/pdf. Size: 79689 bytes. Viewer title: “Assessment grid - English”. One landscape page.

Column header “A1” is at x=148.6. The Writing row label is at x=54.4. A1 body words in that row run from about x=107.9 to x=186.7. The next column, A2, starts at about x=212.5 (“I can write short, simple notes…”).

A1 Writing cell, line by line as placed on the page:

> I can write a short, simple
> postcard, for example sending
> holiday greetings. I can fill in
> forms with personal details, for
> example entering my name,
> nationality and address on a hotel
> registration form.

Joined:

> I can write a short, simple postcard, for example sending holiday greetings. I can fill in forms with personal details, for example entering my name, nationality and address on a hotel registration form.

What matched: the A1 Writing cell. Both occurrences are “for example”.

What did not: the cell does not say “for examples”. The A2 Writing cell, which was not quoted as A1, also says “for example” (“for example thanking someone for something.”).

## 5. Cambridge do

URL: https://dictionary.cambridge.org/grammar/british-grammar/do

Opened in the browser on 2026-12-11. Title: “Do - Grammar - Cambridge Dictionary”. Heading of the relevant subsection: Negative (−) form.

Everyday / formal sentence, in full:

> The negative of the present simple and past simple of all main verbs (except for be and some uses of have as main verbs) is made with auxiliary do + not, which is shortened to don’t (do not), doesn’t (does not) and didn’t (did not). We use the short forms in everyday informal language, and the full forms in more formal situations:

The three apostrophes in don’t, doesn’t, and didn’t are U+2019.

Examples that follow, in order:

> I don’t want to wait for a bus. Let’s get a taxi.

> Jack doesn’t live in the town centre. He’s out in the suburbs.

> Didn’t you get my email? I sent it at about four o’clock.

> The Prime Minister does not take personal phone calls from members of the public. (more formal)

> Did the parents not realise that something serious had happened to their child? (more formal)

A declarative “did not” example is not labeled more formal. The only “(more formal)” labels on examples here are the declarative present “does not” sentence and the question “Did the parents not realise…”. The words “did not” occur in the explanatory sentence as the expansion of “didn’t (did not)”, not as a labeled example.

Emphatic did sentence, in full. Heading: Emphatic forms. It is the past-simple cell of the emphatic column:

> I didn’t recognise your dad, but I did recognise your mum.

The apostrophe in “didn’t” is U+2019.

What matched: the everyday-informal / more-formal sentence; the emphatic did sentence.

What did not: no declarative “did not” example is labeled more formal.


## 6. Workshop PDF self-assessment grid

URL: https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=09000016802faa6e

Opened again in the browser on 2026-12-11. Tab title: “Workshop activities to introduce the CEFR and the ELP”. In-page fetch: HTTP 200, application/pdf, 378122 bytes, 12 pages. The grid is present.

The complete grid is Activity Sheet 1.3 (PDF page 5). The page also prints the same caption on Activity Sheet 1.1 (PDF page 3), the partially empty copy. The A1 and A2 writing cells on those two sheets are the same wording. Words were taken from the A1 and A2 columns by position, not from the mixed text stream.

Page heading: Activity Sheet 1.3

Caption:

> Table 1: Self-assessment grid (CEFR, pp.26–27; © Council of Europe)

The dash in “pp.26–27” is U+2013. The same caption is on Activity Sheet 1.1.

A1 writing:

> I can write a short, simple postcard, for example sending holiday greetings. I can fill in forms with personal details, for example entering my name, nationality and address on a hotel registration form.

A2 writing:

> I can write short, simple notes and messages. I can write a very simple personal letter, for example thanking someone for something.

The postcard line says “for example”. A search of all 12 pages found no “for examples”.
