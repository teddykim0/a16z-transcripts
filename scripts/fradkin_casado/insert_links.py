#!/usr/bin/env python3
"""Insert the inline links from work/links_all.json into the edited transcript.

Anchors were researched on the pre-edit text; REMAP gives the edited wording for those that changed.
Each link goes on the first occurrence of its anchor in body text (speaker-label lines are protected),
searching from the turn with the link's timestamp. Quotes stay outside the link: "[Title](url)".
Usage: insert_links.py <links_all.json> <in.md> <out.md>
"""
import json, re, sys
REMAP = {
    "interaction network effects, and then there are, like, membership network effects":
        "interaction network effects, and then there are membership network effects",
    "we're big investors in GitHub": "We're big investors in GitHub",
    "what is the difference between the price that you charge and your costs":
        "the difference between the price that you charge and your costs",
    "the classic nature of the firm stuff": "Nature of the Firm",
    "you invested in World Labs": "You invested in World Labs",
    "world got acquired": "World got acquired",
}
links, src, dst = json.load(open(sys.argv[1])), open(sys.argv[2]).read(), sys.argv[3]
src = src.replace("I mean, world got acquired by Nvidia", "I mean, World got acquired by Nvidia")  # World Labs (see log)
used, placed, missed = set(), 0, []
for l in links:
    if l["placement"] != "inline" or l["url"] in used:
        continue
    anchor = REMAP.get(l["anchor"], l["anchor"])
    start = src.find("{" + l["ts"] + "}")
    start = 0 if start < 0 else src.rfind("\n**", 0, start)   # search from this turn on; fall back to whole file
    pat = re.compile(r"(?<![\[\w])" + re.escape(anchor) + r"(?![\w\]])")
    for m in pat.finditer(src, max(start, 0)):
        line_start = src.rfind("\n", 0, m.start()) + 1
        if src[line_start:line_start + 2] == "**":           # never inside a speaker label
            continue
        if src[:m.start()].count("[") > src[:m.start()].count("]"):   # never inside another link
            continue
        src = src[:m.start()] + f"[{anchor}]({l['url']})" + src[m.end():]
        used.add(l["url"]); placed += 1
        break
    else:
        missed.append(anchor)
open(dst, "w").write(src)
print(f"placed {placed}; missed {missed}")
