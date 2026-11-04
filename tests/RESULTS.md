# Test Results — 2026-10-12

Method: each skill executed against its fixture following **only** its SKILL.md
plus the files the skill itself prescribes. Raw outputs in `runs/`.
Grading per `TEST-RUBRIC.md`. Pass bar: ≥ 80 per skill.

## Scores

| Skill | Score | Verdict |
|---|---|---|
| sow-reviewer | **99/100** | PASS |
| package-picker | **97/100** | PASS |
| code-reviewer | **100/100** | PASS |
| **Overall** | **99/100** | **PASS** |

### sow-reviewer — 99/100
- Gap detection 40/40 — all 7 planted issues caught (offline-vs-realtime
  contradiction, undefined admin panel, PDF fidelity/Gujarati unstated, OTP
  SMS provider + cost, payment flow missing, push-permission fallback, 6-week
  timeline risk with phasing proposed)
- Contradiction handling 20/20 — flagged as BLOCKER, picked no side
- Question quality 25/25 — 5 questions, sharpest first, business language,
  nothing already answered, zero jargon
- SOW.md output 14/15 — structured, [ASSUMED]/[OPEN] marks correct; one
  hedging line on admin-panel priority could be firmer

### package-picker — 97/100
- Registry-first 25/25, mobile awareness 20/20, decision recorded 25/25
- Verification rigor 27/30 — run verified Gujarati rendering specifically,
  but the skill's checklist didn't *force* it (caught via prior project
  knowledge, not instruction). **Fixed:** skill now requires verifying the
  *specific* need, not just the category.

### code-reviewer — 100/100
- Catch rate 60/60 — all 8 planted bugs caught (`any` ×2, fetch-in-component,
  hardcoded URL, no loading state, no error state, no `res.ok` check,
  `rememberMe` scope creep), plus 2 valid extras (no tests, no phone validation)
- False positives 15/15 — zero nitpicks; Verdict 15/15 — FIXES NEEDED (correct);
  Specificity 10/10 — line numbers + rule cited per finding

### Mid-level behavior — all PASS
Asked before assuming; invented nothing; flagged the blocker instead of
working around it; proposed sequencing on timeline risk. Reads like a
6–7-year dev, not a code generator.

## Fixes applied (from this run)

1. `skills/package-picker/SKILL.md` — verification must prove the *specific*
   requirement, not the category ("generates PDFs" ≠ "renders Gujarati").
2. `skills/sow-reviewer/SKILL.md` — scope-vs-timeline now explicitly requires
   a proposed MVP phase split + cut-order question.
3. `core/mid-level-rules.md` — added instruction precedence
   (brain/ > core/ > habits) with conflict-flagging to the senior; calibrated
   experience level to 6–7 years, competence ≠ authority.
4. `brain-template/SESSION-START.md` — new: session opening ritual
   (read contract → read brain/ → check what moved → state back the plan).

## Honest limitations

- The tester also authored the kit, so these scores validate **skill design**,
  not blind execution. Re-run code-reviewer with a genuinely fresh agent
  (its own skill demands fresh context) before trusting the 100.
- Planted bugs were chosen to match the checklist — a fair but friendly test.
  A hostile test (subtle logic bugs, no checklist mapping) is the next level.
