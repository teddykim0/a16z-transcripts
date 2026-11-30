# Link research brief — a16z: Martin Casado & Andrey Fradkin on defensibility

Read `critical/linking-guide.md` in full first (it is the policy), then skim `critical/link-map.json` and
`examples/link-calibration.tsv` (grep them for any entity before searching the web).

Source text: `output/fradkin_casado/work/clean.md` (cleaned, not yet edited; labels carry `{HH:MM:SS}`).
Editors are smoothing the wording in parallel, so **do not edit any transcript file**. Write JSON only.

## The a16z policy (governs)
**Primary sources only**: papers, reports, news articles about a referenced event or figure, company
announcements, essays, books (Amazon short link or amazon.com page), official product/company pages,
podcast pages, specific posts. **No Wikipedia and no generic concept explainers.** Err toward
over-linking within that set; the editor trims. Calibration: the two prior a16z edits shipped 24 and 34
inline links per ~9,500 words. Economics ideas discussed in substance got their ORIGINAL paper (Coase's
"The Nature of the Firm", Hayek's "The Use of Knowledge in Society").

## Priority: discovery over convenience
Research first the things the speakers point at without naming, which a reader could not search for:
- "you and I were discussing network effects on Twitter, on X" (00:02:11): the actual post/thread.
- "the term network effect ... came from the telcos ... early 1900s" (~00:03:29): the primary source
  (e.g. AT&T / Theodore Vail's annual-report language) if the speaker's claim points there.
- Economists' definitions of network effects / externalities / two-sided markets, when discussed in
  substance: the founding papers (e.g. Rohlfs 1974, Katz & Shapiro 1985, Rochet & Tirole 2003). Link only
  where the text actually engages the idea, on the stating clause.
- "a great paper about competition in the search engine industry between Bing and Google" (~00:38–00:40?
  find it in the text): the actual paper.
- "my colleague, Andrei Hagiu, has a bunch of HBR articles": his HBR articles relevant to the
  conversation (e.g. on network effects or data as competitive advantage).
- Any essay or post by Martin Casado (a16z) that the conversation is plainly about (e.g. on data moats),
  when the text discusses that idea.
- The flywheel concept's primary source, if the discussion engages it.
- Then named things: "Justified Posteriors" (the podcast), World Labs, CoreWeave, ElevenLabs, OpenRouter,
  Clubhouse's rise and fall (a news story on the event, not the company page), anything else specific.
  Do NOT link household names used in passing (Google, Facebook, Amazon, Airbnb, Uber, Microsoft).

**Unnamed ideas** (a speaker describing a named law or principle without naming it, e.g. Metcalfe's law
for "value grows with the square of the users"): put them in the JSON with `"placement": "suggested"`
unless a primary source (the original paper/essay) exists, then `"inline"`.

## Verification (mandatory)
Never guess a URL or construct a slug. Every URL must be one you saw in a search result or fetched page.
Never use wikichip.org. Prefer the publisher's own page (journal DOI, NBER, HBR, a16z.com, the company).

## Output
Write a JSON list to the path given in your task. One object per link:
```
{"ts": "00:02:11", "locator": "<6-12 words copied from clean.md around the anchor>",
 "anchor": "<the shortest words in that passage to carry the link>", "entity": "...",
 "url": "...", "type": "paper|essay|news|announcement|product|podcast|book|post|unnamed-concept|unnamed-source",
 "placement": "inline|suggested", "confidence": "high|medium|low",
 "verified_via": "search|fetch|map|calibration", "evidence_query": "<the query whose results listed this exact URL, or 'link-map'>",
 "note": "<why this page; the runner-up you considered>"}
```
Return a short summary: count inline/suggested, and anything you searched for but could not find.
