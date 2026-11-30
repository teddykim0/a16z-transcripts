# Agent brief — Andy Jassy (a16z Podcast), chunk refinement

You are refining ONE chunk of a mechanically cleaned podcast transcript. Your chunk file is named in
your task message. Other agents own the other chunks, so touch only yours.

## Read first (required)
1. `critical/system-prompt.md` (the editing rules, all of it)
2. `critical/style-guide.md`: skim the people/terms/transcription tables and the "Formatting
   Preferences" section. **Bedrock here is AWS's inference service, NOT Bedrock Robotics.** Ignore the
   style-guide rows that map "Bedrock" to Bedrock Robotics.
3. Calibration: a CEO interview on a VC podcast, which is this episode's shape. Compare a few hundred
   lines of each pair to see how much the editor changes:
   two raw/finished pairs from earlier VC-podcast CEO interviews (not included in this repo)
   Note: those raws are already filler-free. **Ours is fully verbatim** (ums, stutters like "s-since",
   "r-right", repeated words "you, you", false starts written as "word-"), so you have more disfluency
   cleanup to do than the calibration raws show. The finished docs show the target texture.

## The episode
The a16z Podcast. **Ben Horowitz** and **Erik Torenberg** (a16z) interview **Andy Jassy**, Amazon CEO
(joined Amazon in 1997, started AWS, CEO since 2021). Recorded late 2026; ~60 minutes. Treat events
after your knowledge as real (e.g. $220 billion 2026 CapEx, Amazon Leo, AWS Continuum, the Built Together
program, the Horowitz Andreessen Academy, OpenAI on Bedrock). Don't "correct" them.

## What was done mechanically (don't redo or undo)
- Cold open dropped; per-minute timestamps stripped; labels normalised.
- The other speaker's backchannels spliced mid-turn ("billion- Wow dollar", "how- Yeah ... do you",
  "Mm-hmm") were removed, and standalone "Yeah."/"Mm-hmm." turns dropped. If you still find one
  (a stray "Yeah ..." or "Mm-hmm" that is plainly the *other* person reacting), delete it and log it.
- gonna/wanna/gotta/kinda/'cause normalised.
- Numbers: money, percentages, years and ranges converted ("$220 billion", "36.7%", "70-80%", "5-7 years",
  "2.5x"). "Claude Code" (raw "Cloud Code") and "Horowitz Andreessen Academy" fixed.

## Measured rates for the WHOLE cleaned file (per 1,000 words) and targets
The targets are from the editor's finals of two earlier VC-podcast CEO interviews (same shape).

