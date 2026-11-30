# Linking Guide: Hyperlink Enrichment

*Calibrated against the editor's finalized transcripts from this system's earlier work (nine
finalizations, about 930 real links) and against the editor's own link brief for a16z. House link
choices live in `examples/link-calibration.tsv` (`anchor<TAB>url`). Mine it for source choices, and
reuse `critical/link-map.json` for recurring entities.*

## THE a16z RULE: primary sources only

This is the governing link policy for every a16z episode. Every other section of this guide applies
**inside** it.

**Link only to primary sources:** papers, reports, news articles about a referenced event or figure,
company announcements, shareholder letters, official product pages, books (Amazon short links),
essays, datasets and fund pages. **No Wikipedia for most things, and no generic concept explainers**
(what is inference, what is run rate, what is "AI native"). Within that set, **still err toward
over-linking**: the editor trims.

- The editor's brief, in their words: "stick to links for only things like papers and stuff… err on
  overlinking… no need to wiki link to most things."
- Measured: Andy Jassy went from 76 inline links (the old, Wikipedia-and-explainer playbook) to
  **34 inline (+2 suggested)** under this rule; Cowen/Imas shipped **24 inline + 2 suggested, no
  Wikipedia**.
- **The top priority is the specific paper, report, news story or announcement a speaker points at
  without naming it** ("a study came out last year", "they just announced", "the METR report"). See
  "Link a reference the speaker makes without naming it" below.
