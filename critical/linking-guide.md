# Linking Guide: Hyperlink Enrichment

*Calibrated against the editor's finalized transcripts from this system's earlier work (seven
finalizations, 756 real links). House link choices live in `examples/link-calibration.tsv`
(`anchor<TAB>url`). Mine it for source choices, and reuse `critical/link-map.json` for recurring
entities.*

## Links are on by default

Every a16z episode goes through link enrichment unless the editor opts it out. The editor may say
"no links" for an episode: the Wilson/Dixon episode (`output/a16z_wilson_dixon/`) shipped with "no links
necessary". When an episode is opted out, skip this stage entirely, skip `critical/tools/check_links.py`,
and say so in the delivery message.

## Where this runs in the pipeline

After chunks are combined and the Contents list and section headers are inserted, before the `.docx`
delivery. **Edit tool only**: never rewrite the file. Inline Markdown links become real hyperlinks when
`critical/tools/md_to_docx.py` converts the file for delivery.

Insert links **after** every spelling arbitration and **before** `critical/tools/smart_quotes.py` curls
the text. A spelling corrected after the link pass loses its link, and curled apostrophes make anchors
miss.

## Calibration facts (headline)

- **The editor links aggressively.** Finished transcripts ran from about one link per 98 words to one
  per 230 words. VC/founder conversations ran lighter, at 46-74 links per episode. Assume an hour-long
  a16z episode wants several dozen links, and a long, technical one wants 100+.
- **Wikipedia is ~55% of links, not 100%.** The rest are explainers, primary sources, papers, news,
  X profiles, firm pages, books, videos and cross-references. Picking the *right kind* of source matters.
- **Link core-subject terms once, at first mention; don't skip them.** In an AI episode the editor linked
  "AI safety", "AI alignment", "superintelligence" and "LLM" even though the whole episode was about
  them. Link a core term **once** at its first named mention, then never again.
- **Also link foundational concepts a layman wouldn't know**, even if they're basic *within the field*:
  GPUs, gradient descent, topology, hill climbing, order of magnitude (when it carries meaning). The
  test is "would a general reader know this", not "would a technical reader".

The full set of lessons is in "Calibration facts from past finalizations" below.

## Source playbook: pick the link type by what the thing IS

| Thing mentioned | Link to | Examples |
|---|---|---|
| **Technical term / jargon** | The clearest **explainer** (often not Wikipedia) | tokens → blogs.nvidia.com/blog/ai-tokens-explained; context length → ibm.com/think/topics/context-window; KV cache → huggingface.co/blog/not-lain/kv-caching; GPU kernel → modal.com/gpu-glossary; inference → cloud.google.com/discover/what-is-ai-inference |
| **General concept / phenomenon** | Wikipedia | brain-computer interfaces, quantum computing, cross-entropy, catch-up growth (investopedia) |
| **Named idea / essay / hypothesis** | The **primary source** | "The Bitter Lesson" → incompleteideas.net; "scaling hypothesis" → gwern.net; an essay title → the author's own site |
| **Academic paper** | **arXiv** (or the official PDF) | DeepSeek R1 → arxiv.org/abs/2501.12948; prover-verifier → arxiv.org/abs/2407.13692 |
| **Person: VC / founder / operator** | **Firm team page** or **X profile** | a partner → the firm's /team/ page or x.com/<handle> |
| **Person: a16z partner or staff** | The **a16z.com team page** when one exists, else X profile | find the page by search; never construct the slug |
| **Person: researcher / academic / public figure** | Wikipedia, personal site, Google Scholar, or a faculty/bio page | |
| **The guest(s)** | A **bio page** at intro: firm team page, faculty page, company bio, or LinkedIn | not a Wikipedia stub or a press release |
| **Company / fund / lab** | Wikipedia (established) or homepage (startup) | established VC firms, chipmakers → Wikipedia; a young startup → its homepage |
| **Product / feature** | Official product page | Claude Code → claude.com/product/claude-code; Robotaxi → tesla.com/robotaxi; Trainium → aws.amazon.com |
| **Book** | **Amazon** (`amzn.to` short link), title italicized | `[*Guns, Germs, and Steel*](https://amzn.to/...)` |
| **Referenced real-world event** (funding, policy, hire, lawsuit, acquisition) | A **news article** about it | a $3B raise → techcrunch; an acquisition → theverge/cnbc; a state AI bill → natlawreview; export controls → axios/csis |
| **"When we spoke / as I said at that talk / one of your posts"** | The **other episode / talk / clip / post** (anchor the whole phrase) | an earlier a16z Podcast episode, a YouTube talk with `?t=`, a blog post |
| **Tweet referenced** | The specific X post | x.com/<handle>/status/... |

