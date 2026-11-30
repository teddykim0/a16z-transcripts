#!/usr/bin/env python3
"""Combine edited chunks, insert TOC + timestamped H3 headers, strip per-turn {ts}.
Usage: combine_cowen_imas.py <chunks_dir> <out.md>"""
import re, sys, glob
SECTIONS = [
    ("00:00:00", "The METR report"),
    ("00:05:35", "Revenue and price competition"),
    ("00:09:47", "The case against explosive growth"),
    ("00:18:02", "Beyond GDP"),
    ("00:22:53", "Alignment as mechanism design"),
    ("00:28:54", "Organizing intelligence"),
    ("00:32:48", "Jobs and agents"),
    ("00:38:33", "The political economy of AI"),
    ("00:42:24", "Origin stories"),
    ("00:49:03", "Where the rents go"),
    ("00:55:19", "Nvidia and underrated ideas"),
    ("00:58:46", "Higher ed and economics"),
]
body = "".join(open(f).read().rstrip() + "\n\n" for f in sorted(glob.glob(sys.argv[1] + "/chunk*.md")))
for ts, title in SECTIONS:
    pat = re.compile(r"(?m)^(\*\*[^*]+\*\*) \{" + ts + r"\}$")
    assert len(pat.findall(body)) == 1, (ts, pat.findall(body))
    body = pat.sub(lambda m: f"### {ts} – {title}\n\n{m.group(1)} {{{ts}}}", body)
n = len(re.findall(r"(?m)^\*\*[^*]+\*\* \{[\d:]+\}$", body))
body = re.sub(r"(?m)^(\*\*[^*]+\*\*) \{[\d:]+\}$", r"\1", body)
body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
toc = "## Timestamps\n\n" + "\n".join(f"{ts} – {t}" for ts, t in SECTIONS) + "\n\n## Transcript\n\n"
open(sys.argv[2], "w").write(toc + body)
print("labels", n, "sections", len(SECTIONS), "words", len(body.split()))
