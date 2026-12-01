---
title: Trivense
tags: [ai-dev-brain, project, trivense, expo, supabase]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/Trivense, main, 2026-11-04)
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

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