## Anchoring rules

- Anchor the **natural phrase**. **Entities and terms get the bare name**: "epitaxy", not "Epi is short
  for epitaxy"; "GPT-4", not "GPT-4 era"; "monorepo", not "the monorepo". **Events, claims and sources
  get the clause**: "SSI has raised $3 billion", "you guys announced last week", "I recently published a
  blog post". Long-clause anchors are for a paper, a news story or a claim, never for a term.
- **First *named* mention** for entities (people, companies, concepts). If first referenced obliquely
  and **named later**, link the named mention, since a reader who skipped the first wouldn't connect
  the name. **An abbreviation counts as a new named mention** (an intro "Alignment Research Center" and
  a later "ARC" can both be linked).
- Don't relink the same entity repeatedly. A recurring core term gets one link at its best source.
  The editor occasionally links an entity twice; first-mention dedupe stays our default.
- A speaker's repeated "my article/post" may point to different artifacts. Check whether a later
  mention names a *different* thing before deduping.
- Don't link the host's or guest's own name in the body beyond the first contextual mention.

## What still isn't linked

- Truly everyday words with no specific referent, and plain abstractions whose only target is a
  dictionary definition (see lesson 6).
- The same entity over and over (dedupe to first named mention).
- Anything whose URL can't be **verified** to resolve to the right thing → bottom list, never inline.

## URL resolution & verification

**HARD RULE: never construct or guess a URL slug, and never use WikiChip (`wikichip.org`).** Every URL
must come from a page you fetched or from a search result that listed that exact URL. One past delivery
shipped four WikiChip links that the editor found dead. Search still *finds* WikiChip pages in its
index, so search evidence cannot catch the problem: the domain is banned outright. Use Semiconductor
Engineering, Wikipedia or a primary source instead. The same audit found 3 URLs that no search could
surface (a corporate newsroom page, a research-institute slug, a LinkedIn profile) and 4 that live at a
slightly different address (`/publications/` vs `/research/`, a `/company/stories/` path, a `/global/`
prefix, a lowercase path). **Guessed or remembered paths are a real failure mode.**

- Link-research agents must record, for every entry, `"verified_via": "fetch"|"search"` and
  `"evidence_query"` (the query whose results listed the URL, or "fetched"). No evidence, no link.
  `"verified_via": "map"|"prior"|"calibration"` passes only when the URL appears in `critical/link-map.json`,
  `examples/link-calibration.tsv`, or a `*.tsv` beside the JSON (e.g. `work/prior_episode_links.tsv`).
- **Before building the `.docx`, run
  `python3 critical/tools/check_links.py output/<episode>/<name>_edited.md output/<episode>/work/<name>_links*.json`.**
  It fetches each URL. Where the egress proxy blocks fetching, as it does in most cloud sessions, it
  accepts a URL only with recorded search evidence. It exits non-zero on anything DEAD, banned or
  unevidenced. Fix or demote every failure before delivery.

Resolution order:

1. **`critical/link-map.json` first**: reuse the cached URL for recurring entities (consistency and
   speed); append newly resolved ones. Check `examples/link-calibration.tsv` for the editor's own choice
   for the same anchor.
2. Otherwise resolve per the source playbook above, then **verify the URL resolves to the right entity**
   (web fetch/search; guard disambiguation: which "Miller", which "Alex"). For people, confirm the X
   handle or team page belongs to the right person.
3. Unverifiable → bottom list, not inline. But see lesson 5: demote only when the target genuinely
   cannot be identified.

## Confidence → placement

| Confidence | Placement |
|---|---|
| **High** (verified, unambiguous, clearly worth linking) | Inline `[anchor](url)` |
| **Medium** (verified, but a judgment call on relevance) | Inline, and noted in the link log |
| **Low / on-the-fence** (uncertain target or marginal) | **Not inline**: "Suggested links (review)" section at the bottom |

## Link log (appended at end)

After any "Suggested links (review)" section, append an HTML comment auditing every link:

```
<!-- LINK LOG
| Anchor | URL | Type | Confidence | Note |
|---|---|---|---|---|
| The Bitter Lesson | http://www.incompleteideas.net/IncIdeas/BitterLesson.html | essay/primary | High | named idea |
| Bill | https://x.com/bgurley | person/X | High | Bill Gurley, VC |
-->
```

