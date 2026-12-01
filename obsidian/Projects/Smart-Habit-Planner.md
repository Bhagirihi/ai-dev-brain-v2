---
title: Smart Habit Planner
tags: [ai-dev-brain, project, smart-habit-planner, expo, supabase]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/smart-habit-planner, main, 2026-11-04)
---

# Smart Habit Planner

Expo habit-planner app: routines, streaks, widgets, notifications, Supabase persistence/auth, RevenueCat premium.

## Stack / branch

- **Repo:** `Bhagirihi/smart-habit-planner` (public in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Expo ~58.0.21, RN 0.88.0, React 19.3, TypeScript ~6.0.3. Single `App.tsx` + `src/` (`screens/`, `components/`, `widgets/`, `theme.ts`, `streak.ts`, `supabase.ts`, `firebase.ts`, `revenuecat.ts`, `navigation.ts`).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `app.json` (`main`).

## Navigation / state / backend / payments

- **Navigation:** no navigation lib in deps; a hand-rolled `src/navigation.ts` + `screens/`. The mechanism was **not read** in the sweep — do not describe it as verified fact.
- **State:** none in deps; AsyncStorage 2.2.0.
- **Backend:** Supabase (`@supabase/supabase-js` ^2.118.0) + React Native Firebase app/analytics/crashlytics ^27.1.0 + RevenueCat (`react-native-purchases` ^11.0.0) + `expo-auth-session`, `expo-widgets`, `expo-notifications`.
- **Styling:** `theme.ts`, `@expo/ui` ~58.0.25; no icon lib in deps.
- **Testing / gates:** `typecheck` only; no test runner in scripts. The brain must add gates rather than report "tests pass".

## Conventions — what the brain should default to for Smart Habit Planner

- RNFB is ^27.1.0 here vs ^24.1.1 in Rasoi — do not copy Firebase version pins between repos. RevenueCat is ^11.0.0 here vs ^10.4.0 in Rasoi/Trivense — do not copy that major version across repos either.
- Supabase Auth + `expo-auth-session`; do not re-litigate auth per feature.
- Widgets via `expo-widgets` — prebuild + device build to test, never Expo Go.
- Pure streak engine in `src/streak.ts` is DB-agnostic — keep it that way; persistence is Supabase, the engine is not.

## Gotchas

- Version drift vs Rasoi (above) is the main trap.
- No test runner — see [[Testing-and-QA]] for the gates to add.
- See [[Gotchas]] for the full entries.

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
