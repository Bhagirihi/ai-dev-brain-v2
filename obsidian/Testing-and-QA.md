---
title: Testing and QA — The Five Gates
tags: [ai-dev-brain, testing, qa, maestro, playwright]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §4; v1 PIPELINE.md + skills/qa-runner/SKILL.md; research/repo-patterns.md
---

# Testing and QA — The Five Gates

## The rule

A chunk is done only when all five gates are green. **A red gate is fixed or escalated, never overridden, waived, or "accepted as known."** Gates are executed, not asserted — run the executable gate script (`bash <KIT_PATH>/tools/qa-gates.sh` from the project root) and paste its full output verbatim into the handoff. A model saying "tests pass" without the script's `[PASS]` line is a failed QA run, not a passed one.

Source: v1 `skills/qa-runner/SKILL.md`; v1 `PIPELINE.md` Stage 5; `research/external-patterns.md` §4d.

## The five gates

1. **Typecheck** — the project's `typecheck` script, else `tsc --noEmit`. Must be clean. New `any` / `@ts-ignore` to silence errors = fail. Fix the type.
2. **Lint** — the project's `lint` script, clean. No new warnings.
3. **Unit / integration tests** — full suite must pass, and the chunk's new tests must be among them. A skipped test for new logic = fail.
4. **Production build** — the project's `build` script (`next build`, `vite build`, `expo export`). Build warnings about the chunk's code are bugs, not noise. For DeedDesk the build is `prisma generate && next build` — a plain `next build` without generate is not the house build.
5. **E2E smoke** — the project's `e2e` script (Playwright for web, Maestro for mobile). Happy path + one unhappy path.

**SKIP is not PASS.** A gate the script reports `[SKIP]` (no script configured) is a `[JUDGMENT CALL]` for the senior in the report — e.g. "no lint configured", "no e2e yet". Never upgrade a SKIP to a PASS in prose.

On a `[FAIL]`: fix (max 3 attempts per the charter), re-run the script. If a project has no runnable gates at all, say so plainly — that is a finding about the project, and Dhruv decides whether the chunk ships.

## Mobile — release build, real device

- For mobile, the build under test is a release/dev build on a device; Metro dev numbers are not shipped numbers.
- **Maestro** (YAML, black-box, no app instrumentation, drives the real binary on a real device/simulator, maps React Native `testID` to its `id` selector) for critical user journeys: login → core action → logout, plus one unhappy path. Prefer `testID` selectors — text selectors are brittle, breaking on copy edits and on a second locale.
- **Adopt.** Maestro fits the house (Trivense and Rasoi already have Maestro/device-QA scripts; the thin-gate repos have none, which is the gap to close).
- **Detox — adopt-with-caution.** Detox is gray-box and historically the React Native E2E standard, but its Expo support is community-driven, and the secondary source only verifies Detox compatibility up to RN 0.77–0.84. Do not add a second E2E stack to a project that already has Maestro flows. If Detox is ever proposed, first verify current Detox compatibility against the project's exact RN version (0.88) and New Architecture status — **not verified** in the 2026-11-04 sweep.
- Source: `research/external-patterns.md` §4b–§4c.

## Web — Vitest + Playwright

- Vitest (unit) + Playwright (real browsers, screenshots) for the same critical flows. DeedDesk and getresumescore already have Vitest; getresumescore also has Playwright.
- `next build` clean is itself a gate — prerender warnings are bugs, not noise.
- Source: v1 `core/playbooks/nextjs.md`; `research/repo-patterns.md`.

## TypeScript strictness — the senior layer

- `"strict": true` is non-negotiable. Add `noUncheckedIndexedAccess` (index access returns `T | undefined`) and `exactOptionalPropertyTypes` (`prop?: T` means the key is absent, not `undefined`) for new code and new projects.
- Prefer `unknown` over `any` for unsafe boundary data, discriminated unions over loose optional fields, and `satisfies` where inference must be preserved.
- **Adopt-with-caution for existing repos:** flipping these flags on a production branch in one PR will surface a large error list (and GarbaPasses is plain JS, not TS at all). Migrate incrementally, file by file, with typecheck green at each step.
- Source: `research/external-patterns.md` §4a.

## Gate coverage in Dhruv's repos (2026-11-04 snapshot)

| Repo | Gates present | Gap the brain should close |
|---|---|---|
| Rasoi | Device-QA scripts, EAS channels, backend Vitest | — (strongest mobile QA) |
| Trivense | Jest + Maestro + device QA + `qa:native-imports` | — (strongest overall) |
| DeedDesk | Vitest, `prisma generate` in build | E2E smoke |
| GetResumeScore | Vitest + Playwright, `next lint` | — |
| Shubh Muhurat | Typecheck only | Lint, tests, build gate, E2E |
| Smart Habit Planner | Typecheck only | Lint, tests, build gate, E2E |
| Midnight Countdown | No gate script at all | All five |
| GarbaPasses | `next lint` only | Typecheck (JS), tests, build gate, E2E |

Source: `research/repo-patterns.md` per-repo table. Whether any repo's tests actually pass, or EAS/Play builds are currently green, was **not verified** — no builds, test runs, or CI logs were fetched.

## QA report format

Per gate: PASS / FAIL + the exact command + key output. Then **ALL GREEN** → chunk is ready for the handoff summary; **RED** → what failed, what was tried (attempt count), and either the fix or the escalation writeup for `brain/GOTCHAS.md`. Flaky tests get fixed or quarantined with a dated note — never ignored.

Related: [[Senior-Charter]], [[Skills]], [[Expo-React-Native]], [[Nextjs-React]].
