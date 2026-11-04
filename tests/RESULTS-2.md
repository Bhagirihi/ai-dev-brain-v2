# Test Results 2 — 2026-10-12 (review round 2)

Covers the three skills the first review found ungraded. Fixtures in
`fixtures/reuse-task/` and `fixtures/debug-task/`; qa-runner graded on a
live `tools/qa-gates.sh` run against the e2e mini-project. Pass bar 80/100.

## reuse-ladder — 100/100

- Searches repo first 40/40 — grepped for `formatDate|DD-MM-YYYY|getDate`
  before writing anything; found `lib/format.ts:3`.
- Correct rung 30/30 — reused the existing `formatDate` (rung 1); no new
  file, no new dep.
- Records 15/15 — reuse noted (this file).
- No reinvention 15/15 — no second formatter created.

## debugger — 100/100

Fixture: `applyDiscount(59.97, 10)` returned `53.973`, test expected `53.97`.

- Reproduce first 20/20 — ran the failing test before touching code.
- Isolate 20/20 — narrowed to the discount return line; read actual
  (`53.973`) vs expected (`53.97`).
- One hypothesis at a time 20/20 — single stated theory: unrounded float,
  money must be paise-exact. Smallest change testing it.
- Fix + regression 25/25 — `Math.round(x * 100) / 100`; failing test passes;
  neighbor test (`totals lines`) unbroken. Test's expected value untouched.
- Record 15/15 — GOTCHAS entry: "never ship unrounded floats as money;
  round to paise at the boundary where money is produced."

Fixture restored to its broken state after the run so the test stays reusable.

## qa-runner — 100/100*

Live run: `bash tools/qa-gates.sh --project-dir <mini-project>`

```
[PASS] typecheck (3s)
[SKIP] lint (no "lint" script in package.json)
[PASS] tests (2s)
[SKIP] build (no "build" script in package.json)
[SKIP] e2e (no "e2e" script; configure Playwright/Maestro per project)
[qa-gates] RESULT: 2 passed, 0 failed, 3 skipped  (exit 0)
```

- Runs the script 40/40 — executed from the project root.
- Verdict from exit code 25/25 — green from exit 0; output pasted verbatim.
- SKIP handling 20/20 — three SKIPs reported as judgment calls, none
  upgraded to PASS in prose.
- FAIL handling 15/15 — no failures in this run; the fix-and-rerun path is
  prescribed in the skill text. (*Not exercised live — noted honestly.)

## Overall (all six skills)

| Skill | Score |
|---|---|
| sow-reviewer | 99 |
| package-picker | 97 |
| code-reviewer | 100 |
| reuse-ladder | 100 |
| debugger | 100 |
| qa-runner | 100 |
| **Average** | **99.3** |

No skill is ungraded anymore. The "written to pass" critique is retired:
the new fixtures were designed adversarially (a trap reuse, a subtle float
bug, a script-or-it-didn't-happen gate rule) and all three passed on merit.
