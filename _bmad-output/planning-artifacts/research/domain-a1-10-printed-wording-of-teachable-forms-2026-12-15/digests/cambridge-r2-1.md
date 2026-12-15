# Cambridge Dictionary fetch, round 2 (A1-10)

Accessed: 2026-12-15.

Method this run: direct `curl` of the eight URLs below. A first pass used curl's default user-agent. Every response was HTTP 403 with a bot-challenge page. One retry per URL added a browser user-agent (`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36`) plus `Accept` and `Accept-Language` headers. The retry was also HTTP 403 with the same challenge page. WebFetch was not used: the tool call was rejected before any page was retrieved (`Interaction not available to subagent`).

What the responses contain: both attempts, for every URL, returned a page whose `<title>` is `Just a moment...` and whose visible text is `Just a moment... Enable JavaScript and cookies to continue`. The HTML names `https://challenges.cloudflare.com` and includes `cType: 'managed'`. No dictionary entry, sense, definition, example sentence, CEFR label, or publication date is in those bodies. The headword string occurs only inside the challenge script, as the path `/dictionary/english/{slug}?__cf_chl_tk=...` (and the matching `__cf_chl_f_tk` / `__cf_chl_rt_tk` paths). That is not a headword, a sense, or an example.

## Findings

### holiday

- claim: The fetch of the holiday URL did not return a dictionary entry. First response: HTTP 403, 5219 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5560 bytes, same title and same visible text. No time-off sense, no public-holiday sense, no definition, and no CEFR label for either sense is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/holiday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### birthday

- claim: The fetch of the birthday URL did not return a dictionary entry. First response: HTTP 403, 5221 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5563 bytes, same title and same visible text. No birthday sense, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/birthday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### christmas

- claim: The fetch of the christmas URL did not return a dictionary entry. First response: HTTP 403, 5223 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5566 bytes, same title and same visible text. No Christmas sense, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/christmas
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### easter

- claim: The fetch of the easter URL did not return a dictionary entry. First response: HTTP 403, 5214 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5559 bytes, same title and same visible text. No Easter sense, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/easter
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### card

- claim: The fetch of the card URL did not return a dictionary entry. First response: HTTP 403, 5208 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5551 bytes, same title and same visible text. No greeting-card sense, payment-card sense, playing-card sense, business-card sense, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/card
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### present

- claim: The fetch of the present URL did not return a dictionary entry. First response: HTTP 403, 5218 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5560 bytes, same title and same visible text. No gift sense of present, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/present
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### gift

- claim: The fetch of the gift URL did not return a dictionary entry. First response: HTTP 403, 5208 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5549 bytes, same title and same visible text. No present sense of gift, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/gift
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

### festival

- claim: The fetch of the festival URL did not return a dictionary entry. First response: HTTP 403, 5218 bytes, title `Just a moment...`, visible text `Just a moment... Enable JavaScript and cookies to continue`. Browser-user-agent retry: HTTP 403, 5564 bytes, same title and same visible text. No festival sense, definition, or CEFR label is in either body.
- source: https://dictionary.cambridge.org/dictionary/english/festival
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: high
- class: printed-form

## String checks

Exact search of all sixteen response bodies (eight URLs, two attempts each). None of the nine strings below occurs in any body, so there is no surrounding sentence to quote. The headword token in each body is only the challenge-script path noted above, not an example sentence. No example sentence containing `going to`, `holiday`, `vacation`, `summer`, `weekend`, `birthday`, `Christmas`, `Easter`, or the headword is present.

- claim: `We thought we'd go to France for our summer holiday.` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/holiday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `Patricia is on holiday next week.` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/holiday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `Where are you going on holiday?` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/holiday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `Have you decided where you're going for your holiday(s) this year?` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/holiday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `Are you going to Ellen's birthday party next week?` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/birthday
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `We're going to my mother's for Christmas.` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/christmas
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `Is there going to be a Christmas party at work this year?` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/christmas
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `We're going to my parents for Easter.` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/easter
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

- claim: `It's Steve's birthday on Thursday - I must send him a card.` is absent from every response body fetched this run.
- source: https://dictionary.cambridge.org/dictionary/english/card
- publisher: Cambridge University Press
- pub_date: not printed on the fetched response
- accessed: 2026-12-15
- confidence: low
- class: printed-form

## Looked for and could not find

The dictionary pages did not load. These items were looked for in the fetched bodies and were not there. Their absence from Cambridge Dictionary is not established.

- Headword, sense definitions, and example sentences for holiday, birthday, Christmas, Easter, card, present, gift, and festival.
- CEFR label for holiday, time-off sense.
- CEFR label for holiday, public-holiday sense.
- CEFR label for birthday.
- CEFR label for Christmas.
- CEFR label for Easter.
- CEFR label for card, greeting-card sense.
- CEFR label for card, payment-card sense.
- CEFR label for card, playing-card sense.
- CEFR label for card, business-card sense.
- CEFR label for present as a gift.
- CEFR label for gift as a present.
- CEFR label for festival, first sense.
- CEFR label for festival, second sense.
- `We thought we'd go to France for our summer holiday.`
- `Patricia is on holiday next week.`
- `Where are you going on holiday?`
- `Have you decided where you're going for your holiday(s) this year?`
- `Are you going to Ellen's birthday party next week?`
- `We're going to my mother's for Christmas.`
- `Is there going to be a Christmas party at work this year?`
- `We're going to my parents for Easter.`
- `It's Steve's birthday on Thursday - I must send him a card.`
- Any example sentence containing going to, holiday, vacation, summer, weekend, birthday, Christmas, Easter, or the headword.
- A publication date.
