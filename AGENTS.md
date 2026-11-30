# a16z Transcript Editor — Agent Instructions

These instructions are for any AI coding agent that can read and edit files in this repo and run commands. `CLAUDE.md` and `GEMINI.md` are one-line pointers here, so tools that look for those names load this file too.

Read `critical/SESSION_CONTEXT.md` at the start of every session for full project context, goals, and history.

## Interactive Editing Workflow

The editor drops raw transcripts into the chat as uploads (or pastes them). There is no `raw/` folder.
Copy each upload into `examples/raw/` (keep its original filename) before working on it:

1. **Read** `critical/system-prompt.md` and `critical/style-guide.md`
2. **Load calibration examples.** Use a hand-finalized pair from `examples/finished/` (with its raw in
   `examples/raw/`) first: **`examples/finished/Andrey Fradkin & Martin Casado _ Transcript.docx`** (raw
   `examples/raw/EP - Andrey Fradkin and Martin_1.rtf`; our delivery `output/fradkin_casado/work/delivered_v1.md`) is the first
   a16z final, a two-person argument-dense conversation. Study what the editor changed (all crosstalk; see
   `output/fradkin_casado/work/final_diff_changes.txt`). Pipeline-edited reference episodes in `output/`, raws in `examples/raw/`:
   - `andy_jassy/` (2026, Ben Horowitz + Erik Torenberg; verbatim YouTube RTF, cold open, timestamps): the best match for a CEO or founder interview
   - `cowen_imas/` (2026, Erik Torenberg; Descript-style RTF, two guests, timestamps): the best match for a multi-guest ideas conversation
   - `a16z_wilson_dixon/` (2018, Sonal Chokshi; plain text, no timestamps)

   These three are not hand-finalized. Study them for structure, section headers and paragraph rhythm, and take
   punctuation from the rules and the style audit. The Wilson/Dixon edit in particular over-uses ellipses
   (7.8 per 1,000 against a house range of 0.25–2.28). Extract DOCX text via Python zipfile (see below).
3. **Convert** if needed (RTF via `libreoffice --headless --convert-to txt`, or Python regex strip)
4. **Mechanical Python cleanup** (do NOT regenerate the transcript with an LLM at this step). A short Python script handles:
   - **Find the source's own section headers by FORMATTING, not by line shape.** Producer-supplied headers are a distinct paragraph style. In RTF they carry a larger `\fsNN` (e.g. `\fs28` = 14pt vs `\fs22` = 11pt body). In DOCX they carry a Heading `w:pStyle`. Parse paragraph by paragraph and key on that. A "short line with no terminal punctuation" heuristic **will** miss headers phrased as questions (two of six were once missed this way and landed in the body as stray text). Always cross-check the count of detected headers against the distinct-style paragraph count.
   - Strip per-turn `[HH:MM:SS]` timestamps, but keep them aside: the timestamp of the first turn under each section header is needed if the episode gets timestamped headers
   - Normalize speaker labels (`Name:` on own line → `**Name**` on own line, no colon)
   - Apply known transcription fixes from `critical/style-guide.md` (find-replace by regex)
   - Normalize casualness: gonna → going to, wanna → want to, gotta → got to, kinda → kind of, 'cause → because
   - Merge consecutive same-speaker turns split by short backchannels ("Yeah." / "Right." / "Got it.")
   - Drop standalone backchannel-only turns when they only break a continuous thought
   - Output: a cleaned `*.md` file at ~95% of raw word count, structured but still rough
   - **Number normalisation is a regex hazard.** A spell-out pass once produced `5.six` from `5.6` and `25six` from `256`. Guard with lookarounds for digits, `.` and `,` on both sides, then grep the output for `\d\.[a-z]` and `\d[a-z]{3,}` damage. Agents caught it in their decisions logs, so read every log before combining.
   - A producer chapter marker that is also a speaker's spoken line stays in the body as that turn **and** becomes the header.
   - Keep the a16z intro and the legal disclosure boilerplate ("the content provided here is for informational purposes only…") verbatim.
5. **Pre-process flagging.** Note obvious issues to handle in editing: consecutive same-speaker turns that survived merging, third-person self-references, ambiguous "he/she"/"my cofounder" attributions.
   - **Verify the speaker labels by content before trusting them.** The Wilson/Dixon source had the labels swapped throughout, and another source had three swapped regions. Biographical self-references are the tell. See `critical/system-prompt.md` → Pre-Processing, which also covers interleaved (Rev) raws and duplicate takes.
