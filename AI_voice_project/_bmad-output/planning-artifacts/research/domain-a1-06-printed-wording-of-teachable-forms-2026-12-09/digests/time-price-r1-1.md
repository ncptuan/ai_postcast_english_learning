# Printed wording: telling the time, numbers, and prices

Research digest. Accessed 2026-12-09. No teaching verdict. Claims below are limited to pages and PDFs opened this run. A Cambridge Dictionary blog hit was not opened and is not used.

## Leads

Cambridge Dictionary Grammar, on the page headed Time, prints the clock readings from `9.00 nine o'clock` through `10.00 ten o'clock`, including `9.45 quarter to ten or nine forty-five`, and prints `Not: What hour is it?` and `Not: It's quarter past ten o'clock.` It prints `What time is it, please?`, `What's the time, please, Mark?`, `Could you tell me the time, please?`, and `Have you got the time, please?` It does not print `What's the time?` alone, `A quarter to seven.`, `Do you have the time please?`, `Can you tell me the time, please?`, `It's 9.45.`, or `The train leaves at three o'clock.`

The British Council / EAQUALS Core Inventory, Appendix E, under the A1 running header, prints those missing sentences in the blocks `Understanding and Using Numbers`, `Understanding and Using Prices`, and `Telling the time`. The example sentences are roman (`BritishCouncilSans-Light`), not italic. The same three short lines that the A1 poster repeats (`We have three cats and one dog.`, `How much does the room cost?` / `45 Euros per night.`, `What's the time? A quarter to seven.`) are also roman. No spelled-out reading of the cardinals 7, 45, 50, or 500 is printed. The only reading-aloud gloss in those blocks is `(nine forty-five)` beside `9.45`.

Council of Europe Table 1, the A1 cell, does not name numbers, prices, or clock times. It does name familiar everyday expressions and very basic phrases. Illustrative descriptors that do name numbers, quantities, prices, or time were opened. In the Chapter 3 scales the A1 information-exchange line uses `3 o'clock`. In the earlier structured overview the matching A1 line uses `three o'clock`. No Council of Europe page opened this run returned 403.

## Sources

1. Cambridge University Press / Cambridge Dictionary. “Time.” Grammar. URL: https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time (the fetch title is Time; the path is `telling-the-time`). Publication date: not printed on the fetched page. Accessed 2026-12-09.
2. Brian North, Angeles Ortega, and Susan Sheehan. *A Core Inventory for General English*. British Council / EAQUALS. URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf. Printed publication-data page: copyright British Council/EAQUALS, ISBN 978-086355-653-1. No year is printed on that page. PDF metadata `CreationDate` is `D:20101103110438Z` (2010-11-03). Accessed 2026-12-09. Local PDF: `imports/core-inventory.pdf`.
3. British Council / EAQUALS. Core Inventory posters file. URL: https://www.eaquals.org/wp-content/uploads/Core-Inventory-Posters-2018-update.pdf. Page 1 is the sheet whose objective line says “by the end of your A1 level course.” PDF metadata `CreationDate` `D:20110401154608+01'00'`, `ModDate` `D:20180831101148+01'00'`. No year was read off the A1 example lines. Accessed 2026-12-09. Local PDF: `imports/core-inventory-posters-2018.pdf`.
4. Council of Europe. “Global scale - Table 1 (CEFR 3.3): Common Reference levels.” URL: https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale. Publication date: not present in the fetched body. Accessed 2026-12-09.
5. Council of Europe. PDF headed “Chapter 3 THE CEFR ILLUSTRATIVE DESCRIPTOR SCALES: COMMUNICATIVE LANGUAGE ACTIVITIES AND STRATEGIES,” extract beginning at page 47. URL: https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4. Publication date: not printed in the opened extract. Accessed 2026-12-09.
6. Council of Europe. “Common European Framework of Reference for Languages: Learning, teaching, assessment. Structured overview of all CEFR scales.” URL: https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=090000168045b15e. Publication date: not printed in the opened extract. Accessed 2026-12-09.

British Council LearnEnglish was not opened. A second inventory URL, `https://www.teachingenglish.org.uk/sites/teacheng/files/media/documents/pub-british-council-eaquals-core-inventoryv2.pdf`, was not used: curl returned 403, then an HTTP/2 stream error. Quotes are from the EAQUALS-hosted PDF that did download.

`pdftotext` did not run. The poppler binary failed to load `libfreetype` (exit 134). The saved extract `imports/inventory-time-prices.txt` is a pypdf text extract of `core-inventory.pdf`, with that failure noted at the top. Italic vs roman for the A1 examples was read from font names on the PDF (`BritishCouncilSans-Light` versus `BritishCouncilSans-Italic` / `LightItalic`), not from `pdftotext`.

