#!/usr/bin/env python3
"""Add the Timestamps TOC + section headers, strip per-turn timestamps from labels, append the
Suggested links section. Prose is untouched. Usage: assemble.py <linked.md> <links_all.json> <out.md>"""
import json, re, sys
# One section per ~3 minutes, on the production team's chapter boundaries (their video times run ~53 s ahead
# of the transcript's audio times). A third field anchors a section whose first turn lost its timestamp.
SECTIONS = [("00:00:00", "Founders vs. economists"), ("00:02:11", "Defining network effects"),
            ("00:04:45", "Negative network effects"), ("00:10:54", "The user acquisition mistake"),
            ("00:12:09", "Why Clubhouse faded", "No, yeah. Please.\n\n**Andrey Fradkin**"),
            ("00:13:53", "Moats before launch"), ("00:16:46", "The case for OpenRouter"),
            ("00:18:57", "SaaS moats"), ("00:25:57", "Growing markets"), ("00:28:52", "AWS and platforms"),
            ("00:32:30", "Data network effects"), ("00:35:43", "Google's tiny edge"), ("00:36:43", "Flywheels"),
            ("00:38:13", "Foundation models"), ("00:41:52", "Ignoring the models"),
            ("00:44:36", "When to call an economist")]
s = open(sys.argv[1]).read(); links = json.load(open(sys.argv[2]))
for ts, title, *anchor in SECTIONS:
    if anchor:   # header goes on the label that ends the anchor text
        i = s.index(anchor[0]) + len(anchor[0]) - len(anchor[0].split("\n\n")[-1])
    else:
        label = re.search(r"(?m)^\*\*[^*]+\*\* \{" + ts + r"\}$", s)
        assert label, ts
        i = label.start()
    s = s[:i] + f"### {ts} – {title}\n\n" + s[i:]
s = re.sub(r"(?m)^(\*\*[^*]+\*\*) \{\d\d:\d\d:\d\d\}$", r"\1", s)
# an italic title that got a link inside the italics: *[t](u)* -> [*t*](u) (md_to_docx only renders the latter)
s = re.sub(r"\*\[([^\]]+)\]\(([^)]+)\)\*", r"[*\1*](\2)", s)
toc = "## Timestamps\n\n" + "\n".join(f"{x[0]} – {x[1]}" for x in SECTIONS) + "\n\n## Transcript\n\n"
sug = [l for l in links if l["placement"] == "suggested"]
tail = "\n## Suggested links (review)\n\n" + "\n".join(
    f"- {l['ts']} “{l['anchor']}” → [{l['entity']}]({l['url']}) ({l['confidence']}: {l['note'][:160]})" for l in sug) + "\n"
open(sys.argv[3], "w").write(toc + s.strip() + "\n" + tail)
print(len(SECTIONS), "sections;", len(sug), "suggested links")
