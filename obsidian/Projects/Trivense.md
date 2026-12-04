---
title: Trivense
tags: [ai-dev-brain, project, trivense, expo, supabase]
type: project
updated: 2026-12-04
source: research/repo-patterns.md (Bhagirihi/Trivense, main, 2026-11-04); read-only review 2026-12-04 (GitHub main head a6e776ea; firebase.js from local copy, not byte-verified vs head — GitHub 429, see below)
---

# Trivense

Expo app — the most "full-stack native" repo in Dhruv's set: React Navigation 7 + Supabase + native Google Sign-In + RevenueCat + AdMob + Sentry, with the strongest test/QA setup of the mobile repos.

## Stack / branch

- **Repo:** `Bhagirihi/Trivense` (public in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Expo ~54.0.35, RN 0.81.5, React 19.1, TypeScript ~5.9.2. `index.js` + `src/` (`screens/`, `services/`, `context/`, `config/`, `theme/`, `locales/`, `fetcher/`).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `app.config.js` (`main`).

## Navigation / state / backend / payments

- **Navigation:** React Navigation 7 (`@react-navigation/native` ^7.1.6 + native-stack/stack) — **not** expo-router.
- **State:** `src/context/` (React Context); no state library in deps; AsyncStorage 2.2.0.
- **Backend:** Supabase (`@supabase/supabase-js` ^2.50.0) + Google Sign-In (`@react-native-google-signin/google-signin` ^13.3.1) + `expo-auth-session` + RevenueCat ^10.4.0 + AdMob ^16.3.4 + Sentry RN ~7.2.0. **No Firebase dep in `package.json`** — despite a `firebase/` dir and `googleServicesFile` in `app.config.js`; that setup was **not verified** in the sweep.
- **Styling:** Google fonts (Inter, Manrope) + bundled TTFs via `expo-font` in `app.config.js`; `src/theme/`; no icon lib in deps.
- **Testing / gates:** Jest 29 + `jest-expo` + Testing Library, Maestro stability scripts, device-QA scripts, `qa:native-imports` script; `expo-dev-client` in devDeps. Strongest overall QA in the set — use it as the model for the thin-gate repos.

## Conventions — what the brain should default to for Trivense

- **React Navigation 7, not Expo Router.** Never migrate navigation as a side effect of a feature.
- Expo 54 / RN 0.81.5 per the 2026-11-04 snapshot — re-read `package.json` before quoting versions or copying pins from SDK 58 repos.
- Supabase Auth + native Google Sign-In; do not re-litigate auth per feature.
- `qa:native-imports` exists precisely because native imports break Expo Go — run it; the test target is a dev build / EAS build, never Expo Go.
- `app.config.js` reads AdMob/Sentry IDs from env with test-ID fallbacks — don't ship the fallbacks as production config.

## Gotchas

- Its `push:github` script pushes to a *different* repo name (`moneyexpensemobile`) — **never run it blindly**.
- Firebase dir without a Firebase dep (above) — read deps before repeating descriptions.
- See [[Gotchas]] for the full entries.

## Review 2026-12-04 (read-only, GitHub `main`)

- **Head:** `a6e776ea91aede4b461dba73124d9ab4840ad661`, 2026-12-04T08:22:27Z — "Also un-ignore android/app/google-services.json (EAS skips prebuild for bare projects, so nothing copies it there)". Same-morning priors: `56465147` (un-ignore `firebase/google-services.json`), `c0d78245` (datetimepicker 8.4.4 → 8.4.5), `ca3c1625` (Kotlin Gradle plugin pinned to 2.3.0), `4a427479` (Sentry replay + OTA + native Firebase).
- **Version at head:** 1.0.1, runtimeVersion `1.0.1`, package `com.trivense.app`. Stack (verified live, `package.json` + `app.config.js`, ref `main`): Expo SDK 54 (~54.0.35), RN 0.81.5, React 19.1.0, new-arch enabled; Sentry `@sentry/react-native ~7.2.0`; native Firebase `@react-native-firebase/app|analytics|crashlytics ^23.4.0`; OTA `expo-updates ~29.0.20`, updates URL `https://u.expo.dev/373dac47-…`, `checkAutomatically: ON_LOAD`, production channel; Supabase `@supabase/supabase-js ^2.50.0`; Google Sign-In `^13.3.1`; AdMob `^16.3.4`; RevenueCat `react-native-purchases ^10.4.0`. **versionCode:** not re-read from `android/app/build.gradle` in this review (GitHub 429, local copies lack `android/`); per MEMORY 4 Dec the EAS production build was **versionCode 24**.
- **Risk — Analytics failure silently disables Crashlytics, `src/utils/firebase.js`, `initFirebase()`, lines 99–111:** `initialized = true` is set at line 99 before the async work, and the Analytics enable call is unguarded and runs before Crashlytics — `await analytics().setAnalyticsCollectionEnabled(true);` (line 106), then `await crashlytics().setCrashlyticsCollectionEnabled(true);` (line 111). If `setAnalyticsCollectionEnabled` throws (e.g. Firebase misconfigured — the exact failure mode seen in the 4 Dec build saga, `processReleaseGoogleServices` / missing `google-services.json`), the promise rejects and the Crashlytics block below never runs. The two enablements should each be independently try/caught — the file's own header promises "Nothing here throws — telemetry must never break the app", which this ordering breaks. **Caveat:** `index.js` and `src/utils/firebase.js` were read from local working copy `~/workspace/trivense-fix` (files dated 2026-12-04 06:23, consistent with commit `4a427479`) — **not byte-verified against head**, because GitHub returned HTTP 429 on the next three reads and the reviewer stopped retrying that provider. Treat these two files as matching the 4 Dec push, not as head-verified.
- **Second flag — token in a URL, `package.json:48`:** `"push:github": "git push https://x-access-token:$(gh auth token)@github.com/Bhagirihi/Trivense.git HEAD:main"` — the GitHub token is embedded in a URL, where it can land in shell history, logs, or error output. Prefer credential-helper / `gh auth setup-git` instead. (Also note the old `push:github` gotcha in this note — it pushes to a different repo name — **never run it blindly**.)
- **Strength — production builds fail fast on test AdMob IDs, `app.config.js`, `admobAppId()`, lines 11–17:** production builds throw ("Refusing to ship Google test ad IDs to real users") unless the real Android AdMob ID comes from EAS env; dev/Expo Go keeps the test IDs. iOS is deliberately exempt — still unregistered in AdMob, test ID with a warning only.
- **Play status — per MEMORY, not re-verified live:** per MEMORY 4 Dec five-app review, Trivense live in **Production at 1.0.0 (versionCode 18)**, Open testing 1.0.0 (19); no rating/reviews. The 4 Dec ASO review found its listing wrongly positioned — it doesn't say what makes it different (one-tap UPI settle-up, INR-first, WhatsApp) and suggests leading with trips. Per MEMORY 4 Dec, a production AAB was **built** (EAS `fa25f759`, SDK 54, **versionCode 24**) after 5 attempts, carrying Sentry replay + native Firebase + OTA — "go live once uploaded to Play and installed." **No memory entry confirms the upload to Play actually happened.** Per MEMORY 18 Nov: "Trivense 1.0.1 upload to Play Internal still outstanding" at that date; "Trivense privacy URL in Play listing" was listed as not verified.
- **NOT VERIFIED (2026-12-04 review):** test/build status — no `npm install`, `tsc`, lint, or jest run; no build attempted (MEMORY 4 Dec records `npm install` clean / 1,230 packages during the build-sync, and the EAS vc24 build finishing — both per MEMORY, not re-run here); live Firebase Analytics/Crashlytics and Sentry — code present and guarded, but no events/crashes observed from a real device or console; Sentry DSN/org (`rasoi-app` / `trivense-mobile`) lives in EAS env, not in the repo; guest login gate — e2e scripts include a guest flow (`test:e2e:guest`), but the exact login gate was never verified (per MEMORY 4 Dec); `android/app/build.gradle` versionCode/versionName — not re-read (GitHub 429, local copies lack `android/`); AdMob real-vs-test IDs — real Android ID confirmed in EAS prod env per MEMORY 4 Dec, not re-checked here; iOS still test ID per `app.config.js`; Play upload status of the vc24 AAB, listing text, privacy URL, review/rating counts — unknown from this review.

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]], [[Play-Store-Review-2026-12-04]], [[Accuracy-Log]].
