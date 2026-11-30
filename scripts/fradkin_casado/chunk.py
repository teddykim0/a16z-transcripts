#!/usr/bin/env python3
"""Split the cleaned file into N chunks of roughly equal words, only at speaker-turn boundaries.
Usage: chunk.py <clean.md> <outdir> <n>"""
import re, sys, os
t = open(sys.argv[1]).read(); outdir = sys.argv[2]; n = int(sys.argv[3])
starts = [m.start() for m in re.finditer(r"^\*\*.+?\*\* \{.+?\}$", t, re.M)] + [len(t)]
turns = [t[a:b] for a, b in zip(starts, starts[1:])]
total = sum(len(x.split()) for x in turns); target = total / n
os.makedirs(outdir, exist_ok=True)
chunks, cur = [], []
for x in turns:
    cur.append(x)
    if len(chunks) < n - 1 and sum(len(y.split()) for y in cur) >= target:
        chunks.append(cur); cur = []
chunks.append(cur)
for i, c in enumerate(chunks, 1):
    open(os.path.join(outdir, f"chunk{i}.md"), "w").write("".join(c).rstrip() + "\n")
    ts = re.findall(r"\{(\d\d:\d\d:\d\d)\}", "".join(c))
    print(f"chunk{i}: {len(c)} turns, {sum(len(y.split()) for y in c)} words, {ts[0]}–{ts[-1]}")
