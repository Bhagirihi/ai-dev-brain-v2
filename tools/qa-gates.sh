#!/usr/bin/env bash
# qa-gates.sh - executable QA gates for the AI Dev Brain kit.
#
# Run from the PROJECT root (not the kit dir):
#   bash /path/to/ai-dev-brain/tools/qa-gates.sh [--project-dir DIR]
#
# Exit code: 0 if every executed gate passes, else the number of failed gates.
# A gate with no configuration is reported SKIP - never PASS. SKIP is a
# judgment call for the senior, not a green light.
#
# The qa-runner skill must run this script and paste its output verbatim.
# A gate is green only if this script says so.

set -u

PROJECT_DIR="$PWD"
for arg in "$@"; do
  case "$arg" in
    --project-dir=*) PROJECT_DIR="${arg#*=}" ;;
    --project-dir) shift; PROJECT_DIR="${1:-$PWD}" ;;
  esac
done
cd "$PROJECT_DIR" || { echo "[qa-gates] ERROR: cannot cd to $PROJECT_DIR"; exit 99; }

PASS=0; FAIL=0; SKIP=0
FAILED_GATES=""

has_npm_script() {
  [ -f package.json ] && node -e "
    try {
      const p = require('./package.json');
      const s = (p.scripts && p.scripts['$1']) || '';
      if (s && !/echo \"Error: no test specified\"/i.test(s)) { process.exit(0); }
    } catch (e) {}
    process.exit(1);
  " 2>/dev/null
}

run_gate() { # name, command...
  local name="$1"; shift
  local start=$SECONDS
  echo "[qa-gates] --- gate: $name"
  echo "[qa-gates] cmd: $*"
  if "$@" > /tmp/qa-gate-out.txt 2>&1; then
    local dur=$((SECONDS - start))
    echo "[PASS] $name (${dur}s)"
    PASS=$((PASS + 1))
  else
    local code=$?
    local dur=$((SECONDS - start))
    echo "[FAIL] $name (exit $code, ${dur}s)"
    echo "[qa-gates] output tail:"
    tail -20 /tmp/qa-gate-out.txt | sed 's/^/[qa-gates]   /'
    FAIL=$((FAIL + 1))
    FAILED_GATES="$FAILED_GATES $name"
  fi
}

skip_gate() { # name, reason
  echo "[SKIP] $1 ($2)"
  SKIP=$((SKIP + 1))
}

echo "[qa-gates] project: $PROJECT_DIR"
echo "[qa-gates] started: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Gate 1 - typecheck
if has_npm_script typecheck; then
  run_gate "typecheck" npm run -s typecheck
elif [ -f tsconfig.json ] && { [ -x node_modules/.bin/tsc ] || command -v tsc >/dev/null 2>&1; }; then
  if [ -x node_modules/.bin/tsc ]; then run_gate "typecheck" node_modules/.bin/tsc --noEmit
  else run_gate "typecheck" tsc --noEmit; fi
else
  skip_gate "typecheck" "no typecheck script and no tsconfig.json"
fi

# Gate 2 - lint
if has_npm_script lint; then
  run_gate "lint" npm run -s lint
else
  skip_gate "lint" "no \"lint\" script in package.json"
fi

# Gate 3 - tests
if has_npm_script test; then
  run_gate "tests" npm run -s test
else
  skip_gate "tests" "no runnable \"test\" script in package.json"
fi

# Gate 4 - production build
if has_npm_script build; then
  if command -v timeout >/dev/null 2>&1; then
    run_gate "build" timeout 600 npm run -s build
  else
    run_gate "build" npm run -s build
  fi
else
  skip_gate "build" "no \"build\" script in package.json"
fi

# Gate 5 - e2e
if has_npm_script e2e; then
  run_gate "e2e" npm run -s e2e
else
  skip_gate "e2e" "no \"e2e\" script; configure Playwright/Maestro per project"
fi

echo "[qa-gates] RESULT: $PASS passed, $FAIL failed, $SKIP skipped"
if [ "$FAIL" -gt 0 ]; then
  echo "[qa-gates] failed gates:$FAILED_GATES"
fi
exit "$FAIL"
