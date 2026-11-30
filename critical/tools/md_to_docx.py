#!/usr/bin/env python3
"""Convert an edited transcript Markdown file into a .docx with real styles.

Why: pasting Markdown into Google Docs leaves literal `**name**` / `### header`.
Uploading a .docx with real bold runs, Heading 3 styles, and clickable hyperlinks
to Drive lets the editor open it in Google Docs with formatting intact (the Drive
Drive create-file upload does not interpret Markdown or HTML on import — only this
.docx path preserves formatting reliably).

Handled:
  - `### X`            -> Heading 3   (`##` -> Heading 2; a single `#` -> Word Title style)
  - a line that is entirely `**X**`   -> paragraph with a bold run (speaker label)
  - inline `[text](url)`              -> real hyperlink
  - inline `**bold**` and `*italic*`  -> bold / italic runs
  - blank lines separate paragraphs

Also applied: straight quotes/apostrophes -> curly (typographic) via smart_quotes.py,
which protects link URLs, inline code, and HTML comments from conversion.

Stripped before conversion (kept only in the repo .md):
  - the "Suggested links (review)" section
  - HTML comments (<!-- ... -->), e.g. the decisions log and LINK LOG

Usage: python3 critical/tools/md_to_docx.py input.md [output.docx]
"""
import os
import re
import sys
import base64
import struct
from io import BytesIO
import docx
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from smart_quotes import curlify  # straight quotes/apostrophes -> curly (URL-safe)
from docx.oxml import OxmlElement

# URL may contain balanced parentheses: en.wikipedia.org/wiki/GLM_(AI).
# A plain [^)]+ truncates those at the first ")" and ships a dead link.
URL_PAT = r"https?://(?:[^\s()]|\((?:[^\s()])*\))+"
LINK_RE = re.compile(r"\[([^\]]+)\]\((" + URL_PAT + r")\)")
# token order: link | bold+strike | strike | bold | italic
INLINE_RE = re.compile(
    r"(\[[^\]]+\]\(" + URL_PAT + r"\)|\*\*~~[^*]+~~\*\*|~~[^~]+~~|\*\*[^*]+\*\*|\*[^*]+\*)"
)
IMG_REF_RE = re.compile(r"!\[[^\]]*\]\[(\w+)\]")
IMG_DEF_RE = re.compile(r"^\[(\w+)\]:\s*<?data:image/\w+;base64,([^>\s]+)>?\s*$", re.M)
# a line that is only a local-file image: ![alt](relative/or/absolute/path.jpg)
IMG_FILE_RE = re.compile(r"^!\[([^\]]*)\]\((?!https?://)([^)]+)\)$")


def add_hyperlink(paragraph, text, url, italic=False):
    """Append a clickable hyperlink run to a paragraph (python-docx has no native API)."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1155CC")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    if italic:
        rPr.append(OxmlElement("w:i"))
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def add_internal_link(paragraph, text, anchor):
    """A hyperlink to a bookmark in this document (the TOC → heading links). Google Docs imports these as links to the heading."""
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("w:anchor"), anchor)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1155CC")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_bookmark(paragraph, name, bid):
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bid))
    start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bid))
    paragraph._p.insert(1 if paragraph._p.pPr is not None else 0, start)
    paragraph._p.append(end)


def add_inline(paragraph, text):
    """Render inline links / bold / italic / strikethrough into a paragraph."""
    for token in INLINE_RE.split(text):
        if not token:
            continue
        m = LINK_RE.fullmatch(token)
        if m:
            # An italicized foreign term that is also linked is written `[*term*](url)`.
            label = m.group(1)
            italic = len(label) > 2 and label.startswith("*") and label.endswith("*") \
                and not label.startswith("**")
            add_hyperlink(paragraph, label[1:-1] if italic else label, m.group(2), italic)
        elif token.startswith("**~~") and token.endswith("~~**"):
            r = paragraph.add_run(token[4:-4])
            r.bold = True
            r.font.strike = True
        elif token.startswith("~~") and token.endswith("~~"):
            paragraph.add_run(token[2:-2]).font.strike = True
        elif token.startswith("**") and token.endswith("**"):
            paragraph.add_run(token[2:-2]).bold = True
        elif token.startswith("*") and token.endswith("*"):
            paragraph.add_run(token[1:-1]).italic = True
        else:
            paragraph.add_run(token)


def _png_size(data: bytes):
    """Return (width_px, height_px) from a PNG's IHDR chunk."""
    return struct.unpack(">I", data[16:20])[0], struct.unpack(">I", data[20:24])[0]


def _jpeg_size(data: bytes):
    """Return (width_px, height_px) from a JPEG's first SOF marker."""
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            h = struct.unpack(">H", data[i + 5:i + 7])[0]
            w = struct.unpack(">H", data[i + 7:i + 9])[0]
            return w, h
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return None


