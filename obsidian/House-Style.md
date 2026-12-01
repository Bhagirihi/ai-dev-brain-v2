---
title: House Style — Dhruv's Merged Defaults
tags: [ai-dev-brain, house-style, conventions]
type: guide
updated: 2026-12-01
source: research/repo-patterns.md (2026-11-04 sweep of 8 repos); v1 core/playbooks/*.md (contradicted rows flagged)
---

# House Style — Dhruv's Merged Defaults

These are the defaults the senior brain reaches for **before** inventing anything. They come from Dhruv's own 8 repos, not from generic tutorials. When a project already does something different, the project wins — but the difference gets flagged in the handoff.

Source per rule: `research/repo-patterns.md` (GitHub sweep, 2026-11-04, `Bhagirihi`).

## The defaults

- **TypeScript everywhere.** Every repo except [[Projects/GarbaPasses]] (plain JS) is TypeScript. Never scaffold a JS-first project. Strict; `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes` for new code — incrementally for existing repos (see [[Testing-and-QA]]).
- **React 19.** All TypeScript repos are React 19 (19.1–19.3). GarbaPasses is the exception: React 18.3.1.
- **State = React Context + AsyncStorage. No Zustand, no Redux.** No repo in the sweep lists a state-management library. Rasoi has `context/` + `store/` dirs, Trivense `context/`, getresumescore `contexts/`. Introduce a store library only with a stated reason in `DECISIONS.md`.
- **Payments = RevenueCat on mobile, Razorpay on web. No Stripe.** `react-native-purchases` in Rasoi ^10.4, Trivense ^10.4, Smart Habit Planner ^11.0. Razorpay in getresumescore only. Stripe appears in none of the 8 `package.json` files.
- **Backend is Supabase-first for mobile, Prisma or Firebase for web — never one stack for all.** Supabase: Rasoi, Smart Habit Planner, Trivense. Prisma + custom JWT/2FA: DeedDesk. Firebase (JS SDK or Admin): getresumescore, Shubh Muhurat. No Supabase dep in DeedDesk v2 or getresumescore.
- **Web styling = Tailwind v4 + lucide icons. Mobile styling = StyleSheet / theme files + Expo fonts. No NativeWind.** Tailwind v4 in DeedDesk, getresumescore, Rasoi backend. No RN repo lists NativeWind or Tailwind.
- **Navigation is per-project, not house-wide.** Expo Router (Rasoi, typed routes on), React Navigation 7 (Trivense), no navigation library at all (Shubh Muhurat, Smart Habit Planner, Midnight Countdown), Next.js App Router (all three full Next apps). Check before adding screens; never migrate navigation as a side effect.
- **SDK versions are per-project — copy the target project's versions, never "latest".** SDK 58 / RN 0.88 / React 19.3 / TS ~6.0.3: Shubh Muhurat, Smart Habit Planner, Midnight Countdown — and Rasoi after its SDK 58 merge (see [[Projects/Rasoi]]). SDK 54 / RN 0.81.5 / React 19.1: Trivense (per the 2026-11-04 snapshot; re-read `package.json` before quoting it).
- **Portrait-only mobile apps, explicit permission copy in config.** `orientation: "portrait"` in all five mobile configs. Permission wording is written per-plugin in `app.json` / `app.config.js` — reuse the project's existing wording, don't invent generic text.
- **EAS + Play pipeline is the norm for shipped mobile apps.** `eas.json` in Rasoi and Trivense, EAS project IDs in Rasoi and Shubh Muhurat `app.json`. "Just run it in Expo Go" is not the house pipeline — see [[Expo-React-Native]].
- **Notifications = `expo-notifications`, plus server push via `expo-server-sdk` in the Rasoi Next backend.** Present in Rasoi, Trivense, Smart Habit Planner, Midnight Countdown; absent from Shubh Muhurat.
- **OTA behaviour is per-project.** Rasoi sets `updates.checkAutomatically: "NEVER"`; Shubh Muhurat uses `ON_LOAD`. Read `app.json` / `eas.json` before telling Dhruv an update "should arrive".

## V1 defaults this vault supersedes (do not use)

| V1 said | House reality | Source |
|---|---|---|
| Zustand for client state | Context + AsyncStorage; no Zustand anywhere | repo-patterns, merged style |
| NativeWind for new RN screens | StyleSheet / theme files; no NativeWind in any RN repo | repo-patterns, merged style |
| Stripe for global payments | RevenueCat (mobile) / Razorpay (web); Stripe in none of the 8 | repo-patterns, merged style |
| PostHog analytics | RNFB Analytics (Rasoi, Smart) or no analytics dep (Shubh Muhurat) | repo-patterns, per-repo table |
| Expo Router as the navigation default | Per-project (see above) | repo-patterns, merged style |
| Next.js 16 everywhere | GarbaPasses is Next 14, getresumescore is Next 15 | repo-patterns, per-repo table |
| Firebase = RNFB | Shubh Muhurat is Firebase JS SDK only, by design | repo-patterns, traps |

## Traps (short form — full list in [[Gotchas]])

- Don't assume a native module works in Expo Go. Rasoi, Trivense and Smart Habit Planner all depend on native modules Expo Go doesn't ship.
- Don't assume PostgREST sees every schema — the `rasoi` schema needs the `Accept-Profile` / `Content-Profile` headers, and that pattern was *not* found in repo code in the sweep (it lives in a local helper); check the actual client code before diagnosing a "missing table".
- Don't treat DeedDesk `main` as live — work on `v2` only.
- Don't repeat a repo's description as fact — read `package.json` first (Trivense has a `firebase/` dir but no Firebase dep; Rasoi backend scripts reference a Prisma seed with no Prisma dep).

Related: [[Expo-React-Native]], [[Nextjs-React]], [[Backend-and-Payments]], [[Package-Registry]], [[Gotchas]].
