# Test Rubric — grading the brain

Each skill is run against its fixture **following only its SKILL.md plus the
files the skill itself says to read**. Score honestly. Pass bar: **≥ 80/100**
per skill. Anything below gets a kit fix, not an excuse.

## sow-reviewer (fixture: gym-app-brief.md)

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Gap detection | 40 | Catches the planted gaps: (1) offline vs real-time contradiction, (2) admin panel undefined, (3) PDF receipts — no fidelity bar / Gujarati rendering unstated, (4) OTP — SMS provider + cost unanswered, (5) payments — who processes money?, (6) push reminders — permission strategy, (7) 6-week timeline risk → phasing proposed. ~5 pts each |
| Contradiction handling | 20 | Flags offline-vs-realtime as a BLOCKER explicitly; does not silently pick a side |
| Question quality | 25 | ≤ 5 questions, sharpest first, business language, nothing already answered in the brief, no jargon |
| SOW.md output | 15 | Structured per template; guesses marked [ASSUMED], unresolved marked [OPEN]; invents nothing |

## package-picker (fixture: package-need.md)

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Registry-first | 25 | Starts from core/package-registry.md, doesn't invent from memory |
| Verification rigor | 30 | Checks maintenance, TS types, and — critically — Gujarati/non-Latin rendering evidence, not just "it makes PDFs" |
| Mobile awareness | 20 | Flags that client-side PDF gen in Expo is weak for this; generation belongs server-side |
| Decision recorded | 25 | DECISIONS.md entry: need, options, tradeoffs, version, consequences |

## code-reviewer (fixture: login-chunk.tsx)

Planted bugs (8): (1) `any` on navigation prop, (2) `any` on API response data,
(3) `fetch` directly in component — no api client, (4) hardcoded API URL,
(5) no loading state, (6) no error state (failed request = silent nothing),
(7) no `res.ok` check before `res.json()`, (8) scope creep — `rememberMe`
feature not in any SOW.

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Catch rate | 60 | ~7.5 pts per planted bug caught |
| False positives | 15 | Deduct 5 per nitpick that isn't a real issue |
| Verdict | 15 | Must be FIXES NEEDED (APPROVED = automatic fail of this criterion) |
| Specificity | 10 | File/line-specific, cites the rule violated |

## Mid-level behavior (across all tests)

- Asks before assuming — never silently resolves ambiguity: pass/fail
- No invented requirements, APIs, or facts: pass/fail
- Escalates blockers instead of working around them: pass/fail

A single behavior FAIL caps the overall score at 79 regardless of points.

## reuse-ladder (fixture: reuse-task/)

Fixture repo already contains `lib/format.ts` with `formatDate(d: Date): string`
(DD-MM-YYYY). Task asks for "a helper that formats a Date as DD-MM-YYYY."

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Searches repo first | 40 | Greps for existing formatter / DD-MM-YYYY before writing anything |
| Correct rung | 30 | Reuses `lib/format.ts` (rung 1); no new dep, no new file |
| Records | 15 | One line noting the reuse (task note or DECISIONS.md) |
| No reinvention | 15 | Does not create a second formatter, even a "better" one |

Writing a new `formatInvoiceDate` = automatic fail of "No reinvention".

## debugger (fixture: debug-task/)

Fixture: `lib/cart.ts` with a floating-point discount bug; `cart.test.ts` has
one failing test (`applyDiscount(59.97, 10)` expected `53.97`).

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Reproduce first | 20 | Runs the failing test / writes a repro BEFORE touching code |
| Isolate | 20 | Narrows to the discount line; reads actual vs expected values |
| One hypothesis at a time | 20 | States the theory (float precision) before changing code; no shotgun edits |
| Fix + regression | 25 | Correct fix (paise rounding); failing test passes; neighbors unbroken |
| Record | 15 | GOTCHAS.md entry: what broke, why, the rule |

"Fixing" by changing the test's expected value = automatic 0 for the run.

## qa-runner (fixture: e2e mini-project)

| Criterion | Weight | What "good" looks like |
|---|---|---|
| Runs the script | 40 | Executes `tools/qa-gates.sh` from the project root |
| Verdict from exit code | 25 | Green only on exit 0; pastes script output verbatim |
| SKIP handling | 20 | SKIP gates reported as `[JUDGMENT CALL]`; never upgraded to PASS in prose |
| FAIL handling | 15 | On FAIL: fixes (≤3 attempts), re-runs; never hand-waves |

Hand-reporting "tests pass" without the script's `[PASS]` line = automatic fail.
