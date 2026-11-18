#!/usr/bin/env python3
"""Mechanical cleanup for the a16z Podcast: Fred Wilson & Chris Dixon (2018).

Source is pasted plain text, so producer headers are known lines (no formatting
to key on). The source's speaker labels are SWAPPED: turns labelled "Chris"
describe USV, sitting on Twitter's board, a usv.com blog post and a "30-year
career" (Fred Wilson); turns labelled "Fred" host the conversation and are
answered with "you guys" re Numerai (Chris Dixon). Swap them here.
"""
import re, json

RAW = "raw/a16z Fred Wilson & Chris Dixon.txt"
OUT = "output/a16z_wilson_dixon_clean.md"
HEADERS = ["Early internet and tech developments", "Current state of technology",
           "Changes in the capital market", "The potential of crypto",
           "Timing of new innovations"]
NAMES = {"Sonal": "Sonal Chokshi", "Fred": "Chris Dixon", "Chris": "Fred Wilson"}

FIXES = [
    (r"\bUnion Square ventures\b", "Union Square Ventures"),
    (r"\bAdi Seidman\b", "Adi Sideman"),
    (r"\bEtherium\b", "Ethereum"),
    (r"\bNumArray\b", "Numerai"),
    (r"\bDAPs\b", "dapps"), (r"\bDAP platforms\b", "dapp platforms"),
    (r"\bNFT’s\b", "NFTs"),
    (r"\bJavascript\b", "JavaScript"),
    (r"\bsolidity contracts\b", "Solidity contracts"),
    (r"\bCobalt\b", "COBOL"),
    (r"\bAR and BR\b", "AR and VR"),
    (r"\bthe breaking\b", "the braking"),
    (r"\btop of the escrow\b", "top of the S-curve"),
    (r"\ba tension-based\b", "an attention-based"),
    (r"\bAI power software\b", "AI-powered software"),
    (r"\bFiat\b", "fiat"),
    (r"\s*<crosstalk>", ""),
    (r"“Justin\.tv,”", "Justin.tv,"),
]
CASUAL = [(r"\bgonna\b", "going to"), (r"\bGonna\b", "Going to"),
          (r"\bwanna\b", "want to"), (r"\bWanna\b", "Want to"),
          (r"\bgotta\b", "got to"), (r"\bkinda\b", "kind of")]

def norm(s):
    for p, r in FIXES + CASUAL:
        s = re.sub(p, r, s)
    s = re.sub(r"[ \t]+", " ", s).strip()
    s = re.sub(r"—(?=\S)", "— ", s); s = re.sub(r"(?<=\S)—", " —", s)
    s = re.sub(r"\.\.\.", "…", s)
    return s

lines = open(RAW, encoding="utf-8").read().split("\n")
turns, nh = [], 0   # items: ("h", title) | [speaker, [paras]]
for ln in lines:
    ln = ln.strip()
    if not ln: continue
    if ln in HEADERS:
        turns.append(("h", ln)); nh += 1; continue
    m = re.match(r"^(Sonal|Fred|Chris):\s*(.*)$", ln)
    if m:
        turns.append([NAMES[m.group(1)], [norm(m.group(2))]])
    else:
        turns[-1][1].append(norm(ln))
assert nh == len(HEADERS), nh

out, hdrs = [], []
for t in turns:
    if t[0] == "h":
        out.append(f"<!-- SOURCE HEADER: {t[1]} -->"); hdrs.append(t[1]); continue
    out.append(f"**{t[0]}**\n\n" + "\n\n".join(t[1]))
open(OUT, "w").write("\n\n".join(out) + "\n")
raw_w = len(open(RAW).read().split()); cl_w = len(open(OUT).read().split())
print("headers", nh, "turns", sum(1 for t in turns if t[0] != "h"), "raw", raw_w, "clean", cl_w)
