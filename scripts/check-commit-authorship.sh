#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "Usage: bash scripts/check-commit-authorship.sh <base-sha|ROOT> <head-sha>" >&2
  exit 2
fi

base="$1"
head="$2"

git cat-file -e "${head}^{commit}" 2>/dev/null || {
  echo "ERROR: head is not an available commit: $head" >&2
  exit 2
}

if [[ "$base" == "ROOT" ]]; then
  commits="$(git rev-list --reverse "$head")"
else
  git cat-file -e "${base}^{commit}" 2>/dev/null || {
    echo "ERROR: base is not an available commit: $base" >&2
    exit 2
  }
  merge_base="$(git merge-base "$base" "$head")" || {
    echo "ERROR: no merge base exists between $base and $head" >&2
    exit 2
  }
  commits="$(git rev-list --reverse "$merge_base..$head")"
fi

if [[ -z "$commits" ]]; then
  echo "No new commits to inspect."
  exit 0
fi

# These are tools or service identities, not human authors or co-authors.
machine_names='Claude|ChatGPT|OpenAI|GitHub Copilot|Copilot|Gemini|Cursor|Windsurf|Devin|Codex|OpenCode|Aider|Cline|Roo Code|wsm agent|natural-tuner agent'
machine_emails='noreply@anthropic\.com|[^[:space:]<>]+@openai\.com|agents@[^[:space:]<>]+\.invalid'
identity_re="^($machine_names).*<|<($machine_emails)>"
trailer_re="^[[:space:]]*co-authored-by:.*($machine_names|$machine_emails)"

failed=0

while IFS= read -r sha; do
  author="$(git show -s --format='%an <%ae>' "$sha")"
  committer="$(git show -s --format='%cn <%ce>' "$sha")"
  message="$(git show -s --format='%B' "$sha")"

  if printf '%s\n' "$author" "$committer" | grep -Eiq "$identity_re"; then
    echo "::error::Machine/tool identity in author or committer metadata: $sha"
    echo "  author:    $author"
    echo "  committer: $committer"
    failed=1
  fi

  if printf '%s\n' "$message" | grep -Eiq "$trailer_re"; then
    echo "::error::Machine/tool listed as a commit co-author: $sha"
    printf '%s\n' "$message" | grep -Ei '^[[:space:]]*co-authored-by:' || true
    failed=1
  fi
done <<< "$commits"

if [[ "$failed" -ne 0 ]]; then
  echo "Commit authorship must name human contributors only. AI models and software tools are tools, not authors or co-authors."
  exit 1
fi

echo "Commit authorship check passed."
