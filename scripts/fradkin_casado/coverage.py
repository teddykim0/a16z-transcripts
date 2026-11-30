#!/usr/bin/env python3
"""Flag source sentences whose content words mostly vanished from the edit (possible dropped content).
Usage: coverage.py <clean.md> <edited.md> [from_ts to_ts]"""
import re, sys
STOP = set("""the a an and or but so that this those these there their they them then than what which who
with from into about just like really very actually kind sort know mean think yeah okay going would could
should because where when have been were your you're it's that's don't i'm we're they're thing things""".split())
def words(s): return {w for w in re.findall(r"[a-z][a-z'’]+", s.lower()) if len(w) > 3 and w not in STOP}
clean = open(sys.argv[1]).read(); edited = open(sys.argv[2]).read()
if len(sys.argv) > 3:
    a = clean.index("{" + sys.argv[3] + "}"); b = clean.index("{" + sys.argv[4] + "}")
    clean = clean[a:b]
ew = words(edited)
body = re.sub(r"(?m)^\*\*.*$", "", clean)
flag = 0
for sent in re.split(r"(?<=[.?!])\s+", body):
    w = words(sent)
    if len(w) < 4: continue
    cov = len(w & ew) / len(w)
    if cov < 0.6:
        flag += 1; print(f"{cov:.0%}  {sent.strip()[:160]}")
print("flagged", flag)
