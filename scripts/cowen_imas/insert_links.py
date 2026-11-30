#!/usr/bin/env python3
"""Insert verified links (work/cowen_imas_links.json) at first occurrence of the EDITED-text anchor.
Body only (after '## Transcript'); skips label/header lines. Two entries go to 'Suggested links (review)'."""
import json, re, sys
p = "output/cowen_imas/cowen_imas_edited.md"
J = {e["anchor"]: e["url"] for e in json.load(open("output/cowen_imas/work/cowen_imas_links.json"))}
MAP = [  # (json anchor, edited-text anchor)
 ("The METR report","METR report"),("S-1 statement","S-1 statement"),("Hayekian concerns","Hayekian concerns"),
 ("Ramp has a really nice data set","a really nice data set"),("a beautiful paper out there","a beautiful paper"),
 ("GDPB","GDP-B"),("atoms relative to bits","atoms relative to bits"),("the great stagnation","the great stagnation"),
 ("the Hugging Face incident","the Hugging Face incident"),("said in his speech","in his speech"),
 ("organizing intelligence paper","organizing intelligence paper"),("Coasean ceiling","Coasean ceiling"),
 ("Citizens United","Citizens United"),("Marginal Revolution","Marginal Revolution"),("the Penguin Guide","the Penguin Guide"),
 ("Piketty","Piketty"),("Capital in the 21st century","*Capital in the 22nd Century*"),
 ("things that I've written about","things that I've written about"),("economic policy for AGI","economic policy for AGI"),
 ("Machine Age Fund","Machine Age Fund"),("Situational Awareness","*Situational Awareness*"),("Lucas critique","Lucas critique"),
 ("Age of Em","*Age of Em*"),("a new paper out on digital twins","a new paper out on digital twins"),
]
SUGGEST = [("a really nice paper estimating this","a really nice paper estimating these preferences (Comin, Lashkari & Mestieri, \"Structural Change With Long-Run Income and Price Effects\"; uses postwar data, not ~200 years, so the match is uncertain)"),
           ("dogmatic slumbers","dogmatic slumbers (Kant, *Prolegomena*)")]
s = open(p).read()
head, body = s.split("## Transcript\n", 1)
lines = body.split("\n"); n = 0
for ja, ea in MAP:
    url = J[ja]
    for i, l in enumerate(lines):
        if l.startswith("**") or l.startswith("###"): continue
        k = l.find(ea)
        if k >= 0 and "](" not in l[max(0,k-1):k+len(ea)+2]:
            lines[i] = l[:k] + f"[{ea}]({url})" + l[k+len(ea):]; n += 1; break
    else: sys.exit(f"anchor not found: {ea}")
body = "\n".join(lines).rstrip() + "\n\n## Suggested links (review)\n\n" + "\n".join(f"- {d}: {J[a]}" for a, d in SUGGEST) + "\n"
open(p, "w").write(head + "## Transcript\n" + body)
print("inserted", n)