## Form check

Status is against the exact string. “FOUND with a difference” means a printed neighbour, quoted, is not the string itself.

| Form | Status | Where the quote sits |
| --- | --- | --- |
| What's the time? | FOUND verbatim | Inventory A1 Telling the time; A1 poster. Cambridge prints a longer question. |
| A quarter to seven. | FOUND verbatim | Inventory A1 Telling the time; A1 poster. Not on the Cambridge page. |
| What time is it? | FOUND verbatim | Cambridge, in the “Half two” dialogue. Inventory Appendix E, A1, under Questions, not under Telling the time. |
| Do you have the time please? | FOUND verbatim | Inventory A1 Telling the time. No comma before please. Not on the Cambridge page. |
| Can you tell me the time, please? | FOUND verbatim | Inventory A1 Telling the time. Cambridge prints Could, not Can. |
| It's 9.45. and a gloss nine forty-five | FOUND verbatim, gloss in parentheses | Inventory: `It's 9.45. (nine forty-five)`. Cambridge prints the reading in the 9.45 row, not the sentence `It's 9.45.` |
| The train leaves at three o'clock. | FOUND verbatim | Inventory A1 Telling the time. Not on the Cambridge page. Not on the A1 poster lines read. |
| o'clock only with exact hours; a Not: example such as quarter past ten o'clock | FOUND verbatim | Cambridge: `Not: It's quarter past ten o'clock.` |
| What hour is it? | FOUND as a form they reject | Cambridge: `Not: What hour is it?` Not printed as an accepted question. |
| What time is it, please? | FOUND verbatim | Cambridge, Asking the time. |
| What's the time, please | FOUND with a difference | Cambridge: `What's the time, please, Mark?` |
| We have three cats and one dog. | FOUND verbatim | Inventory A1 Numbers; A1 poster. Roman. |
| My father is 45 years old. | FOUND verbatim | Inventory A1 Numbers. Not on the A1 poster lines read. |
| There are 500 people in our village. | FOUND verbatim | Inventory A1 Numbers. Not on the A1 poster lines read. |
| How much does the room cost? and 45 Euros per night | FOUND verbatim | Inventory A1 Prices; A1 poster. Roman. |
| The train ticket to York is 7 pounds 50 (pence). | FOUND verbatim | Inventory A1 Prices. Line breaks after `pounds`. |
| I spend about 50 dollars a day. | FOUND verbatim | Inventory A1 Prices. |
| Reading-aloud of 7, 45, 50, or 500 | NOT FOUND | None. See the separate note on `(pence)` and `(nine forty-five)`. |

## Inventory A1 blocks: every example, roman

Appendix E states, in roman: `Content given in italics was considered less "core" in the analysis.` The book also says less-core points `are shown in italics in the lists of exponents in Appendix E.`

On the exponents page, the running header extracted with the section is `A1`. The three blocks below are headed in roman `BritishCouncilSans-Regular`. Every example sentence in them is `BritishCouncilSans-Light` (roman). None of these sentences is in an Italic font. Bullets are Zapf Dingbats, not italics.

**3 Understanding and Using Numbers**

- `We have three cats and one dog.`
- `My father is 45 years old.`
- `There are 500 people in our village.`

**4 Understanding and Using Prices**

- `How much does the room cost?` / `45 Euros per night.`
- `The train ticket to York is 7 pounds` / `50 (pence).`
- `I spend about 50 dollars a day.`

**5 Telling the time**

- `What's the time? A quarter to seven.`
- `Do you have the time please?`
- `Can you tell me the time, please?` / `It's 9.45. (nine forty-five)`
- `The train leaves at three o'clock.`

Same A1 appendix, other headers, not inside those three blocks. Quoted only because the form list asks about them. Still roman Light, not italic:

- Under `Questions`: `What time is it?`
- Under `Questions`: `How much does it cost?`
- Under `Describing habit and routines`: `My brother goes to work at 8 o'clock.`
- Under `Prepositions of time, including in/on/at`: `It starts at 6 o'clock.`

A2 and later exponents in the same PDF are left out of this list.

## A1 poster

Page 1 objective line, bold: `be able to do by the end of your A1 level course.`

Roman Light lines that name times, numbers, or prices:

- `I can understand times and dates.`
- `I can understand numbers and prices.`
- `We have three cats and one dog.`
- `How much does the room cost?`
- `45 Euros per night.`
- `What's the time? A quarter to seven.`