- **Wikipedia is an exception, not a default.** Use it only when no primary source exists for a
  thing the reader genuinely needs and the editor has asked for it, or as a "Suggested links
  (review)" entry the editor can promote. A named concept the speaker states without naming
  (Moravec's paradox) goes to Suggested links unless its original essay or paper exists, in which
  case link that inline.
- Filtering by URL domain (as `scripts/andy_jassy/triage_links.py` does) is a quick check: any `wikipedia.org`,
  `investopedia.com`, `britannica.com` or vendor "what is X" page in the inline set needs a reason.

## Links are on by default

Every a16z episode goes through link enrichment unless the editor opts it out. The editor may say
"no links" for an episode: the Wilson/Dixon episode (`output/a16z_wilson_dixon/`) shipped with "no links
necessary". When an episode is opted out, skip this stage entirely, skip `critical/tools/check_links.py`,
and say so in the delivery message.

## Where this runs in the pipeline

After chunks are combined and the TOC and section headers are inserted, before the `.docx`
delivery. **Targeted edits only**: never rewrite the file. Inline Markdown links become real hyperlinks when
`critical/tools/md_to_docx.py` converts the file for delivery.

Insert links **after** every spelling arbitration and **before** `critical/tools/smart_quotes.py` curls
the text. A spelling corrected after the link pass loses its link, and curled apostrophes make anchors
miss.

## Calibration facts (headline)

- **a16z density is set by the primary-source rule, not by the general calibration.** An hour-long
  a16z episode lands at roughly 25-40 inline links (Cowen/Imas 24, Jassy 34). Within the primary-source
  set, err toward over-linking; the editor trims.
- **Elsewhere the editor links aggressively.** On the earlier finalizations (other shows, where
  Wikipedia and explainers were welcome) density ran from about one link per 98 words to one per 230,
  and Wikipedia was about 55% of links. Those numbers describe how hard the editor looks for targets,
  not which targets an a16z episode takes.
- **Core-subject terms and foundational jargon** (LLM, GPUs, inference, run rate) were linked to
  Wikipedia or explainers on those earlier shows. On a16z they are **not** linked unless a primary
  source exists for the specific thing said (the paper that introduced it, the product page for the
  named product, the report that measured the figure).

The full set of lessons is in "Calibration facts from past finalizations" below.

## The governing principle: discovery over convenience

A link on something the speaker names mostly saves the reader a search. A link on something the text
describes but never names reveals that it exists, which the reader could not easily learn from the
text. **Rank every candidate by how hard the target is to discover from the text:**

1. **Discovery links, the highest value.** Papers, reports, events, results or sources the text points
   at without naming: the actual news story behind "solving two Millennium Prize Problems", the paper
   behind "they published a plot", the earlier a16z episode behind "as we discussed last time", the
   shareholder letter behind "I wrote about this a few years ago". Search hard for these and never
   trade them away for volume.
2. **Disambiguation links.** A name a reader could search but would land on the wrong thing or
   struggle to find: a little-known person, an internal codename, a product that shares its name with
   something else.
3. **Convenience links.** A named entity with an obvious page. On a16z these are wanted only when the
   page is a primary source (the company's announcement, the product page, the fund page). They are
   the first to cut when a passage is dense, and never a reason to skip a pass for the first two kinds.

When a research agent's count runs high, check that the share of tier 1 links isn't low. A long list of
convenience links with no discovery links fails the editor even if every URL is correct.

## Link taste: the best page, not the default page

Once a target is chosen, **pick the page that will best help this reader understand it**, within the
primary-source set. The default page (a homepage, a press-release index) is a fallback, not the goal.

- **Search for quality, not just existence.** Run at least one query aimed at the best artifact (the
  paper's own page or PDF, the original announcement post, the report's landing page, the chart of the
  exact figure cited), not only the first hit.
- **What wins:** the original paper or report over coverage of it; the company's own announcement over
  a trade-press rewrite; a chart or dataset of the exact number a speaker cites over an article that
  mentions it; the specific shareholder letter over the investor-relations index; the canonical essay
  on the author's own site over a repost.
- **What loses:** SEO explainer farms and listicles, vendor marketing pages, a paywalled article when
  an open primary is as good, and anything thinner than the source it summarizes.
- **Match the page to the reader's need at that moment.** A claim built on a dataset needs the chart;
  a quoted line needs the source text; a referenced event needs the news story.
- **Record the runner-up.** The research JSON `note` names the alternative considered and why the
  chosen page beat it ("Reuters summary vs. the company's own post; the post has the numbers"). The
  editor can then swap it, and the next finalization diff shows whose taste won.

## Link a reference the speaker makes without naming it (HIGH PRIORITY)

A speaker often points at a specific paper, report, study, announcement or event without naming it:
"a study came out showing…", "they just announced a deal", "the report found 40%". The reader doesn't
know there is a name to look up. **On a16z this is the top priority**, because the target is almost
always a primary source.

The same move applies to ideas: a speaker can state a known, named principle without naming it. In one
finalization the editor linked the sentence "But that's not the way it works for AIs", said while
explaining that what is easy for humans is hard for machines and the reverse, to Moravec's paradox. Our
research had missed it because it only looked for *named* things.

- **Do a separate research pass for it.** Read each turn and ask: is the speaker pointing at a
  specific paper, report, dataset, announcement, letter, lawsuit, deal or event? Is the speaker stating
  a known principle, effect, paradox, law or result (Goodhart's law, Jevons paradox, Amdahl's law,
  comparative advantage, the bitter lesson, the lump-of-labour fallacy)?
- **Anchor the sentence or clause that states it**, not a keyword. Use the shortest span that carries
  it ("But that's not the way it works for AIs", "a study came out last year").
- **This overrides "first named mention"** only when the thing is never named. If the speaker names it
  later, link the named mention instead.
- **Placement on a16z:** an unnamed paper, report, announcement or event → inline when found and
  verified. An unnamed named *concept* → "Suggested links (review)", unless its primary source (the
  original essay or paper, such as Sutton's "The Bitter Lesson" for the bitter lesson) exists, in which case
  link that inline.
- **Confidence:** high or medium when the sentence is close to a textbook statement or plainly refers
  to one identifiable item. If it only gestures, use the suggested list.
- Every link brief must ask for this pass explicitly, and every research JSON tags these entries
  `"type": "unnamed-concept"` (or `"unnamed-source"` for a paper/report/event) so the hit rate can be
  measured on the next finalization.

## Source playbook: pick the link type by what the thing IS

The a16z default is always a primary source. Wikipedia appears only in the exception column.

| Thing mentioned | a16z default (primary source) | Examples | Exception |
|---|---|---|---|
| **Academic paper / working paper** | **arXiv**, the journal page, NBER, SSRN or the official PDF | DeepSeek R1 → arxiv.org/abs/2501.12948; an economics working paper → nber.org/papers/... | |
| **Report / study / dataset** | The publisher's **report page or PDF**, or the dataset itself | the METR report → metr.org; an Opportunity Insights study → its paper page; a statistic → the agency's table | |
| **Referenced real-world event** (funding, policy, hire, lawsuit, acquisition, launch) | A **news article** about that event, at the first mention | a $3B raise → techcrunch; an acquisition → theverge/cnbc; a state AI bill → natlawreview; export controls → axios/csis | |
| **Company announcement / milestone** | The company's **own announcement** (newsroom, blog post), else news | a program launch → the company's press post | |
| **Shareholder letter / memo / filing** | The letter or filing itself | an annual shareholder letter → the company's IR PDF; an S-1 → sec.gov | |
| **Product / feature / service** | Official product page | Trainium → aws.amazon.com/ai/machine-learning/trainium | |
| **Named essay / thesis / idea with an author** | The **primary source** on the author's own site | "The Bitter Lesson" → incompleteideas.net; an a16z essay → a16z.com/... | |
| **Book** | **Amazon short link** (`link.amazon/…`; `amzn.to` on earlier finals), title italicized | `[*Guns, Germs, and Steel*](https://link.amazon/...)` | |
| **Fund / firm / startup** | The **fund page or homepage** | a fund → its fund page; a startup → its homepage | Wikipedia only if the editor asks |
| **The guest(s)** | **No link on a16z.** The editor removed our guest bio (faculty page) on Fradkin/Casado | | |
| **Person: a16z partner or staff** | The **a16z.com team page** when one exists | find the page by search; never construct the slug | X profile |
| **Person: VC / founder / operator / academic** | Firm team page, faculty page, personal site, or X profile | | Wikipedia only for a public figure with no other page, and only if the editor asks |
| **"When we spoke / as I said at that talk / one of your posts"** | The **other episode / talk / clip / post** (anchor the whole phrase) | an earlier a16z Podcast episode, a YouTube talk with `?t=`, a blog post | |
| **Tweet referenced** | The specific X post | x.com/<handle>/status/... | |
| **Named concept stated or named** (Moravec's paradox, Jevons paradox) | The original essay or paper if one exists | the bitter lesson → incompleteideas.net | otherwise Wikipedia in **Suggested links (review)** |
| **Technical term / jargon / general concept** | **Not linked** | inference, run rate, AI native, tokens | a concept explainer only if the editor asks |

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

a16z episodes are VC/tech conversations, often with 2-4 speakers, across crypto, AI, startups,
economics and policy. **Primary sources only** (see the rule at the top); within that set, err toward
over-linking.

- **Papers, reports, studies, datasets** → the paper or report itself. These are the core of an a16z
  link set: on Cowen/Imas nearly every inline link was a paper, report, book, essay, dataset or fund page.
- **Milestones and events** (a raise, an acquisition, a launch, a bill, a lawsuit) → the news article
  about that event, or the company's own announcement.
- **Operating claims** (a shareholder letter, an S-1, an earnings figure) → the letter or filing.
- **Products and programs** → the official product or program page.
- **People:** guests → no bio link on a16z (editor removed it); a company is linked through its announcement or the news about it, never its homepage; a16z people → the a16z.com team page when it exists
  (found by search, never a constructed slug).
- **Companies and funds** → homepage or fund page, and only when the company's own page tells the
  reader something; household names (Amazon, Google, Nvidia) stay unlinked unless a specific
  announcement is being discussed.
- **Jargon and general concepts** → not linked. **Named essays and theses** → the primary source.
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
| H (biography/history) | 57 (+2 suggested) | 51 (89%) | 6 re-pointed | 6 | 63 | ~1 per 112 words |
| I (three-speaker AI) | 120 (+4 suggested) | 110 (92%) | 10 | 4 (added or re-pointed) | 114 | |
| **Fradkin/Casado (a16z, first a16z final)** | 21 (+8 suggested) | 19 (90%) | 2: guest bio page, company homepage | 0 | 19 | ~1 per 400 words |

The keep rate is consistently 81-98%. Where we missed, **we under-linked**: the editor added far more
than they removed in the earlier finalizations, and in the four most recent density was about right.

a16z deliveries so far (not yet hand-finalized), under the primary-source rule:

| a16z episode | Inline | Suggested | Notes |
|---|---|---|---|
| Wilson/Dixon (2018) | 0 | 0 | opted out ("no links necessary") |
| Tyler Cowen & Alex Imas | 24 | 2 | papers, reports, books, essays, a dataset, a fund page; no Wikipedia |
| Andy Jassy | 34 | 2 | first shipped 76 inline + 5 suggested under the old playbook; re-run under the rule |

**Finalization H lessons (biography/history):**
- **Books → Amazon short links** (`link.amazon/B0…`): the editor re-pointed all four of our full
  `amazon.com/dp/` URLs. They also linked an intro reference to the guest's book series to its Amazon page.
- **Find the actual artifact, again.** Our trade-press *summary* of a newspaper investigation became
  the newspaper's article itself; a business-news piece on a failed rail project became a local
  outlet's story on its failure. Search could not reach the newspaper's site for verification, so we
  settled for a secondary source; the editor didn't. **Put the primary article inline, or at least in
  Suggested links, even when only a summary verifies, and say so.**
- **Episode-angle re-points**: a generic housing concept → a library's history of that housing in the
  episode's city.
- **Added what we skipped as unresolvable**: a minor figure (his newspaper obituary) *and* the claim
  about him (a magazine piece on the dispute), a candidate's first campaign, and the human "cost" of a
  foreign infrastructure program → a story on displacement clashes, placed next to our kept link in the
  same clause. **Two links in one clause is fine.**
- **Producer overlay notes are good link targets**: all four overlay notes ("article overlays of …",
  a book cover) became links the editor kept or re-pointed.
- Neither suggested link was used.

**Finalization I lessons (three-speaker AI):**
- **Removed: generic explainers on loose anchors.** An economy article for a passing analogy, an
  encyclopedia bio of a philosopher (the quote link stayed), a robot demo, a phrase-origin page, an ARR
  explainer, a training-technique explainer, two market-news stories on throwaway clauses ("Nvidia's
  down"), and a **second** link to an entity already linked. **Don't double-link one entity, even
  with two different targets.**
- **The event beats the concept.** "Millennium Prize Problems" moved off its Wikipedia page onto the
  news story of the actual event, at the *first* mention ("solving Millennium Prize Problems").
- **Added**: an S-1, "coding agents", and Moravec's paradox on a sentence that states it without
  naming it ("But that's not the way it works for AIs").
- Four anchors had to be remapped after editing because research ran on the cleaned file.

**Pipeline lessons from the a16z deliveries:**
- **Researcher anchors come from pre-edit text.** Map each to the edited wording before insertion
  (`scripts/cowen_imas/insert_links.py` does it explicitly); an unmapped anchor silently fails to land.
- **Demoting a candidate in `insert_links.py` still reserved its URL.** A demoted "dominant provider →
  Nvidia" blocked a speaker's real, later "NVIDIA" link. **Drop such entries instead of demoting them.**
- Filter the inline set by domain before delivery (`scripts/andy_jassy/triage_links.py`) to catch
  Wikipedia and explainer URLs that slipped past the rule.

1. **Density.** On a16z, density follows from the primary-source rule (about 25-40 for an hour). On
   the earlier shows it ran one link per 100-230 words. Either way, don't stop at a "healthy-looking"
   count: check that each section has links (lesson 12).

2. **Core terms (earlier shows).** RL, LLMs, deep learning, alignment and similar were added once each
   by the editor in an AI episode. **On a16z, don't link a core term to Wikipedia or an explainer**;
   link it only through a primary source for the specific thing said.

3. **Jargon (earlier shows).** The editor added package manager, sandboxes, GPUs, pull request,
   telemetry, tokens and more on those episodes. **On a16z jargon is not linked** unless the speaker
   names a specific product, paper or report.

4. **Find the actual artifact: news for events, primaries for ideas.** The misses had one shape: **we
   linked the dictionary and missed the news.** Every referenced event, figure or quote gets its news
   piece (a WSJ story on AI progress in math, a Quanta story rather than the problem database it
   describes, an Atlantic piece on a mathematician's post, the specific match article rather than one
   link on "Go"). A named idea takes its primary source even when only alluded to: a phrase that is an
   essay's title links to that essay. An essay beats the tweet that coined a term when one exists.
   **A primary report belongs on the phrase that asks for it** (a host's "summarize the incident" →
   the incident report PDF). A vague phrase about a real event ("a very challenging moment for
   cybersecurity") links to that event. **The event beats the concept**: move a link from a concept
   page to the news story of the actual event, at the first mention. **Don't double-link one entity**,
   even with two candidate targets; pick the better one.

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
     poker and "the AI safety space", and bare homepage links to Amazon, GitHub and Steve Jobs. On
     a16z, leave such an entity unlinked unless a specific announcement, filing or product is meant.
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
   company. **On a16z the Wikipedia and explainer half of this lesson does not apply**; keep the
   "specific over general" half (the exact model card, the exact repo, the exact report).

9. **No guest bio links and no company homepages on a16z** (Fradkin/Casado final: the editor removed the guest's faculty page and OpenRouter's homepage and kept 19 of our 21 links, adding none). A homepage or profile is a convenience link, not a source. Link a company through the announcement or news story the speaker refers to.
10. **Don't "normalize" a URL a producer supplied.** We rewrote a producer's `arxiv.org/pdf/...` link to
    `/abs/`; the editor changed it back.

11. **Books go to an Amazon short link, title italicized.** `[*Title*](https://link.amazon/...)` in the
    newest finalization (`amzn.to` earlier; the editor re-pointed full `amazon.com/dp/` URLs to the short
    form). The editor also links tweets and YouTube talks.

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
