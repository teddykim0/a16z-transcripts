#!/usr/bin/env python3
"""Add the Timestamps TOC + section headers, strip per-turn timestamps from labels, append the
Suggested links section. Prose is untouched. Usage: assemble.py <linked.md> <links_all.json> <out.md>"""
import json, re, sys
SECTIONS = [("00:00:00", "Defining network effects"), ("00:09:37", "Reasoning it through"),
            ("00:17:38", "Beyond marketplaces"), ("00:23:37", "Growing markets"),
            ("00:30:22", "Platforms, data and flywheels"), ("00:38:13", "Foundation models"),
            ("00:41:52", "What economists can offer")]
s = open(sys.argv[1]).read(); links = json.load(open(sys.argv[2]))
for ts, title in SECTIONS:
    label = re.search(r"(?m)^\*\*[^*]+\*\* \{" + ts + r"\}$", s)
    assert label, ts
    s = s[:label.start()] + f"### {ts} – {title}\n\n" + s[label.start():]
s = re.sub(r"(?m)^(\*\*[^*]+\*\*) \{\d\d:\d\d:\d\d\}$", r"\1", s)
# an italic title that got a link inside the italics: *[t](u)* -> [*t*](u) (md_to_docx only renders the latter)
s = re.sub(r"\*\[([^\]]+)\]\(([^)]+)\)\*", r"[*\1*](\2)", s)
toc = "## Timestamps\n\n" + "\n".join(f"{ts} – {t}" for ts, t in SECTIONS) + "\n\n## Transcript\n\n"
sug = [l for l in links if l["placement"] == "suggested"]
tail = "\n## Suggested links (review)\n\n" + "\n".join(
    f"- {l['ts']} “{l['anchor']}” → [{l['entity']}]({l['url']}) ({l['confidence']}: {l['note'][:160]})" for l in sug) + "\n"
open(sys.argv[3], "w").write(toc + s.strip() + "\n" + tail)
print(len(SECTIONS), "sections;", len(sug), "suggested links")
