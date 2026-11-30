#!/usr/bin/env python3
"""Drop backchannel-only turns that just interrupt one speaker's continuous thought, and rejoin.

A turn is dropped when ALL hold: it is only backchannel words (Yeah / Mm-hmm / Right / Yep / Sure /
Okay / Yes ...), the same speaker talks on both sides of it, and the turn before it is not a question
(a "Yes." answering a question is a real answer). The two halves are rejoined: as one sentence when the
first half breaks off mid-sentence ("-", "...", or no terminal punctuation), else as a new paragraph.
Usage: merge_turns.py <in.md> <out.md>
"""
import re, sys
t = open(sys.argv[1]).read()
parts = re.split(r"^(\*\*.+?\*\* \{.+?\})\n", t, flags=re.M)
turns = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts), 2)]
BC = re.compile(r"^(?:(?:yeah|yes|yep|yup|mm-hmm|mm|hmm|right|sure|okay|ok|uh-huh|totally|exactly|true|"
                r"got it|for sure|great|cool)[,.!]?\s*)+(?:\.\.\.)?\s*$", re.I)
name = lambda h: re.match(r"\*\*(.+?)\*\*", h).group(1)
out, dropped, joined = [], 0, 0
for h, body in turns:
    if out and len(out) >= 2 and name(out[-2][0]) == name(h) and BC.match(out[-1][1]) \
            and not out[-2][1].rstrip().endswith("?"):
        out.pop(); dropped += 1
        ph, pbody = out[-1]
        b = re.sub(r"^\.\.\.\s*", "", body)
        if re.search(r"(-|\.\.\.|…|[^.?!\"”])\s*$", pbody):          # first half broke off mid-sentence
            pbody = re.sub(r"\s*(-|\.\.\.|…)\s*$", "", pbody)
            w = re.match(r"\S+", b).group(0)
            if not (w == "I" or w.startswith("I'") or w[:1].isupper() and w.lower() not in
                    {"and", "but", "so", "or", "the", "that", "which", "is", "of", "to", "in", "as", "like"}):
                pass
            elif w.lower() in {"and", "but", "so", "or", "the", "that", "which", "is", "of", "to", "in", "as", "like"}:
                b = b[0].lower() + b[1:]
            out[-1] = (ph, pbody + " " + b); joined += 1
        else:
            out[-1] = (ph, pbody + "\n\n" + b)
        continue
    out.append((h, body))
open(sys.argv[2], "w").write("\n\n".join(f"{h}\n\n{b}" for h, b in out) + "\n")
print(f"turns {len(turns)} -> {len(out)}; dropped {dropped} backchannel turns; {joined} rejoined mid-sentence")
