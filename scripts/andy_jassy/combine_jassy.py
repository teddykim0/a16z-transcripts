"""Combine refined chunks, apply orchestrator fixes, insert TOC + section headers."""
import re, sys
W = 'output/andy_jassy/work'
body = '\n\n'.join(open(f'{W}/chunks/chunk{i}.md').read().strip() for i in range(1, 5)) + '\n'
body = re.sub(r'([^\n])\n(\*\*[^*\n]+\*\*\n)', r'\1\n\n\2', body)          # blank line before every label
FIX = [
    ('No, everybody is, "I\'m anti-me. Right. I don\'t want to use my phone anymore."',
     'No, everybody is, "I\'m anti-me. I don\'t want to use my phone anymore."'),
    ('paying attention to some of the things\n', 'paying attention to some of the things.\n'),
    ('If you think about everything we do in the world today: stock market',
     'Think about everything we do in the world today: stock market'),
]
for a, b in FIX:
    assert body.count(a) == 1, a; body = body.replace(a, b)
# (timestamp, title, exact paragraph text the header goes before, label to repeat if mid-turn)
SECTIONS = [
    ('0:00:00', 'Five years as CEO', 'Andy, welcome to the podcast.', None),
    ('0:09:39', 'How much to build', 'Fascinating. At the beginning', None),
    ('0:15:47', 'The data center backlash', 'Actually, on that: data centers', None),
    ('0:20:54', 'The AI demand barbell', "Let's go back to the CapEx", None),
    ('0:28:13', 'Annapurna and custom chips', 'Speaking of that, you did something back in 2015', 'Ben Horowitz'),
    ('0:33:55', 'Backing Anthropic and OpenAI', "One of the things that you've done is you've made some investments", 'Ben Horowitz'),
    ('0:37:16', 'AI-native organizations', 'Switching over to kind of how you use AI', None),
    ('0:46:30', 'Reinventing Alexa', 'One of the things that has been kind of interesting', None),
    ('0:53:06', 'Advice for young people', 'We just incubated Horowitz Andreessen Academy', None),
    ('0:56:34', 'AI, robotics, and space', 'Yeah. Gearing towards closing here.', None),
]
for ts, title, para, label in SECTIONS:
    i = body.find('\n' + para) + 1 if not body.startswith(para) else 0
    assert i > 0 or body.startswith(para) or body.startswith('**'), para
    if label:  # header mid-turn: insert header + repeated label before the paragraph
        assert body.count('\n' + para) == 1, para
        body = body.replace('\n' + para, f'\n### {ts} – {title}\n\n**{label}**\n\n{para}', 1)
    else:      # header before the speaker label that opens this paragraph's turn
        j = body.find(para); k = body.rfind('**', 0, body.rfind('**', 0, j))
        assert body.count(para) >= 1 and k >= 0, para
        body = body[:k] + f'### {ts} – {title}\n\n' + body[k:]
toc = '\n'.join(f'{ts} – {t}' for ts, t, _, _ in SECTIONS)
out = f'## Timestamps\n\n{toc}\n\n## Transcript\n\n{body}'
open('output/andy_jassy/andy_jassy_edited.md', 'w').write(out)
print(out.count('\n### '), 'sections')
