# Red team: printed wording of four claims

Skeptic pass. Accessed 2026-12-09. No teaching verdict. A verdict below rests only on a publisher page or the named PDF opened this run. Search snippets were not used as evidence. Blogs, coursebooks, and answer engines were not used.

## 1. Cambridge `coffee`, drink sense “a drink, usually hot” — SURVIVES

On https://dictionary.cambridge.org/dictionary/english/coffee the British English entry (Cambridge Advanced Learner's Dictionary & Thesaurus) has one level badge in the page markup, class `epp-xref`, text `A1`, sitting in the block whose grammar is `[ U ]` and whose definition is:

> a dark brown powder with a strong flavour and smell that is made by crushing the dark seeds of a tropical bush and used to make a drink:

The drink sense on that same page is a separate definition block. Its grammar is `[ C or U ]`. Its level list is empty. The definition is:

> a drink, usually hot, made from the dark brown powder produced from crushed coffee beans:

URL: https://dictionary.cambridge.org/dictionary/english/coffee

A Cambridge Dictionary page that puts `A1` on that drink sense was not found.

Checked and not an overturn:

- https://dictionary.cambridge.org/dictionary/english-spanish/coffee is the Cambridge English–Spanish Dictionary, a different dictionary. The phrase “a drink, usually hot, made from the dark brown powder produced from crushed coffee beans” is on that page, and that definition block’s level list is empty. The only `A1` is on the powder block: “a dark brown powder with a strong flavour and smell that is made by crushing dark beans from a tropical bush and used to make a drink”.
- https://dictionary.cambridge.org/dictionary/learner-english/coffee is the Cambridge Learner's Dictionary, a different dictionary. It prints `A1` beside “coffee noun (DRINK)”, but the definition is “a hot drink made from dark beans that are made into a powder, or a cup of this drink:”, not “a drink, usually hot”.
- https://dictionary.cambridge.org/dictionary/essential-british-english/coffee is the Cambridge Essential Dictionary, a different dictionary. It prints `A1` beside “a hot drink made from dark beans that are made into a powder, or a cup of this drink:”, again not “a drink, usually hot”.

## 2. Core Inventory A1 nouns block — SURVIVES

URL: https://www.eaquals.org/wp-content/uploads/EAQUALS_British_Council_Core_Curriculum_April2011.pdf

`pdftotext -layout` of that file puts the A1 nouns block in one column on the spread whose footer prints 44 and 45. The column reads:

> 121 Nouns
> n How much/many and very common
> countable and uncountable
> n How much money do you have?
> n How many sisters do you have?
> n Do you like cheese?
> n I bought an apple and some bread.
> n Mira has very short hair.
> 123 There is/there are

Those are the only five example sentences in that column before item 123. No sixth example is in the block. `Mira has very short hair.` is the fifth example in that column, not an item of its own. On the same baseline, the neighbouring columns are different items: `n It was very good.` under Past simple (to be), and `n Our shop is on the High Street.` under 133a Prepositions of place.

## 3. Cambridge Grammar, bare `What's the time?` — SURVIVES

URL: https://dictionary.cambridge.org/grammar/british-grammar/time

Under Telling the time, Asking the time, the page prints:

> What’s the time, please, Mark?

A text search of that page for `What's the time` / `What’s the time` returned only that line. It did not return the bare question `What's the time?`. The same page does print `What time is it?` in the “Half two” dialogue. That is a different question.

## 4. CEFR Table 1, A1 cell — SURVIVES

URL: https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale

The single table on that page has this A1 cell:

> Can understand and use familiar everyday expressions and very basic phrases aimed at the satisfaction of needs of a concrete type. Can introduce him/herself and others and can ask and answer questions about personal details such as where he/she lives, people he/she knows and things he/she has. Can interact in a simple way provided the other person talks slowly and clearly and is prepared to help.

In that cell, the word counts are zero for `number`, `numbers`, `price`, `prices`, `clock`, and `time`.
