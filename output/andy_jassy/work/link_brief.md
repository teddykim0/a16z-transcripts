# Link-research brief — Andy Jassy (a16z Podcast)

You are researching hyperlinks for ONE range of sections of
`/home/user/transcripts/output/andy_jassy/andy_jassy_edited.md`. **Do NOT edit the transcript.** Write
your results to the JSON file named in your task. The orchestrator inserts the links mechanically.

## Read first
- `critical/linking-guide.md`, all of it, including the calibration sections at the bottom.
- `critical/link-map.json` (the cache; `entities` maps name → URL). Reuse its URLs where they fit.
- `examples/link-calibration.tsv`: the editor's own anchor → URL choices. Grep it for any entity you
  consider (e.g. `grep -i trainium examples/link-calibration.tsv`).

## Context and density
An a16z Podcast interview: Ben Horowitz and Erik Torenberg with Amazon CEO Andy Jassy, recorded late
2026 (after your knowledge cutoff; treat Amazon Leo, AWS Continuum, Built Together, the Horowitz
Andreessen Academy, OpenAI on Bedrock, Amazon's ~$18B/$50B Anthropic/OpenAI investments as real and
**search for them**). This is a business/VC show, so aim for moderate density: roughly
**one link per 150–200 words**, i.e. ~25–30 for your half. Link:
- Products/services (Bedrock, EC2, Graviton, Trainium, Zoox, Amazon Leo, Continuum, Prime Video, Fire TV,
  Alexa, Claude Code, ChatGPT…) → official product page or Wikipedia, per the guide.
- Companies (Annapurna Labs, CoreWeave, Intel, NVIDIA, UPS…) → Wikipedia. **Don't link Amazon, AWS,
  OpenAI or Anthropic as bare household names** (the editor removed those before). But a specific
  *event* involving them (Amazon's investment in OpenAI/Anthropic, OpenAI models coming to Bedrock, the
  $220 billion CapEx guidance, the 36.7% AWS growth quarter, the CoreWeave debt/equity skittishness,
  Built Together, the data-center backlash, St. Joseph County taxes, Amazon's 16 Leadership Principles,
  regionalization of Amazon's fulfillment network, the Bedrock team's 76-day rebuild) → **a news
  article or primary source** — search hard for these; they are the most valuable links.
- Concepts a layman wouldn't know: CapEx, run rate, HBM, DRAM, NIC, x86, virtualization, inference,
  post-training, fine-tuning, pen testing, two-pizza teams, the innovator's dilemma (book → Amazon or
  Wikipedia per the calibration TSV), last-mile delivery, low Earth orbit, free cash flow, stateful
  runtime/agents, etc.
- People named in passing. The host/guest themselves: link at most once at first mention (check the
  calibration TSV for how the editor links a16z people / Ben Horowitz, if at all).
Skip everyday words. Link each entity once, at its first occurrence in YOUR range (the other agent
owns the other range; the orchestrator dedupes by URL, earliest wins).

## Verification (HARD RULE)
Egress fetching is usually blocked, so use WebSearch. **A URL is acceptable only if it came from
link-map.json, link-calibration.tsv, or a search result that listed that exact URL.** Never construct
or guess a slug. Never use wikichip.org. If you can identify the target but can't surface its URL,
put it at confidence "low" with a note. Search hard before demoting.

## Output
Write a JSON array to your output file. One object per link:
```
{"anchor": "<exact substring of the transcript, its first occurrence within YOUR section range>",
 "url": "...", "section": "<section header timestamp>", "type": "concept|person|news|paper|product|org|book",
 "confidence": "high|medium|low", "verified_via": "map|calibration|search",
 "evidence_query": "<the search query, or 'link-map'/'calibration-tsv'>", "note": "..."}
```
Anchor rules: copy the anchor **exactly** from the file (straight quotes, same case). Use the
natural phrase, not just one noun, where that reads better ("$220 billion of CapEx", "a service called
Continuum"). Don't anchor inside a `**Speaker**` label or a `###` header. Avoid anchors that also occur
earlier in the document outside your range (or choose a longer, unique phrase).

Return a short summary: count by confidence, and anything you couldn't verify.
