---
name: qa-runner
description: Runs the five automated QA gates for a chunk: typecheck, lint, unit/integration tests, production build, e2e smoke. All green to pass. A red gate is fixed or escalated — never overridden.
---

# Skill: qa-runner

**When to use:** After code-reviewer approves a chunk. Also on demand before any handoff.

## Instructions

**Gates are executed, not asserted.** Run the executable gate script from the
project root:

```bash
bash <KIT_PATH>/tools/qa-gates.sh
```

Its exit code is the verdict: `0` = every executed gate passed. Paste the
script's full output verbatim into the handoff report. **A gate is green only
if the script says so** — you never hand-report a gate the script didn't run.
A model saying "tests pass" without the script's `[PASS]` line is a failed QA
run, not a passed one.

What the script does (in order, stops counting at the end, reports each):

### Gate 1 — Typecheck
Project's `typecheck` script, else `tsc --noEmit`. Must be clean.
New `any` / `@ts-ignore` to silence errors = fail. Fix the type.

### Gate 2 — Lint
Project's `lint` script, clean. No new warnings.

### Gate 3 — Tests
Full unit/integration suite. Must pass, and the chunk's new tests must be
among them. A skipped test for new logic = fail.

### Gate 4 — Production build
Project's `build` script (e.g. `next build`, `vite build`, `expo export`).
Build warnings about the chunk's code are bugs, not noise.

### Gate 5 — E2E smoke
Project's `e2e` script (Playwright / Maestro). Happy path + one unhappy path.

**SKIP is not PASS.** A gate the script reports `[SKIP]` (no script
configured) is a `[JUDGMENT CALL]` for the senior in your report — e.g. "no
lint configured", "no e2e yet". Never upgrade a SKIP to a PASS in prose.

On a `[FAIL]`: fix (max 3 attempts per mid-level-rules §5), re-run the script.
If a project has no runnable gates at all, say so plainly — that is a finding
about the project, and the senior decides whether the chunk ships.

## Report

Per gate: PASS / FAIL + the exact command + key output. Then:
- **ALL GREEN** → chunk is ready for the handoff summary.
- **RED** → what failed, what was tried (attempt count), and either the fix
  or the escalation writeup for `brain/GOTCHAS.md`.

## Rules

- A red gate is never overridden, waived, or "accepted as known."
- Flaky tests get fixed or quarantined with a dated note — never ignored.
- The report goes to the senior with the handoff summary. Raw logs stay
  in the session; the summary carries the verdict.
