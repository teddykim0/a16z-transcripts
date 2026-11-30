"""Mechanical cleanup for the a16z Andy Jassy raw (YTSave RTF token stream from parse_rtf.py).
Usage: python3 clean_jassy.py tokens.json out.md
"""
import json, re, sys
toks = json.load(open(sys.argv[1]))
FULL = {'Andy Jassy', 'Ben Horowitz', 'Erik Torenberg'}

# --- build turns: list of [speaker, [paragraph strings]] ---
turns, cur, buf = [], None, []
def flush_para():
    global buf
    s = ' '.join(x.strip() for x in buf if x.strip())
    if s and cur is not None: cur[1].append(s)
    buf = []
for kind, val in toks:
    if kind == 'spk':
        flush_para(); cur = [val, []]; turns.append(cur)
    elif kind == 'para': flush_para()
    elif kind == 'text': buf.append(val)
flush_para()

# --- cold open: drop everything before Erik's "Andy, welcome" (it recurs at 13:41 and 23:36) ---
start = next(i for i, t in enumerate(turns) if t[0] == 'Erik Torenberg' and 'welcome' in ' '.join(t[1]))
turns = turns[start:]
# --- label fix: "Thanks for having me." answers Erik's welcome, so it is Andy ---
assert turns[1][1] == ['Thanks for having me.'] and turns[1][0] == 'Ben Horowitz'
turns[1][0] = 'Andy Jassy'

# --- embedded backchannels (the other speaker's interjections spliced into a turn) ---
EMBED = [
    ("start and- Mm-hmm", "start and"), ("sixty-nine billion- Wow", "sixty-nine billion"),
    ("And so how- Yeah ... do you", "And so how do you"), ("perfectly clean. Yeah. You're", "perfectly clean. You're"),
    ("track. Uh- Mm ... I don't", "track. I don't"), ("this past, uh", "this past, uh"),
    ("Yes ... um, um, comes up", "comes up"), ("Doing good work, but- Yeah ... I was like", "Doing good work, but I was like"),
    ("really- Yeah ... it's unbelievable", "really unbelievable"), ("Um- Yeah ... and so how", "And so how"),
    ("twenty-nine years ago. Mm-hmm. I started", "twenty-nine years ago. I started"),
    ("together, you know, as an industry and- Mm-hmm", "together, you know, as an industry and"),
    ("sometimes to focus on- Yeah ... the security", "sometimes to focus on the security"),
    ("so different- Mm ... because", "so different because"), ("like something- Yeah", "like something"),
    ("with, uh, Alexa. Right. But,", "with, uh, Alexa. But,"),
    ("examples that aren't, but e-almost- Yeah ... every", "examples that aren't, but almost every"),
    ("transition where- Yeah ... lots", "transition where lots"), ("they didn't wanna- Yeah ... learn", "they didn't wanna learn"),
    ("over the last- Yeah. Mm-hmm ... you know, 10 years", "over the last, you know, 10 years"),
    ("working on. Mm. To think", "working on. To think"), ("prepare for, for this- Yeah ... uh, transformation", "prepare for, for this, uh, transformation"),
    ("to end on, uh- Yeah. So endless", "to end on, uh. So endless"),
    ("today. Mm-hmm. There's only so much memory", "today. There's only so much memory"),
    ("talking about- Mm-hmm ... but I can", "talking about, but I can"),
    ("in 2027. I think- Yeah. You know,", "in 2027. You know,"),
    ("in a very similar way. Yeah.", "in a very similar way."),
    ("fraud or business process automation. Mm-hmm. In the middle", "fraud or business process automation. In the middle"),
]
def all_text():
    return '\n'.join(p for t in turns for p in t[1])
for a, b in EMBED:
    hit = False
    for t in turns:
        for i, p in enumerate(t[1]):
            if a in p: t[1][i] = p.replace(a, b); hit = True
    if not hit and a != b: print('EMBED MISS:', a)

# paragraph-boundary splits ("billion- Wow" then next para "dollar annual") -> join paragraphs that start lowercase
for t in turns:
    out = []
    for p in t[1]:
        if out and re.match(r'[a-z]', p) and not re.search(r'[.?!"]\s*$', out[-1]):
            out[-1] = out[-1].rstrip() + ' ' + p
        else: out.append(p)
    t[1] = out

# --- drop standalone backchannel turns, then merge consecutive same-speaker turns ---
BACK = re.compile(r'^(?:yeah|yes|right|mm-hmm|mm|wow|uh|um|okay)[.!,\s]*(?:\.\.\.)?\s*$', re.I)
turns = [t for t in turns if not (len(t[1]) == 1 and BACK.match(t[1][0].strip()))]
merged = []
for t in turns:
    if merged and merged[-1][0] == t[0]: merged[-1][1].extend(t[1])
    else: merged.append(t)