The A1 language-work sample also prints other sentences (greetings, routines, and so on). They are not number, price, or time examples and are not copied here. Page 2 is the sheet for “the end of your A2 level course” and is left out.

## Cambridge page: time questions and clock readings

Section `Time: talking about clock or calendar time`:

`When we talk about specific clock times, time is countable. We do not say hour:`

`What time is it now?`

`Not: What hour is it?`

Section `Telling the time` / `Asking the time`. The page says `We can ask about the time in different ways:` and prints:

- `What time is it, please?`
- `What's the time, please, Mark?`
- `What time does the meeting start?`
- `Could you tell me the time, please? (more formal)`
- `At what time does the concert begin? (formal and literary style)`
- `What time do you make it? (informal)`
- `Have you got the time, please?`

`Saying the time` prints `am` for `times between 12.00 in the night and 11.59 in the day` and `pm` for `times between 12.00 in the day and 11.59 in the night`, then:

- `I never get up before 10 am.`
- `We weren't home until 1.00 am.`
- `It was 7.00 pm before the plane took off.`
- `We usually have a lunch break at 12.30 pm.`

Clock rows, as fetched:

- `9.00 nine o'clock`
- `9.05 five past nine or nine oh five`
- `9.10 ten past nine or nine ten`
- `9.15 quarter past nine or nine fifteen`
- `9.20 twenty past nine or nine twenty`
- `9.25 twenty-five past nine or nine twenty-five`
- `9.30 half past nine or nine thirty`
- `9.35 twenty-five to ten or nine thirty-five`
- `9.40 twenty to ten or nine forty`
- `9.45 quarter to ten or nine forty-five`
- `9.50 ten to ten or nine fifty`
- `9.55 five to ten or nine fifty-five`
- `10.00 ten o'clock`

`We only use o'clock for the hour:`

`It's ten o'clock.`

`Not: It's quarter past ten o'clock.`

Outside five-minute intervals: `9.01 one minute past nine`; `9.03 three minutes past nine`; `9.36 twenty-four minutes to ten`; `9.58 two minutes to ten`.

Twenty-four-hour clock `especially in formal writing and in timetables.` Table pairs: `09.00` / `9.00 am`; `11.45` / `11.45 am`; `13.15` / `1.15 pm`; `22.50` / `10.50 pm`. Examples: `At thirteen hundred (hours), a bus will collect passengers from the front of the hotel.` and `The meeting ended at eighteen forty.`

Other printed time wordings on the same page: `It's quarter to two.` `Is it quarter past yet?` `No, it's only ten past.` `At twenty to.` Spoken English: `What time is it?` / `Half two.` The warning under that dialogue: `This means 2.30, not 1.30.`

The fetched markdown does not mark italics, so italic status on the Cambridge page is not established. `Not:` is printed as the word `Not:`.

## Council of Europe

### Table 1, A1 cell, verbatim

From the fetched table, row label `A1` under `BASIC USER`:

`Can understand and use familiar everyday expressions and very basic phrases aimed at the satisfaction of needs of a concrete type. Can introduce him/herself and others and can ask and answer questions about personal details such as where he/she lives, people he/she knows and things he/she has. Can interact in a simple way provided the other person talks slowly and clearly and is prepared to help.`

That cell does not contain the words number, price, quantity, or clock time. The same A1 paragraph, with line breaks, is in the structured-overview PDF, section `1.1 Global scale`.

### Illustrative descriptors that name numbers, quantities, prices, or time

Chapter 3 PDF. Level header is the one printed on the scale. These are level-labels, not sample sentences for telling the time.

**Overall oral comprehension, A1**

`Can follow language which is very slow and carefully articulated, with long pauses for them to assimilate meaning. Can recognise concrete information (e.g. places and times) on familiar topics encountered in everyday life, provided it is delivered slowly and clearly.`

**Overall oral comprehension, Pre-A1** (not the A1 row)

`Can recognise numbers, prices, dates and days of the week, provided they are delivered slowly and clearly in a defined, familiar everyday context.`

**Understanding announcements and instructions, A1**

`Can understand figures, prices and times given slowly and clearly in an announcement by loudspeaker, e.g. at a railway station or in a shop.`

**Understanding announcements and instructions, A2** (later level, quoted because it names the terms)

`Can understand basic instructions on times, dates and numbers, etc., and on routine tasks and assignments to be carried out.`

**Reading for orientation, A1**

`Can understand basic hotel information (e.g. times when meals are served).`

`Can find and understand simple, important information in advertisements, programmes for special events, leaflets and brochures (e.g. what is proposed, costs, the date and place of the event, departure times).`

