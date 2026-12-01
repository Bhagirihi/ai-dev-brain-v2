---
title: Midnight Countdown — A Day Away
tags: [ai-dev-brain, project, midnight-countdown, a-day-away, expo]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/midnight-countdown, main, 2026-11-04)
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

Related: [[House-Style]], [[Expo-React-Native]], [[Testing-and-QA]], [[Gotchas]].
