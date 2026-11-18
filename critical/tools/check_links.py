#!/usr/bin/env python3
"""Pre-delivery link gate. Run on the edited .md (or a link-research JSON) BEFORE building the .docx.

Why it exists: a past delivery shipped four WikiChip links (`/wiki/yield`, `/wiki/COAG`, `/wiki/Foveros`, a fuse.wikichip news URL) that the editor found dead,
and a search audit found 7 more URLs that were missing or at the wrong address. "A search result showed the exact URL" was the stated
rule, but nothing enforced it.

What it does, per distinct URL:
  1. Tries a real HTTP GET (browser UA, redirects followed). 2xx/3xx -> LIVE. 404/410/DNS failure -> DEAD.
  2. If the egress proxy blocks the request (CONNECT 403/407, which is common in cloud sessions), the URL
     is UNCHECKED. It then passes only if the research JSON recorded search evidence for it:
     "evidence_query" plus "verified_via": "search", meaning the query whose results listed this exact URL.
  3. Any URL on a BANNED domain (wikichip.org) always fails: its pages are still indexed by search, so
     search evidence passes them, but they don't load for readers.

Usage:
  python3 critical/tools/check_links.py output/<episode>/<name>_edited.md [output/<episode>/work/<name>_links*.json ...]
  verified_via "map"/"prior"/"calibration" passes only when the URL appears in link-map.json,
  examples/link-calibration.tsv, or a *.tsv beside the JSON (e.g. work/prior_episode_links.tsv).
Exit status 1 if anything is DEAD, or UNCHECKED without evidence.
"""
import json
import re
import sys
import urllib.error
import urllib.request

LINK_RE = re.compile(r"\[([^\][]*)\]\((https?://(?:[^()\s]|\([^()\s]*\))*)\)")
BANNED = ("wikichip.org",)  # indexed by search but dead for readers : always fail
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"


def probe(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return "LIVE", r.status
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return "DEAD", e.code
        return ("LIVE" if e.code in (401, 403, 405, 429) else "UNCHECKED"), e.code  # bot walls = exists
    except urllib.error.URLError as e:
        msg = str(e.reason)
        if "Tunnel connection failed" in msg or "403" in msg or "407" in msg:
            return "UNCHECKED", "proxy-blocked"
        if "Name or service not known" in msg or "nodename nor servname" in msg:
            return "DEAD", "dns"
        return "UNCHECKED", msg[:60]
    except Exception as e:  # timeouts etc.
        return "UNCHECKED", type(e).__name__


def main():
    src, jsons = sys.argv[1], sys.argv[2:]
    text = open(src).read()
    if src.endswith(".json"):
        urls = [e["url"] for e in json.load(open(src))]
        jsons = [src] + jsons
    else:
        body = text.split("\n## Suggested links")[0]
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        urls = [u for _, u in LINK_RE.findall(body)]
    evidence = {}
    # Cached URLs (link-map, the house calibration TSV, a prior episode's extracted links) count as
    # evidenced only if the URL literally appears in one of those files.
    import glob, os
    caches = ["critical/link-map.json", "examples/link-calibration.tsv"]
    for j in jsons:
        caches += glob.glob(os.path.join(os.path.dirname(j), "*.tsv"))
    cache_text = "".join(open(c).read() for c in caches if os.path.exists(c))
    for j in jsons:
        for e in json.load(open(j)):
            if e.get("evidence_query") and e.get("verified_via") in ("search", "fetch"):
                evidence[e["url"]] = e["evidence_query"]
            elif e.get("verified_via") in ("map", "prior", "calibration") and e["url"] in cache_text:
                evidence[e["url"]] = "cache:" + e["verified_via"]
    bad = []
    seen = set()
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        if u.count("(") != u.count(")"):
            bad.append((u, "unbalanced parentheses"))
            continue
        if any(d in u for d in BANNED):
            bad.append((u, "banned domain (dead for readers even when search-indexed)"))
            continue
        status, why = probe(u)
        if status == "DEAD":
            bad.append((u, f"DEAD ({why})"))
        elif status == "UNCHECKED" and u not in evidence:
            bad.append((u, f"UNCHECKED ({why}) and no search evidence recorded"))
        print(f"{status:9} {why!s:>14}  {'ev ' if u in evidence else '   '}{u}")
    print(f"\n{len(seen)} URLs checked; {len(bad)} failing")
    for u, why in bad:
        print(f"  FAIL {why}: {u}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