**Obtaining goods and services, A1**

`Can ask people for things and give people things. Can ask for food and drink using basic expressions. Can handle numbers, quantities, cost and time.`

**Obtaining goods and services, A2**

`Can give and receive information about quantities, numbers, prices, etc.`

**Information exchange, A1**

`Can indicate time by lexicalised phrases like "next week", "last Friday", "in November", "3 o'clock".`

`Can express numbers, quantities and cost in a limited way.`

**Information exchange, Pre-A1**

`Can use and understand simple numbers in everyday conversations.`

`Can ask and tell what day, time of day and date it is.`

Structured overview PDF, earlier bank. Wording that differs from Chapter 3:

**Transactions to obtain goods and services, A1**

`Can ask people for things and give people things. Can handle numbers, quantities, cost and time.`

**Transactions to obtain goods and services, A2**

`Can give and receive information about quantities, numbers, prices etc.`

**Information exchange, A1**

`Can indicate time by such phrases as next week, last Friday, in November, three o'clock.`

The structured-overview A1 information-exchange lines that were read stop at `three o'clock.` They do not include the Chapter 3 sentence `Can express numbers, quantities and cost in a limited way.` The strings `figures, prices` and `prices and times` were not found in that overview file.

A mediation region of the Chapter 3 extract is column-scrambled. No mediation descriptor is quoted from it.

## Claims