def _image_size(data: bytes):
    """(width_px, height_px) for a PNG or JPEG, or None if undetectable."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return _png_size(data)
    if data[:2] == b"\xff\xd8":
        return _jpeg_size(data)
    return None


def add_file_image(doc, path, base_dir):
    """Insert a picture from a local file, scaled to fit the page."""
    src = path if os.path.isabs(path) else os.path.join(base_dir, path)
    if not os.path.exists(src):
        return None
    with open(src, "rb") as fh:
        data = fh.read()
    size = _image_size(data)
    p = doc.add_paragraph()
    if size:
        w_px, h_px = size
        # cap so width <= 5.5in and height <= 6.5in, preserving aspect ratio
        width_in = min(5.5, 6.5 * w_px / h_px)
        p.add_run().add_picture(BytesIO(data), width=Inches(width_in))
    else:
        p.add_run().add_picture(BytesIO(data), width=Inches(5.5))
    return p


def add_line_with_images(doc, line, img_defs):
    """Render a line that contains ![][id] image references (text + embedded pictures)."""
    p = doc.add_paragraph()
    for tok in re.split(r"(!\[[^\]]*\]\[\w+\])", line):
        m = IMG_REF_RE.fullmatch(tok) if tok else None
        if m:
            iid = m.group(1)
            if iid in img_defs:
                data = base64.b64decode(img_defs[iid])
                w_px, h_px = _png_size(data)
                # cap so width <= 5in and height <= 7in, preserving aspect ratio
                width_in = min(5.0, 7.0 * w_px / h_px)
                p.add_run().add_picture(BytesIO(data), width=Inches(width_in))
        elif tok and tok.strip():
            add_inline(p, tok)
    return p


def preprocess(md: str) -> str:
    """Drop HTML comments and the 'Suggested links (review)' section."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.DOTALL)
    lines, out, skip, skip_level = md.splitlines(), [], False, 0
    for line in lines:
        h = re.match(r"^(#{1,6})\s+Suggested links", line, re.I)
        if h or re.match(r"^\s*Suggested links \(review\)\s*$", line, re.I):
            skip, skip_level = True, len(h.group(1)) if h else 2
            continue
        # Only a header at the SAME OR HIGHER level ends the section. A deeper
        # subheading (e.g. "### Deliberately not linked") belongs to it — ending
        # the skip there leaks the rest of the appendix into the document.
        nxt = re.match(r"^(#{1,6})\s+\S", line) if skip else None
        if nxt and len(nxt.group(1)) <= skip_level:
            skip = False
        if not skip:
            out.append(line)
    return "\n".join(out)


def convert(md_path: str, docx_path: str):
    base_dir = os.path.dirname(os.path.abspath(md_path))
    with open(md_path, encoding="utf-8") as f:
        md = preprocess(curlify(f.read()))

    # collect base64 image reference-definitions, then drop them from the body flow
    img_defs = dict(IMG_DEF_RE.findall(md))

    doc = docx.Document()
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(11)

    # TOC lines under "## Timestamps" (or "## Contents" when there are no timestamps) that match a later "### …"
    # heading become internal links to that heading.
    h3 = [m.group(1).strip() for m in re.finditer(r"^###\s+(.*)$", md, re.M)]
    bookmarks = {t: f"_toc_{i}" for i, t in enumerate(h3)}
    in_toc = False

    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if re.match(r"^\[\w+\]:\s*<?data:image/", line):  # image def line — skip
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if h:
            level = min(len(h.group(1)), 3)
            in_toc = level == 2 and h.group(2).strip().lower() in ("contents", "timestamps")
            # A single `#` is the document title ("Transcript"): finished docs use
            # Word's Title style there, not Heading 1 (python-docx: level 0 = Title).
            hp = doc.add_heading(h.group(2).strip(), level=0 if level == 1 else level)
            if level == 3 and h.group(2).strip() in bookmarks:
                add_bookmark(hp, bookmarks[h.group(2).strip()], list(bookmarks).index(h.group(2).strip()) + 1)
            continue
        if in_toc and line.strip() in bookmarks:
            p = doc.add_paragraph()
            add_internal_link(p, line.strip(), bookmarks[line.strip()])
            continue
        if re.fullmatch(r"\*\*~~[^*]+~~\*\*", line.strip()):  # struck speaker label
            p = doc.add_paragraph()
            r = p.add_run(line.strip()[4:-4])
            r.bold = True
            r.font.strike = True
            continue
        if re.fullmatch(r"\*\*[^*]+\*\*", line.strip()):  # speaker label on its own line
            p = doc.add_paragraph()
            p.add_run(line.strip()[2:-2]).bold = True
            continue
        fi = IMG_FILE_RE.match(line.strip())
        if fi:  # standalone local-file image
            add_file_image(doc, fi.group(2).strip(), base_dir)
            continue
        if IMG_REF_RE.search(line):  # line with embedded image references
            add_line_with_images(doc, line, img_defs)
            continue
        p = doc.add_paragraph()
        add_inline(p, line)

    doc.save(docx_path)
    return docx_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: python3 md_to_docx.py input.md [output.docx]")
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"\.md$", "", src) + ".docx"
    print(convert(src, dst))
