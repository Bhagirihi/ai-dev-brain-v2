---
title: Play Store Review 2026-12-04
tags: [ai-dev-brain, play-store, review, moc]
type: moc
updated: 2026-12-04
source: read-only GitHub reviews 2026-12-04 (one reviewer per app) + ~/MEMORY.md dated Play notes; no Play Console access in this review
---

# Play Store Review — 2026-12-04

Read-only review of all five Play Store apps plus DeedDesk (web, not Play), done for the 2026-12-04 senior-brain evaluation (32/100 — the brain had been judged on documents only, with no executed code evidence). Each app was verified against GitHub (head commit, `package.json`, `app.json`/`app.config.js`, one source file read in full) and against `~/MEMORY.md` for Play/listing status. **No Play Console or AdMob console was opened in this review — every Play claim below is "per MEMORY <date>, not re-verified live" unless it says otherwise.** No gates were run here except the Shubh gates recorded separately (local tree only, see [[Projects/Shubh-Muhurat]]).

## Summary table

| App | Repo / branch | Version | Last commit (head) | Review finding (file + line) | Play status (date / source) |
|---|---|---|---|---|---|
| Rasoi | `Bhagirihi/Rasoi` / `prod` | 1.0.19, vc18 in `app.json` (vc20 per MEMORY 1 Dec — unresolved, `app.config.ts` not read) | `4f8bda5f`, 2026-12-03 — "Wire real AdMob prod unit IDs" | Risk: stale Sentry org `rasoi-app` in `App/app.json` (deleted 1–2 Nov 2026). Strength: guarded AdMob loader, `App/components/AdMobBanner.tsx:78-88` | Per MEMORY, not re-verified live: ASO draft saved 5 Nov, NOT submitted; Prod 1.0.16 / Open testing 1.0.19; 3 Dec ads batch pushed, no OTA published |
| Shubh Muhurat | `Bhagirihi/shubh-muhurat` / `main` | 1.0.3, vc11 | `3c70e610`, 2026-12-04 — "Point RNFB plugin at google-services.json (fixes prebuild)" | Risk: `findCrossing()` returns the search limit as a real crossing, `src/panchang/panchang.ts`. Strength: 28-iteration bisection, sub-second precision, same file | Per MEMORY, not re-verified live: vc10 LIVE since 26 Nov; vc11 AAB built 4 Dec (EAS `f0cc8602`), not on any phone yet; AdMob 0 requests (console 15 Nov); ASO v2 submitted 26 Nov |
| A Day Away | `Bhagirihi/midnight-countdown` / `main` | 1.0.0, vc2 (local `app.json` only — GitHub 429, `main` app.json not verified) | `31af5d77`, 2026-12-04 — "Add google-services.json + Firebase app/crashlytics plugins" | Risk: rewarded-ad 30s timeout ignores an earned reward, `src/lib/ads.ts` `showRewardedAd()`. Strength: lazy ads module with Expo Go guard, same file | Per MEMORY, not re-verified live: Internal vc1 rolled out; 0 closed testers opted in (3 Dec) — 12-tester/14-day gate not started; no public listing (Play 404, 4 Dec); privacy policy says "no advertising SDKs" vs AdMob planned |
| Trivense | `Bhagirihi/Trivense` / `main` | 1.0.1, vc24 per MEMORY (build.gradle not re-read — GitHub 429) | `a6e776ea`, 2026-12-04 — "Also un-ignore android/app/google-services.json" | Risk: Analytics failure silently disables Crashlytics, `src/utils/firebase.js:99-111` (local copy, not byte-verified vs head). Strength: prod builds fail fast on test AdMob IDs, `app.config.js:11-17` | Per MEMORY, not re-verified live: Prod 1.0.0 vc18; vc24 AAB built 4 Dec (EAS `fa25f759`), upload to Play unconfirmed; listing mispositioned (ASO review 4 Dec) |
| NutriScan (ex-ScanRisk) | `Bhagirihi/Food_ScanRisk` / `main` | 1.0.0, vc3 | `2c43953f`, 2026-12-04 — "NutriScan notifications: per-scan alert + 7 daily reminders" | Risk: launch-test flag set before the send, `src/lib/sentry.ts:196-204`. Strength: triple-guarded init, `src/lib/sentry.ts:43` + prod replay masking | Per MEMORY, not re-verified live: listing PUBLISHED 3 Dec (NutriScan name + screenshots); vc3 in Closed Alpha review; 11 more testers + 14 days needed for production access; AdMob Limited ad serving; another NutriScan owns the brand term (100K+ installs) |
| DeedDesk (web, NOT Play) | `Bhagirihi/DeedDesk` / `v2` only | Next 16.3.7 (no versionCode) | `b24f507b`, 2026-11-30 — scroll fixes | Risk: auto-seeded LAWYER account, hard-coded demo password, seeding defaults on, `lib/server/config.ts:48` + `lib/server/db.ts:147-181`. Strength: purpose-scoped JWTs, `lib/server/auth.ts:106` | Per MEMORY 2026-11-25, not re-verified live: Vercel production redeploy (ec9bd5c), Sentry LIVE; whether head `b24f507b` is deployed live is unknown |