`critical/tools/md_to_docx.py` strips the "Suggested links (review)" section and the `<!-- LINK LOG -->`
from the delivered `.docx` (they stay in the repo `.md`).

## a16z emphasis

a16z episodes are VC/tech conversations, often with 2-4 speakers, across crypto, AI, startups and
policy. Density is moderate to high, rising with how technical the episode is.

- **People:** VC and founder guests → firm team page or X profile; a16z people → the a16z.com team page
  when it exists (found by search, never a constructed slug). Link each guest's name at the intro to a
  bio page.
- **Companies and funds** → Wikipedia (established) or homepage (startup).
- **Milestones** (a raise, an acquisition, a launch, a bill) → the news article about that event.
- **Jargon** (crypto, ML, infrastructure) → explainers; **named essays and theses** → the primary source;
  **papers** → arXiv.
- **Cross-references** to earlier a16z Podcast episodes, talks, or a16z posts → that episode or post,
  verified by search.

## Calibration facts from past finalizations

Each finalization was diffed link-by-link against what we shipped (kept / removed / re-pointed /
added). The numbers:

| Finalization | We shipped | Editor kept | Removed | Added | Final | Density |
|---|---|---|---|---|---|---|
| A | 71 | 50 | a few (~15 re-pointed) | 58 | 108 | ~1 per 230 words |
| B | 50 | 44 (88%) | 6 | 34 | 87 | |
| C | 134 | 116 (87%) | 18 | 35 | 151 | |
| D | 145 | 132 (91%) | 13 | 12 | 145 | right |
| E | 68 | 55 (81%) | 13 (4 re-pointed, 13 re-anchored) | 19 | 75 | ~1 per 178 words |
| F | 139 | 136 (98%) | 3 | 28 | 167 | ~1 per 98 words |
| G | 108 | 99 (92%) | 5 (4 re-pointed) | 4 | 107 | ~1 per 188 words |

The keep rate is consistently 81-98%. Where we missed, **we under-linked**: the editor added far more
than they removed in every finalization but the two most recent, where density was right.

1. **Density.** Aim for roughly one link per 100-230 words, higher for technical or history-heavy
   episodes. Don't stop at a "healthy-looking" count: check that each section has links (lesson 12).

2. **Link the episode's core terms once.** RL, LLMs, deep learning, alignment, weights, SFT and pass@1
   were all added by the editor in an AI episode where we had let them slip. One link each, at first
   mention.

3. **Link ordinary technical and infrastructure jargon.** The editor added package manager, sandboxes,
   virtual machine, Bash, GPUs, LLMs, pull request, telemetry, gradient updates, vulnerability, prompt
   injection, ablations, model-weight exfiltration, ML, online learning and tokens. We had explicitly
   rejected "package manager" and "sandbox" as too well known: wrong. A term the speaker glosses in-line
   still gets a link.

