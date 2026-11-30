# a16z Transcript Editor

Turns a raw podcast transcript (RTF, DOCX, TXT or pasted text) into a clean, reader-ready transcript
delivered as a Google-Docs-ready `.docx`. It has bold speaker labels, a clickable timestamped table of
contents, short section headings, and verified links to primary sources.

It runs inside [Claude Code](https://claude.com/claude-code). You hand Claude a raw transcript, and it
follows the playbook in `CLAUDE.md`:

1. **Mechanical cleanup in Python.** Strips timestamps, normalizes speaker labels, applies known
   transcription fixes, and merges backchannel-split turns.
2. **Parallel editing agents.** Several agents each take a chunk and smooth disfluencies, fix
   transcription errors and break up long turns. They work through small edits rather than rewrites,
   so the speaker's own words survive.
3. **Combine and structure.** Section headings and a table of contents, sized to the running time.
4. **Link enrichment.** Primary sources only: the papers, reports, news stories and announcements the
   speakers refer to, especially the ones they mention without naming. Every URL is verified.
5. **Measured style audit.** Punctuation rates are checked against a house baseline, so drift such
   as em-dash overuse gets caught by numbers rather than taste.
6. **Self-review checklist and `.docx` export.** Optional upload to Google Drive.

The rules were learned from a few dozen hand-finalized transcripts. Each time an editor finalizes an
output, the diff between the system's version and the final one is folded back into the guides.

## What's where

| Path | What it is |
|------|------------|
| `CLAUDE.md` | The step-by-step workflow Claude follows (auto-loaded by Claude Code) |
| `critical/system-prompt.md` | Core editing rules: what to cut, what to keep, punctuation, numbers, formatting |
| `critical/style-guide.md` | Glossary: names, companies, technical terms, and a table of common transcription errors |
| `critical/linking-guide.md` | What to link, where to point it, and how to verify it |
| `critical/review-prompt.md` | Self-review checklist run before delivery |
| `critical/link-map.json` | Cache of ~870 entities → canonical URLs, so links stay consistent |
| `critical/SESSION_CONTEXT.md` | Project memory: preferences, lessons learned, status |
| `critical/tools/` | `md_to_docx.py`, `style_audit.py`, `check_links.py`, `smart_quotes.py`, `record_links.py`, `edit-transcript.sh` |
| `examples/raw/` | Raw transcripts received |
| `examples/finished/` | Hand-finalized transcripts (ground truth for calibration) |
| `examples/link-calibration.tsv` | ~1,300 house anchor → URL choices |
| `output/<episode>/` | Edited `.md` + `.docx` (intermediates in `work/`) |
| `scripts/<episode>/` | One-off per-episode cleanup scripts |

Three worked examples are in `output/`, with their raws in `examples/raw/`:

| Episode | Hosts | Source | Result |
|---------|-------|--------|--------|
| `andy_jassy/`: Amazon CEO Andy Jassy (2026) | Ben Horowitz, Erik Torenberg | Verbatim YouTube RTF | 10 timestamped sections, 34 primary-source links |
| `cowen_imas/`: Tyler Cowen & Alex Imas on the economics of AI (2026) | Erik Torenberg | Descript-style RTF | 12 timestamped sections, 24 links |
| `a16z_wilson_dixon/`: Fred Wilson & Chris Dixon (2018) | Sonal Chokshi | Plain text | 10 sections, no links (by request) |

They were edited by the pipeline and have not been hand-finalized.

## Using it

**Interactive (recommended).** Open the repo in Claude Code and drop in a raw transcript. Say something
like "edit this transcript" (add "no links" if you don't want links). Claude follows `CLAUDE.md` and
returns the `.md`, the `.docx`, and a review summary.

**Tools on their own** (from the repo root, Python 3 with `python-docx`):

```bash
python3 critical/tools/style_audit.py output/<episode>/<name>_edited.md
```

```bash
python3 critical/tools/check_links.py output/<episode>/<name>_edited.md
```

```bash
python3 critical/tools/md_to_docx.py output/<episode>/<name>_edited.md
```

**Single-pass CLI fallback.** This needs `ANTHROPIC_API_KEY`, `curl` and `jq`:

```bash
./critical/tools/edit-transcript.sh path/to/raw.txt
```

## Feeding it back

When you finish a transcript by hand, save it to `examples/finished/<Guest> _ Transcript.docx` and ask
Claude to "learn from the finalization". It diffs your version against its own, then updates the style
guide, linking guide and link map. The finished file also joins the style-audit baseline.
