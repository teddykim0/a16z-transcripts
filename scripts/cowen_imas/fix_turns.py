#!/usr/bin/env python3
"""Orchestrator attribution fixes on the cleaned file (verified by content; see decisions log).
Usage: fix_turns.py <clean.md> <out.md>"""
import re, sys
src = open(sys.argv[1]).read()
turns = []
for block in re.split(r"(?m)^(?=\*\*[^*]+\*\* \{)", src):
    if not block.strip(): continue
    m = re.match(r"\*\*([^*]+)\*\* \{([\d:]+)\}\n", block)
    paras = [p.strip() for p in block[m.end():].split("\n\n") if p.strip()]
    turns.append({"name": m.group(1), "ts": m.group(2), "paras": paras})
def find(ts, name):
    for i, t in enumerate(turns):
        if t["ts"] == ts and t["name"] == name: return i
    raise KeyError((ts, name))
log = []
E, T, A = "Erik Torenberg", "Tyler Cowen", "Alex Imas"
# 1. Tyler's "I like to say GDP, the most underrated statistic..." split into Erik's turn
i = find("00:21:06", E); p = turns[i]["paras"][0]
assert p.startswith("GDP, the most underrated statistic that there is Yeah. ")
turns[i]["paras"][0] = p.split("there is Yeah. ", 1)[1]
turns[i-1]["paras"][-1] = turns[i-1]["paras"][-1].rstrip() + " GDP, the most underrated statistic that there is."
log.append("21:06 moved 'GDP, the most underrated statistic that there is' from Erik to the end of Tyler's 'I like to say'")
# 2. "Your origin" (Alex) + "Story of how you became an economist." (Tyler) -> Tyler
i = find("00:42:38", A); assert turns[i]["paras"] == ["Your origin"]
turns[i+1]["paras"][0] = "Your origin story of how you became an economist."
turns[i+1]["ts"] = "00:42:38"; del turns[i]
log.append("42:38 'Your origin story...' joined as Tyler's question (Alex replies 'that's a very self-serving question, Tyler')")
# 3. "The, Alex, what question would you ask Tyler?" labeled Tyler -> Erik
i = find("00:45:44", T); q = turns[i]["paras"][0]; assert "would you ask Tyler" in q
assert turns[i-1]["name"] == E and turns[i-1]["paras"] == ["Yeah."]
turns[i-1]["paras"] = ["Yeah. " + q.replace("The, Alex,", "Alex,")]; del turns[i]
log.append("45:44 'Alex, what question would you ask Tyler?' re-attributed Tyler -> Erik")
# 4. "In" dangling at end of Erik 52:35 -> Tyler "In anything, not just technology."
i = find("00:52:35", E); assert turns[i]["paras"][-1].endswith(", In")
turns[i]["paras"][-1] = turns[i]["paras"][-1][:-4] + "?"
j = find("00:53:52", T); turns[j]["paras"][0] = "In anything, not just technology."
log.append("53:52 dangling 'In' moved from Erik to Tyler: 'In anything, not just technology.'")
# 5. "But again, the structural forces..." -> Tyler 56:27
i = find("00:56:52", E); p = turns[i]["paras"][0]
s = "But again, the structural forces will take over sooner or later. "
assert p.startswith(s); turns[i]["paras"][0] = p[len(s):]
turns[i-1]["paras"][-1] += " " + s.strip()
log.append("56:52 'But again, the structural forces will take over sooner or later.' moved Erik -> Tyler")
# 6. Higher-ed interleave
i = find("00:58:46", E); p = turns[i]["paras"][-1]
s = " I hope you all do something and spend more money on it than what you've announced"
assert p.endswith(s); turns[i]["paras"][-1] = p[:-len(s)]
j = find("00:59:18", T); tp = turns[j]["paras"]
tp[0] = "I hope you all do something and spend more money on it than what you've announced, and put some of your best people on it." + tp[0][len("And put some of your best people on it."):]
k = tp[1].index(" Amazing. Yeah, we'd love to have you.")
erik_q = tp[1][k+1:]; tp[1] = tp[1][:k]
turns.insert(j+1, {"name": E, "ts": "00:59:40", "paras": [erik_q]})
log.append("58:46-59:45 'I hope you all do something...' moved Erik -> Tyler; 'Amazing. Yeah, we'd love to have you. Alex, where...' split out of Tyler as Erik (ts 00:59:40 approximate)")
# 7. Closing
i = find("01:01:58", E); assert turns[i]["paras"][-1] == "Thank you. Thank you."
turns[i]["paras"].pop()
j = find("01:02:04", T); turns[j]["paras"] = ["Thank you. My pleasure."]
del turns[j+1]
log.append("62:04 closing: Erik's trailing 'Thank you. Thank you.' + Tyler 'My' / Alex 'Pleasure.' -> Tyler 'Thank you. My pleasure.' (uncertain who said which)")
# 8. Drop standalone backchannels that split another speaker's continuous turn; merge
BC = {"Yeah.", "Yeah,", "Yeah ...", "Yeah. Yep.", "Yep."}
changed = True
while changed:
    changed = False
    for i in range(1, len(turns)-1):
        t = turns[i]
        if len(t["paras"]) == 1 and t["paras"][0] in BC and turns[i-1]["name"] == turns[i+1]["name"] != t["name"]:
            log.append(f"{t['ts']} dropped {t['name']} backchannel '{t['paras'][0]}' and merged {turns[i+1]['name']}'s turns")
            turns[i-1]["paras"] += turns[i+1]["paras"]; del turns[i:i+2]; changed = True; break
# 9. Strip Descript interleaved-backchannel markers inside turns
n = 0
for t in turns:
    for k, p in enumerate(t["paras"]):
        q = re.sub(r"\s*\b(?:Yeah|Yes) \.\.\.\s*", " ", p).strip(); q = re.sub(r"\s+", " ", q)
        if q != p: n += 1; t["paras"][k] = q
log.append(f"stripped {n} inline 'Yeah ...'/'Yes ...' interleaved backchannel markers")
out = "\n".join(f"**{t['name']}** {{{t['ts']}}}\n\n" + "\n\n".join(t["paras"]) + "\n" for t in turns)
open(sys.argv[2], "w").write(out)
print(len(turns), "turns"); print("\n".join(log))