6. **Edit with parallel sub-agents on the most capable model available. Make targeted edits only (the agent's find-and-replace or patch tool); never rewrite a whole file. ALWAYS parallelize.**
   A single-threaded hand pass measurably under-edits (measured once at 23% vs 32% on conjunctions and 0% vs
   28% on tics), and the shortfall is invisible without measuring. If capacity forces a hand fallback,
   measure against a prior agent-run transcript and top up before delivery. Split the cleaned transcript into 4–5 chunk files (~2,500–3,000 words each) and dispatch parallel sub-agents, one per chunk. If your tool cannot run sub-agents, run a separate session on each chunk rather than one pass over the whole file. Each agent:
   - Reads `critical/system-prompt.md` and `critical/style-guide.md` and the calibration example
   - Receives its chunk file path and a list of known transcription fixes / attribution traps for the episode
   - Refines prose **only through targeted edits**: smoothing disfluencies, breaking long turns into 3–6 sentence paragraphs, fixing in-context transcription errors, resolving ambiguous attributions
   - Does NOT add section headers or TOC (those are added in the combine step)
   - Does NOT rewrite the whole chunk in one go
   - Returns a brief decisions log
   - **Brief hygiene.** Put the source's measured per-1,000 rates (sentence-initial And/So/But, "I think", em-dash, ellipsis, colon) and the targets in the brief as numbers. Agents then report their chunk's rate and decline to manufacture changes when they are already on target. Derive any per-chunk topic summary from the chunk file itself, not from an outline. Trace every instruction to its source: never pass along a margin note's suggestion as if the producer had said it. If the raw is interleaved (Rev), name split-sentence reassembly in the brief with worked examples. **Give agents the crosstalk rule (`critical/system-prompt.md` → Crosstalk): an interjection stays only if it adds something; otherwise cut it and rejoin the sentence without dashes.** **Tell agents an ellipsis is only for a real trail-off. A mid-sentence restart usually becomes a full stop.** (On the Wilson/Dixon edit, the agents over-converted false-start dashes to ellipses.)
7. **Combine** the refined chunks into `output/<episode>/<name>_edited.md`
8. **Insert TOC and section headers** with targeted edits (the orchestrator does this, not the agents, since they can't see neighboring chunks)
   - **Titles: name the point.** (Open question for a16z, 2026-11-30.) The production team's chapter titles state the takeaway or pose the question, about 5–6 words: "Why growing markets beat moats", "When more users make a product worse", "Is a flywheel a network effect?", "Why Google wins with a tiny edge". Our short topic labels ("Flywheels", "SaaS moats") say what is discussed, not what the reader learns. Until the editor decides, keep titles short but make them carry the point where a few words can. The older house rule, from long-form finals: 2–5 words, noun phrase. In past finalizations the editor shortened nearly every long title, including ones preserved verbatim from a producer's own TOC: "Tens of thousands of agents, an impossible task, and a universal cheat" → "Agents get kicked off". **A producer's TOC is a draft to follow for topic, not wording.** Deferring to the producer's wording has been wrong even when their titles were fresh: the two titles the editor changed in one finalization were exactly the two where we had dropped our own shorter draft for the producer's.
   - **Section breaks: one section per point, not per minutes.** A section is one point a reader could jump to and come away with: a definition, a claim, a lesson, a worked example, or a new question. Break where the conversation starts delivering a new point, not where the subject area changes. Tests: (1) can you state the section's takeaway in one line? If it has two, split it; (2) would a reader want to jump straight here? A named example (a company's story) or a piece of evidence (a paper, a number) usually earns its own section; (3) don't split one continuous argument just because it runs long. Length follows from content: the a16z production team's chapters for Fradkin/Casado ran from about 1 minute (the flywheel question, the Clubhouse example) to about 8 (one argument about where SaaS moats come from), 16 in 49 minutes. Our first pass grouped by subject area ("Platforms, data and flywheels") and hid three separate points under one umbrella. a16z conversations are argument-dense and published as video with chapters for skimming and sharing; the transcript's TOC serves the same reader. **When the production team has published chapters (YouTube/X), use their boundaries**: they encode exactly this judgment. Their times are video times and can run ahead of the transcript's (about 53 s on Fradkin/Casado), so check each chapter against the turns and keep the transcript's own times.
   - **Structure (raw has timestamps, the usual case for YouTube/Descript exports):** no Title paragraph. Start with Heading-2 `## Timestamps`, then one TOC line per section reading `HH:MM:SS – Title`, then Heading-2 `## Transcript`, then `### HH:MM:SS – Title` sections. Use the time of the first turn under each header. The first section is `00:00:00` by convention, even after a cold open. When the raw has only whole-minute markers, interpolate by word offset within the minute (`scripts/andy_jassy/timeat.py`). **Don't renumber timestamps**, because the editor re-times the TOC after their own cuts.
   - **Raw without timestamps** (Wilson/Dixon): the same layout with Heading-2 `## Contents` and plain titles.
   - `critical/tools/md_to_docx.py` turns every TOC line under `## Timestamps` or `## Contents` that matches a later `### …` heading into a clickable link to that heading.
9. **Link enrichment** (targeted edits only, see `critical/linking-guide.md`). Links are on by default, but the editor can opt an episode out (Wilson/Dixon: "no links necessary").
    - **a16z policy: primary sources only.** Papers, reports, news articles about a referenced event or figure, company announcements, shareholder letters, official product pages, books (Amazon short links), essays, datasets. **No Wikipedia for most things and no generic concept explainers.** Still err toward over-linking within that set, because the editor trims. (Jassy went 76 → 34 inline under this rule; Cowen/Imas shipped 24, none of them Wikipedia.)
    - **Value = discovery, not convenience.** The best link is the specific paper, report, news story or announcement a speaker points at without naming ("they published a plot", "the METR report came out"). Research those first. A named principle stated but never named (e.g. "that's not the way it works for AIs" → Moravec's paradox) goes to Suggested links unless a primary source exists. Every link brief asks for this pass explicitly.
    - **Find the actual artifact**: the original article or paper, not a summary of it. Pick the page that best serves the reader, and record the runner-up in the research JSON `note`.
    - Weigh each candidate against the interview's subject: don't trivially link the episode's central topic
    - Link the **first *named* mention** (if first referenced obliquely and named only later, link the named mention)
    - Consult `critical/link-map.json` first; **verify every URL** (web fetch/search, guard disambiguation) before inserting
    - High/medium confidence → inline `[anchor](url)`; on-the-fence → a "Suggested links (review)" section at the bottom
    - Append newly resolved entities to `critical/link-map.json`
    - **Never guess a URL slug, never use wikichip.org** (a past delivery shipped four dead WikiChip links and 7 missing or misaddressed URLs). Research JSON must carry `verified_via` + `evidence_query` per entry, and **`python3 critical/tools/check_links.py output/<episode>/<name>_edited.md output/<episode>/work/<name>_links*.json` must pass before the `.docx` is built**
10. **Style audit (measurable).** Run `python3 critical/tools/style_audit.py output/<episode>/<name>_edited.md`. It compares
    punctuation rates against the house baseline (aggregates from 16 hand-finalized transcripts, plus anything in `examples/finished/`). It flags anything outside the observed range
    and anything more than 1.5x off the recency median. The system's standing failure mode is
    **em-dash overuse**: any em-dash joining two complete clauses should be a full stop, and a plain
    aside takes commas. **Do not add ellipses.** Use one only for a real trail-off, never as a container for "I
    don't know" or for an abandoned restart (in one finalization the editor cut 18 of our 25; in another, 4 of 9). See `critical/system-prompt.md` → Punctuation. Don't strip colons to zero either. Fix before delivering.
    Also confirm numeric ranges are hyphenated (`$10-15 million`), not "X to Y" or comma pairs.
11. **Self-review** using the checklist in `critical/review-prompt.md`, auditing the decisions logs and verifying:
    - Word count ratio (diagnostic, not target)
    - No orphan speaker labels above section headers
    - No dropped substantive content
    - Profanity preserved
    - Attribution traps resolved correctly
    - Links: only first-named mentions, no unverified URLs inline, episode subject not over-linked
12. **Append decisions log + link log as HTML comments** at the bottom of the edited file for the editor's reference
13. **Report** the review results and deliver the edited transcript
14. **Archive** the raw input to `examples/raw/`, and any hand-finalized version the editor returns to `examples/finished/` (named `<Guest> _ Transcript.docx`). It joins the `critical/tools/style_audit.py` baseline automatically; add its name to `NEWEST_FIRST` in that script.
15. **Save** the edited output to `output/<episode>/`: the final `.md` and `.docx` at the top of that folder, and every intermediate (cleaned file, chunks, link JSONs, briefs, logs) in `output/<episode>/work/`. Put the episode's one-off scripts in `scripts/<episode>/`. `<episode>` is a lowercase slug such as `a16z_wilson_dixon`
16. **Deliver as a Google-Docs-ready file** (fixes formatting loss). Curly quotes/apostrophes are applied automatically: `critical/tools/md_to_docx.py` runs `critical/tools/smart_quotes.py` (URL-safe straight→curly conversion) on the Markdown before building the `.docx`. To also curl the repo `.md` in place, run `python3 critical/tools/smart_quotes.py output/<episode>/<name>.md` before generating the `.docx`. A Drive upload does NOT interpret Markdown or HTML on import (`text/plain` converts to a Doc but keeps literal `**`/`###`; `text/markdown` and `text/html` upload as raw files). The reliable path is a real `.docx` with actual styles:
    - Run `python3 critical/tools/md_to_docx.py output/<episode>/<name>_edited.md` → produces `output/<episode>/<name>_edited.docx` with real Heading-3 sections, bold speaker labels, clickable TOC and hyperlinks. It auto-strips the "Suggested links (review)" section and `<!-- ... -->` comments from the delivered copy (they stay in the repo `.md`).
    - Upload it with your tool's Google Drive connector, if it has one (`title` = "`<Guest> — Transcript`", MIME type `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, optionally into an "Edited Transcripts" folder). If the connector accepts a file reference instead of inline base64, use that: one connector takes `"sha256:<hex>:<absolute path>"`, which avoids pasting a large file through the conversation. Without a Drive connector, hand the editor the `.docx` to upload themselves. It opens in Google Docs with full formatting (or pick "Save as Google Docs").
    - Return the Drive URL to the editor.
    - The upload step is interactive-only (the standalone `critical/tools/edit-transcript.sh` has no Drive access); the `.docx` itself can still be generated in the CLI flow.

### Production notes in a source document

A producer's working `.docx` may carry comments (`word/comments.xml`). Extract them, but sort them:
- **Apply the transcript-level FIXes**: "SPLIT TURN" notes (merge the turn the transcriber broke),
  ear-checks on a garbled term, and a genuinely missing word.
- **Do not act on CUT / VISUAL / HIGHLIGHT notes, or on structural NOTEs that move or replace recorded
  speech.** Those are video-edit proposals. **A comment in the margin is a suggestion; a new cut of the
  document is an instruction.** Once, the producer's next cut deleted both passages the notes had
  proposed to *move*.
- **Escalate the structural ones to the top of the delivery message**, with timestamps and the exact
  edit each would need. Never bury a reorder-or-not decision in the decisions log.

Figures embedded in a production doc are for the video edit, not the reading transcript. Extract them to
`output/<episode>/<name>_figures/` and reference them in the repo `.md`, but deliver the `.docx` without
them unless asked (`md_to_docx.py` supports local `![](path.jpg)` images if wanted).

### A producer re-cut: re-run the pipeline; porting is a last resort

When a producer sends a new cut, re-run the pipeline (extract, clean, dispatch the agents) even if most
paragraphs still match. A port once matched 83% of paragraphs and was still rejected: the earlier edit
was calibrated to the earlier cut, the port shipped a hybrid of old and new sentences, and one round of
matcher debugging had silently substituted a sentence for its neighbour. Port only when the agents cannot
be run at all. If you do port, normalise everything the edit changes (e.g. number words) before matching,
and run an adjacent-duplicate scan and a repeated-sentence count on the output.

Carry the **links** forward, because they are verified URLs, not prose, then apply the
`critical/linking-guide.md` re-cut rule. Two things a producer's re-cut never carries forward, so re-apply them
every time: the transcript-level FIXes (transcriber-split turns), and the consecutive same-speaker turns
that their trim creates. Strikethrough marking a cut is load-bearing but not infallible, because
producers generate it with scripts. Report every signature of a bad strike (an orphaned body, a partial
strike that leaves no terminal punctuation or starts mid-sentence) instead of trusting it. A re-cut can
also contain new recording, so diff for it. On a re-cut, also diff the turn structure and the host's
questions against the earlier transcription: a turn the earlier cut had and the new one absorbed is a
repair, not an edit. A multi-tab Google Doc exports every tab back to back into one `.docx`, so split it
on the repeated opening speaker label.

### Why the hybrid pipeline (Python cleanup + Edit-only refinement)

Having agents regenerate the entire transcript in one full-file write caused stream timeouts on long episodes and burned tokens on content that was already in place. The hybrid pipeline:
- Spends zero LLM tokens on mechanical cleanup (timestamps, speakers, casualness, known fixes)
- Spends LLM tokens only on judgment work (disfluency smoothing, attribution, paragraph rhythm)
- Each edit sends just a diff, so a 10k-word file requires ~30–60 small edits per chunk instead of one massive rewrite
- Parallel agents on chunk files don't conflict (each agent owns its file)
- The orchestrator (the main agent session) handles cross-chunk concerns: TOC, section headers, consistency checks

**Rule of thumb:** if you're about to regenerate >500 contiguous words in one write, stop and find a set of targeted edits instead.

### DOCX Text Extraction (for loading examples)

LibreOffice may fail on DOCX files. Use Python instead:
```python
import zipfile, xml.etree.ElementTree as ET
z = zipfile.ZipFile('path/to/file.docx')
tree = ET.parse(z.open('word/document.xml'))
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
for p in tree.findall('.//w:p', ns):
    texts = [t.text for t in p.findall('.//w:t', ns) if t.text]
    print(''.join(texts) if texts else '')
```

## When the Editor Finalizes a Transcript

After the editor does their final hand pass and saves it to `examples/finished/`:

1. **Diff** the system output against the finalized version
2. **Identify** patterns: corrections, formatting changes, content the editor restored or removed
3. **Diff the links**: which of our links the editor kept, removed, or re-pointed, and which links they added that we missed. This reveals their real aggressiveness and taste
4. **Update** `critical/style-guide.md` with any new term spellings, names, or preferences
5. **Update** `critical/linking-guide.md` (thresholds/tiers), `critical/link-map.json` (newly confirmed entity→URL pairs) and `examples/link-calibration.tsv` from the link diff
6. **Update** `critical/SESSION_CONTEXT.md` with lessons learned
7. **Suggest** any updates to `critical/system-prompt.md` if recurring issues are found
8. **Add** the finalized file's name to `NEWEST_FIRST` in `critical/tools/style_audit.py`

## File Locations

```
AGENTS.md            this file (repo root; CLAUDE.md and GEMINI.md point here for tools that look for those names)
README.md            overview for people new to the repo
critical/            the system itself: read and maintain these
  system-prompt.md     core editing rules (modify when patterns emerge)
  style-guide.md       living reference for names, terms, preferences, known transcription errors
  linking-guide.md     hyperlink-enrichment policy
  review-prompt.md     self-review checklist
  SESSION_CONTEXT.md   cross-session memory (always update at session end)
  link-map.json        cache of recurring entity → canonical URL
  tools/               md_to_docx.py, smart_quotes.py, style_audit.py, check_links.py,
                       record_links.py, edit-transcript.sh (run from the repo root)
examples/raw/        every raw received (archive chat uploads here)
examples/finished/   the editor's hand-finalized versions (ground truth; style_audit baselines)
examples/link-calibration.tsv   house anchor → URL choices
output/<episode>/    final .md + .docx on top; intermediates in work/
scripts/<episode>/   one-off per-episode scripts
```

## Key Rules

- **Never** drop complete sentences or thoughts
- **Never** change word choice unless it's a clear transcription error
- **Small grammar smoothing is preferred**: `there's` + plural → `there are`, and agreement/tense slips. Prefer a grammar-smoothed source's wording for these small fixes. No rewording beyond that.
- **Never grammar-correct spoken English beyond that.** `which` for `that`, `between` for
  `among`, `till`, `anyways`: the editor keeps all of these. Supplying a genuinely *missing* word is
  in scope; tidying a construction that is merely informal is not. See `critical/system-prompt.md`.
- **Budget hyphenation like a word change.** `open source` stays open (21 open vs 4 hyphenated
  across finished docs), as do `closed source`, `small scale`, `speed up`.
- **Never** "correct" technical jargon or unfamiliar terms
- Under-edit > over-edit
- Speaker labels: `**Name**` on its own line, no colon
- Section headers: `## Timestamps` TOC (or `## Contents` when the raw has no timestamps) + `## Transcript` + short `###` titles (see `critical/system-prompt.md`)
- Hyperlinks: primary sources only, added automatically per `critical/linking-guide.md` unless the editor opts out. Verify every URL, link first-named mentions, don't over-link the episode's subject
- Final delivery is a `.docx` (via `critical/tools/md_to_docx.py`) uploaded to Drive, so bold names, headings and links survive in Google Docs without copy-paste
- Always load a calibration example before editing
- Always update `critical/SESSION_CONTEXT.md` before ending a session

## CLI Pipeline

For batch/standalone use: `./critical/tools/edit-transcript.sh <input-file> [--no-review]`

Set `TRANSCRIPT_PROVIDER` (`anthropic`, `openai` or `gemini`), `TRANSCRIPT_MODEL` (that provider's most capable model ID) and the provider's API key (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` or `GEMINI_API_KEY`). See the script for details. The interactive workflow above
produces noticeably better edits; the CLI is a single-pass fallback.
