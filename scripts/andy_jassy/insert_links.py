"""Insert researched links into the edited .md (first occurrence in the body, outside labels/headers/comments)."""
import json, re, sys
md_path = sys.argv[1]; jsons = sys.argv[2:]
md = open(md_path).read()
head, body = md.split('\n## Transcript\n', 1)
entries = []
for j in jsons:
    entries += json.load(open(j))
DROP_ANCHORS = set()
seen_urls, inline, suggested, log = set(), [], [], []
def protected_spans(s):
    spans = []
    for m in re.finditer(r'<!--.*?-->', s, re.S):
        spans.append((m.start(), m.end()))
    for m in re.finditer(r'^\*\*[^\n]*$|^###[^\n]*$|\[[^\]\n]*\]\([^)\n]*\)', s, re.M):
        spans.append((m.start(), m.end()))
    return spans
# order entries by first position in body
def pos(a):
    i = body.find(a)
    return i if i >= 0 else 10**9
entries.sort(key=lambda e: pos(e['anchor']))
for e in entries:
    a, u = e['anchor'], e['url']
    if a in DROP_ANCHORS:
        log.append((e, 'dropped: duplicate target')); continue
    if u in seen_urls:
        log.append((e, 'dropped: URL already linked earlier')); continue
    if e['confidence'] == 'low':
        suggested.append(e); seen_urls.add(u); log.append((e, 'suggested')); continue
    placed = False
    start = 0
    while True:
        i = body.find(a, start)
        if i < 0: break
        if not any(s <= i < t or s < i + len(a) <= t for s, t in protected_spans(body)):
            body = body[:i] + f'[{a}]({u})' + body[i + len(a):]
            placed = True; break
        start = i + 1
    if placed:
        seen_urls.add(u); inline.append(e); log.append((e, 'inline'))
    else:
        log.append((e, 'NOT PLACED: anchor not found'))
md = head + '\n## Transcript\n' + body.rstrip() + '\n'
if suggested:
    md += '\n## Suggested links (review)\n\n' + '\n'.join(f"- {e['anchor']} → {e['url']} ({e.get('note','')[:160]})" for e in suggested) + '\n'
rows = '\n'.join(f"| {e['anchor'][:60]} | {e['url']} | {e['type']} | {e['confidence']} | {e['verified_via']}: {str(e.get('evidence_query',''))[:80]} | {status} |" for e, status in log)
md += '\n<!-- LINK LOG\n| Anchor | URL | Type | Confidence | Evidence | Status |\n|---|---|---|---|---|---|\n' + rows + '\n-->\n'
open(md_path, 'w').write(md)
print('inline', len(inline), 'suggested', len(suggested))
for e, s in log:
    if s != 'inline': print(s, '|', e['anchor'][:70])
