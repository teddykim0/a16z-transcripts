import re, sys
s = open(sys.argv[1]).read()
parts = re.split(r'(?m)^(?=\*\*[^*]+\*\*$)', s)
parts = [p for p in parts if p.strip()]
wc = [len(re.sub(r'^\*\*.*\*\*$', '', p, flags=re.M).split()) for p in parts]
total = sum(wc); n = int(sys.argv[3]); target = [total * (i + 1) / n for i in range(n - 1)]
cuts, acc = [], 0
cum = []
for w in wc: acc += w; cum.append(acc)
for t in target:
    # boundary after turn i: choose i minimizing |cum[i]-t| where the turn ends in sentence punctuation
    best = min((i for i in range(len(parts) - 1) if re.search(r'[.?!"]\s*$', parts[i].strip())), key=lambda i: abs(cum[i] - t))
    cuts.append(best + 1)
bounds = [0] + cuts + [len(parts)]
for k in range(n):
    chunk = ''.join(parts[bounds[k]:bounds[k + 1]])
    open(f"{sys.argv[2]}/chunk{k+1}.md", 'w').write(chunk.rstrip() + '\n')
    print(f"chunk{k+1}: turns {bounds[k]}-{bounds[k+1]-1}, {sum(wc[bounds[k]:bounds[k+1]])} words; starts: {parts[bounds[k]].splitlines()[0]} / {parts[bounds[k]].split(chr(10))[2][:60]}")
