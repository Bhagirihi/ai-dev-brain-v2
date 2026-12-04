---
title: Accuracy Log
tags: [ai-dev-brain, accuracy, log]
type: log
updated: 2026-12-04
source: 2026-12-04 senior-brain evaluation (32/100) + read-only Play Store / DeedDesk review 2026-12-04 + Shubh gates 2026-12-04
---

# Accuracy Log

The claim log from evaluation roadmap step 8: every load-bearing claim in this vault, with status **VERIFIED** / **NOT VERIFIED** / **CORRECTED**, the evidence, and the date. Review weekly. A claim stays NOT VERIFIED until evidence exists — a claim is never upgraded on the strength of being written down twice.

## How to use this log

- **VERIFIED** — checked against a live source or an executed run in this task, with the evidence named (commit SHA, file + line, exit code, log path).
- **NOT VERIFIED** — asserted in the vault (or in MEMORY) but not checked live or not run. Do not quote it as fact to Dhruv or in a review.
- **CORRECTED** — was wrong, now fixed, with what it was and what replaced it.

## Claims the 2026-12-04 evaluation flagged (overconfident / unverified)

| Claim | Status | Evidence / date |
|---|---|---|
| Detox is compatible with RN 0.88 / New Architecture for Expo | NOT VERIFIED | Secondary source only verifies up to RN 0.77–0.84 (external-patterns, 2026-11-04). Do not encode Detox as the E2E pick for SDK 58 repos until a Detox run on RN 0.88 exists. |
| FlashList / Reanimated / MMKV help Dhruv's specific apps | NOT VERIFIED | No benchmarks run on any of his apps (external-patterns, 2026-11-04). Adopt-with-caution / measured-only in [[Performance-and-Native-Bridging]]; the 3 Dec Rasoi perf note says the lag is compute, not design. |
| Next.js 16 Cache Components is enabled in DeedDesk v2 or the Rasoi backend | NOT VERIFIED | Next 16 caching is opt-in (`cacheComponents` + `"use cache"`); whether it is enabled in either repo was not verified in the 2026-11-04 sweep or the 2026-12-04 review. Check `next.config.ts` first. |
| Live RLS state of any Supabase table (incl. Rasoi anon key reading `rasoi.User` emails/phones) | NOT VERIFIED | Per MEMORY 1 Dec re-check (RLS permissive); not probed live in the 2026-12-04 review. |
| Live RevenueCat state (entitlement mapping, Restore flow, RTDN, Rasoi Plus) | NOT VERIFIED | Per MEMORY: stored RevenueCat API key invalid 13 Nov (needs rotating); Restore 402 test open; RTDN not connected; mapping unverified. Not checked live 2026-12-04. |
| Live Razorpay state (test/live key separation, webhook config) | NOT VERIFIED | Not checked live. `rzp-key.csv` in GetResumeScore is flagged only as rotate-don't-just-delete — contents never reproduced. |
| Live Sentry state (DSN working, source maps uploading, events landing) for any app | NOT VERIFIED | Code + DSN/env per MEMORY 4 Dec for all five apps; no live signal checked 2026-12-04. DeedDesk: `SENTRY_AUTH_TOKEN` + dashboard confirmation still open per MEMORY 2026-11-25. |
| Rasoi `prod` is the repo's default branch | NOT VERIFIED | `prod` is the deployed branch verified in the sweep; whether it is the default branch was not verified. |
| DeedDesk `main` contents / deployed state | NOT VERIFIED (deliberately) | `main` is behind, not deployed; not fetched. Work on `v2` only. |
| Any repo's tests pass / EAS or Play builds are currently green | NOT VERIFIED — except Shubh typecheck below | No builds, test runs, or CI logs fetched in the 2026-11-04 sweep or the 2026-12-04 review, except the one executed gate below. |

## Executed evidence added 2026-12-04 (closes part of the evaluation gap)

