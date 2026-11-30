#!/usr/bin/env python3
"""Per-1,000-word rates of the habits the agent brief targets. Usage: rates.py <file.md> [...]"""
import re, sys

PATTERNS = [
    ("And/So/But-initial", r"(?:^|[.?!]\s)(?:And|So|But)\b", re.M),
    ("I think", r"\bI think\b", 0),
    ("you know", r"\byou know\b", re.I),
    ("filler like", r"(?:,\s*like,|^like,|[.?!]\s+Like,)", re.I | re.M),
    ("kind of", r"\bkind of\b", re.I),
    ("I mean", r"\bI mean\b", 0),
    ("em-dash", r"—", 0),
    ("ellipsis", r"…|\.\.\.", 0),
    ("colon", r":(?!\d)", 0),
    ("broken-off hyphen", r"\w-(?=\s|$)", re.M),
]

for p in sys.argv[1:]:
    t = open(p).read()
    t = t.split("## Suggested links")[0]
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"(?m)^(\*\*.+?\*\*.*|#+ .*|\d+:\d\d:\d\d – .*)$", "", t)
    w = len(t.split()) or 1
    cells = [f"{name} {len(re.findall(pat, t, fl)) / w * 1000:.2f}" for name, pat, fl in PATTERNS]
    print(f"{p}: {w} words\n   " + "\n   ".join(cells))
