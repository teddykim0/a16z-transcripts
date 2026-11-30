#!/usr/bin/env python3
"""Convert a finalized Google-Docs .docx back to the repo's Markdown shape for diffing:
headings -> #/##/###, a bold-only paragraph -> **Label**, hyperlinks -> [text](url), italics kept.
Usage: docx_to_md.py <in.docx> <out.md>"""
import re, sys, zipfile
import xml.etree.ElementTree as ET
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
z = zipfile.ZipFile(sys.argv[1])
rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("word/_rels/document.xml.rels"))}
styles = {}
if "word/styles.xml" in z.namelist():
    for s in ET.fromstring(z.read("word/styles.xml")).iter(W + "style"):
        n = s.find(W + "name")
        styles[s.get(W + "styleId")] = n.get(W + "val") if n is not None else ""
def run_text(r):
    t = "".join(x.text or "" for x in r.iter(W + "t"))
    rp = r.find(W + "rPr")
    it = rp is not None and rp.find(W + "i") is not None and rp.find(W + "i").get(W + "val") not in ("0", "false")
    bd = rp is not None and rp.find(W + "b") is not None and rp.find(W + "b").get(W + "val") not in ("0", "false")
    return t, it, bd
out = []
for p in ET.fromstring(z.read("word/document.xml")).iter(W + "p"):
    ps = p.find(W + "pPr/" + W + "pStyle")
    sname = styles.get(ps.get(W + "val"), ps.get(W + "val")).lower() if ps is not None else ""
    parts, bolds = [], []
    for el in p:
        if el.tag == W + "r":
            t, it, bd = run_text(el)
            if t.strip(): bolds.append(bd)
            parts.append(f"*{t}*" if it and t.strip() else t)
        elif el.tag == W + "hyperlink":
            txt = "".join(run_text(r)[0] for r in el.iter(W + "r"))
            url = rels.get(el.get(R + "id"))
            parts.append(f"[{txt}]({url})" if url else txt)   # internal (TOC) links -> plain text
            if txt.strip(): bolds.append(False)
    text = re.sub(r"\*\*", "", "".join(parts)).strip()
    if not text: continue
    m = re.search(r"heading (\d)", sname) or (re.search(r"title", sname) and re.match("", ""))
    if "heading" in sname:
        out.append("#" * int(re.search(r"\d", sname).group(0)) + " " + text.replace("*", ""))
    elif bolds and all(bolds) and len(text) < 60:
        out.append(f"**{text}**")
    else:
        out.append(text)
open(sys.argv[2], "w").write("\n\n".join(out) + "\n")
print(len(out), "paragraphs")