| Claim | Status | Evidence / date |
|---|---|---|
| Shubh Muhurat typecheck passes | VERIFIED (local tree only) | `npm run typecheck` (`tsc --noEmit`) exit 0, zero errors, 2026-12-04, in verify copy `~/workspace/shubh-gates-verify/`; `npm install` exit 0, 573 packages, 38s, react-native 0.88.0 verified. Log: `~/workspace/shubh-gates-verify/gates.log`. Local tree is behind `main` by 3 commits (2026-12-04) — this PASS does not cover `main`. |
| Shubh Muhurat has lint / tests | CORRECTED → NOT PRESENT | No lint script, no eslint config/binary; no test script, no test files, no jest/vitest (2026-12-04 gates). Do not claim lint/test coverage for Shubh. |
| Shubh gates on GitHub `main` | NOT VERIFIED | Fetching main files hit GitHub HTTP 429 (hard stop, no retry) 2026-12-04. `main` (Sentry + native Firebase, head `3c70e610`) is still NOT VERIFIED. |
| A Day Away `main` app.json (vc2, package) | NOT VERIFIED | GitHub fetch hit HTTP 429 2026-12-04; values in [[Projects/Midnight-Countdown]] are from the local clone only. |
| Trivense `src/utils/firebase.js` matches head | NOT VERIFIED (matches 4 Dec push) | Read from local `~/workspace/trivense-fix`, not byte-verified vs head `a6e776ea` — GitHub 429 on the next reads, 2026-12-04. |
| Trivense `android/app/build.gradle` versionCode | NOT VERIFIED | Not re-read 2026-12-04 (GitHub 429, local copies lack `android/`). vc24 per MEMORY 4 Dec only. |

## New review claims added 2026-12-04 (all VERIFIED against GitHub unless marked)

