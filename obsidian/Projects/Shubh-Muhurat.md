---
title: Shubh Muhurat — Saral Panchang
tags: [ai-dev-brain, project, shubh-muhurat, expo, firebase]
type: project
updated: 2026-12-04
source: research/repo-patterns.md (Bhagirihi/shubh-muhurat, main, 2026-11-04); read-only review + gates 2026-12-04 (GitHub main head 3c70e610; gates on local tree only, see below)
---

# Shubh Muhurat — Saral Panchang

Offline Hindu calendar and muhurat app (Expo, React Native, TypeScript). Fully offline Drik-method panchang engine — tithi, nakshatra, choghadiya, Rahu Kaal, hora and muhurat. Live on Google Play.

## Stack / branch

- **Repo:** `Bhagirihi/shubh-muhurat` (private in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Expo ^58, RN 0.88.0, React 19.3, TypeScript ~6.0.3. Single `App.tsx` + `src/`.
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `app.json` (`main`).

## Navigation / state / backend / payments

- **Navigation:** none in deps (no router/navigation lib); screens under `src/screens/`.
- **State:** none in deps; AsyncStorage 2.2.0.
- **Backend:** Firebase **JS SDK** `firebase` ^13.1.0 only — no `@react-native-firebase/*`, no Supabase, no payments, no Sentry in deps. This is deliberate: the JS-SDK switch removed the Expo Go crash that RNFB caused.
- **Styling:** no icon/font lib in deps beyond Expo; `expo-linear-gradient`, `expo-location`; maroon/gold theme in `app.json` (`#5E1224`).
- **Testing / gates:** `typecheck` (`tsc --noEmit`) only; no test runner in scripts. The brain should add gates, not assume them.

## Conventions — what the brain should default to for Shubh Muhurat

- **JS SDK only.** Never add an RNFB import — it reintroduces the Expo Go crash.
- Offline-first is the product: the panchang engine is local; do not propose a backend for core timings.
- OTA: `updates.checkAutomatically: "ON_LOAD"` — the opposite of Rasoi's `NEVER`. Check `app.json` before telling Dhruv an update "should arrive".
- Widget = custom config plugin (`plugins/withWidget.js`), needs prebuild — not an Expo Go feature.

## Gotchas

- Android package `in.shubhmuhurat.app` starts with `in.`, a Kotlin hard keyword — hand-written Kotlin must use the backticked package form or the build fails at the package line; Expo-generated Kotlin already escapes it.
- See [[Gotchas]] for the full entries.

## Review 2026-12-04 (read-only, GitHub `main`)

- **Head:** `3c70e610455bf968c0d858f12113cdb9f7a2619d`, 2026-12-04T07:36:20Z — "Point RNFB plugin at google-services.json (fixes prebuild)". Same-day priors: `14ea9f83` (google-services.json + Firebase app/crashlytics plugins), `c627d320` (Sentry + native Firebase Analytics/Crashlytics, guarded; needs DSN, google-services.json, vc11 build).
- **Version at head:** 1.0.3, **versionCode 11**, runtimeVersion `1.0.3`, package `in.shubhmuhurat.app`, OTA production channel `ON_LOAD`. Stack: Expo SDK 58, RN 0.88.0, React 19.3.0, TS ~6.0.3, `react-native-google-mobile-ads ^16.5.0`, `@sentry/react-native ^8.14.0`, `@react-native-firebase/app|analytics|crashlytics ^24.1.1`, Firebase JS SDK `^13.1.0`, `sp-react-native-in-app-updates ^2.0.0`. Scripts: `typecheck` (`tsc --noEmit`), `verify` (`node tools/verify.ts`), `build:aab` / `build:local`. AdMob: real Android app ID; iOS still the test ID. `googleServicesFile: ./google-services.json` now present (the 4 Dec prebuild fix).
- **Risk — silent wrong end-time, `src/panchang/panchang.ts`, `findCrossing()`:** it returns the search limit as if it were a real crossing when no crossing is found within 40 hours — no error, no flag; the UI would show a fabricated end-time. Unreachable in normal operation (all four angles cross well within 40h), but a bad astronomy input or a future refactor surfaces as silently wrong panchang data. Same file, acknowledged in its own comment: Vikram Samvat uses UT month/year (`const gregMonth = sunriseUT.getUTCMonth(); // rough (UT vs IST differs by <1 day at edges)`) — samvat year can be off by one for a ~5.5-hour window around the new-year boundary.
- **Strength — precise boundary search, same file:** end-times found by 30-minute stepping with angle unwrapping, then a 28-iteration bisection (`for (let i = 0; i < 28; i++) {`), sub-second precision, Moon's <8°/30-min movement explicitly justified in the comment. Well-documented (each anga's definition, karana fixed/floating split, Disha Shool verified-vs-Drik note), fully offline — no network dependency in the core calculation path.
- **Gates — VERIFIED, but on the LOCAL tree only (2026-12-04):** local tree `~/workspace/shubh-muhurat-app/` is behind `main` by 3 commits dated 2026-12-04 (`c627d320`, `14ea9f83`, `3c70e610`). In verify copy `~/workspace/shubh-gates-verify/`: `npm install` exit 0, 573 packages in 38s, react-native 0.88.0 verified; `npm run typecheck` (`tsc --noEmit`) **exit 0, zero errors — PASS on the local tree**. Lint: **NOT PRESENT** — no lint script, no eslint config/binary. Tests: **NOT PRESENT** — no test script, no test files, no jest/vitest. Gates on GitHub `main` were **NOT run**: fetching main files hit GitHub HTTP 429 (hard stop, no retry), so `main` (Sentry + native Firebase) is still NOT VERIFIED. Full log: `~/workspace/shubh-gates-verify/gates.log`.
- **Play status — per MEMORY, not re-verified live:** Release 10, 1.0.3, **vc10 LIVE since 26 Nov 2026**, production, all 178 countries, 5★ from 1 review; vc10 has no ads (built before AdMob). **vc11 AAB built 4 Dec** (EAS `f0cc8602`, finished, SDK 58) — goes live only once uploaded to Play and installed; not on any phone yet per MEMORY 4 Dec. AdMob app-ads.txt published 26 Nov at dhruvdave.in; console 15 Nov: app not store-linked, "Requires review", all three units 0 requests / 0 impressions / $0.00. No UMP/consent code in Shubh (per MEMORY 26 Nov). ASO v2 submitted 26 Nov 08:55 IST ('no ads' removed; live page shows 'Contains ads') + 8 screenshots, review typically ≤7 days; that submission also carried 3 pre-existing pending changes he did not review (Hindi/Gujarati listings, Stitch feature graphic). Data Safety still says no collection — must be updated for AdMob before that build ships. Open oddity 3 Dec: dashboard shows 'Changes not yet sent for review' but Publishing overview empty — cause unidentified. 14 closed testers (+5 Internal). Share-app feature pushed 1 Dec, OTAs shipped, phone check still pending. ASO review 4 Dec: live listing wrong ('30 cities' vs 48, 'no data collected' vs AdMob) — corrected v2 listing decision pending from him.
- **NOT VERIFIED (2026-12-04 review):** `tsc` / `tools/verify.ts` / any build or prebuild on `main` — not run; whether the vc11 AAB has been uploaded to Play or installed; live AdMob requests/impressions, store-linking, 'Requires review' status (last console check in MEMORY is 15 Nov); Play listing / ASO v2 review outcome / Data Safety update / 3 Dec oddity; phone checks (share sheet, 'Turn on notifications' button, OTA delivery, vc11 on-device); Sentry/Firebase actually reporting (code + DSN/env per MEMORY 4 Dec, no live signal checked). Local clone is stale and not a git repo — it lacks `src/lib/sentry.ts` and `src/lib/firebaseNative.ts`; all version/file claims above come from GitHub `main` at head `3c70e610`.

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]], [[Play-Store-Review-2026-12-04]], [[Accuracy-Log]].
