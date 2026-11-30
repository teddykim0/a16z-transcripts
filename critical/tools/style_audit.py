#!/usr/bin/env python3
"""Measure an edited transcript's punctuation style against the house baseline.

Why it exists: an early delivery ran 8.51 em-dashes per 1,000 words against a
finished-doc median of 2.51 (3.4x the median, 2x the highest finished doc), and
the editor's first note was "you overused em dashes". Neither that nor the
opposite drift on ellipses was visible without measuring, so this makes style a
checklist step rather than a matter of taste.

Baselines:
  * EMBEDDED_BASELINE holds aggregate rates (min / max / median, plus a recency
    median from the three newest) from 16 transcripts the editor finalized by
    hand before this repo was split out. They ship as numbers only.
  * Every hand-finalized transcript added to examples/finished/ (.docx or .md)
    joins the baseline automatically. Name the newest ones in NEWEST_FIRST to
    steer the recency median toward them.

Usage:  python3 critical/tools/style_audit.py output/<episode>/<name>_edited.md
"""
import glob
import os
import re
import statistics
import sys
import xml.etree.ElementTree as ET
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from smart_quotes import curlify  # measure what ships: the .docx export curls quotes

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

# label -> (regex, guidance shown when the output falls outside the range)
METRICS = {
    "em-dash —":   (r"—",      "Reserve for genuine interruption/aside. When an em-dash joins two "
                               "complete clauses, the editor makes it a period + new sentence."),
    "ellipsis …":  (r"…",      "DO NOT ADD THESE. One finalization cut 18 of the 25 we shipped "
                               "and finished at 0.52/1,000, below the old range floor. An ellipsis "
                               "standing in for a spoken 'I don't know' or a trailing-off is what the "
                               "user removes; keep roughly the source's own count."),
    "quotes “”":   (r"[“”]",   "Voiced/internal speech gets quotation marks."),
    "colon :":     (r":(?!\d)", "Prefer a comma for 'the question is, does it matter'."),
    "semicolon ;": (r";",      "The editor essentially never uses semicolons."),
}


def docx_text(path: str) -> str:
    tree = ET.parse(zipfile.ZipFile(path).open("word/document.xml"))
    return "\n".join(
        "".join(t.text for t in p.findall(".//w:t", NS) if t.text)
        for p in tree.findall(".//w:p", NS)
    )


# Aggregates from 16 hand-finalized transcripts (rates per 1,000 words of prose).
EMBEDDED_BASELINE = {
    "n": 16,
    "em-dash —":   {"lo": 0.88, "hi": 4.36, "median": 2.69, "recent": 0.99},
    "ellipsis …":  {"lo": 0.25, "hi": 2.28, "median": 0.95, "recent": 0.41},
    "quotes “”":   {"lo": 1.03, "hi": 14.75, "median": 6.20, "recent": 7.81},
    "colon :":     {"lo": 0.16, "hi": 1.68, "median": 0.82, "recent": 0.82},
    "semicolon ;": {"lo": 0.00, "hi": 0.14, "median": 0.00, "recent": 0.00},
    "num_floor": 1.43,   # lowest spelled-out : bare-digit ratio for counts 1-12
}

# Newest hand-finalized files in examples/finished/, newest first (substring of the file name).
# File mtime is useless here (a fresh clone stamps every file the same), so keep this explicit.
NEWEST_FIRST: tuple = ("Andrey Fradkin",)


def md_text(path: str) -> str:
    return prose_of_md(curlify(open(path, encoding="utf-8").read()))


def prose_of_md(md: str) -> str:
    """Body prose only: drop TOC, headers, speaker labels, links, and appendices."""
    body = md.split("## Transcript", 1)[-1]
    body = body.split("## Suggested links")[0]
    # HTML comments are annotations, not prose: decisions/link logs, figure and
    # timestamp markers, and any producer comments carried over from the source.
    # Leaving them in skews every rate (they are AI-written, not the speakers').
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body)     # unwrap links
    body = re.sub(r"(?m)^#{1,6} .*$", "", body)
    body = re.sub(r"(?m)^\*\*[^*]+\*\*\s*$", "", body)        # speaker labels
    body = re.sub(r"(?m)^!\[[^\]]*\]\([^)]*\)\s*$", "", body)  # image lines
    return body


def rate(text: str, pattern: str) -> float:
    words = len(text.split()) or 1
    return len(re.findall(pattern, text)) / words * 1000


