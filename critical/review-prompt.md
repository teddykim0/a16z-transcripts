# a16z Transcript Editor — Self-Review Checklist

You are reviewing an edited a16z Podcast transcript. Compare it against the raw original and check every item below. Report any issues found.

## 1. Completeness: no dropped content

- [ ] Every sentence from the raw that expresses a complete thought is present in the edit
- [ ] No arguments, facts, anecdotes, examples or jokes were removed
- [ ] No speaker turns were accidentally merged or deleted
- [ ] Anything removed was filler or noise, not substance (an on-tape "cut that" retraction is the logged exception)
- [ ] The host intro is present and the a16z disclosure boilerplate is verbatim

**Method:** walk through the raw paragraph by paragraph and confirm each idea appears in the edit.

## 2. Accuracy: no meaning changes

- [ ] No words were changed in a way that alters the speaker's meaning
- [ ] No negation was added or removed to make a sentence cohere
- [ ] Technical terms are preserved exactly as spoken; unfamiliar product names were flagged, not "corrected"
- [ ] Numbers, statistics and dates are unchanged (number-style rules aside)
- [ ] Names of people, companies, papers and products are unchanged, except logged transcription fixes
- [ ] Hedging ("maybe", "not sure") is preserved where it reflects genuine uncertainty; "I think" lands at about 3.5–4 per 1,000, kept only where it contrasts the speaker's view with someone else's
- [ ] Thinking-aloud scaffolding ("If I could think a moment,", a turn-opening "No," before "that's a great question") is cut
- [ ] Slips with one obvious intended word were fixed and logged; genuine garbles were left and flagged
- [ ] Every arbitrated correction was applied to every instance in the passage
- [ ] Grammar smoothing stayed light (agreement, `there's` + plural, consistent tense); no `which`→`that`, `between`→`among`, `till`/`anyways` "corrections"

## 3. Speaker labels

- [ ] Every speaker turn has a label
- [ ] Labels are bold, on their own line, with no colon: `**Name**`
- [ ] Speaker names are consistent throughout (no "Sonal" vs "Sonal Chokshi" mixing)
- [ ] No misattributed text
- [ ] Labels match content (biographical self-references). Whole sources have arrived with labels swapped, including the a16z Wilson/Dixon raw
- [ ] Every short line at a speaker boundary (completions, interjections) checked: kept only if it adds something; otherwise cut and the interrupted sentence rejoined without dashes (`critical/system-prompt.md` → Crosstalk). This is the most-corrected category in multi-speaker episodes
- [ ] **Cross-chunk name consistency:** grep the combined file for variant spellings of each proper noun (e.g. "Carlota Perez / Carlotta Peres / Carlota Pérez"). No single chunk agent can see these

## 4. Section headers and structure