turns = merged

FIX = [
    # numbers
    (r"\bt-two hundred and twenty billion dollars\b", "$220 billion"),
    (r"\btwo hundred and twenty billion dollars\b", "$220 billion"),
    (r"\btwenty, twenty-eight percent\b", "28%"),
    (r"\btwenty twenty-six\b", "2026"), (r"\btwenty twenty-one\b", "2021"), (r"\btwenty-twenty-seven\b", "2027"),
    (r"\babout eighty percent higher", "about 80% higher"),
    (r"\balmost three times bigger", "almost 3x bigger"), (r"\babout two and a half times bigger", "about 2.5x bigger"),
    (r"\btwenty-five years\b", "25 years"), (r"\btwenty months\b", "20 months"), (r"\bover ten years\b", "over 10 years"),
    (r"\bthirty-six point seven percent\b", "36.7%"),
    (r"\ba hundred and sixty-nine billion dollar annual", "$169 billion annual"),
    (r"\bseventy to eighty percent\b", "70-80%"), (r"\babout twenty percent\b", "about 20%"),
    (r"\bmaybe six, seven years\b", "maybe 6-7 years"),
    (r"\babout thirty years\b", "about 30 years"), (r"\babout five to six years\b", "about 5-6 years"),
    (r"\babout three billion dollars\b", "about $3 billion"),
    (r"\bsix hundred million dollars\b", "$600 million"),
    (r"\bTwenty-five billion dollar run rate", "$25 billion run rate"),
    (r"\bfive to seven years\b", "5-7 years"), (r"\bthree to five years\b", "3-5 years"),
    (r"\bthirty to forty percent\b", "30-40%"),
    (r"\btwo million dollars\b", "$2 million"),
    (r"\beighteen billion in Anthropic and like fifty billion in OpenAI", "$18 billion in Anthropic and like $50 billion in OpenAI"),
    (r"\bseventy-six days\b", "76 days"), (r"\bforty people\b", "40 people"),
    (r"\btwenty-nine years ago\b", "29 years ago"),
    (r"\ba eighty percent\b", "an 80%"),
    (r"\bfive hundred million households\b", "500 million households"),
    (r"\bTwo pizza teams\b", "two-pizza teams"),
    # transcription
    (r"\bCloud Code\b", "Claude Code"),
    (r"\bHorowitz and Andresen Academy\b", "Horowitz Andreessen Academy"),
    # casualness
    (r"\bgonna\b", "going to"), (r"\bGonna\b", "Going to"), (r"\bwanna\b", "want to"), (r"\bWanna\b", "Want to"),
    (r"\bgotta\b", "got to"), (r"\bkinda\b", "kind of"), (r"\bKinda\b", "Kind of"),
    (r"(?<=[.?!] )'cause\b", "Because"), (r"^'cause\b", "Because"), (r"'cause\b", "because"),
    # spacing/odd
    (r"\s+\.\.\.\s+", " ... "), (r"[ \t]{2,}", " "),
]
for t in turns:
    for i, p in enumerate(t[1]):
        for a, b in FIX: p = re.sub(a, b, p)
        t[1][i] = p.strip()

# --- post-fixes found on reviewing the turn list ---
for t in turns:
    t[1] = [re.sub(r"^Mm\. ", "", x) for x in t[1]]
    t[1] = [re.sub(r"^I think- Yeah\. You know,", "You know,", x) for x in t[1]]
# Andy's "for you to-" is the tail of Ben's investment question
for i, t in enumerate(turns):
    if t[0] == 'Andy Jassy' and t[1][0].startswith('for you to- '):
        turns[i-1][1][-1] = turns[i-1][1][-1].rstrip() + ' for you to?'
        t[1][0] = t[1][0][len('for you to- '):]
# Andy's interrupted "It's-" splits Ben's anti-data-center joke: drop it, merge Ben's two lines
for i in range(len(turns)-2):
    if turns[i+1][0] == 'Andy Jassy' and turns[i+1][1] == ["It's-"] and turns[i][0] == turns[i+2][0] == 'Ben Horowitz':
        turns[i][1].extend(turns[i+2][1]); del turns[i+1:i+3]; break

out = []
for spk, paras in turns:
    assert spk in FULL, spk
    out.append(f"**{spk}**\n")
    for p in paras: out.append(p + "\n")
open(sys.argv[2], 'w').write('\n'.join(out))
txt = ' '.join(p for t in turns for p in t[1])
print(len(turns), 'turns;', len(txt.split()), 'words')
for m in re.finditer(r"\d\.[a-z]|\d[a-z]{3,}", txt): print('NUMBER DAMAGE?', m.group(0))
