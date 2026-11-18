#!/usr/bin/env python3
"""
smart_quotes.py — convert straight quotes/apostrophes to curly (typographic) ones
in a Markdown transcript, WITHOUT corrupting link URLs, reference defs, inline
code, HTML comments, or base64 image data.

Usage:
    python3 smart_quotes.py <file.md>        # rewrites the file in place
    from smart_quotes import curlify         # curlify(text) -> text

Curly characters produced:
    '  ->  ’ (U+2019) apostrophe / closing single      ‘ (U+2018) opening single
    "  ->  “ (U+201C) opening double                    ” (U+201D) closing double
"""
import re
import sys

# Protect regions that must never be touched (URLs, code, comments, data URIs).
# Order matters: comments first (may contain link tables), then link targets, etc.
_PROTECT = [
    re.compile(r"<!--.*?-->", re.S),          # HTML comments (LINK LOG, decisions log)
    re.compile(r"`[^`]*`"),                    # inline code
    re.compile(r"\]\([^)]*\)"),                # inline-link target: ](url)
    re.compile(r"^\[[^\]]+\]:\s*.*$", re.M),   # reference/image defs: [id]: <...>
    re.compile(r"<data:[^>]*>"),               # angle-bracketed data URIs
    re.compile(r"https?://\S+"),               # any bare URL
]


def _protect(text):
    stash = []

    def stash_sub(m):
        stash.append(m.group(0))
        return f"\x00{len(stash)-1}\x00"

    for pat in _PROTECT:
        text = pat.sub(stash_sub, text)
    return text, stash


def _restore(text, stash):
    return re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], text)


def _curlify_quotes(text):
    # Double quotes: opening after start/space/opening-bracket/dash; closing otherwise.
    out = []
    for i, ch in enumerate(text):
        if ch == '"':
            prev = text[i - 1] if i > 0 else "\n"
            out.append("“" if prev in ' \t\n([{—–-/' or i == 0 else "”")
        else:
            out.append(ch)
    text = "".join(out)

    # Single quotes / apostrophes.
    # 1) Leading elisions: 'cause, 'em, 'til, '90s  -> right single quote (apostrophe)
    text = re.sub(r"(?<=[\s\"“(])'(?=(?:cause|em|til|tis|round|bout|n|\d))", "’", text, flags=re.I)
    # 2) Between word chars or after a word char (contraction / possessive / plural) -> ’
    text = re.sub(r"(?<=[A-Za-z0-9])'(?=[A-Za-z0-9])", "’", text)   # don't, it's
    text = re.sub(r"(?<=[A-Za-z0-9])'", "’", text)                    # kids', James'
    # 3) Opening single quote: start / space / bracket, followed by a word char -> ‘
    text = re.sub(r"(?<=[\s(\[{—–])'(?=[A-Za-z0-9])", "‘", text)
    text = re.sub(r"^'(?=[A-Za-z0-9])", "‘", text, flags=re.M)
    # 4) Any remaining straight apostrophe -> ’
    text = text.replace("'", "’")
    return text


def curlify(text):
    """Return text with straight quotes converted to curly, protecting URLs/code/comments."""
    text, stash = _protect(text)
    text = _curlify_quotes(text)
    return _restore(text, stash)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 smart_quotes.py <file.md>")
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        src = f.read()
    new = curlify(src)
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    n_apos = new.count("’") + new.count("‘")
    n_dq = new.count("“") + new.count("”")
    straight_left = len(re.findall(r"(?<=[A-Za-z])'", new))
    print(f"curlified {path}: {n_apos} curly single, {n_dq} curly double; "
          f"straight apostrophes remaining after protected regions: {straight_left}")
