#!/usr/bin/env python3
"""Mechanical cleanup for the a16z Tyler Cowen & Alex Imas raw (Descript-style RTF).

- One `{...}` group per run. Turn = `{\\cf1 [ts]}{ }{\\b\\cfN Name:\\b0}{ text}`.
  `{\\pard \\line \\par}` = paragraph break. Mid-paragraph `{\\cf1 [ts]}` minute markers are dropped.
- Per-turn timestamp kept in braces after the label for header placement.
- No producer section headers exist (only the \\fs48 filename title), checked by font size.
- Stutter / fragment cleanup: "Fir- first" -> "first", "g-g-go" -> "go", "mo-more" -> "more",
  "I-- To" kept as dash (agents judge).
- casualness, known fixes. Does NOT merge turns.
Usage: python3 clean_cowen_imas.py <in.rtf> <out.md>
"""
import re, sys

rtf = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
fs = set(re.findall(r"\\fs(\d+)", rtf))
assert fs == {"48"}, fs  # only the title is sized: no producer headers

# unicode escapes
rtf = re.sub(r"\\u(-?\d+)\??", lambda m: chr(int(m.group(1)) % 65536), rtf)
rtf = rtf.replace("\\'92", "'").replace("\\'93", '"').replace("\\'94", '"')

groups = re.findall(r"\{((?:[^{}]|\{[^{}]*\})*)\}", rtf)
turns, cur, para = [], None, []
pending_ts = None
for g in groups:
    if g.startswith("\\pard"):
        if cur is not None and para:
            cur["paras"].append(" ".join(para)); para = []
        continue
    m = re.match(r"\\cf1 \[(\d\d:\d\d:\d\d)\]$", g)
    if m:
        pending_ts = m.group(1); continue
    m = re.match(r"\\b\\cf\d (.+?):\\b0$", g)
    if m:
        if cur is not None and para:
            cur["paras"].append(" ".join(para)); para = []
        cur = {"name": m.group(1), "ts": pending_ts, "paras": []}
        turns.append(cur); continue
    if g.startswith("\\b\\fs48") or g.startswith("\\colortbl") or g.startswith("\\fonttbl") or g.startswith("\\f0"):
        continue
    if cur is None: continue
    t = g.strip()
    if t:
        para.append(t)
if cur is not None and para:
    cur["paras"].append(" ".join(para))

CASUAL = [(r"\bgonna\b","going to"),(r"\bGonna\b","Going to"),(r"\bwanna\b","want to"),(r"\bWanna\b","Want to"),
          (r"\bgotta\b","got to"),(r"\bGotta\b","Got to"),(r"\bkinda\b","kind of"),(r"\bKinda\b","Kind of"),
          (r"'cause\b","because"),(r"'Cause\b","Because")]
FIXES = [(r"\bTyler Cohen\b","Tyler Cowen"),(r"\bPaul Cristiano\b","Paul Christiano"),
         (r"\bA to Z podcast\b","a16z Podcast"),(r"\bAlex Emos\b","Alex Imas"),(r"\bAlex Dimas\b","Alex Imas"),
         (r"\b(?:Meta|media|Minter) report\b","METR report"),(r"\bS1 statement\b","S-1 statement")]

def stutter(s):
    # repeated hyphenated stutter: g-g-go -> go ; mo-more -> more ; I-Is -> Is ; A-at -> at
    s = re.sub(r"\b(\w{1,3})-(?:\1-)*(\1\w*)", r"\2", s, flags=re.I)
    s = re.sub(r"\b([A-Za-z])-([A-Za-z])-(\w+)", r"\3", s)
    # "Fir- first", "p- the", "h- how": dangling fragment + space -> drop fragment
    s = re.sub(r"(?<![\w'’])\w{1,4}- (?=\w)", "", s)  # not after an apostrophe (fixed 2026-11-30)
    # immediate word repeats: "some, some" / "the the" / "going, going"
    for _ in range(2):
        s = re.sub(r"\b(\w+(?:'\w+)?)(,? \1\b)+", r"\1", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r" ,", ",", s)
    s = re.sub(r"(^|[.?!] )([a-z])", lambda m: m.group(1)+m.group(2).upper(), s)
    return s

out = []
for t in turns:
    out.append(f"**{t['name']}** {{{t['ts']}}}\n")
    for p in t["paras"]:
        for pat, rep in CASUAL + FIXES: p = re.sub(pat, rep, p)
        out.append(stutter(p) + "\n")
body = "\n".join(out)
open(sys.argv[2], "w").write(body)
raw_words = sum(len(p.split()) for t in turns for p in t["paras"])
print("turns", len(turns), "raw words", raw_words, "clean words", len(body.split()) - 2*len(turns))
