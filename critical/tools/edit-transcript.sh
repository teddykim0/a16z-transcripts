#!/usr/bin/env bash
set -euo pipefail

# a16z Transcript Editor — CLI Pipeline
# Usage: ./edit-transcript.sh <input-file> [--no-review]
#
# Accepts: .md, .txt, .rtf, .mp3, .wav, .m4a, .mp4, .mov, .webm
# Requires: TRANSCRIPT_PROVIDER (anthropic | openai | gemini), TRANSCRIPT_MODEL, and that
#           provider's API key (ANTHROPIC_API_KEY, OPENAI_API_KEY or GEMINI_API_KEY)
# Optional: libreoffice (for RTF), ffmpeg + whisper (for audio/video)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"  # repo root (script lives in critical/tools/)
OUTPUT_DIR="$SCRIPT_DIR/output"
ARCHIVE_DIR="$SCRIPT_DIR/examples/raw"
EXAMPLES_RAW="$SCRIPT_DIR/examples/raw"
EXAMPLES_FINISHED="$SCRIPT_DIR/examples/finished"
SYSTEM_PROMPT="$SCRIPT_DIR/critical/system-prompt.md"
REVIEW_PROMPT="$SCRIPT_DIR/critical/review-prompt.md"
STYLE_GUIDE="$SCRIPT_DIR/critical/style-guide.md"

PROVIDER="${TRANSCRIPT_PROVIDER:-}"
MODEL="${TRANSCRIPT_MODEL:-}"
MAX_TOKENS="${TRANSCRIPT_MAX_TOKENS:-16000}"
EXAMPLE_WORDS="${TRANSCRIPT_EXAMPLE_WORDS:-2000}"

# --- Helpers ---

usage() {
    echo "Usage: $0 <input-file> [--no-review]"
    echo ""
    echo "Supported formats: .md .txt .rtf .mp3 .wav .m4a .mp4 .mov .webm"
    echo ""
    echo "Environment variables:"
    echo "  TRANSCRIPT_PROVIDER  Required. anthropic | openai | gemini"
    echo "  TRANSCRIPT_MODEL     Required. The model ID to use (pick that provider's most capable model)"
    echo "  ANTHROPIC_API_KEY / OPENAI_API_KEY / GEMINI_API_KEY   Required: the key for your provider"
    echo "  TRANSCRIPT_MAX_TOKENS  Max output tokens (default: 16000)"
    exit 1
}

die() {
    echo "ERROR: $1" >&2
    exit 1
}

check_deps() {
    command -v curl >/dev/null 2>&1 || die "curl is required but not installed"
    command -v jq >/dev/null 2>&1 || die "jq is required but not installed (apt install jq)"
    [ -n "$MODEL" ] || die "TRANSCRIPT_MODEL is not set (the model ID to use)"
    case "$PROVIDER" in
        anthropic) [ -n "${ANTHROPIC_API_KEY:-}" ] || die "ANTHROPIC_API_KEY is not set" ;;
        openai)    [ -n "${OPENAI_API_KEY:-}" ]    || die "OPENAI_API_KEY is not set" ;;
        gemini)    [ -n "${GEMINI_API_KEY:-}" ]    || die "GEMINI_API_KEY is not set" ;;
        *) die "TRANSCRIPT_PROVIDER must be anthropic, openai or gemini" ;;
    esac
}

# --- Show Detection ---
# This repo is a16z-only; the label just tags the run.

detect_podcast() {
    echo "a16z"
}

# --- DOCX Text Extraction ---

extract_docx_text() {
    local docx_path="$1"
    python3 -c "
import zipfile, xml.etree.ElementTree as ET, sys
z = zipfile.ZipFile('$docx_path')
tree = ET.parse(z.open('word/document.xml'))
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
for p in tree.findall('.//w:p', ns):
    texts = [t.text for t in p.findall('.//w:t', ns) if t.text]
    print(''.join(texts) if texts else '')
" 2>/dev/null
}

# --- Few-Shot Example Loading ---