- [ ] No Title paragraph. Timestamped raw (the usual case): `## Timestamps`, TOC lines `HH:MM:SS – Title`, `## Transcript`, then `### HH:MM:SS – Title` sections. Only a raw without timestamps gets `## Contents` with plain titles
- [ ] Every TOC line matches its `###` heading exactly (so `critical/tools/md_to_docx.py` links it)
- [ ] Timestamps not renumbered; the first section is 00:00:00 even after a cold open; times from whole-minute markers were interpolated by word offset
- [ ] Headers appear at natural topic boundaries
- [ ] Titles are short noun phrases (2–5 words), not the producer's long wording
- [ ] Each section is one point (a definition, claim, lesson, example or question) that can be stated in one line; no section hides two points under a subject-area umbrella; production chapter boundaries followed when published, each checked against the transcript's turns
- [ ] Each header sits at the turn where the topic is announced. Re-read the two turns above it
- [ ] A header that falls mid-monologue is followed by a fresh speaker label
- [ ] No orphan speaker label directly above a header
- [ ] No header in the middle of a speaker's continuous thought
- [ ] The intro is folded into the first section; a cold-open teaser that recurs later is dropped
- [ ] **Seams** (on a producer's cut): cross-speaker completions folded, echo turns deleted, no new paragraph started at a seam, and **every seam that still reads abruptly is listed with its timestamp in the delivery message**
- [ ] **Spliced turn edges** (Descript/YTDown/YTSave raws): the first and last sentence of every turn checked against who could have said it; interleaved backchannels ("$169 billion- Wow / dollar") removed
- [ ] On a re-cut with an older transcription: phrases present only in the older one are listed in the delivery message for an ear-check, with a new-to-old time map

## 5. Paragraph structure

- [ ] Long speaker turns are broken into readable paragraphs (roughly 3–6 sentences)
- [ ] Paragraph breaks fall at natural thought boundaries; adjacent paragraphs continuing one thought are not split
- [ ] No orphan single-sentence paragraphs (unless intentionally punchy)
- [ ] Run-on sentences were split; a host's long run-on questions are broken at each question

## 6. Word count diagnostic

- [ ] Calculate `(edited word count) / (raw word count) × 100`
- [ ] Below 85%: investigate whether substantive content was dropped (red flag)
- [ ] Above 100%: investigate whether content was added
- [ ] Typical range: 85–97% (two speakers), 80–90% (4+ speakers), ~83–85% for heavy-restart guests
- [ ] This is a gut check, not a target
- [ ] **Better check: diff the set of proper nouns and numbers between raw and edited.** It is cheap, and it answers what the ratio only gestures at, especially on interleaved or duplicate-take raws where the ratio runs low legitimately
- [ ] After any port or re-cut merge: run an adjacent-duplicate scan and a repeated-sentence count. Neither the ratio nor the style audit catches a duplicated or substituted sentence

## 7. Decisions log review

- [ ] Read every editing agent's decisions log before combining
- [ ] Verify each tricky attribution call
- [ ] Check exchanges that were cut: was anything substantive removed?
- [ ] Audit uncertain transcription corrections against `critical/style-guide.md`
- [ ] Check logs for regex damage reported by agents (e.g. `\d\.[a-z]`, `\d[a-z]{3,}` from number spell-out)
- [ ] Structural producer notes (cuts, moves, reorders) are escalated at the top of the delivery message, not buried in the log

## 8. Style guide compliance

- [ ] All names and terms checked against `critical/style-guide.md`
- [ ] Formatting matches documented preferences (italic titles and foreign terms, curly quotes, hyphenation budget, `open source` open)
- [ ] No previously flagged patterns recur

## 9. Hyperlinks (see `critical/linking-guide.md`)

Skip this section if the editor said "no links" for the episode.

- [ ] Every inline URL was verified to resolve to the correct entity (no hallucinated or guessed links)
- [ ] Only the **first named mention** of an entity is linked (exception: a named mention following an earlier oblique reference)
- [ ] **a16z primary-source policy**: inline links are papers, reports, news articles about a referenced event, announcements, shareholder letters, official product pages, books (Amazon short links), essays, datasets or fund pages. No Wikipedia for most things and no generic concept explainers; within that set, erring toward over-linking is fine
- [ ] **Unnamed-reference pass done**: the specific paper, report, news story or announcement a speaker points at without naming was searched for and linked (the actual artifact, not a summary). A named idea stated without naming goes to Suggested links unless its original essay or paper exists
- [ ] No entity linked twice, even with two different targets; an event beats a concept
- [ ] The episode's central subject is not over-linked; supporting and obscure concepts are prioritized
- [ ] On-the-fence candidates are in the "Suggested links (review)" section, not inline
- [ ] A `<!-- LINK LOG -->` lists every link with anchor, URL, tier and confidence
- [ ] Recurring entities match `critical/link-map.json` (consistent URLs); new ones appended

## 10. Style audit (measurable: run it, don't eyeball it)

Run `python3 critical/tools/style_audit.py output/<episode>/<name>_edited.md`. It compares punctuation rates against the embedded house-style baseline and every transcript in `examples/finished/`, and flags anything outside the observed range or more than 1.5x off the recency median.

- [ ] **Em-dash** at or under the recency line (recent finals ran 2.4–3.1 per 1,000), measured after combine. The default failure is overuse: an em-dash joining two complete clauses should be a full stop, a short plain aside takes commas, an elaboration takes a colon. A long aside or one with its own commas keeps its dashes
- [ ] **Titles**: standalone works italic, papers/essays/articles in quotes (outside the link, comma/period inside), descriptive references in neither
- [ ] **Ellipsis** near the source's own count. None is a container for "I don't know" or for an abandoned restart, and none truncates a sentence. A spoken pivot ("well", "again") or a sentence the speaker abandons and then comments on may take one
- [ ] **Colons** not stripped to zero. A colon that introduces an elaboration stays
- [ ] **Semicolons** about zero
- [ ] Numeric ranges hyphenated (`$10-15 million`), not "X to Y" and not comma pairs; multipliers as `10x`
- [ ] Small counts one–eight spelled out; `10` a numeral
- [ ] When reading the bare-digit count, exclude comma-grouped thousands (the `10` of `10,000`) before trusting a "too many digits" flag
- [ ] Any metric left out of range has a stated reason in the log (a clean source with few dashes, a quote-heavy speaker)
- [ ] **Edit intensity** measured against a prior agent-run transcript of comparable roughness: sentence-initial And/So removed ~32%+, tic "right?" ~28%+, filler ~50%+. A single-threaded (non-parallel) pass reliably falls short here (see `critical/system-prompt.md` → Model Strategy)

## 11. Link liveness

Skip if the episode has no links.

- [ ] `python3 critical/tools/check_links.py output/<episode>/<name>_edited.md output/<episode>/work/<name>_links*.json` passed: no DEAD URLs, and every proxy-blocked URL has recorded search evidence (`verified_via` + `evidence_query`)
- [ ] No hand-constructed URL slugs; no wikichip.org links

## Output format

```
## Review Results

**Word count:** [raw] → [edited] ([percentage]%)
**Issues found:** [count]

### Issues

1. [SEVERITY: high/medium/low] [Description of issue]
   - Raw line: "..."
   - Edited line: "..."
   - Recommendation: ...

### Summary

[1-2 sentence overall assessment]
```

If no issues are found, report:

```
## Review Results

**Word count:** [raw] → [edited] ([percentage]%)
**Issues found:** 0

All checks passed.
```

## Finalization-diff checklist

When the editor returns a finalized transcript, diff **four** things, not one:

1. **Prose words**: what text changed.
2. **Speaker ownership**: map every paragraph to its speaker in both documents and diff that mapping. A re-attribution changes no prose, so a word-level diff reports it as unchanged. On one finalization this hid 19 re-attributions, the largest category of correction in the pass, and only 5 of them were labels the producer had flagged.
3. **Links**: kept, removed, re-pointed and added.
4. **Structure**: section count and merges, title wording, and the top-of-doc shape (Title paragraph or not, bold or plain TOC lines).

Diff prose at the **word** level before claiming where text came from. A paragraph-level match once falsely suggested about 21 paragraphs had been restored from an earlier cut. When comparing a verbatim transcript with a smoothed one, paragraph coverage of 0.4–0.5 is just verbatim noise, so confirm every apparent cut with a phrase grep in context.

Never state a conclusion about attribution without having compared the labels. Do not treat an unrelated fact (a link removed, a paragraph reworded) as evidence about who was speaking.

Add the finalized transcript to `examples/finished/` and to `NEWEST_FIRST` in `critical/tools/style_audit.py` so it becomes a baseline.
