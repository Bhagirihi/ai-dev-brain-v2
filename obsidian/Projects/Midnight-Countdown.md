---
title: Midnight Countdown — A Day Away
tags: [ai-dev-brain, project, midnight-countdown, a-day-away, expo]
type: project
updated: 2026-12-04
source: research/repo-patterns.md (Bhagirihi/midnight-countdown, main, 2026-11-04); read-only review 2026-12-04 (GitHub main head 31af5d77; app.json values from local clone only — GitHub 429, see below)
---

# Midnight Countdown — "A Day Away"

Local-only countdown app: events, calendar/contacts integration, widgets, app lock. No backend, no auth, no payments, no analytics.

## Stack / branch

- **Repo:** `Bhagirihi/midnight-countdown` (public in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Expo ~58.0.22, RN 0.88.1, React 19.3, TypeScript ~6.0.3. `App.tsx` + `src/` (`components/`, `lib/`, `widgets/`).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `app.json` (`main`).

## Navigation / state / backend / payments

- **Navigation:** no navigation lib in deps (mechanism not read in the sweep — do not describe it as verified fact).
- **State:** none in deps; AsyncStorage 2.2.0.
- **Backend:** **none at all** — local-only. Device APIs: `expo-calendar`, `expo-contacts`, `expo-image-picker`, `expo-local-authentication`, `expo-notifications`, `expo-sharing`, `expo-widgets` (4 widgets in `app.json`: Small / Medium / Large / Next-up), `react-native-view-shot`.
- **Styling:** Google fonts (JetBrains Mono, Plus Jakarta Sans, Space Grotesk), `@expo/ui`, `@expo/vector-icons`; dark theme (`#0F0F11`).
- **Testing / gates:** no typecheck, lint, or test script — only `start` / `android` / `ios` / `web`. The brain must add gates, not assume them.

## Conventions — what the brain should default to for Midnight Countdown

- **Local-only by design.** Do not propose a backend, auth, or paywall as if one exists, and do not present its subscription UI as wired (no purchases dep).
- Repo name ≠ product name ≠ package: repo `midnight-countdown`, display name "A Day Away", package `com.adayaway.app`, npm name `a-day-away`. Use the right name for the right context.
- Widgets are the product surface here — prebuild + device build to test, never Expo Go.

## Gotchas

- Name/package mismatch (above) — the most common confusion in this repo.
- No gates at all — see [[Testing-and-QA]].
- See [[Gotchas]] for the full entries.

## Review 2026-12-04 (read-only, GitHub `main`)

- **Head:** `31af5d7793b5c35e0deaeb67f28a2b30d59f8453`, 2026-12-04T06:54:22Z — "Add google-services.json + Firebase app/crashlytics plugins". Prior: `a03aa51d` (2026-12-04T06:28:44Z, "Add Sentry, Firebase Analytics/Crashlytics, and OTA support"). Nothing before that since 15 Nov 2026 (AdMob real Android IDs).
- **Version:** 1.0.0; package `com.adayaway.app`, versionCode **2** — **from the local clone's `app.json` only**: the GitHub `get_file_contents` call for `app.json` hit HTTP 429 (rate limit, hard stop, no retry), so `main`'s `app.json` was NOT verified. The local `app.json` has no `googleServicesFile` pointer and no `@react-native-firebase/app` plugin — MEMORY says `main`'s 4 Dec commits added both, so this is almost certainly local-clone staleness, not a main-branch gap (unverified). Stack from GitHub `main` `package.json`: Expo SDK 58 (~58.0.22), RN 0.88.1, React 19.3.0, TS ~6.0.3, `expo-updates ~58.0.23`, `@sentry/react-native ^8.14.0`, `@react-native-firebase/app|analytics|crashlytics ^24.1.1`, `react-native-google-mobile-ads ^17.4.0`. Scripts are only `start`/`android`/`ios`/`web` — **no `test`, `lint`, or `typecheck` script**.
- **Risk — rewarded-ad timeout ignores an earned reward, `src/lib/ads.ts`, `showRewardedAd()`:** a 30-second timer resolves `'failed'` even when `EARNED_REWARD` already fired (`const timer = setTimeout(() => finish('failed'), 30000);`). If the ad loads slowly or the user is still watching at 30s, the promise resolves `'failed'` and the caller treats a legitimately watched ad as a failure — the user can watch the full rewarded ad and still not get the 9:16 Story share-card unlock. Fix direction: resolve `earned ? 'earned' : 'failed'`. Impact limited to the premium Story-design unlock; no crash or data loss.
- **Strength — lazy ads module with Expo Go guard, `src/lib/ads.ts`:** the native ads module is loaded via `loadAdsModule()` (`adsModule = await import('react-native-google-mobile-ads');` inside try/catch), and `isAdsRuntimeAvailable()` returns false in `ExecutionEnvironment.StoreClient` / `appOwnership === 'expo'`. Ads stay silently off in Expo Go and web instead of crashing at import. `src/config/admob.ts` documents the deliberate absence of interstitial/app-open units — a product decision enforced in code, not just convention.
- **Play status — per MEMORY, not re-verified live:** free, en-US, Lifestyle, Everyone/PEGI 3; EAS 1.0.0/vc1; Internal testing ROLLED OUT (5 Nov 2026). **3 Dec 2026:** still no production — 0 closed testers opted in, so the 12-tester / 14-day gate has not started; install + phone check, then promote to Closed, still pending. **4 Dec ASO review:** no public listing (Play 404); privacy policy says "no advertising SDKs" while AdMob ads are planned — resolve before ads ship. **12 Nov:** Google replied to the info request — info accepted, review processing; no approval email will come; ads=YES flip in review. Watch cron `play-support-ticket-watch` every 12h (Gmail only). AdMob code done and verified locally, pushed 14–15 Nov; real Android IDs pushed 15 Nov, iOS still test IDs. 9:16 Story share-card now premium rewarded-gated (was free); 1:1 Square free default. **4 Dec (code):** Sentry + Firebase + OTA added in code (`a03aa51d`, `31af5d77`); Sentry DSN set in EAS prod env; Firebase project `a-day-away-1e130` already existed; `google-services.json` added — **none of it live until a rebuild, which had not happened at the time of that note**.
- **NOT VERIFIED (2026-12-04 review):** `main`'s `app.json` (GitHub 429); `src/lib/sentry.ts` / `src/lib/firebase.ts` contents (neither exists in the local clone — they arrived on `main` in `a03aa51d`; GitHub fetch blocked by the same 429); build / test / typecheck status — nothing installed, built, or run, and `package.json` has no test/lint/typecheck script anyway; live AdMob (real Android unit IDs in code, zero live ad requests / verification status not checked); Play Console, EAS build, or OTA channel state — not checked live. Local-clone divergence: local head is `cc7d62e` ("Local-only snapshot: AdMob vc2 + Stitch fix pass working tree (NOT pushed)") with uncommitted modifications to `app.json` and `src/config/admob.ts` — local files may differ from `main` in both directions.

Related: [[House-Style]], [[Expo-React-Native]], [[Testing-and-QA]], [[Gotchas]], [[Play-Store-Review-2026-12-04]], [[Accuracy-Log]].
