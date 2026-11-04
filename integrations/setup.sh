#!/usr/bin/env bash
# setup.sh - wire the AI Dev Brain contract into a project, with the REAL kit path.
#
# Usage:
#   bash setup.sh --kit-path /abs/path/to/ai-dev-brain --project /abs/path/to/project
#
# What it does:
#   1. Verifies --kit-path is really the kit (checks core/mid-level-rules.md).
#      A wrong path is a hard error - it never writes a broken AGENTS.md.
#   2. Verifies the project dir exists; warns if brain/ is missing.
#   3. Writes <project>/AGENTS.md and <project>/.cursor/rules/dev-brain.mdc
#      with the verified path substituted (no <KIT_PATH> left behind).
#   4. Re-reads what it wrote and confirms the path resolves.

set -euo pipefail

KIT_PATH=""
PROJECT=""

while [ $# -gt 0 ]; do
  case "$1" in
    --kit-path) KIT_PATH="${2:?--kit-path needs a value}"; shift 2 ;;
    --kit-path=*) KIT_PATH="${1#*=}"; shift ;;
    --project) PROJECT="${2:?--project needs a value}"; shift 2 ;;
    --project=*) PROJECT="${1#*=}"; shift ;;
    *) echo "unknown arg: $1"; exit 2 ;;
  esac
done

[ -n "$KIT_PATH" ] || { echo "ERROR: --kit-path is required"; exit 2; }
[ -n "$PROJECT" ] || { echo "ERROR: --project is required"; exit 2; }
[ -f "$KIT_PATH/core/mid-level-rules.md" ] || {
  echo "ERROR: $KIT_PATH does not look like the ai-dev-brain kit"
  echo "       (missing core/mid-level-rules.md). Nothing written."
  exit 1
}
[ -d "$PROJECT" ] || { echo "ERROR: project dir not found: $PROJECT"; exit 1; }
[ -d "$PROJECT/brain" ] || {
  echo "WARN: $PROJECT/brain/ not found - copy brain-template/ there first."
}

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

sed "s|<KIT_PATH>|$KIT_PATH|g" "$SCRIPT_DIR/AGENTS.md" > "$PROJECT/AGENTS.md"
mkdir -p "$PROJECT/.cursor/rules"
sed "s|<KIT_PATH>|$KIT_PATH|g" "$SCRIPT_DIR/cursor/dev-brain.mdc" > "$PROJECT/.cursor/rules/dev-brain.mdc"

# Verify: no placeholder left, and the referenced files resolve.
if grep -q "<KIT_PATH>" "$PROJECT/AGENTS.md" "$PROJECT/.cursor/rules/dev-brain.mdc"; then
  echo "ERROR: placeholder survived substitution. Nothing to trust here."
  exit 1
fi
for f in core/mid-level-rules.md PIPELINE.md; do
  [ -f "$KIT_PATH/$f" ] || { echo "ERROR: kit file missing: $KIT_PATH/$f"; exit 1; }
done

echo "OK: contract wired into $PROJECT"
echo "  - AGENTS.md"
echo "  - .cursor/rules/dev-brain.mdc"
echo "  kit: $KIT_PATH (verified)"
echo "Next: fill brain/PROJECT.md, then run the sow-reviewer skill on the brief."
