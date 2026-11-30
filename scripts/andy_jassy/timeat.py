"""Interpolated time of a phrase in the raw. The raw marks each whole minute mid-sentence, so a word's
time = last marker + (its offset / words in that minute) * 60s. Usage: timeat.py tokens.json "phrase" ..."""
import json, re, sys
toks = json.load(open(sys.argv[1]))
words, marks = [], [(0, 0)]  # marks: (word index, seconds)
for k, v in toks:
    if k == 'ts':
        h, m, s = map(int, v.split(':')); marks.append((len(words), h*3600 + m*60 + s))
    elif k == 'text': words += v.split()
marks.append((len(words), marks[-1][1] + 60 * (len(words) - marks[-1][0]) / max(1, (marks[-1][0] - marks[-2][0]))))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
nw = [norm(w) for w in words]
def t_of(i):
    for (a, ta), (b, tb) in zip(marks, marks[1:]):
        if a <= i < b: return ta + (i - a) / (b - a) * (tb - ta)
for ph in sys.argv[2:]:
    p = [norm(w) for w in ph.split() if norm(w)]
    hits = [i for i in range(len(nw)) if nw[i:i+len(p)] == p]
    for i in hits:
        t = int(t_of(i)); print(f"{t//3600}:{t%3600//60:02d}:{t%60:02d}  {ph!r}  (word {i})")
    if not hits: print('NOT FOUND', ph)