{claim: "Cambridge rejects What hour is it? as the way to ask the clock time.", exact quote: "What time is it now? Not: What hour is it?", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints What time is it, please? as a way of asking the time.", exact quote: "What time is it, please?", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints What's the time only with please and the name Mark, not as the bare question.", exact quote: "What's the time, please, Mark?", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge's formal ask uses Could you, not Can you.", exact quote: "Could you tell me the time, please? (more formal)", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints At what time as formal and literary.", exact quote: "At what time does the concert begin? (formal and literary style)", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints Have you got the time, please? It does not print Do you have the time please?", exact quote: "Have you got the time, please?", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints the 9.45 reading as quarter to ten or nine forty-five, not as the sentence It's 9.45.", exact quote: "9.45 quarter to ten or nine forty-five", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge restricts o'clock to the exact hour and prints a Not: example with quarter past.", exact quote: "We only use o'clock for the hour: It's ten o'clock. Not: It's quarter past ten o'clock.", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints half past, quarter past, and a bare What time is it? in the Half two dialogue.", exact quote: "What time is it? Half two. This means 2.30, not 1.30.", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints twenty to and quarter past without the hour when the hour is known.", exact quote: "At twenty to.", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints nine fifteen as an alternative to quarter past nine.", exact quote: "9.15 quarter past nine or nine fifteen", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints am and pm with clock times, and a 24-hour pair for 13.15.", exact quote: "13.15 1.15 pm", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Cambridge prints a 24-hour spoken form, thirteen hundred hours.", exact quote: "At thirteen hundred (hours), a bus will collect passengers from the front of the hotel.", source URL: "https://dictionary.cambridge.org/grammar/british-grammar/telling-the-time", publisher: "Cambridge University Press / Cambridge Dictionary", pub_date: "not printed", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Telling the time prints What's the time? A quarter to seven. in roman.", exact quote: "What's the time? A quarter to seven.", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Telling the time prints Do you have the time please? with no comma, in roman.", exact quote: "Do you have the time please?", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Telling the time prints Can you tell me the time, please? and It's 9.45 with the gloss nine forty-five, in roman.", exact quote: "Can you tell me the time, please? It's 9.45. (nine forty-five)", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Telling the time prints The train leaves at three o'clock. in roman.", exact quote: "The train leaves at three o'clock.", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Numbers prints three cats, 45 years, and 500 people, in roman, with no spelled-out reading of 45 or 500.", exact quote: "We have three cats and one dog. My father is 45 years old. There are 500 people in our village.", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Prices prints the room-cost question and 45 Euros per night, in roman.", exact quote: "How much does the room cost? 45 Euros per night.", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Prices prints the York ticket with 7 pounds 50 and the parenthetical pence, in roman. (pence) names the unit. It is not a spelled-out reading of 7 or 50.", exact quote: "The train ticket to York is 7 pounds 50 (pence).", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Prices prints I spend about 50 dollars a day. in roman, digits not spelled out.", exact quote: "I spend about 50 dollars a day.", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "Inventory A1 Questions, not the Telling the time header, prints What time is it? in roman.", exact quote: "What time is it?", source URL: "https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf", publisher: "British Council / EAQUALS", pub_date: "not printed on the publication-data page; PDF CreationDate 2010-11-03", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "The A1 poster repeats three of the inventory examples in roman, plus two can-do lines about times, numbers, and prices.", exact quote: "I can understand times and dates. I can understand numbers and prices. We have three cats and one dog. How much does the room cost? 45 Euros per night. What's the time? A quarter to seven.", source URL: "https://www.eaquals.org/wp-content/uploads/Core-Inventory-Posters-2018-update.pdf", publisher: "British Council / EAQUALS", pub_date: "PDF CreationDate 2011-04-01; ModDate 2018-08-31; year not read on the example lines", accessed: "2026-12-09", confidence: "high", class: "printed-wording"}

{claim: "CEFR Table 1 A1 is the familiar-expressions cell and does not name numbers, prices, or clock time.", exact quote: "Can understand and use familiar everyday expressions and very basic phrases aimed at the satisfaction of needs of a concrete type. Can introduce him/herself and others and can ask and answer questions about personal details such as where he/she lives, people he/she knows and things he/she has. Can interact in a simple way provided the other person talks slowly and clearly and is prepared to help.", source URL: "https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale", publisher: "Council of Europe", pub_date: "not printed in the fetched body", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "Chapter 3 A1 overall oral comprehension names places and times, not a clock sentence.", exact quote: "Can recognise concrete information (e.g. places and times) on familiar topics encountered in everyday life, provided it is delivered slowly and clearly.", source URL: "https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "Chapter 3 A1 announcements names figures, prices and times.", exact quote: "Can understand figures, prices and times given slowly and clearly in an announcement by loudspeaker, e.g. at a railway station or in a shop.", source URL: "https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "Chapter 3 A1 reading for orientation names costs and departure times.", exact quote: "Can find and understand simple, important information in advertisements, programmes for special events, leaflets and brochures (e.g. what is proposed, costs, the date and place of the event, departure times).", source URL: "https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "Chapter 3 A1 obtaining goods and services names numbers, quantities, cost and time.", exact quote: "Can handle numbers, quantities, cost and time.", source URL: "https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "Chapter 3 A1 information exchange names 3 o'clock inside a lexicalised-phrase descriptor, and names numbers, quantities and cost.", exact quote: "Can indicate time by lexicalised phrases like \"next week\", \"last Friday\", \"in November\", \"3 o'clock\". Can express numbers, quantities and cost in a limited way.", source URL: "https://rm.coe.int/chapter-3-communicative-language-activities-and-strategies/1680a084b4", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "The structured overview's A1 information-exchange line spells three o'clock and does not use the digit form 3 o'clock.", exact quote: "Can indicate time by such phrases as next week, last Friday, in November, three o'clock.", source URL: "https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=090000168045b15e", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

{claim: "The structured overview's A1 transactions line names numbers, quantities, cost and time.", exact quote: "Can handle numbers, quantities, cost and time.", source URL: "https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=090000168045b15e", publisher: "Council of Europe", pub_date: "not printed in the opened extract", accessed: "2026-12-09", confidence: "high", class: "level-label"}

## What was not found

- No spelled-out reading of 7, 45, 50, or 500. `(pence)` is a unit label. `(nine forty-five)` reads `9.45`, not the cardinal 45. Cambridge's `nine forty-five`, `nine fifteen`, `nine fifty`, and `ten to ten` are readings of clock times, not of those cardinals.
- `A quarter to seven.` is not on the Cambridge Time page. Neighbours there are `quarter to ten`, `It's quarter to two.`, and `9.45 quarter to ten or nine forty-five`.
- `Do you have the time please?` and `Can you tell me the time, please?` are not on the Cambridge Time page.
- `It's 9.45.` as a full sentence is not on the Cambridge Time page.
- `The train leaves at three o'clock.` is not on the Cambridge Time page and was not on the A1 poster lines read.
- `My father is 45 years old.` and `There are 500 people in our village.` and `I spend about 50 dollars a day.` and the York ticket sentence were not on the A1 poster lines read.
- `What hour is it?` is not printed as an accepted form on the Cambridge page. It was not in the inventory A1 number, price, or time blocks.
- British Council LearnEnglish: no page opened, so no LearnEnglish quote.
- TeachingEnglish `core-inventoryv2.pdf`: download failed (403, then HTTP/2 error). Not quoted.
- `pdftotext` did not produce the extract. pypdf did.
- Chapter 3 mediation text was too scrambled to quote.
- No 403, or similar refusal, on the Council of Europe URLs that were opened. The Table 1 wording above is from the fetch, not from memory.
