# a16z Transcript Editor: Session Context

*Last updated: 2026-11-30 (Andrey Fradkin & Martin Casado delivered; four a16z episodes).*

Read this file at the start of every session. It holds the project's goal, the editor's standing
preferences, how the pipeline works and why, and the lessons that earlier work paid for. Append a
short entry to the Session log at the end of every session.

## 1. Project goal

Turn raw a16z Podcast transcripts into polished, reader-ready transcripts. The deliverable is a
Google-Docs-ready `.docx` with real heading styles, bold speaker labels and clickable links.

The audience is the editor, who does the final hand pass for accuracy before publication, and
through them the readers of the published transcript. The system does all the readability work
(filler and scaffolding removal, paragraph breaks, sentence splitting, punctuation, section headers,
table of contents, links) so the editor's pass is short and focused on accuracy.

a16z episodes usually have a host (Sonal Chokshi on older episodes; Erik Torenberg, sometimes with
Ben Horowitz, on recent ones) and two to four speakers, on venture,
tech, crypto, AI, startups and policy. Expect VC and startup vocabulary, company and fund names, and
references to essays, posts and people that a general reader will not know.

## 2. Editor preferences (current)

**Fidelity**
- Never drop a complete sentence or thought. Cut discourse scaffolding freely ("Okay.", "Okay,
  cool.", "One second.", "Anyways,", a mid-turn "Absolutely."), but never cut a sentence that
  carries a proposition, even if it restates something nearby.
- Never change word choice unless it is a clear transcription error. Never "correct" jargon,
  unfamiliar product names or intentional jokes and mispronunciations. Preserve historical or former
  company names as spoken.
- Never add or remove a negation, even when the sentence reads as contradictory. Flag it.
- Light grammar smoothing is preferred: `there's` + plural → `there are`, agreement and tense slips.
  Nothing beyond that: keep `which` for `that`, `between` for `among`, `till`, `anyways`.
- Supplying a genuinely missing word is in scope. Tidying a merely informal construction is not.
- Profanity is preserved as spoken.
- Casualness is normalized: gonna → going to, wanna → want to, gotta → got to, kinda → kind of,
  'cause → because.
- Under-edit beats over-edit. When unsure, leave it and flag it.

**Style**
- Sentence-initial "And", "So", "But" that carry no meaning are cut (the editor removes about 35%
  of them). Run-ons joined with ", and" or ", but" are split into sentences. We historically
  under-split.
- Sentence-initial "I think" / "I would say" is cut where the sentence is already hedged, doubles a
  nearby hedge, or hedges a non-opinion. Keep it only where the sentence contrasts the speaker's view
  with someone else's. Target about 3.5–4 per 1,000 whatever the source rate (lesson 29). Mid-clause
  ", I think," asides go too.
  "I guess" and "Look," as tics go.
- "kind of" is often a real qualifier ("kind of in that camp"). Remove it only as a pure tic.
- Voiced and internal speech gets quotation marks ("Oh, we got dropped back in the desert").
- Em-dashes are spaced (` — `), used for genuine interruption or a clause-level aside. An em-dash
  joining two complete clauses becomes a full stop. A short plain aside takes commas; an aside that is
  long or contains its own commas keeps (or gets) dashes (lesson 31). An elaborating dash can become a
  colon. Put the dash at the clause boundary, not inside a phrase.
- Ellipses for a real trail-off and for a spoken mid-sentence pivot ("more to do with… Well,",
  "that… Again,"). Never as a container for "I don't know", never for an abandoned restart (that is
  usually a full stop), never to truncate a sentence (lesson 30).
- Thinking-aloud scaffolding ("If I could think a moment,", a turn-opening "No," before "that's a
  great question") is cut, whatever the guest. Do not brief agents to keep it.
- Colons are fine in moderation and the editor adds one to introduce an elaboration. Do not strip
  them to zero, and do not insert them to satisfy a metric.
- Numbers: spell out one to eight; leave 10 as a numeral; force nothing for nine, eleven, twelve.
  Numerals for dates, years, large quantities, percentages and money. Ranges are hyphenated with the
  unit once (`$10-15 million`, `5-10 gigawatts`, `10-15x`). Multipliers take x notation (`10x`,
  `100X`, `4-5x`), not "times". `$100K`, not `100K`.
- Hyphenation is budgeted like a word change. `open source`, `closed source`, `small scale`,
  `speed up` stay open. Genuine technical compounds do take a hyphen (`next-token-prediction`,
  `zero-days`, attributive `chain-of-thought`).
- Curly quotes and apostrophes everywhere (applied automatically at delivery).
- Paragraphs of 3–6 sentences, but do not split a paragraph that continues one thought.
- Short interjections stay as their own turns ("That was good.", "It's a bank.").
- A cold-open teaser that repeats later is dropped; the transcript starts at the host's intro.
- If a speaker retracts something on tape ("cut that"), drop it.

**Format**
- Speaker labels: `**Name**` on its own line, no colon, no blank line between label and text.
- No inline bolding of names in the body.
- Structure, when the raw has timestamps (the usual case for YouTube/Descript RTF exports): no Title
  paragraph; Heading-2 `## Timestamps` with one TOC line per section as `HH:MM:SS – Title` (each
  becomes a clickable link to its heading); Heading-2 `## Transcript`; Heading-3
  `### HH:MM:SS – Title` sections in the body. The first section is 00:00:00 by convention, even
  after a cold open. Only when the raw has no timestamps (Wilson/Dixon) use Heading-2 `## Contents`
  with plain titles.
- Section titles: short 2–5 word noun phrases. A producer's titles or in-doc TOC are a draft for
  topic, never for wording, even when they are fresh.
- Sections: one per point (a definition, claim, lesson, example or question), not per minutes (editor, 2026-11-30:
  "extract the more abstract reason why those breaks are there"). Use the production team's published chapter
  boundaries when they exist; their video times may run ahead of the transcript's, so check each.
- Never renumber timestamps; the editor re-times after their own cuts. Keep timestamp data through
  the pipeline. When the raw has only whole-minute markers, interpolate a section's time by word
  offset within its minute (`scripts/andy_jassy/timeat.py`).
- Links on by default, unless the editor says "no links" for an episode. **a16z links are primary
  sources only**: papers, reports, news about a referenced event, company announcements, shareholder
  letters, product pages, books (Amazon short links), essays, datasets, fund pages. No Wikipedia for
  most things and no generic concept explainers; still err toward over-linking within that set. See
  `critical/linking-guide.md`.
- Ad reads, if present, are set off as their own deletable `Sponsor:` section, with no load-bearing
  link inside them. Expect the editor to delete them.
- Embedded figures in a production document are for the video edit; deliver without them.

## 3. Architecture and pipeline

The full step list is in `AGENTS.md`. In short:

1. **Archive and convert.** Copy the upload to `examples/raw/`. Convert RTF/DOCX to text.
2. **Mechanical Python cleanup** (no LLM): detect producer headers by formatting, strip or set
   aside timestamps, normalize speaker labels, apply known fixes from `critical/style-guide.md`,
   normalize casualness, merge turns split by backchannels. Output a rough cleaned `.md` at roughly
   95% of the raw word count. Per-episode scripts go in `scripts/<episode>/`.
3. **Pre-process flagging**, starting with verifying speaker labels against content.
4. **Parallel edit-only agents on the most capable model available**, one per chunk of about 2,500–3,000 words (scale the chunk
   count with length). Each reads `critical/system-prompt.md`, `critical/style-guide.md` and the
   calibration material, refines prose only through small targeted edits, never rewrites the whole chunk,
   adds no headers, and returns a decisions log with its chunk's measured rates.
5. **Orchestrator combine**: merge chunks into `output/<episode>/<name>_edited.md`, then insert the
   TOC and section headers (agents cannot see neighbouring chunks).
6. **Link enrichment** per `critical/linking-guide.md`: research agents write JSON with
   `verified_via` + `evidence_query`; a deterministic script inserts them; `critical/tools/check_links.py`
   must pass before the `.docx` is built.
7. **Style audit** with `critical/tools/style_audit.py` (punctuation rates against the house baseline).
8. **Self-review** with `critical/review-prompt.md`, including a substitution-classification check.
9. **Deliver**: `critical/tools/md_to_docx.py` builds the `.docx` (runs `smart_quotes.py`, strips
   the "Suggested links (review)" section and HTML comments), then upload to Drive.

**Why hybrid.** Agents that regenerated whole transcripts in one full-file write hit stream-idle timeouts on long
episodes and spent tokens re-emitting text that was already right. Python does the mechanical work
for free and deterministically. LLM effort goes only to judgment: disfluency, attribution, rhythm,
in-context transcription errors. Each edit sends a diff, so a 10k-word chunk takes 30–60 small edits.
Parallel agents own separate files and never conflict. The orchestrator owns everything that spans
chunks: headers, TOC, cross-chunk consistency, links, audit. Rule of thumb: if you are about to
regenerate more than 500 contiguous words in one write, find a set of targeted edits instead.

Use the most capable model available for editing; a smaller model dropped passages, misattributed lines and sanitized profanity.

## 4. Input support and environment

**Sources**
- Plain text (pasted or uploaded), RTF, DOCX, Markdown, Google Docs (via Drive export).
- RTF: `libreoffice --headless --convert-to txt` often fails; `striprtf` (pip) is the default
  fallback, and a compiled-regex `finditer` tokenizer handles very large RTFs in about a second (a
  per-character slicing stripper is O(n²) and hangs). `striprtf` drops HYPERLINK field URLs, so grep
  the raw RTF for `HYPERLINK`/`http` before concluding a doc has no links.
- DOCX: LibreOffice may fail; use Python `zipfile` + `xml.etree` (snippet in `AGENTS.md`). Producer
  comments live in `word/comments.xml`. Heading styles live in `w:pStyle`.
- Rev and similar tools produce **interleaved** raws: backchannels spliced into the other speaker's
  turn (`<text>- Yeah ... <text continues>`) and single sentences split across two or three labels.
  Diagnostic: after cleanup, count paragraphs still containing `...` and turns under five words.
- Google Docs exports can carry `[a]` comment anchors (strip them before matching labels), `\&`
  escapes, `~~strikethrough~~` cut marks and heading bookmark junk.
- **A multi-tab Google Doc exports every tab back to back into one `.docx`.** Split on the repeated
  opening label/timestamp, on Title paragraphs, or on `w:sectPr` section breaks (lesson 33). A link's
  `#heading=h.xxx` identifies the intended tab.
- Audio and video are not supported (no ffmpeg/whisper installed).

**Environment**
- Python 3.11. `pip install striprtf python-docx` early; the container often lacks them.
- `jq` is required by `critical/tools/edit-transcript.sh`.
- Use the session scratchpad for temp files, not a repo-local folder.
- Egress is often restricted. Check `curl -sS "$HTTPS_PROXY/__agentproxy/status"` early. When
  curl/WebFetch are blocked, WebSearch may still work; verify a URL only when a search returns that
  exact URL with a matching title, and record the evidence. Some finance sites block the client.
  The web-search budget is shared and can run out late in link research, so batch queries
  (`"Exact Title" wikipedia; "Second Title" wikipedia`, three per query).

**Drive**
- Upload with the agent's Google Drive connector (create-file action), MIME type
  `application/vnd.openxmlformats-officedocument.wordprocessingml.document`. If the connector accepts a
  file reference, use it (one takes **`"sha256:<hex>:<absolute path>"`** in place of base64). No inline base64 is then needed,
  so a full-length docx uploads and converts to a Google Doc with headings and links intact.
- A Drive upload does not interpret Markdown or HTML on import: `text/plain` becomes a Doc with
  literal `**`/`###`, and `text/markdown`/`text/html` upload as raw files. Only a real `.docx` works.
- To download a large Drive file, export it, let the oversized tool result persist to a file, then
  `json.load` that file and `base64.b64decode` it with Bash. No bytes pass through the model.
- The upload is interactive-only; the CLI script has no Drive access.
- The Drive connector cannot replace a Doc's content. To deliver a revision, upload it as a new Doc and
  rename the old one (e.g. "… — Transcript (v1, heavy links)").

## 5. Lessons learned

1. **A hand pass measurably under-edits.** A single-threaded main-context pass applied the
   high-frequency edits at about a third of the agent rate (conjunctions 23% vs 32%, tics 0% vs 28%,
   filler 0% vs ~50%), and retention and readability looked normal. Always parallelize. If forced to
   fall back to a hand pass, measure it against a prior agent-run transcript and top up before
   delivery.
2. **Over-editing is invisible to retention and to the style audit.** A delivery was rejected with
   "you changed the original language too much" while its volume of change (6.3% of source words)
   matched an accepted one. Classifying the substitutions (deletion, punctuation, hyphenation,
   numeral, rewording, grammar) found 44 grammar "corrections" and 90 hyphenations against a baseline
   of 0 and 22. After the fix, deliveries touched 2–3.4% of source words with zero grammar rewrites,
   and the editor kept 97–99% of our sentences verbatim. Run the substitution classification on
   every delivery.
3. **A convention derived from one document is a hypothesis.** Three rules went wrong this way
   (numerals everywhere, "one through twelve", an agreement rule from one instance). Measure across
   the whole finished set before writing a rule down, and never put a one-instance rule into an
   agent brief as an imperative, because nine agents will apply it uniformly.
4. **Put measured rates and targets in the agent brief as numbers.** Agents then report their
   chunk's rate and decline to manufacture changes when already on target. Done this way, final
   rates landed within a few percent of the editor's on every metric.
5. **Em-dash overuse is the standing failure mode.** Combined files have repeatedly landed at 4–8.5
   per 1,000 against a house median near 2.5, and recent finals run 2.4–2.8. Audit the combined
   file, not chunk self-reports (per-chunk rates average the problem away).
6. **Ellipses were over-corrected.** After an "ellipses are underused" note, we shipped 25 where the
   source had 5 and the editor kept 7; on another episode they removed 4 of 9. Do not scatter
   ellipses. Brief agents that an ellipsis is for trailing off or a spoken pivot (lesson 30), and a
   mid-sentence restart becomes a full stop.
7. **Verify speaker labels by content before trusting them.** Labels have been swapped throughout a
   whole raw, swapped in regions, or lumped (one generic label covering three people). Biographical
   self-references are the tell. A turn that begins mid-sentence in lowercase is misattributed.
8. **Diff speaker ownership, not just prose.** One finalization changed the speaker on 19 paragraphs
   while 98% of prose was unchanged, and a prose-only diff showed nothing. Only 5 of the 19 were
   labels the producer had flagged; the unflagged labels were the real risk. Never state an
   attribution conclusion without looking at the labels.
9. **Find producer headers by formatting, not line shape.** A "short line without terminal
   punctuation" heuristic missed two of six headers phrased as questions. Key on font size or
   heading style, require the paragraph to have text, and cross-check the count.
10. **Number normalisation is a regex hazard.** A spell-out pass produced `5.six` from `5.6` and
    `25six` from `256`. Guard with lookarounds for digits, `.` and `,`, then grep for `\d\.[a-z]`
    and `\d[a-z]{3,}`. Exclude comma-grouped thousands when counting bare digits. Grep across
    chunks for the same quantity in two forms.
11. **Regexes that consume Markdown URLs must use the balanced-paren form**
    `(?:[^()\s]|\([^()\s]*\))*`. A first-`)` pattern truncated Wikipedia URLs like
    `Attention_(machine_learning)` in the converter, the link recorder, the insertion guard and the
    diff tooling, and shipped dead links. Use `critical/tools/record_links.py` and refuse to insert any
    URL with unbalanced parentheses.
12. **Protected-span regexes: DOTALL only on the comment pattern.** A `^\*\*.*$` label pattern under
    `re.S` swallowed the whole document and the link inserter placed zero links. Also: guard
    placeholders can nest, so expand until none survive and assert no NUL bytes remain.
13. **Validate the delivered artifact, not just the Markdown.** Compare the `.docx` hyperlink count
    with the `.md`'s after any post-link pass, check the heading list, and confirm nothing from the
    review section or logs leaked. Never write a literal HTML comment marker inside the decisions
    log, because the stripping regex ends at the inner `-->`.
14. **A producer re-cut means re-running the pipeline.** A port of an accepted edit onto a new cut
    (83% of paragraphs matching) was rejected: it shipped a hybrid of old and new sentences and once
    swapped a sentence for its neighbour. Port only if agents cannot run at all, and then normalise
    number words before matching and scan for adjacent duplicates. Carry the verified links forward,
    then list the old targets that did not carry over and re-anchor each, because anchor-matching
    silently drops links whose wording changed.
15. **A margin comment is a suggestion; a new cut of the document is an instruction.** Apply
    transcript-level FIXes (split turns, ear-checks, a missing word). Do not execute CUT, VISUAL,
    HIGHLIGHT or structural move notes; escalate structural ones at the top of the delivery message.
    Trace every instruction to its source: a note left by a previous AI session is not the
    producer's.
16. **Verify before fixing, and re-attack "could not identify."** Many apparent garbles were real
    names, products or models once searched (a company name heard as two words, a capitalised term
    read as an ordinary word, "future-dated" paper IDs that were real). Search any capitalised-ish
    noun or model name before treating it as generic or fake.
17. **Slips vs. garbles.** Fix an unambiguous slip with one obvious intended word, and log it. Flag a
    real garble and leave it as spoken; it is either genuine or the passage gets cut. Across
    independent re-transcriptions, a garble that persists is probably genuine and one that changes
    was an error. Agents must surface inferred substitutions to the orchestrator, not push them in.
18. **Cross-agent agreement is evidence.** When two agents independently flag the same term or the
    same paragraph's attribution, it is very likely right. Repeated independent flags belong at the
    top of the delivery message as a decision for the editor, not buried in a log.
19. **An agent reporting a mid-sentence chunk end may be reporting the raw.** Check the raw before
    "stitching". Source gaps and duplicated paragraphs in the raw get kept, marked and escalated.
20. **Read every decisions log before combining.** Agents caught regex damage, wrong-chunk
    instructions and too-wide rules. Derive per-chunk topic summaries from the chunk file, not the
    outline. Read agent pushback; it has corrected house rules.
21. **Measure the raw's own baseline before treating an audit flag as an error.** A quote-heavy or
    trail-off-heavy speaker will exceed the house range legitimately. Audit the instances, then
    record why a flag was left standing. Inserting punctuation to satisfy a metric is backwards.
22. **Links: demote only when you cannot identify the target, never because you cannot open it or
    the anchor is awkward.** Find the actual artifact (the article, post or paper named or
    described). Link ordinary technical jargon a general reader would not know and the episode's
    core terms once each. Do not link abstract dictionary nouns or household products. Entities get
    the bare name as anchor; claims and events get the clause. Never guess a URL slug; never use
    wikichip.org. Insert links before curling quotes, and remap anchors if research ran on the
    cleaned file but insertion runs on the edited one. Dedupe by URL after merging parts, then check
    which anchor survived. Finalize the part split before writing link-agent prompts.
23. **Word-count ratio is a diagnostic, not a target.** Clean sources land at 96–100%; interleaved
    or heavily disfluent ones at 80–85% with nothing lost. A better check is diffing the set of
    proper nouns and numbers between raw and edited.
24. **Check for takes.** Scan the first and last turns for a re-recorded intro and scan for
    duplicate openings of major segments. When a header lands mid-turn, check whether a speaker
    label is missing. Check an ad read's tail for substantive conversation before treating it as a
    unit.
25. **Header placement**: put a header where the topic is announced (the question-initiating turn),
    and re-read the two turns above every inserted header. A producer chapter marker that is also a
    spoken line stays in the body as that turn and becomes the header too.
26. **Two-source episodes**: when an audio transcript and a script or storyboard disagree, the audio
    transcript is the content authority. Sentences found only in the script need prominent
    ear-check flags.
27. **Operational hygiene.** Split chunks only after sentence-final punctuation and check the
    combined word count for a gap between chunks. Before retrying a failed agent, verify its chunk
    is byte-identical to the pristine split. Look for a new raw in the chat upload, every recently
    pushed branch and Drive (two Docs can share a title; the body's date line tells them apart).
28. **Diff at the word level before claiming where text came from**, and sanity-check any diff
    script against the file it describes. When a delivered link or term is corrected, grep the
    passage for other instances of the same error.
29. **"I think" needs a hard numeric target.** On a stacked-hedge source (11.7 per 1,000) the agents
    stopped at 6.7, keeping "opinion" uses, and in the finalization the editor cut 52 more and
    finished at 3.35. Almost all the extra cuts were sentence-openers on a claim the speaker plainly
    holds ("I think that's…", "I think the…") and mid-clause ", I think," asides. Brief about 3.5–4
    per 1,000 whatever the source rate, and keep the opinion-marker exception narrow: only where the
    sentence contrasts the speaker's view with someone else's.
30. **An ellipsis belongs at a spoken pivot.** A source with 0 ellipses, shipped with 0, came back
    with 7 (0.45 per 1,000), six of them replacing a dash, colon or scaffold where the speaker pivots
    aloud: "more to do with — well, what actually?" → "with… Well,", "that — again," → "that…
    Again,", "behavior — if" → "behavior… If". A sentence the speaker abandons and then comments on
    is a trail-off ("You couldn't help feeling… I'll answer you directly"). An abandoned restart
    with no spoken pivot is still a full stop.
31. **Which asides take dashes.** Em-dash rate is not the only test. Converting every dash aside to
    commas to hit the house rate was partly reverted: **an aside that is long or contains its own
    commas keeps (or gets) dashes; a short plain aside takes commas** ("I think — I hope —" → commas).
    The editor even added a pair around a long comma-laden aside. On a re-transcribed or dash-heavy
    source, measure the em-dash rate after combine, because agents judging each dash locally leave
    the total high.
32. **Seams in a producer's cut.** A cut of a cut is full of bad strikes: same-speaker label repeats
    are seams, and trims leave orphan fragments, splices and passages pasted twice. The editor repairs
    seams from the audio (six restorations in one final appear in no tab of the source), so **list
    every seam that reads abruptly in the delivery message with its timestamp.** Fold a cross-speaker
    completion into the sentence ("a very— / It's expensive. / —way to get feedback" → "a very
    expensive way to get feedback"), delete echo turns ("Not sufficiently." after "Or not
    sufficiently."), and **do not start a new paragraph at a seam** (the editor rejoined 26). An
    independent full transcription in another tab is the best ear-check proxy. "I agree with <host>"
    addressed to the host is a vocative: "I agree, <host>,".
33. **A splice can sit at a turn boundary.** A Descript-style raw put a speaker's opening or closing
    words onto the other speaker's turn ("I like to say / GDP, the most underrated…", "Your origin /
    Story of…"). Check the first and last sentence of every turn against who could have said it, and
    fix with content-verified, scripted repairs (`scripts/cowen_imas/fix_turns.py`).
34. **A re-cut you can't hear: the editor checks it against the older audio.** When two
    transcriptions of one recording exist, the editor restored a phrase the newer transcriber had
    trimmed and several words it lacked ("the vast *majority*", "an interlocking *web*"). **Diff the
    two transcriptions, list every phrase present only in the older one in the delivery message**
    for an ear-check, and give a section-by-section map from the new times to the old audio's times
    (a moved block needs two jumps).
35. **Supply missing words; restore quotation marks on reported speech.** One finalization supplied
    six missing words in 7,000 ("it played a big role", "a lot of material there") and turned reported
    speech back into quotes where the speaker was plainly quoting. A word used as a word gets scare
    quotes. On a narrator guest who voices everyone, a quote rate far above the house range is right;
    don't trim it.
36. **Multi-tab Google Docs.** A link carrying `#heading=h.xxx` names a heading, and that ID survives
    in the exported `.docx` as bookmark `_xxx`: grep `word/document.xml` for it to find which tab the
    editor meant. Tabs in the export may be delimited by a Title paragraph naming the tab, or (in
    another export of the same doc) only by `w:sectPr` section breaks; check which before slicing. A
    trailing thumbnail/title brainstorm after the closing line is not transcript.
37. **`critical/link-map.json` is `{"_meta", "entities"}`. Always write into `m["entities"]`.** A flat
    write once clobbered the whole map to a hundred-odd keys; it was restored from git.
38. **The Drive connector cannot replace a Doc's content.** Deliver a revision as a new upload and rename
    the old Doc (e.g. "(v1, heavy links)") so the editor can tell them apart.
39. **Interleaved backchannels inside a turn** ("$169 billion- Wow / dollar", "how- Yeah ... do you")
    can cross a paragraph break. Remove them with an exact-string list, then rejoin paragraphs that
    begin lowercase, and re-check the labels at both ends of each affected turn.

40. **Reused cleanup regexes carry their bugs to the next episode.** The stutter pass copied from the
    Cowen/Imas script treated the "s-" of "that's-" as a stuttered fragment and produced "So that'I". Guard
    fragment-dropping regexes with `(?<![\w'’])`, and grep cleaned output for `\w'[A-Z] ` and for orphaned
    contractions. (The Cowen/Imas edit was checked and was not affected.)
41. **Interleaved splices: remove the plain ones mechanically, hand the mixed ones to agents.** A regex on
    `word- <backchannel> ... Word` safely removed 55 "Yeah/Mm-hmm/Okay" splices; the 21 that carried content
    ("Usually not. Oh, okay ...") went to the agents with the rule "acknowledgment → delete; substantive →
    its own short turn". A turn-merge pass then dropped 43 backchannel-only turns that split one thought.
42. **Measure dropped content, don't eyeball it.** `scripts/fradkin_casado/coverage.py` checks that each
    source sentence's content words survive in the edit (whole file, then windowed by timestamp). It is the
    quick way to audit an agent that replaced a large block in one edit.
43. **Italic title + link:** write `[*Title*](url)`. If a link lands inside existing italics (`*[Title](url)*`),
    `md_to_docx.py` drops the link silently. Count hyperlinks in the built `.docx` against the `.md`.

44. **Crosstalk: an interjection stays only if it adds something.** The first a16z finalization changed no
    words at all (97.9% of sentences verbatim); all 10 changes removed the listener's interjections ("Yeah.", "Please.",
    "Classic.", "Well, some industries —", "I see. So that's —") and rejoined the speaker's sentence without dashes. It
    kept the ones that add content ("It's externalities.", a two-way overlap). Em-dashes 3.66 → 2.76. Rule in
    `critical/system-prompt.md` → Crosstalk.
45. **Sections are points, not minutes.** The editor rejected "one section per 3 minutes" as mechanical: a section is
    one point a reader could jump to (definition, claim, lesson, example, question); length follows from content. The
    production team's chapters (1-8 minutes) encode exactly that judgment, so use them when published.
46. **a16z links: no guest bio and no company homepage.** The editor kept 19 of 21 and removed only those two.

## 6. Current status

- **2026-11-18: this repo was split out** from a broader multi-podcast editing system, keeping the
  pipeline, tools and general rules and dropping show-specific material. It is a16z-only.
- **Four a16z episodes so far. Fradkin/Casado is hand-finalized** (`examples/finished/`, the ground truth and the
  style_audit recency target); the other three are not, so don't calibrate punctuation against them.
- **Fred Wilson & Chris Dixon (2018)**, hosted by Sonal Chokshi. Raw: `examples/raw/a16z Fred Wilson &
  Chris Dixon.txt` (pasted plain text, ~10.5k words, three speakers). Output:
  `output/a16z_wilson_dixon/a16z_wilson_dixon_edited.md` + `.docx` (~9,100 prose words, 10
  sections); cleanup script `scripts/a16z_wilson_dixon/clean_a16z.py`.
  - **The speaker labels were swapped throughout**: the turns labelled Chris were Fred Wilson (USV,
    the Twitter board, investing since '94). Fixed globally in `clean_a16z.py`.
  - The producer's 5 headers were retitled short and split to 10 for ~65 minutes. **No timestamps**
    (the source had none), so it uses `## Contents` with plain titles.
  - **No links**, at the editor's request ("no links necessary").
  - Ellipsis sits at **7.8 per 1,000** (agents over-converted false-start dashes; ~30 turns genuinely
    trail off). The audit also shows em-dash 4.08, quotes 11.24 and colons 0.00 outside range.
  - Open flags: "Eric Thornburg" ("Tech and Money" post) unverified; "the standard" → "sustaining"
    and "why does" → "why doesn't" flagged for an ear-check. Delivered as a file, not uploaded.
- **Tyler Cowen & Alex Imas (2026-11-17)**, host Erik Torenberg. Raw: YTDown Descript-style verbatim
  RTF (`[HH:MM:SS]` per turn), 141 turns, 10,655 words, 62:04. Output: `output/cowen_imas/`; scripts
  in `scripts/cowen_imas/`.
  - Splices at turn boundaries (lesson 33), fixed by `fix_turns.py` (seven content-verified repairs).
  - Four agents: And/So/But 20.7 → ~9 per 1,000, "I think" 6.3 → ~4.5.
  - 12 timestamped sections (about one per 5 minutes, flagged as mergeable). 24 inline links + 2
    suggested, papers/reports/books/essays/a dataset/a fund page only, no Wikipedia.
  - Uploaded to Drive as "Tyler Cowen & Alex Imas — Transcript".
  - Open ear-checks: Raj Chetty (raw "Ross Jette"), University of Austin (raw "you Austin"),
    "Capital in the 22nd Century" (he said 21st), "incubated Horowitz and Andreessen academy", and who
    said the closing thank-yous.
- **Andy Jassy (2026-11-20, links re-run 2026-11-23)**, hosts Ben Horowitz + Erik Torenberg. Raw:
  YTSave RTF of the YouTube video, fully verbatim, with a cold open, whole-minute `[HH:MM:SS]`
  markers mid-sentence, and interleaved backchannels. Output: `output/andy_jassy/`; scripts in
  `scripts/andy_jassy/`.
  - ~28 interleaved backchannels removed (lesson 39); two wrong boundary labels fixed ("Thanks for
    having me" labelled Ben; Ben's "for you to-" opening Andy's turn).
  - `timeat.py` interpolates section times within whole-minute markers. The interview starts at
    0:00:45 after the cold open; section 1 is 00:00:00 by convention.
  - 4 agents: 11,429 → 9,318 words (81.5%); And/So/But 15.4 → 7.5, "I think" 5.9 → 4.6. 10 sections.
  - Links: 76 inline under the old playbook, then **34 inline + 2 suggested after the editor's
    primary-source policy**; `check_links.py` 0 failing. Delivered as a Google Doc; the first upload
    was renamed "(v1, heavy links)" (lesson 38).
  - Verified real: Horowitz Andreessen Academy, AWS Continuum, Amazon's Built Together program,
    Amazon Leo.
- **`examples/finished/` holds the Fradkin/Casado final.** `critical/tools/style_audit.py` uses an embedded baseline
  aggregated from 16 earlier hand-finalized transcripts plus every file there, and blends the a16z finals into
  the recency target until there are three. When the editor returns a finalized a16z
  transcript, save it to `examples/finished/`, add it to `NEWEST_FIRST` in `style_audit.py`, and run
  the finalization diff described in `AGENTS.md` (prose, speaker ownership, links, headers).
- Calibration pairs for agents: until a finalized a16z pair exists, use the embedded house rules and
  the a16z edits for structure only (Cowen/Imas or Jassy for the timestamped form, Wilson/Dixon for
  the untimed form).

## 7. Session log

Append one entry per session: date, episode, what was delivered (word counts, sections, links), what
was new about the source, measured rates, lessons, and what is still open. Fold general lessons into
section 5 and the rule docs.

### 2026-11-18: repo split

- Created this standalone a16z repo from the multi-podcast system. Distilled the cross-session
  memory into this file; kept the pipeline, tools, rule docs and the Wilson/Dixon episode as the
  house example. No new episode was edited.

### 2026-11-30: lesson sync

- Folded later work into this repo: general lessons from two finalization diffs and a re-cut
  episode in the wider system, plus the two new a16z deliveries (Cowen/Imas, Jassy).
- New standing rules: timestamped structure (`## Timestamps` / `## Transcript` / `### HH:MM:SS –
  Title`) whenever the raw has timestamps; **a16z links are primary sources only**; "I think" target
  about 3.5–4 per 1,000; ellipsis at spoken pivots; dash-aside rule; seam handling; re-cut
  ear-check list. Lessons 29–39 added; `critical/linking-guide.md` reworked around the primary-source
  rule.
- No episode was edited.

### 2026-11-30: Andrey Fradkin & Martin Casado (a16z, defensibility)
- Raw: `examples/raw/EP - Andrey Fradkin and Martin_1.rtf` (Descript-style, 48:41, 9,904 words, 281 turns). Host
  Martin Casado, guest Andrey Fradkin (BU economist). Output `output/fradkin_casado/`; scripts in `scripts/fradkin_casado/`.
- Cleanup: 55 plain splices and 146 um/uh removed; 43 backchannel turns merged (281 → 195). 4 Opus agents in parallel.
  Final 7,650 words (77%). And/So/But 23.9 → 8.0, "I think" 8.3 → 3.4, "you know" 10.2 → 0.3.
- Orchestrator: flywheel echo turns removed, nine dangling turn-final dashes resolved, "..." → "…", ranges hyphenated,
  "World got acquired" (World Labs; AMD acquisition linked). Em-dash 3.66 (crosstalk), ellipsis 0.92, colon 0.13 (source had none).
- First delivered with 7 sections; the editor then asked for a16z's higher density, and it was re-sectioned to 16 on the
  production team's published chapters (video times ~53 s ahead of the transcript). 21 inline + 8 suggested links, all primary sources; `check_links.py` 0 failing (search evidence only:
  the container could not fetch the sites). Discovery hits: Rohlfs 1974 for "an economist at Bell Labs", the Lerner
  index described without being named, Fradkin's own OpenRouter paper, Casado's "The Empty Promise of Data Moats",
  the NBER Bing/Google paper, a16z's Clubhouse round on "an interesting investment".
- Delivered as Google Doc "Andrey Fradkin & Martin Casado — Transcript". 15 ear-checks listed in the file's DECISIONS LOG.
- Not found: the Casado–Fradkin network-effects thread on X that prompted the episode.

### 2026-11-30: Fradkin & Casado finalization diff (first a16z final)
- Saved as `examples/finished/Andrey Fradkin & Martin Casado _ Transcript.docx` (the editor edited the 7-section v1 Doc).
  Text: `output/fradkin_casado/work/finished_editor.md` (`scripts/fradkin_casado/docx_to_md.py`); changes:
  `output/fradkin_casado/work/final_diff_changes.txt`. Compared against v1 rebuilt from git through the same converter.
- 97.9% of our sentences verbatim, 99.8% word-sequence match, **no word-level changes**. All 10 change sites are
  crosstalk: interjections cut and sentences rejoined (427 → 390 paragraphs). Rates otherwise identical.
- Links: kept 19 of 21; removed the guest's faculty page and OpenRouter's homepage; added none. (Google Docs export
  split the HBR link into three runs: an artifact, not an edit.)
- Sections: the editor asked for the production team's density, then for the reason behind it rather than a
  per-minute rule. Recorded as "one section per point". **Open question:** title style. The production team's titles
  state the takeaway ("Why growing markets beat moats"); ours have been short topic labels.
- style_audit: added to `NEWEST_FIRST`, blended with the embedded recency median until there are three a16z finals.

- Delivered the final as Google Doc "Andrey Fradkin & Martin Casado — Transcript (final)": the editor's finalized text
  verbatim (374 paragraphs identical) with the 16 production-chapter sections placed on it by
  `scripts/fradkin_casado/resection_final.py` (matches each header's turn by its opening words; rejoins the
  export-split HBR link). Earlier Docs renamed "(v1, 7 sections)" and "(v2, superseded)".
