---
title: Shubh Muhurat — Saral Panchang
tags: [ai-dev-brain, project, shubh-muhurat, expo, firebase]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/shubh-muhurat, main, 2026-11-04)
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

Related: [[House-Style]], [[Expo-React-Native]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
