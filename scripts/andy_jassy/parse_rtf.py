"""Parse the YTSave-style RTF into a token stream: speaker / para / ts / text."""
import re, sys, json
src = open(sys.argv[1], encoding='utf-8').read()
groups = re.findall(r'\{((?:[^{}\\]|\\.)*)\}', src)
toks = []
for g in groups:
    m = re.match(r'\\b\\cf\d+ (.+?):\\b0$', g)
    if m: toks.append(('spk', m.group(1))); continue
    if re.match(r'\\pard\s+\\line\s+\\par$', g): toks.append(('para', '')); continue
    m = re.match(r'\\cf2 \[(\d\d:\d\d:\d\d)\]$', g)
    if m: toks.append(('ts', m.group(1))); continue
    if g.startswith('\\') : continue
    toks.append(('text', g))
json.dump(toks, open(sys.argv[2], 'w'), indent=0)
print(len(toks), 'tokens')