## Cross-app patterns found

- **4 Dec was a Sentry/Firebase day:** Shubh, A Day Away, Trivense, and NutriScan all landed Sentry + native Firebase + `google-services.json` work on 4 Dec. None of it is live on devices yet without a rebuild/upload — the vault must not describe it as live.
- **Stale config after an org/project move:** Rasoi's `app.json` still points at the deleted Sentry org `rasoi-app`; Trivense's Sentry org in EAS env is also the old `rasoi-app` project name. Check the Sentry org/project in config files after any org move, before the next build.
- **Test AdMob IDs on iOS:** Rasoi, Shubh, A Day Away, NutriScan all still carry Google's iOS test app ID in code. Only Trivense fails fast on test IDs in production builds (`app.config.js:11-17`) — that pattern should be copied to the others.
- **Guarded native-module loading is now house style:** Rasoi (`AdMobBanner.tsx`), A Day Away (`ads.ts`), NutriScan (`sentry.ts:43`), Trivense (`firebase.js`) all guard native imports. Shubh's original JS-SDK-only choice was the same instinct. Do not add an unguarded native import anywhere.
- **No gates anywhere is still the norm:** Shubh (local tree) has only `typecheck`; A Day Away has no test/lint/typecheck script at all; the other apps' gates were not run in this review. The only executed evidence in this round is Shubh's local typecheck PASS (see below).
- **GitHub rate limit hit:** A Day Away's `app.json` and Trivense's `firebase.js`/`build.gradle` fetches hit HTTP 429 — those values are labelled local-only / not byte-verified in the project notes. Do not re-fetch in a tight loop; spread GitHub reads out.

## Executed evidence in this round (the evaluation's gap, partly closed)

- **Shubh Muhurat gates — VERIFIED, local tree only (2026-12-04):** `npm install` exit 0 (573 packages, 38s); `npm run typecheck` (`tsc --noEmit`) **exit 0, zero errors — PASS**. Local tree is behind `main` by 3 commits (2026-12-04). Lint: NOT PRESENT. Tests: NOT PRESENT. Gates on GitHub `main`: NOT RUN (GitHub 429). Full log: `~/workspace/shubh-gates-verify/gates.log`. See [[Projects/Shubh-Muhurat]] and [[Accuracy-Log]].
- **Everything else in this review is read-only evidence** (head SHA + file + line), not executed evidence. Test/build status for Rasoi, A Day Away, Trivense, NutriScan, and DeedDesk remains NOT VERIFIED — see [[Accuracy-Log]].

## What is still NOT VERIFIED (whole review)

- Live Play Console state for all five apps (listing text, track versions, tester counts, review outcomes, Data Safety).
- Live AdMob state (requests, impressions, store-linking, Limited-serving status) for all five apps.
- Live Sentry / Crashlytics / Analytics signal for any app.
- Live RLS, RevenueCat, Razorpay, and Supabase migration state (DeedDesk migrations 5 + 6 exist in the repo; application to live Supabase unconfirmed).
- Whether the vc11 (Shubh), vc24 (Trivense), and vc3 (NutriScan) AABs have been uploaded to Play.
- Rasoi `app.config.ts` vs `app.json` versionCode (18 vs 20); NutriScan guest-vs-required login (MEMORY contradicts itself); Trivense guest login gate.

Related: [[Projects/Rasoi]], [[Projects/Shubh-Muhurat]], [[Projects/Midnight-Countdown]], [[Projects/Trivense]], [[Projects/NutriScan]], [[Projects/DeedDesk]], [[Accuracy-Log]], [[Architecture-Decisions]], [[Home]].