def num_ratio(t):
    """spelled-out small numbers per bare digit 1-12 — the house style runs heavily spelled-out."""
    d = len(re.findall(r"(?<![\w.$-])(?:[1-9]|1[0-2])(?![\d%.\-:])(?!,\d)", t))
    w = len(re.findall(r"\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",
                       t, re.I))
    return w / max(d, 1), w, d


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: python3 critical/tools/style_audit.py output/<episode>/<name>_edited.md")
    target = prose_of_md(curlify(open(sys.argv[1], encoding="utf-8").read()))

    REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    fdir = os.path.join(REPO, "examples", "finished")
    files = sorted(glob.glob(os.path.join(fdir, "*.docx")) + glob.glob(os.path.join(fdir, "*.md")))
    read = lambda f: docx_text(f) if f.endswith(".docx") else md_text(f)
    ref = [read(f) for f in files]
    recent = [read(f) for name in NEWEST_FIRST for f in files if name in os.path.basename(f)]
    B = EMBEDDED_BASELINE

    print(f"{sys.argv[1]}  ({len(target.split()):,} words of prose)")
    print(f"calibrated against the embedded baseline ({B['n']} finalized transcripts)"
          f" + {len(ref)} in examples/finished/\n")
    print("%-14s %8s %8s %-16s %8s" % ("metric", "output", "median", "finished range", "recent"))
    problems = []
    for label, (pat, advice) in METRICS.items():
        b = B[label]
        vals = sorted(rate(t, pat) for t in ref)
        lo, hi = min([b["lo"]] + vals), max([b["hi"]] + vals)
        # Medians: the embedded median stands in for its 16 docs; local docs shift it only once there are several.
        med = statistics.median([b["median"]] * B["n"] + vals) if vals else b["median"]
        # Local recent finals steer the target, blended with the embedded recency median until there
        # are three or more of them (one a16z final alone is too thin to steer by).
        rvals = [rate(t, pat) for t in recent]
        rmed = statistics.median(rvals + ([b["recent"]] if len(rvals) < 3 else [])) if rvals else b["recent"]
        got = rate(target, pat)
        if got > hi:
            verdict, sev = "OVER", got / max(med, 0.01)
        elif got < lo:
            verdict, sev = "UNDER", max(med, 0.01) / max(got, 0.01)
        else:
            verdict, sev = "ok", 0
        print("%-14s %8.2f %8.2f %-16s %8.2f %s" % (
            label, got, med, "%.2f-%.2f" % (lo, hi), rmed,
            "" if not sev else f"<== {verdict} ({sev:.1f}x)"))
        if sev:
            problems.append((label, verdict, advice))
        # The full range is wide enough to hide a real drift (a delivery once sat "inside the
        # range" on ellipses at 1.70 while the editor's recent docs ran ~1.2 and they finished
        # that episode at 0.52). Steer by the recency median and flag anything far from it.
        elif rmed and (got > rmed * 1.5 or got < rmed / 1.5):
            problems.append((label, "OFF THE RECENCY BASELINE (%.2f vs %.2f)" % (got, rmed),
                             advice))

    # Conventions that are pass/fail rather than a rate.
    tight = len(re.findall(r"\w—\w", target))
    if tight:
        print(f"\nem-dash spacing: {tight} TIGHT em-dash(es) — house style is a spaced ' — '.")
        problems.append(("em-dash spacing", "TIGHT",
                         "Replace every word—word with word — word."))

    got_ratio, w, d = num_ratio(target)
    floor = min([B["num_floor"]] + [num_ratio(t)[0] for t in ref])
    print(f"small numbers: {w} spelled out vs {d} bare digits 1-12 "
          f"= {got_ratio:.1f}:1 (finished docs never go below {floor:.1f}:1)")
    if got_ratio < floor:
        problems.append(("small numbers", "TOO MANY DIGITS",
                         "Spell out bare counts one-twelve; keep numerals for dates, years, "
                         "large quantities, percentages, money and ranges."))

    print()
    if problems:
        print("ACTION NEEDED:")
        for label, verdict, advice in problems:
            if verdict.startswith("OFF THE RECENCY"):
                print(f"  {label} is {verdict}. {advice}")
            elif verdict in ("TIGHT", "TOO MANY DIGITS"):
                print(f"  {label}: {verdict.lower()}. {advice}")
            else:
                print(f"  {label} is {verdict} the finished-doc range. {advice}")
    else:
        print("All punctuation rates sit inside the finished-transcript range.")


if __name__ == "__main__":
    main()
