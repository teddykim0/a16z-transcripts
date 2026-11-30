# Agent brief — a16z Podcast: Tyler Cowen & Alex Imas (recorded Nov 11, 2026)

Host **Erik Torenberg** (a16z). Guests **Tyler Cowen** (economist, GMU, Marginal Revolution) and **Alex Imas**
(economist, U Chicago; AGI economics at Google DeepMind). ~62 min, ~10.9k words. Economics of AI.
Do not apply the AI/VC rows of the style guide's
transcription table blindly; use the general rules plus the fixes listed here.

## Read first
1. `critical/system-prompt.md` (whole file) and `critical/style-guide.md` (skim the tables; general rules).
2. Calibration: the editor's newest hand-finalized transcript (not included in this repo) —
   extract text with Python zipfile (see CLAUDE.md), read ~3,000 words of it to absorb sentence rhythm,
   paragraphing and punctuation density.

## Your job
Edit ONLY your chunk file, ONLY with the Edit tool (never Write the whole file). Expect ~60–120 small edits:
this source is a **verbatim Descript transcript** (heavy filler, stray commas from pauses, restarts), much
rougher than a grammar-smoothed autogen. Mechanical cleanup already removed stutters ("Fir- first"),
immediate word repeats, timestamps, and fixed several attributions.

- Keep the `**Name** {HH:MM:SS}` label lines EXACTLY as they are (the orchestrator uses the timestamps). Do not
  add section headers or a TOC.
