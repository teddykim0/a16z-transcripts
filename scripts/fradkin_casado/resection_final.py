#!/usr/bin/env python3
"""Put the 16-section structure on the editor's finalized text without touching their prose.

Each header from <sectioned.md> is placed above the same turn in <final.md>, found by the opening words of the
turn's first paragraph. The final's own TOC and headers are replaced. A link that Google Docs' export split into
several runs pointing at one URL is rejoined. Usage: resection_final.py <final.md> <sectioned.md> <out.md>"""
import re, sys
final, sect = open(sys.argv[1]).read(), open(sys.argv[2]).read()
sect = sect.split("\n## Suggested links")[0]
final = final.split("## Transcript", 1)[1]
final = re.sub(r"(?m)^### .*\n\n", "", final).strip() + "\n"
# rejoin export-split links: [a](u)[b](u)[c](u) -> [abc](u)
pat = re.compile(r"\[([^\]]*)\]\((https?://[^)\s]+)\)\[([^\]]*)\]\(\2\)")
while pat.search(final):
    final = pat.sub(lambda m: f"[{m.group(1)}{m.group(3)}]({m.group(2)})", final)
straight = lambda x: x.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
headers = re.findall(r"(?m)^(### .+)\n\n(\*\*.+?\*\*)\n\n(.+)$", sect)
for head, label, para in headers:
    words = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", para).split()[:8]
    key = straight(" ".join(words))
    for m in re.finditer(r"(?m)^" + re.escape(label) + r"\n\n(.+)$", final):
        body = straight(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m.group(1)))
        if body.startswith(key):
            final = final[:m.start()] + head + "\n\n" + final[m.start():]
            break
    else:
        sys.exit(f"could not place {head!r} (key {key!r})")
toc = "## Timestamps\n\n" + "\n".join(h[4:] for h, _, _ in headers) + "\n\n## Transcript\n\n"
open(sys.argv[3], "w").write(toc + final)
print(f"placed {len(headers)} headers")