| Claim | Status | Evidence / date |
|---|---|---|
| Rasoi head `4f8bda5f`, 2026-12-03, "Wire real AdMob prod unit IDs" | VERIFIED | GitHub `prod`, list_commits, 2026-12-04 review. |
| Rasoi `App/app.json` points Sentry at deleted org `rasoi-app` | VERIFIED (code) | `App/app.json` plugin block, `prod` head `4f8bda5f`; org deleted 1–2 Nov 2026 per MEMORY. Whether it breaks the next build: NOT VERIFIED. |
| Rasoi AdMobBanner guarded loader, `App/components/AdMobBanner.tsx:78-88` | VERIFIED | Read in full from GitHub `prod`, 2026-12-04. |
| Rasoi versionCode 18 vs vc20 (MEMORY 1 Dec) | NOT VERIFIED (discrepancy) | `App/app.json` says 18; MEMORY says Open testing vc20; `App/app.config.ts` not read — may override. |
| Shubh head `3c70e610`, 2026-12-04, vc11, 1.0.3 | VERIFIED | GitHub `main`, list_commits + `package.json`/`app.json`, 2026-12-04 review. |
| Shubh `findCrossing()` returns search limit as a crossing, `src/panchang/panchang.ts` | VERIFIED | Read in full from GitHub `main`, 2026-12-04. |
| Shubh 28-iteration bisection, sub-second precision, same file | VERIFIED | Read in full, 2026-12-04. |
| A Day Away head `31af5d77`, 2026-12-04 | VERIFIED | GitHub `main`, list_commits, 2026-12-04 review. |
| A Day Away rewarded-ad timeout ignores earned reward, `src/lib/ads.ts` | VERIFIED | Read in full (local clone), 2026-12-04. Local clone diverged — see project note. |
| A Day Away lazy ads module + Expo Go guard, same file | VERIFIED | Read in full (local clone), 2026-12-04. |
| Trivense head `a6e776ea`, 2026-12-04, Expo 54 | VERIFIED | GitHub `main`, list_commits + `package.json`/`app.config.js`, 2026-12-04 review. |
| Trivense Analytics failure disables Crashlytics, `src/utils/firebase.js:99-111` | VERIFIED (local copy) | Read in full from local `~/workspace/trivense-fix`; not byte-verified vs head (GitHub 429). |
| Trivense `push:github` embeds a GitHub token in a URL, `package.json:48` | VERIFIED | `package.json` from GitHub `main`, 2026-12-04. |
| Trivense prod fail-fast on test AdMob IDs, `app.config.js:11-17` | VERIFIED | `app.config.js` from GitHub `main`, 2026-12-04. |
| NutriScan head `2c43953f`, 2026-12-04, vc3, 1.0.0 | VERIFIED | GitHub `main`, list_commits + `package.json`/`app.json`, 2026-12-04 review. |
| NutriScan launch-test flag set before send, `src/lib/sentry.ts:196-204` | VERIFIED | Read in full from GitHub `main`, 2026-12-04. |
| NutriScan triple-guarded Sentry init, `src/lib/sentry.ts:43` | VERIFIED | Read in full from GitHub `main`, 2026-12-04. |
| NutriScan login: REQUIRED vs guest-full-access | NOT VERIFIED (MEMORY contradicts itself) | MEMORY 4 Dec audit says REQUIRED; other MEMORY lines say guest = full access. Do not state either as fact until re-checked against code. |
| DeedDesk head `b24f507b`, 2026-11-30, Next 16.3.7 | VERIFIED | GitHub `v2`, list_commits + `package.json`, 2026-12-04 review. |
| DeedDesk SEED_DEMO defaults true; demo LAWYER seeded on first `getRepo()`, `lib/server/config.ts:48` + `lib/server/db.ts:147-181` | VERIFIED | Read in full from GitHub `v2`, 2026-12-04. Demo password described, never quoted. |
| DeedDesk purpose-scoped JWTs, `lib/server/auth.ts:106` | VERIFIED | Read in full from GitHub `v2`, 2026-12-04. |
| DeedDesk migrations 5 + 6 applied to live Supabase | NOT VERIFIED | Migrations exist in the repo (`5_developers_projects`, `6_template_file_hash`); MEMORY 2026-11-28 says still pending; live state not checked 2026-12-04. |
| DeedDesk head `b24f507b` deployed live on Vercel | NOT VERIFIED | Vercel is the deploy target per MEMORY 2026-11-25; no live check 2026-12-04. |
| All Play Console / AdMob console claims in this review | NOT VERIFIED (per MEMORY, dated) | No Play Console or AdMob console opened 2026-12-04. Every Play claim in [[Play-Store-Review-2026-12-04]] and the project notes is labelled with its MEMORY date. |
| Rasoi Context + AsyncStorage, no state library (ADR-001) | VERIFIED | `App/package.json` (`prod` head `4f8bda5f`) has no state library; `App/context/` + `App/store/` + AsyncStorage 2.2.0. See [[Architecture-Decisions]]. |

## Corrected in this round

- **Shubh Muhurat backend (2026-12-01 note):** the vault said "Firebase JS SDK only — no RNFB". That was true at the 2026-11-04 sweep; on 2026-12-04 `main` adds native Firebase (`@react-native-firebase/app|analytics|crashlytics ^24.1.1`, guarded loader) plus Sentry, with `google-services.json` — not live until the vc11 build. The project note now records both eras.
- **A Day Away backend (2026-12-01 note):** the vault said "no backend, no auth, no payments, no analytics". That was true at the sweep; on 2026-12-04 `main` adds Sentry + native Firebase Analytics/Crashlytics + OTA in code — not live until a rebuild. The project note now records both eras.
- **Trivense Firebase (2026-12-01 note):** the vault said "No Firebase dep in `package.json`". That was true at the sweep; on 2026-12-04 `main` has `@react-native-firebase/app|analytics|crashlytics ^23.4.0`. Corrected in the project note.
- **NutriScan did not exist as a vault note:** the rename ScanRisk → NutriScan (3 Dec 2026) was in MEMORY but had no project note. Created [[Projects/NutriScan]] 2026-12-04.

Related: [[Home]], [[Play-Store-Review-2026-12-04]], [[Architecture-Decisions]], [[Testing-and-QA]].