- Smooth disfluencies: filler "like", "sort of", "kind of", "you know", "basically", "I mean", tic "right?",
  false starts ("I think there-- Tyler is exactly spot on" → "Tyler is exactly spot on"), and the many
  **spurious pause-commas** the transcriber inserted ("we're having in, incredible progress" → "we're having
  incredible progress"; "the, revenue increases" → "the revenue increases"). Remove leftover `--` restarts.
- Supply genuinely missing words; small grammar smoothing (there's + plural → there are, agreement) is wanted.
  Do NOT reword otherwise; keep the speaker's specific word.
- Break long turns into 3–6 sentence paragraphs; split run-on sentences aggressively (", and" chains).
- Quote voiced speech with straight double quotes (curly conversion happens later):
  `they're like, "Oh, you're bearish on AGI."`
- Spell out counts one–eight; keep %, money, years, 10, 120, 2,000 as numerals; multipliers as `10x`;
  ranges hyphenated (`3-5%`).
- Never drop a complete sentence or thought. Preserve humor and asides. Never add/remove a negation.

## Measured rates in the source (per 1,000 words) and TARGETS for the finished text
| metric | source | target |
|---|---|---|
| sentence-initial And/So/But | 20.7 | ~7–9 (judge each; keep real contrast/inference) |
| "I think" | 6.3 | ~4 (keep where asserting an opinion; cut doubled/redundant hedges) |
| "like" (all uses) | 9.7 | cut nearly all filler "like"; keep comparative/verb "like" |
| "sort of" / "kind of" | 3.1 / 2.7 | cut most filler uses |
| "basically" | 1.7 | cut most |
| em-dash ` — ` (spaced) | 0 | ≤ 2.5; only for a genuine self-interruption. A dash joining two complete clauses → full stop; an aside → commas; an elaboration → colon |
| ellipsis | ~0 | DO NOT ADD. Only a real trail-off. Abandoned restart → full stop or drop |
| quotes | 0 | ~4–6 (voiced speech is common here) |
| colon | ~0.1 | ~0.8–1.2, only where a clause pays off a setup |
Report your chunk's before/after counts for And/So/But, "I think", em-dash, ellipsis, quotes in your log.

## Episode-wide fixes / names (apply wherever they occur in your chunk)
- **METR report** (already fixed from "Meta/media/Minter report"; one "meter report" may remain → "METR report").
- "Erik" is the host's spelling (Tyler's "Eric, I think you'll live to 120" → "Erik").
- **Nvidia** (never NVIDIA). **Dwarkesh** ("Dorkesh" → Dwarkesh). Leopold = Leopold Aschenbrenner.
- RSI = recursive self-improvement (keep "RSI"). RLVR keep. "AI pilling"/"pilled" keep.
- **Anthropic IPO, the Hugging Face incident, the Jensen situation, the midterms, Texas flipping, Paul
  Christiano's speech** are real events in this recording's world (Nov 2026). Do not "correct" them.
- "Muse" (an AI product/agent, appears twice) — leave as spoken; in "OpenAI, Anthropic, they're Muse is in the
  game, DeepMind is in the game" smooth only the grammar ("OpenAI, Anthropic, Muse is in the game…") and log it.

### Chunk-specific notes
**chunk1 (00:00–18:02)**: "the S-1 statement" (Anthropic's IPO filing). "Hayekian concerns" keep.
Aghion–Jones–Jones paper ("Ben Jones, Chad Jones… Aghion"). "it is decidedly less than one So this could change"
→ missing full stop. "Guyana grew 40%". "3% to 4%" → "3-4%". "the Dwarkesh, the Leopolds, our friends on, who
believe that" — repair the restart, keep the names. "steel man" → "steelman". "homothetic or non-homothetic
preferences" keep. Tyler's 16:53 turn: "I do think this will likely be quicker than those, but still-" is a
trail-off; keep with an em-dash then continue. "you could say I don't know, 40%" keep "I don't know" in commas.
**chunk2 (18:02–32:48)**: "Avi Goldess" → **Avi Collis** (Brynjolfsson's GDP-B coauthor). "GDPB, which is, or
GDPD. I forgot the acronym." → "GDP-B… GDP-D?" — keep his "I forgot the acronym" but write the term as GDP-B
on first mention. "four to, 3% to 5% GDP range" → "3-5% GDP range". "Peter Thiel... atoms relative to bits".
"great stagnation" (Tyler's book *The Great Stagnation*; leave lowercase as spoken unless clearly the title).
"I've been in Alex Tabarrok's lately" keep. "Do, J-Tyler, do you think" → "Tyler, do you think". "principal-agent
theory", "mechanism design" keep. "great in quotes-" → `"great," in quotes`. "Coasean ceiling" keep. Paper:
"organizing intelligence paper" with **Andrew Koh** and **Shane Legg** — keep names. "Ricardian comparative
advantage", "mosaic intelligence", "minimal AGI" keep. "the millennium problems" keep. "a to people" → "two people".
"Strong disagree." keep (Tyler disagrees with the Christiano quote).
**chunk3 (32:48–49:03)**: "Tal, you seem more sober" → "Tyler". "the regul-regulation" → "regulation".
New Texas governor quote needs an opening quote mark: `They're like, "We just want the labor unions involved…
The others we're going to look at again."` "Maybe we'll end up with 52." keep. Erik's standalone "Yeah," /
"Yeah." between Tyler and Alex can go. "unemployment look great, rate looks great" → "the unemployment rate
looks great". "Citizens United", "Elon put in 500 million" keep ("$500 million"). Origin story: Moldova,
Transnistria, Bessarabia; "I only knew one And, of that story" → "I only knew one end of that story".
"Marginal Revolution" (Tyler's blog), "an NPR article, program with Richard Thaler" → "an NPR program". "UC San
Diego". "When the VCs And they want- ... Always ask for the origin story, they're so correct." → repair
("When the VCs always ask for the origin story, they're so correct."), log it. Chess: "Tinker Bell",
"Kasparov", "Ken Rogoff" (grandmaster economist) keep, "Demis" (Hassabis), "Deep Blue". "copium" keep. "Mercor
is working on the poets" keep. The 48:42–48:51 interleave (Erik "the systems will-" / Tyler "I-" / Erik "Are
already good at it and" / Tyler "Whatever They already have great taste") — tidy into a clean interruption
exchange; Tyler's answer starts "Whatever. They already have great taste." "Sibelius' Fifth", "Penguin Guide".
**chunk4 (49:03–end)**: "Dorkesh's essay he collaborated with somebody" → Dwarkesh's; "RG" → "r > g". Alex:
"Capital in the 21st century" — the essay by Dwarkesh and Phil Trammell is titled *Capital in the 22nd
Century*; change to "Capital in the 22nd Century" and log as a title slip. "My paper with, on economic policy for
AGI" — repair the restart. "concentr- the, reliance" → restart. Tyler 51:08: "Fire, language, electricity, and so
on That's no proof" → full stop. "And on our world on that note" → "In our world, on that note". "Machine Age
Fund" keep. Leopold's *Situational Awareness* (italic title: `*Situational Awareness*`). "Lucas critique pilled"
keep. Robin Hanson's *Age of Em*; "M" → "Em" ("Em has to come first", "Em probably will never happen"); close
the quotes properly ("Robin, AI's going to get there first." And Robin says, "No…"). "dogmatic slumbers" keep.
"Ross Jette has a new paper out on digital twins" → likely **Raj Chetty** (research center = Opportunity
Insights); change to Raj Chetty and log it as an ear-check. "incubated Horowitz and Andreessen, academy" — leave
the words but tidy commas; log it as unclear. "as with you Austin and, Minerva" → likely "the University of
Austin and Minerva"; change and log as an ear-check. "phenomenon" → "phenomena". "Gary Becker". Closing turns
are already set; leave them.

## Return
A brief decisions log (≤ 400 words): attribution calls, cuts beyond filler, uncertain fixes, before/after
rates for your chunk. Note anything in your chunk that looks like a misattribution you did NOT fix.