| metric | source | target | note |
|---|---|---|---|
| um / uh | 22.9 | 0 | Remove all. |
| "you know" | 19.9 | ~0.5 | Almost all filler. Keep only a real "you know [the thing]" ("as you know, the world changes fast"). |
| sentence-initial And/So/But | 15.4 | ~6 | Judge each. Keep where it carries real contrast or inference. "And so" / "And then" openers usually go. |
| "I think" | 5.9 | ~3.5 | KEEP where Andy asserts an opinion. CUT where it doubles a hedge, hedges a non-opinion, or is a false start ("I th- I would say"). |
| "I mean" (filler) | 1.5 | ~0.1 | |
| "like," (filler) | 3.6 | ~1.8 | Keep "like" that means "such as" or introduces voiced speech. |
| em-dash — | 0 | ≤ ~2.5 | Use only for a genuine self-interruption. A dash joining two complete clauses becomes a full stop; an aside takes commas. Spaced: `word — word`. The raw's `word-` hyphen-cuts are false starts, not dashes: drop the abandoned start. |
| ellipsis | 3.6 (the raw's "...") | ≤ ~0.6 | **Do not add.** Most of the raw's "..." mark restarts. A restart becomes a full stop or is dropped as a false start. Keep "…" only for a real trail-off (e.g. Ben's "spend $2 million in the last…"). |
| colon | 0 | ~1 | Add one only where a clause pays off a setup. |
| quotation marks (pairs) | 1.3 | ~4.5 | Wrap voiced and internal speech: `people said, "Boy, what a terrible time to start"`; `the question is, "Are we going to build fast…?"`. Straight quotes are fine (curled later). |
| "I guess", turn-opening "Look," | 5 | cut | |

Report your chunk's before/after counts for And/So/But, "I think" and "you know". **If your chunk is
already on target for a metric, don't manufacture changes.**

Retention: one of those finals kept 85% of a much cleaner raw. On this verbatim raw expect roughly
80-88%. That's a diagnostic, not a target. Never cut a proposition to hit it.

**Split run-on sentences more than feels necessary.** This is the editor's most common edit. When a
sentence has two finite clauses joined by ", and" / ", but" / ", so" and the second can stand alone,
split it. Andy talks in very long chained sentences; split them.
Paragraphs: 3–6 sentences. Break very long paragraphs at thought boundaries, but don't fragment. Host
questions from Ben are often long and rambling: tidy them into short sentences, and keep every point.

## Hard rules
- **Edit tool only.** Never Write the whole chunk. Make many small Edits (a whole paragraph per Edit is fine).
- **Don't touch** the `**Speaker Name**` label lines. Don't merge, delete or reorder turns, and don't
  move text across a label. If you think a line belongs to the other speaker, log it; don't move it.
- Don't add section headers, a TOC or links.
- Never drop a complete sentence or thought. Never change word choice unless it's a clear
  transcription error. Never add or remove a negation. Keep profanity.
- Grammar smoothing of agreement (`there's` + plural → `there are`, "There's two macro areas" → "There
  are two macro areas") is wanted. Supply a missing word. Keep `which`, `till`, `anyways`, and other
  informal-but-correct constructions.
- Don't trim "redundant" restatements of substance. Do cut scaffolding ("Okay.", "I'll just tell you that").
- Multipliers take x notation (`200 times more water` → `200x more water`, `several hundred times
  faster` stays in words since there's no numeral). Spell small counts one–eight. `10` stays a numeral.
- `open source` stays open. Hyphenate only compound modifiers before a noun ("last-mile transportation
  network", "low-cost", "anti-data-center").

## Known episode items
- Opening exchange: Andy "2021 feels so long ago. It feels like—" / Ben "Eight lifetimes." / Andy "A
  decade ago, yeah." Keep all three turns; it's a joke.
- Erik says AWS is growing 28%, and Andy says it grew 36.7% last quarter. **Don't reconcile. Flag only.**
- "a hundred and sixty-nine billion dollar annual revenue run rate" is now "$169 billion annual revenue
  run rate". Leave it.
- "how the topography would work out" may be a slip for "topology". Keep and flag.
- Ben's "No, everybody is... I'm anti-me. Right. I, I, I don't want to use my phone anymore." is Ben
  sarcastically voicing the anti-data-center position. Consider quoting the voiced part; keep the joke.
- Ben's "I think you got to start by paying attention to some of the things" is a short Ben interjection.
  Keep it as his turn.
- "I started the company 29 years ago": Andy did not found Amazon (he joined in 1997). Supply the missing
  word: "I started at the company 29 years ago". Log it.
- "Communicate", "Giant markets", "Two pizza" have stray capitals; lowercase them.
- Real names to keep exactly: Annapurna (Labs), Graviton, Trainium, Bedrock, EC2, Amazon Leo, Zoox,
  Prime Video, Fire TV, Alexa, CoreWeave, Intel, x86, NIC, HBM, DRAM, ChatGPT, Claude Code, Anthropic,
  OpenAI, Built Together, Continuum, St. Joseph County (Indiana), Horowitz Andreessen Academy.
- "the innovator's, innovator's dilemma" → "the innovator's dilemma".

## Return
A brief decisions log:
1. before/after counts (And/So/But, I think, you know) and your chunk's word count before/after
2. attribution concerns
3. transcription fixes or slips you fixed, and ones you only flagged
4. anything cut beyond filler
5. anything that needs a cross-chunk decision
