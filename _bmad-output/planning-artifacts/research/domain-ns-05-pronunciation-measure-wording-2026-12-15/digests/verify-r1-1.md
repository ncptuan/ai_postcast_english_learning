# verify r1

Re-opened on 2026-12-15. Cambridge and LearnEnglish pages were reloaded in the browser. Council of Europe PDFs returned HTTP 403 to a direct client; the same URLs opened in the browser as `application/pdf` (English grid 79,689 bytes, `%PDF-1.5`; structured overview 278,274 bytes). Cell text below is reconstructed from the PDF text operators in those files. Europass text is from the page HTML.

## 1. Cambridge prosody — disputed

URL: https://dictionary.cambridge.org/dictionary/english/prosody

Digest: the label text is the single word "specialized", with no further register such as "literature" inside the label.

Page header prints both a domain and a usage label:

`<span class="domain ddomain">literature</span>`

`<span class="lab dlab"><span class="usage dusage">specialized</span></span>`

The usage element text is the single word "specialized". A separate domain element prints "literature". Visible header text: "noun [ U ] LITERATURE specialized".

## 2. Cambridge segmental and suprasegmental — disputed

The usage label on each sense is only "specialized". Each entry also prints a domain the digest does not record. The domain on the speech sense is "phonetics".

Segmental, https://dictionary.cambridge.org/dictionary/english/segmental

Header (first sense, "relating to or forming segments or parts"):

`<span class="domain ddomain">medical</span>`

`<span class="domain ddomain">architecture</span>`

`<span class="lab dlab"><span class="usage dusage">specialized</span></span>`

Second sense ("used to refer to individual units of speech, such as phonemes or phones"):

`<span class="domain ddomain">phonetics</span>`

`<span class="lab dlab"><span class="usage dusage">specialized</span></span>`

Digest: each of the two senses is labeled "specialized" and the label text is only that word.

Suprasegmental, https://dictionary.cambridge.org/dictionary/english/suprasegmental

`<span class="domain ddomain">phonetics</span>`

`<span class="lab dlab"><span class="usage dusage">specialized</span></span>`

Header text: "suprasegmental adjective PHONETICS specialized". The usage element's title attribute is empty. Digest records "specialized" and an empty title, and does not record the phonetics domain.

## 3. Intelligibility examples — opinions sentence verified; accentedness string is on the page

URL: https://dictionary.cambridge.org/dictionary/english/intelligibility

The exact string "accentedness, perceived comprehensibility, and intelligibility" is in the page text, inside this example:

"Interestingly, although accentedness, perceived comprehensibility, and intelligibility were interrelated, it was clear that they were considered separate dimensions."

The digest does not quote that sentence.

The exact string "Any opinions in the examples do not represent the opinion of the Cambridge Dictionary editors" is on the page, inside the sentence the digest quotes:

"These examples are from corpora and from sources on the web. Any opinions in the examples do not represent the opinion of the Cambridge Dictionary editors or of Cambridge University Press or its licensors."

## 4. Shadowing examples — string is on the page; digest does not quote it

URL: https://dictionary.cambridge.org/dictionary/english/shadowing

The exact string "there was no difference between the simultaneous and the delayed condition" is on the page, inside this example:

"Moreover, for the amount of output, there was no difference between the simultaneous and the delayed condition for the shadowing task."

The digest does not quote that sentence, and it does not say the sentence is absent.

## 5. LearnEnglish — verified

URL: https://learnenglish.britishcouncil.org/level/improve-your-english-level/how-can-i-improve-my-english-pronunciation

The page prints a Language level heading and four items, A2, B1, B2, and C1:

```html
<h3>Language level</h3>
<a>A2 Pre-intermediate</a>
<a>B1 Intermediate</a>
<a>B2 Upper intermediate</a>
<a>C1 Advanced</a>
```

Page text of that block:

"Language level

A2 Pre-intermediate

B1 Intermediate

B2 Upper intermediate

C1 Advanced"

The digest lists the same four levels. The page does not print the word "shadowing" (zero matches in the page text and in the HTML).

## 6. Council of Europe English grid — verified

URL: https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=090000168045bb52

A2 listening cell:

"I can understand phrases and the highest frequency vocabulary related to areas of most immediate personal relevance (e.g. very basic personal and family information, shopping, local area, employment). I can catch the main point in short, clear, simple messages and announcements."

It prints "local area". It does not print "local geography" (one "local area", zero "local geography"). The cell ends with a full stop: the characters after "announcements" are "." then a space then the next cell.

This matches the digest quote.

## 7. Structured overview self-assessment grid — verified on the two questions; quote has one extra space

URL: https://rm.coe.int/CoERMPublicCommonSearchServices/DisplayDCTMContent?documentId=090000168045b15e

A2 listening cell on the self-assessment grid:

"I can understand phrases and the highest frequency vocabulary related to areas of most immediate personal relevance  (e.g. very basic personal and family information, shopping, local geography, employment). I can catch the main point in short, clear, simple messages and announcements"

It prints "local geography". It does not print "local area" (zero "local area" in the extracted text; three "local geography"). There is a full stop after "employment)". There is no full stop after "announcements": the next characters are a space and then "I can read" (the reading cell).

Digest quote is the same wording with one space in "relevance (e.g.". The page has two spaces: "relevance  (e.g.".

## 8. Europass — verified

URL: https://europass.europa.eu/en/common-european-framework-reference-language-skills

A2 listening paragraph:

"I can understand phrases and the highest frequency vocabulary related to areas of most immediate personal relevance (e.g. very basic personal and family information, shopping, local area, employment). I can catch the main point in short, clear, simple messages and announcements."

It prints "local area". It does not print "local geography". The paragraph ends with a full stop after "announcements". This matches the digest.
