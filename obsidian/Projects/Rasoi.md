---
title: Rasoi
tags: [ai-dev-brain, project, rasoi, expo, nextjs, supabase]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/Rasoi, prod, 2026-11-04); ~/MEMORY.md (SDK 58 merge 718ee558, buffer fix PR #8, SecureStore fix 257b9879)
---

# Rasoi

Dhruv's flagship and earning priority: a recipe app (Expo) + Next.js API/backend, Supabase-backed, 7,920 recipes in the live catalog (per the research snapshot context; the website's "5,388+" count was stale at the time).

## Stack / branch

- **Repo:** `Bhagirihi/Rasoi`, branch **`prod`** (the branch fetched; whether `prod` is the repo's default branch was not verified in the sweep).
- **App (`App/`):** Expo **~58.0.0** (corrected — see below), RN 0.88.0, React 19.3, expo-router ~58.0.19, TypeScript ~5.9.2, `expo-router/entry`. Android package `com.bhagihiri.rasoiapp` (note the spelling).
- **Backend (`backend/rasoi_backend/`):** Next 16.2.9, React 19.2.4.
- **Correction:** the research snapshot records the app as Expo ~54 / RN 0.81.5. That was pre-merge. SDK 58 was merged to `prod` as `718ee558` (PR #7, 2026-11-04 evening). Encode Expo 58, not 54.
- Source: `research/repo-patterns.md` per-repo table; `~/MEMORY.md` SDK 58 merge note.

## Navigation / state / backend / payments

- **Navigation:** expo-router, file-based, `App/app/` has `(auth)`, `(tabs)`, `recipe/`; `typedRoutes: true` in `App/app.json`.
- **State:** no state library in deps; `App/` has `context/` and `store/` dirs + AsyncStorage 2.2.0 — React Context + persisted local store.
- **Backend:** Supabase (`@supabase/supabase-js` ^2.108.1, app + backend) + React Native Firebase (app/auth/analytics/crashlytics ^24.1.1) + RevenueCat (`react-native-purchases` ^10.4.0) + AdMob (`react-native-google-mobile-ads` ^16.3.3) + Sentry RN ^8.14.0. Backend push via `expo-server-sdk` ^4.0.0, `pg` ^8.16.0, `@supabase/ssr` ^0.12.0.
- **Styling:** no NativeWind/Tailwind in app deps; `lucide-react-native`, `expo-linear-gradient`, Google fonts (DM Sans, Fraunces).
- **Testing / gates:** `qa:preflight`, `qa:smoke/auth/modules/device/full` device-QA scripts; `eas update` channels production/development/preview; backend `vitest`. Strongest mobile QA in the set.

## Conventions — what the brain should default to for Rasoi

- Read `App/package.json` before writing code — the app and the backend are different stacks in one repo; never edit one assuming the other's versions.
- OTA: `App/app.json` sets `updates.checkAutomatically: "NEVER"` — updates are pushed, not auto-fetched.
- Supabase `rasoi` schema: reads use `Accept-Profile`, writes use `Content-Profile` — but that pattern was **not found in repo code** in the sweep (it lives in a local helper); check the actual client code before diagnosing a "missing table".
- Expo Go hardening lives in `expoGo.ts` — read that file in the repo before changing Expo Go behaviour; do not re-derive it from memory.
- Backend `db:*` scripts reference `prisma/seed.ts` with no Prisma dep in `package.json` — verify before running/copying them.

## Gotchas

- **`buffer` fix (PR #8, merge `89dd19a`):** `react-native-svg` imports Node stdlib `buffer`, which Metro cannot resolve after the fresh SDK 58 reinstall pruned the transitively-hoisted `buffer` package. Fix was a direct `buffer` dep (^6.0.3); svg itself was unchanged (15.12.1).
- **SecureStore `::` → `.` fix (commit `257b9879`):** chunked SecureStore keys used `::` separators — colon is illegal in SecureStore keys, and the SDK 58 `expo-secure-store` bump enforces it. Fix in `App/utils/secureStorage.ts` only. Sessions stored under old `::` keys are unreadable — **one-time re-login on existing devices**.
- See [[Gotchas]] for the full entries.

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
