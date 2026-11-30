import re, sys
def rates(path):
    s = open(path).read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = '\n'.join(l for l in s.splitlines() if not l.startswith('**') and not l.startswith('#'))
    w = len(s.split()); k = 1000 / w
    r = {
     'words': w,
     'And/So/But sent-initial': len(re.findall(r'(?:^|[.?!]["”]? )(?:And|So|But)\b', s, re.M)),
     'I think': len(re.findall(r'\bI think\b', s)),
     'you know': len(re.findall(r'\byou know\b', s, re.I)),
     'I mean': len(re.findall(r'\bI mean\b', s)),
     'um/uh': len(re.findall(r'\b(?:um|uh)\b', s, re.I)),
     'like,': len(re.findall(r'\blike,', s, re.I)),
     'right? tic': len(re.findall(r'\bright\?', s, re.I)),
     'I guess': len(re.findall(r'\bI guess\b', s)),
     'em-dash': len(re.findall(r'—', s)),
     'ellipsis': len(re.findall(r'…|\.\.\.', s)),
     'colon': len(re.findall(r':', s)),
     'quotes(pairs)': len(re.findall(r'["“”]', s)) // 2,
    }
    return r, k
for p in sys.argv[1:]:
    r, k = rates(p)
    print(p.split('/')[-1][:30].ljust(30), ' '.join(f"{n}={v}({v*k:.2f})" if n!='words' else f"words={v}" for n, v in r.items()))
