#!/usr/bin/env python3
"""Record a transcript's inline links to JSON.

Uses a BALANCED-parenthesis URL pattern. A naive `\\(([^)]+)\\)` or
`[^\\s)]*` pattern stops at the first ')', which silently truncates URLs like
Wikipedia's `Foo_(bar)` — the record then looks fine but poisons the next
version that consumes it. That has happened before.
"""
import json
import re
import sys

LINK_RE = re.compile(r"\[([^\][]*)\]\((https?://(?:[^()\s]|\([^()\s]*\))*)\)")

src, dst = sys.argv[1], sys.argv[2]
links = LINK_RE.findall(open(src).read())
bad = [u for _, u in links if u.count("(") != u.count(")")]
assert not bad, f"unbalanced URLs extracted — pattern is wrong: {bad}"
json.dump([{"anchor": a, "url": u} for a, u in links], open(dst, "w"), indent=1)
print(f"recorded {len(links)} links ({len(set(u for _, u in links))} distinct) to {dst}")