load_example_pair() {
    local podcast="$1"
    local max_words="$2"
    local raw_file=""
    local finished_file=""

    # Prefer a hand-finalized pair in examples/finished/ when one exists; otherwise fall back to
    # the house reference episode (edited by this pipeline, not yet hand-finalized).
    raw_file="$EXAMPLES_RAW/a16z Fred Wilson & Chris Dixon.txt"
    finished_file="$SCRIPT_DIR/output/a16z_wilson_dixon/a16z_wilson_dixon_edited.md"
    local f
    for f in "$EXAMPLES_FINISHED"/*.docx; do
        [ -f "$f" ] || continue
        local stem; stem="$(basename "$f" | sed 's/ _ Transcript.docx$//')"
        local r; r="$(ls "$EXAMPLES_RAW"/*"$stem"* 2>/dev/null | head -1 || true)"
        if [ -n "$r" ]; then raw_file="$r"; finished_file="$f"; break; fi
    done

    if [ -z "$raw_file" ] || [ ! -f "$raw_file" ] || [ ! -f "$finished_file" ]; then
        return 0  # No example available, skip silently
    fi

    local raw_excerpt
    raw_excerpt="$(convert_to_markdown "$raw_file" | head -c 20000)"
    raw_excerpt="$(echo "$raw_excerpt" | awk -v max="$max_words" '{
        for (i=1; i<=NF; i++) { count++; printf "%s ", $i; if (count >= max) exit }
    }')"

    local finished_excerpt
    if [[ "$finished_file" == *.docx ]]; then
        finished_excerpt="$(extract_docx_text "$finished_file" | head -c 20000)"
    else
        finished_excerpt="$(head -c 20000 "$finished_file")"
    fi
    finished_excerpt="$(echo "$finished_excerpt" | awk -v max="$max_words" '{
        for (i=1; i<=NF; i++) { count++; printf "%s ", $i; if (count >= max) exit }
    }')"

    if [ -n "$raw_excerpt" ] && [ -n "$finished_excerpt" ]; then
        echo "

---

# Calibration Example

Study this raw/finished pair to calibrate your editing style.

## Example Raw Excerpt

$raw_excerpt

## Example Finished Excerpt

$finished_excerpt"
    fi
}

# --- File Conversion ---

convert_to_markdown() {
    local input="$1"
    local ext="${input##*.}"
    ext="$(echo "$ext" | tr '[:upper:]' '[:lower:]')"

    case "$ext" in
        md|txt)
            cat "$input"
            ;;
        rtf)
            if command -v libreoffice >/dev/null 2>&1; then
                local tmpdir
                tmpdir="$(mktemp -d)"
                libreoffice --headless --convert-to txt:"Text" --outdir "$tmpdir" "$input" >/dev/null 2>&1
                local converted="$tmpdir/$(basename "${input%.*}").txt"
                if [ -f "$converted" ]; then
                    cat "$converted"
                    rm -rf "$tmpdir"
                else
                    rm -rf "$tmpdir"
                    die "LibreOffice conversion failed for $input"
                fi
            else
                die "RTF support requires LibreOffice (apt install libreoffice)"
            fi
            ;;
        mp3|wav|m4a|mp4|mov|webm)
            die "Audio/video transcription requires ffmpeg and whisper, which are not installed.
Install with:
  apt install ffmpeg
  pip install openai-whisper

Then re-run this script."
            ;;
        *)
            die "Unsupported file format: .$ext"
            ;;
    esac
}

# --- API Calls ---

# build_payload SYSTEM USER -> request JSON for the configured provider
build_payload() {
    local system_content="$1" user_content="$2"
    case "$PROVIDER" in
        anthropic)
            jq -n --arg model "$MODEL" --argjson max "$MAX_TOKENS" --arg system "$system_content" --arg user "$user_content" \
                '{model: $model, max_tokens: $max, system: $system, messages: [{role: "user", content: $user}]}' ;;
        openai)
            jq -n --arg model "$MODEL" --argjson max "$MAX_TOKENS" --arg system "$system_content" --arg user "$user_content" \
                '{model: $model, max_completion_tokens: $max,
                  messages: [{role: "system", content: $system}, {role: "user", content: $user}]}' ;;
        gemini)
            jq -n --argjson max "$MAX_TOKENS" --arg system "$system_content" --arg user "$user_content" \
                '{systemInstruction: {parts: [{text: $system}]},
                  contents: [{role: "user", parts: [{text: $user}]}],
                  generationConfig: {maxOutputTokens: $max}}' ;;
    esac
}

# call_llm SYSTEM USER -> the model's text reply on stdout
call_llm() {
    local payload response http_code body
    payload="$(build_payload "$1" "$2")"
    case "$PROVIDER" in
        anthropic)
            response=$(printf '%s' "$payload" | curl -s -w "\n%{http_code}" https://api.anthropic.com/v1/messages \
                -H "Content-Type: application/json" -H "x-api-key: $ANTHROPIC_API_KEY" \
                -H "anthropic-version: 2023-06-01" --data-binary @-) ;;
        openai)
            response=$(printf '%s' "$payload" | curl -s -w "\n%{http_code}" https://api.openai.com/v1/chat/completions \
                -H "Content-Type: application/json" -H "Authorization: Bearer $OPENAI_API_KEY" --data-binary @-) ;;
        gemini)
            response=$(printf '%s' "$payload" | curl -s -w "\n%{http_code}" \
                "https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent" \
                -H "Content-Type: application/json" -H "x-goog-api-key: $GEMINI_API_KEY" --data-binary @-) ;;
    esac

    http_code=$(echo "$response" | tail -1)
    body=$(echo "$response" | sed '$d')
    if [ "$http_code" != "200" ]; then
        echo "API error (HTTP $http_code):" >&2
        echo "$body" | jq -r '.error.message // .' >&2
        return 1
    fi

    case "$PROVIDER" in
        anthropic) echo "$body" | jq -r '[.content[] | select(.type == "text") | .text] | join("")' ;;
        openai)    echo "$body" | jq -r '.choices[0].message.content' ;;
        gemini)    echo "$body" | jq -r '[.candidates[0].content.parts[] | .text // empty] | join("")' ;;
    esac
}

# --- Main ---

main() {
    local input=""
    local skip_review=false

    while [ $# -gt 0 ]; do
        case "$1" in
            --no-review) skip_review=true; shift ;;
            --help|-h) usage ;;
            *) input="$1"; shift ;;
        esac
    done

    [ -n "$input" ] || usage
    [ -f "$input" ] || die "File not found: $input"

    check_deps

    local basename
    basename="$(basename "${input%.*}")"
    local timestamp
    timestamp="$(date +%Y%m%d-%H%M%S)"
    mkdir -p "$OUTPUT_DIR/${basename}"
    local output_file="$OUTPUT_DIR/${basename}/${basename}-edited-${timestamp}.md"

    echo "=== a16z Transcript Editor ==="
    echo "Input:  $input"
    echo "Output: $output_file"
    echo "Model:  $PROVIDER / $MODEL"
    echo ""

    # Step 1: Convert to text
    echo "[1/3] Converting input to text..."
    local raw_text
    raw_text="$(convert_to_markdown "$input")"
    local raw_wc
    raw_wc=$(echo "$raw_text" | wc -w | tr -d ' ')
    echo "  Raw word count: $raw_wc"

    # Step 2: Archive raw input
    cp "$input" "$ARCHIVE_DIR/"
    echo "  Archived raw input to examples/raw/"

    # Step 3: Detect podcast type
    local podcast
    podcast="$(detect_podcast "$raw_text")"
    echo "  Detected podcast: $podcast"

    # Step 4: Build system prompt with style guide and calibration example
    local system_content
    system_content="$(cat "$SYSTEM_PROMPT")"
    if [ -f "$STYLE_GUIDE" ]; then
        system_content="$system_content

---

# Style Guide Reference

$(cat "$STYLE_GUIDE")"
    fi

    # Load few-shot example pair for calibration
    local example_content
    example_content="$(load_example_pair "$podcast" "$EXAMPLE_WORDS")"
    if [ -n "$example_content" ]; then
        system_content="$system_content
$example_content"
        echo "  Loaded calibration example for $podcast"
    fi

    # Step 5: Edit
    echo "[2/3] Editing transcript..."
    local edited
    edited="$(call_llm "$system_content" "Please edit the following raw podcast transcript according to your instructions. This is a $podcast podcast transcript.

$raw_text")"

    if [ -z "$edited" ]; then
        die "Received empty response from API"
    fi

    local edited_wc
    edited_wc=$(echo "$edited" | wc -w | tr -d ' ')
    echo "  Edited word count: $edited_wc"

    local pct
    pct=$(echo "scale=0; $edited_wc * 100 / $raw_wc" | bc)
    echo "  Word count ratio: ${pct}% of original"

    # Step 6: Review (unless skipped)
    if [ "$skip_review" = false ]; then
        echo "[3/3] Running self-review..."
        local review_system
        review_system="$(cat "$REVIEW_PROMPT")"
        local review_input="## Raw Transcript

$raw_text

## Edited Transcript

$edited"

        local review
        review="$(call_llm "$review_system" "$review_input")"

        echo ""
        echo "=== Review Results ==="
        echo "$review"
        echo ""

        # Save review alongside output
        echo "$review" > "${output_file%.md}-review.md"
    else
        echo "[3/3] Skipping review (--no-review)"
    fi

    # Step 6: Write output
    echo "$edited" > "$output_file"

    echo ""
    echo "=== Done ==="
    echo "Edited transcript: $output_file"
    if [ "$skip_review" = false ]; then
        echo "Review report:     ${output_file%.md}-review.md"
    fi
    echo ""
    echo "Next steps:"
    echo "  1. Review the edited transcript"
    echo "  2. Make your final edits"
    echo "  3. Save finalized version to examples/finished/"
}

main "$@"
