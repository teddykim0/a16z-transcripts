"""Orchestrator triage of the two research JSONs -> andy_jassy_links_final.json."""
import json
W = 'output/andy_jassy/work'
DEMOTE = {"one dominant provider who's very good": "Andy pointedly doesn't name the provider",
          "all of the nervousness of the last month or two about m": "speculative event match",
          "somewhere between myths and mistruths": "news echo of the episode's own claim, low value",
          "our AI business in AWS is over $25 billion in run rate": "crypto-news secondary source only",
          "ChatGPT": "household name; the editor has removed it before",
          "build it and they will come": "allusion most readers know"}
out = []
for f in ('andy_jassy_links1.json', 'andy_jassy_links2.json'):
    for e in json.load(open(f'{W}/{f}')):
        for k, why in DEMOTE.items():
            if e['anchor'].startswith(k[:50]): e['confidence'] = 'low'; e['note'] = f"DEMOTED by orchestrator: {why}. " + e.get('note', '')
        if e['anchor'].startswith("one dominant provider"): continue  # dropped: would also block Ben's named NVIDIA
        # a16z policy (user, 2026-11-23): primary sources only — news, announcements, letters, papers,
        # product pages. No Wikipedia, no generic concept explainers.
        if 'wikipedia.org' in e['url']: continue
        if any(d in e['url'] for d in ('cloud.google.com/discover', 'stripe.com/resources', 'interconnects.ai',
                                       'ibm.com/think/topics', 'library.hbs.edu', 'history.com')): continue
        out.append(e)
json.dump(out, open(f'{W}/andy_jassy_links_final.json', 'w'), indent=1)
print(sum(e['confidence'] == 'low' for e in out), 'demoted of', len(out))
