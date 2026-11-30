# a16z Transcript Editor

Turns a raw podcast transcript (RTF, DOCX, TXT or pasted text) into a clean, reader-ready transcript
delivered as a Google-Docs-ready `.docx`. It has bold speaker labels, a clickable timestamped table of
contents, short section headings, and verified links to primary sources.

It runs inside an AI coding agent: any tool that can read and edit the files in this repo and run
commands. You hand the agent a raw transcript, and it follows the playbook in `AGENTS.md`:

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
| `AGENTS.md` | The step-by-step workflow the agent follows. `CLAUDE.md` and `GEMINI.md` are one-line pointers to it |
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

| `fradkin_casado/`: Andrey Fradkin & Martin Casado on defensibility (2026) | Martin Casado | Descript-style RTF | 16 sections on the production team's chapters, 21 links. **Hand-finalized** (`examples/finished/`) |

All four were edited by the pipeline; Fradkin/Casado was then finalized by hand, and the diff between the two
drives the rules (see `output/fradkin_casado/work/final_diff_changes.txt`).

## Using it

**Interactive (recommended).** Open the repo in your AI coding agent and drop in a raw transcript. Say
something like "edit this transcript" (add "no links" if you don't want links). The agent follows
`AGENTS.md` and returns the `.md`, the `.docx`, and a review summary.

Most agents load the instructions automatically. Tools that read `AGENTS.md` pick it up directly, and
`CLAUDE.md` and `GEMINI.md` point to it for tools that look for those names. If yours loads none of
them, start by telling it to read `AGENTS.md`.

What works best:
- **Use the most capable model you have.** Smaller models have dropped passages, misattributed lines
  and cleaned up profanity that should stay.
- **Parallel sub-agents matter.** The workflow edits chunks at the same time with separate helpers,
  because a single pass over the whole transcript measurably under-edits. If your tool can't run
  helpers, run a separate session per chunk.
- **Google Drive upload** needs a Drive connection in your tool; otherwise upload the `.docx` yourself.
- **The rules were calibrated on one model's habits.** A different model will drift in its own ways.
  The style audit and review checklist catch the measurable ones, and each finalization you feed back
  teaches the system more.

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

**Single-pass CLI fallback.** It works with Anthropic, OpenAI or Gemini models, and needs `curl` and `jq`.
Set the provider, model and that provider's key, then run it:

```bash
export TRANSCRIPT_PROVIDER=openai   # or anthropic, gemini
```

```bash
export TRANSCRIPT_MODEL=<model ID>
```

```bash
export OPENAI_API_KEY=<key>   # or ANTHROPIC_API_KEY, GEMINI_API_KEY
```

```bash
./critical/tools/edit-transcript.sh path/to/raw.txt
```

## Feeding it back

When you finish a transcript by hand, save it to `examples/finished/<Guest> _ Transcript.docx` and ask
the agent to "learn from the finalization". It diffs your version against its own, then updates the style
guide, linking guide and link map. The finished file also joins the style-audit baseline.
