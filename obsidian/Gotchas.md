---
title: Gotchas — Traps Already Paid For
tags: [ai-dev-brain, gotcha, pitfalls]
type: guide
updated: 2026-12-01
source: research/repo-patterns.md (repo-specific gotchas); ~/MEMORY.md (Rasoi SDK 58 fixes, 2026-11-04); research/external-patterns.md
---

# Gotchas — Traps Already Paid For

A lesson recorded is a bug that happens once. Every entry here names the repo, branch, and file it came from. When a session hits one of these again, it adds the entry to the project's `brain/GOTCHAS.md` the same day — it does not re-learn it in chat.

## Rasoi — SDK 58 port and its fixes #gotcha

Source: `research/repo-patterns.md` (snapshot, 2026-11-04) + `~/MEMORY.md` (2026-11-04 evening, after the snapshot).

- **Snapshot correction:** the research snapshot records Rasoi `prod` as Expo ~54 / RN 0.81.5. That is **out of date**. SDK 58 was merged to `prod` as `718ee558` (PR #7, 2026-11-04 evening): Expo ~58.0.0, RN 0.88.0, React 19.3, expo-router ~58.0.19. Encode Expo 58 for Rasoi, not 54. Trivense is the repo still on Expo 54 in the snapshot.
- **Two codebases in one repo:** `App/` (Expo) and `backend/rasoi_backend/` (Next 16.2.9). Never edit one assuming the other's SDK/versions. Backend `db:*` scripts reference `prisma/seed.ts` with no Prisma dep in `package.json` — verify before running/copying them.
- **Android package spelling:** `com.bhagihiri.rasoiapp` (note the spelling) in `App/app.json`.
- **OTA:** `App/app.json` sets `updates.checkAutomatically: "NEVER"` — updates are pushed, not auto-fetched. Do not tell Dhruv an update "should arrive" without checking this.
- **`buffer` dep fix (PR #8, merge `89dd19a`, 2026-11-04):** `react-native-svg/src/utils/fetchData.ts` imports Node stdlib `buffer`, which Metro cannot resolve — the `buffer` package was no longer in the install tree (previously hoisted transitively, pruned by the fresh SDK 58 reinstall). The svg version itself was unchanged (15.12.1); the fix was a direct `buffer` dependency (^6.0.3). Lesson: after a fresh SDK reinstall, a transitively-hoisted Node polyfill can vanish — a Metro "cannot resolve" for a Node stdlib name means check for a direct dep, not the library that imports it.
- **SecureStore `::` → `.` fix (commit `257b9879`, 2026-11-04):** chunked SecureStore keys used `::` separators (`key::n`, `key::0`…) — colon is illegal in SecureStore keys, and the SDK 58 `expo-secure-store` bump enforces it, throwing on the first session read. Fix, in `App/utils/secureStorage.ts` only: separator `::` → `.`. Consequence: sessions stored under old `::` keys are unreadable by the new code — a **one-time re-login on existing devices**; new logins persist under `.` keys. Lesson: never use `:` in a SecureStore key, and a storage-format change is a migration with a user-visible consequence, not a silent fix.
- **Expo Go hardening:** Rasoi has Expo Go hardening in `expoGo.ts` (per `~/MEMORY.md`, 2026-11-04). Read that file in the Rasoi repo before changing Expo Go behaviour there; do not re-derive it from memory. No further detail about its contents is encoded here because none was in the sources read for this vault.
- **Supabase schema headers:** the `rasoi` schema pattern (`Accept-Profile` reads, `Content-Profile` writes) was not found in repo code in the sweep — it lives in a local helper. Check the actual client code before diagnosing a "missing table".

## Shubh Muhurat #gotcha

- Android package `in.shubhmuhurat.app` starts with `in.`, a Kotlin hard keyword — any hand-written Kotlin (e.g. under `plugins/widget/`) must use the backticked form or the build fails at the package line; Expo-generated Kotlin already escapes it.
- **JS SDK only:** adding any RNFB import reintroduces the Expo Go crash the JS-SDK switch removed.
- Widget = custom config plugin (`plugins/withWidget.js`), needs prebuild — not an Expo Go feature.
- Source: `research/repo-patterns.md`, `package.json` + `app.json` (`main`).

## DeedDesk #gotcha

- Work on `v2` only. `main` is behind and is not the deployed branch.
- Build = `prisma generate && next build` — a plain `next build` without generate is not the house build.
- Sentry configs are committed (`sentry.*.config.ts`, `instrumentation*.ts`) but the DSN lives in env, not in the repo.
- Security headers are set in `next.config.ts`; HSTS is deliberately left to nginx (comment in the file) — don't "fix" it in Next config.
- Replay masking is **DISABLED** and final for DeedDesk — follow the recorded decision, not the external masked-replay default.
- Source: `research/repo-patterns.md`, `package.json` + `next.config.ts` (`v2`).

## GetResumeScore #gotcha

- **Committed payments-key file:** the repo root listing contains `rzp-key.csv`. Treat as a standing security flag: a committed payments-key file must be **rotated/revoked, not just deleted** — deletion alone does not revoke a key already in git history. Its contents are never reproduced anywhere in this vault.
- `next.config.ts` pins several packages as `serverExternalPackages` (pdf-parse, canvas, firebase-admin, jwks-rsa, jose) — server-route changes that touch PDF/resume import must respect that list or the build breaks.
- Source: `research/repo-patterns.md`, `package.json` + `next.config.ts` (`main`).

## Smart Habit Planner #gotcha

- RNFB is ^27.1.0 here vs ^24.1.1 in Rasoi — do not copy Firebase version pins between repos. RevenueCat is ^11.0.0 here vs ^10.4.0 in Rasoi/Trivense.
- No test runner: the brain must add gates rather than report "tests pass".
- Source: `research/repo-patterns.md`, `package.json` (`main`).

## Midnight Countdown ("A Day Away") #gotcha

- Repo name ≠ product name ≠ package: repo `midnight-countdown`, display name "A Day Away", package `com.adayaway.app`, npm name `a-day-away`.
- Local-only by design — do not propose a backend, auth or paywall as if one exists, and do not present its subscription UI as wired (no purchases dep).
- No gate scripts at all.
- Source: `research/repo-patterns.md`, `package.json` (`main`).

## GarbaPasses #gotcha

- Minimal on purpose — Next 14, React 18, no deps beyond Next/React. Any "add auth/payments/DB" proposal is a new stack decision, not an extension of an existing one. `lib/data.js` is the only lib file; there is no API layer in the listing.
- Source: `research/repo-patterns.md`, `package.json` (`main`).

## Trivense #gotcha

- React Navigation 7 + Supabase + Google Sign-In native + AdMob + Purchases + Jest/Maestro — the most "full-stack native" repo, and the one whose `qa:native-imports` script exists precisely because native imports break Expo Go.
- Its `push:github` script pushes to a *different* repo name (`moneyexpensemobile`) — **never run it blindly**.
- `app.config.js` reads AdMob/Sentry IDs from env with test-ID fallbacks — don't ship the fallbacks as production config.
- It has a `firebase/` dir and `googleServicesFile` in `app.config.js` but **no Firebase dep** in `package.json` — read deps before repeating descriptions.
- Source: `research/repo-patterns.md`, `package.json` + `app.config.js` (`main`).

## General traps (all repos)

- **Expo Go:** native modules (RNFB, AdMob, Purchases, Google Sign-In, lottie) do not run in Expo Go. Test target is a dev build / EAS build.
- **Version drift:** never copy a version pin across repos or across time without re-reading `package.json`.
- **Descriptions ≠ deps:** read `package.json` before repeating a repo description (see Trivense and GarbaPasses above).
- **EAS Update is JS-only:** a native change needs a new binary and a new runtime version; an update applies only on an exact platform + runtimeVersion match.

Related: [[House-Style]], [[Expo-React-Native]], [[Projects/Rasoi]], [[Public-Sources]].