4. **Find the actual artifact: news for events, primaries for ideas.** The misses had one shape: **we
   linked the dictionary and missed the news.** Every referenced event, figure or quote gets its news
   piece (a WSJ story on AI progress in math, a Quanta story rather than the problem database it
   describes, an Atlantic piece on a mathematician's post, the specific match article rather than one
   link on "Go"). A named idea takes its primary source even when only alluded to: a phrase that is an
   essay's title links to that essay. An essay beats the tweet that coined a term when one exists.
   **A primary report belongs on the phrase that asks for it** (a host's "summarize the incident" →
   the incident report PDF). A vague phrase about a real event ("a very challenging moment for
   cybersecurity") links to that event.

5. **Demote only when you cannot identify the target.** This lesson repeated in four finalizations.
   Every primary we parked in "Suggested links" (a technical-report PDF, a forensic timeline, an
   incident article, a research org) the editor pulled inline. A researcher we called unverifiable went
   to his personal GitHub page; an anchor we declined as ambiguous ("GBs") went to NVIDIA's Blackwell
   page; a concept we said had "no single referent" got a newsletter explainer. Spend the search instead
   of demoting, and never demote because the anchor is awkward or the page was hard to open.

6. **Household names and everyday words: it depends on the episode.** The test is whether the link
   gives the reader a **specific referent in this episode's context**.
   - When the episode is *not about* the thing, household names and labs are wallpaper. In AI episodes
     the editor removed links on OpenAI, Anthropic, ChatGPT, Minecraft, Upwork, TSMC, Claude Code, SATs,
     poker and "the AI safety space", and bare homepage links to Amazon, GitHub and Steve Jobs. If such
     an entity is worth linking at all, use Wikipedia, not the homepage.
   - When the episode *is about* the thing, link its basic nouns once: a chips episode linked
     transistor, CPU, capacitor, diode and TSMC; a history episode linked llama, smallpox and silk, each
     re-pointed to the episode's angle (llama → Inca animal husbandry, silk → Silk Road).
   - Plain abstractions were removed every time: diminishing returns, power law, paradigm shift,
     oligopoly, economies of scale, vertical integration, butterfly effect, human capital, common
     knowledge, martial law. Distinctive *named* concepts were added: Potemkin village, gene drive,
     pidgin, behaviorism, FUD.
   - **Rule:** link a basic noun once if the episode is about it, or if an article on its role *in this
     story* exists. Skip it if the reader can infer it from the sentence and the only target is a
     dictionary definition. Before dropping a common noun, look for the article about it in this
     episode's context.

7. **Search before treating a name as generic.** Model names that looked like codenames were real
   models with system cards and press. Words that read as ordinary (`autoresearch`, `benchmaxxing`, a
   benchmark name, a product feature called `Tab`, `REINFORCE`) were repos, terms of art, product pages
   and algorithms. Link each model version to its announcement or system card, and re-check whether a
   model or incident now has a Wikipedia article before reaching for news.

8. **Prefer the specific, and the purpose-built explainer.** The exact Hugging Face model page over the
   org page; the specific repo over the general one, with context deciding which (a bare "nanoGPT" means
   Karpathy's repo; "the nanoGPT speedrun" means modded-nanogpt). Purpose-built explainers beat
   Wikipedia for techniques (LLM-as-a-judge → evidentlyai, GRPO → cameronrwolfe, weights → Stanford
   HAI, SFT → the Hugging Face LLM course), but Wikipedia beats a vendor doc for an established concept
   (perplexity, RLHF, scaling laws) and was preferred over a corporate homepage for an established
   company. Use Wikipedia section anchors for a specific event (`Article#Death`) over the article about
   an object. Non-English Wikipedia is fine when no English article exists.

9. **Link the guest's name to a bio page.** At the intro, link each guest to their faculty page, firm or
   company bio, or LinkedIn, not a Wikipedia stub or a press release. The editor linked one interviewee
   we had left unlinked as "no profile found": demote only when no target exists. For a16z guests, the
   firm team page or X profile; for a16z people, the a16z.com team page when it exists.

10. **Don't "normalize" a URL a producer supplied.** We rewrote a producer's `arxiv.org/pdf/...` link to
    `/abs/`; the editor changed it back.

11. **Books go to `amzn.to`, title italicized.** `[*Title*](https://amzn.to/...)`. Playful explainers
    are fine where they fit (a gaming wiki for "KD ratio"). The editor also links tweets and YouTube
    talks.

12. **Parallel link agents.** Link research parallelizes across parts of the transcript. Finalize the
    part split before writing the per-agent prompts: on one episode a rebalanced split left a whole
    section with zero links because its agent assumed another part owned it. After merging, run a
    **per-section link-coverage check**, **dedupe inline links by URL across parts keeping the first**,
    then re-check first-named-mention.

13. **The re-cut trap: porting anchors silently under-links.** On one re-cut, seven of the 35 links the
    editor added were links we already had in earlier versions and lost when we carried links forward by
    exact anchor match. Every entity whose surrounding wording changed in the new transcription drops,
    and the loss is invisible because the density metric still looks healthy. **On a re-cut, port the
    anchors AND re-run link research on the diff:** list the previous version's link targets that did not
    carry over and re-anchor each one against the new text before accepting the set. Run the port after
    every spelling arbitration (one link was lost to a spelling corrected after the port).

14. **When an episode follows a related one, start from the editor's finished links.** Extract the links
    from the finished `.docx` of the earlier episode first; they are editor-verified URLs for the shared
    entities. Cross-reference the earlier episode itself when the speakers refer back to it.

15. **Verify every URL; never WikiChip; never guess a slug.** See "URL resolution & verification".
    Research JSON carries `verified_via` + `evidence_query` per entry, and `critical/tools/check_links.py`
    must pass before the `.docx` is built.

## Maintenance

- After each finalized episode, diff the editor's links against ours (kept / removed / re-pointed /
  re-anchored / added that we missed) and add a row to the calibration table above, plus any new lesson.
- Update `critical/link-map.json` with newly confirmed entity → URL pairs.
- Append new `anchor<TAB>url` pairs to `examples/link-calibration.tsv`.
- If the editor opts an episode out of links, note it so the next similar episode can ask up front.
