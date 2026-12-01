---
title: Public Sources — What the Brain Learned Outside Dhruv's Repos
tags: [ai-dev-brain, public-sources, training]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §6 (verified via GitHub connector 2026-11-04); research/repo-patterns.md (2026-11-04 sweep)
---

# Public Sources — What the Brain Learned Outside Dhruv's Repos

Two kinds of public material trained this brain: Dhruv's own public repos, and exemplary public repos by other people. The verdicts below are for Dhruv's stack only.

## Dhruv's public repos (from the 8-repo sweep)

Of the 8 repos swept on 2026-11-04, the public ones were [[Projects/Trivense]], [[Projects/Smart-Habit-Planner]] and [[Projects/Midnight-Countdown]]. The other five — Rasoi, Shubh Muhurat, DeedDesk, GetResumeScore, GarbaPasses — were private in that sweep, so their patterns are in this vault only because Dhruv supplied them, not because they are public. **Re-check visibility before sharing anything from this vault externally** — visibility can change, and this vault is not the source of truth for it.

Which of the 8 are real products vs throwaway/old:

- **Real, active products — all 8.** None of the 8 is a throwaway in the sweep. The thin-gate ones are early or small products, not experiments to discard:
  - Rasoi — flagship, live, the earning priority.
  - Shubh Muhurat — live on Google Play.
  - DeedDesk — client product (lawyer/builder deeds), active development on `v2`.
  - GetResumeScore — live product (ATS resume builder, Firebase + Razorpay).
  - Smart Habit Planner — active product (Expo 58, Supabase + RevenueCat).
  - Midnight Countdown ("A Day Away") — active product, local-only by design.
  - GarbaPasses — active product, minimal on purpose (Next 14, no backend deps).
  - Trivense — active product, the most full-stack native repo in the set.
- **Not swept, no verdict:** Dhruv has other public repos outside the 8 (older and experimental work). They were **not** reviewed for this build and no claim about them is encoded here. If one is to train the brain, it needs its own sweep first — do not assume an old public repo reflects current house style.

## Exemplary public repos — what to copy, what NOT to copy

All five were verified via the GitHub connector on 2026-11-04 (README / `package.json` / search record read; no code copied here). Source: `research/external-patterns.md` §6.

### expo/expo — https://github.com/expo/expo

- What it is: the Expo monorepo itself (SDK, CLI, EAS tooling, config plugins). README points to docs.expo.dev as the source of truth.
- **Adopt:** the config-plugin + prebuild model, SDK-versioned packages (every Expo package shares the SDK major), and the channel/branch/runtime discipline.
- **Do-not-adopt:** monorepo scale and internal tooling. Dhruv's apps are single apps, not a framework; do not scaffold a monorepo to "be like Expo".

### Shopify/flash-list — https://github.com/Shopify/flash-list

- What it is: `@shopify/flash-list` 2.3.3, a recycling list, MIT, with Jest + typecheck + Expo and React Native fixtures and Detox-style E2E fixtures in its repo.
- **Adopt:** the recycling-list technique for long/complex feeds, and the discipline of shipping a library with typecheck + tests + fixtures.
- **Adopt-with-caution:** replacing every FlatList. Dhruv's repos ship FlatList (where they list at all) and no FlashList; a swap is a measured, per-list decision, and FlashList needs an estimated item size to work well.

### software-mansion/react-native-reanimated — https://github.com/software-mansion/react-native-reanimated

- What it is: the Reanimated monorepo (worklets, UI-thread animations, Fabric example apps, docs packages).
- **Adopt:** the worklet model — animation logic that runs on the UI thread and does not touch JS per frame.
- **Do-not-adopt:** the monorepo layout, or Reanimated itself, for simple animations. Version must be matched to the target SDK / New Architecture; Dhruv's current apps do not list it (except Rasoi after the SDK 58 merge — see [[Projects/Rasoi]]), so adding it is a new native dependency with a dev-build + OTA consequence.

### RevenueCat/react-native-purchases — https://github.com/RevenueCat/react-native-purchases

- What it is: `react-native-purchases` 11.0.0, 1,220 stars, updated 2026-11-04, with Jest + typecheck scripts and Expo example / Maestro test app workspaces in the repo.
- **Adopt:** the entitlement-based API shape and the example-app pattern — a separate test app for purchase flows, so production entitlements are never tested against by hand.
- **Do-not-adopt:** version 11.0.0 into Rasoi/Trivense, which pin 10.4.0. Purchases major versions are not interchangeable; Smart Habit Planner is the only Dhruv repo already on 11.0.0. Also do not copy its `stripe` topic tag into Dhruv's stack — his house payments are RevenueCat (mobile) / Razorpay (web), not Stripe.

### supabase/supabase-js — https://github.com/supabase/supabase-js

- What it is: the isomorphic Supabase JS client (PostgREST, Auth, Realtime, Storage, RPC, Edge Functions), TypeScript, 4,610 stars, updated 2026-11-04.
- **Adopt:** the client as the single typed boundary to PostgREST/Auth, and the habit of putting schema headers (`Accept-Profile` / `Content-Profile`) on the client layer, not scattered through screens.
- **Do-not-adopt:** the assumption that the client alone is security. The JS client cannot enforce RLS, tenant isolation, or service-key secrecy — those live in Postgres policies and server-side code. Also do not import the whole client where a typed, narrow wrapper in `lib/` would do.

## What public sources did NOT verify

- Detox compatibility with RN 0.88 / New Architecture (secondary source only verifies up to RN 0.77–0.84).
- Whether FlashList, Reanimated, or MMKV actually improve Dhruv's specific apps — no benchmarks were run.
- Whether Next.js 16 Cache Components is enabled in DeedDesk v2 or the Rasoi backend.
- Live RLS state, RevenueCat webhook config, Razorpay test/live key separation, or Sentry source-map upload status for any Dhruv app.
- Several §1–§5 external sources are secondary skill summaries citing official docs, not the official docs pages themselves — re-check load-bearing rules against docs.expo.dev / reactnative.dev / nextjs.org / supabase.com/docs.

Related: [[House-Style]], [[Performance-and-Native-Bridging]], [[Backend-and-Payments]], [[Gotchas]].
