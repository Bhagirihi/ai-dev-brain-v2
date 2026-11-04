# AI Dev Brain v2 — senior upgrade (in progress)

Upgrade of the v1 kit (`~/workspace/ai-dev-brain/`, 2026-10-12) to a
senior-level React Native / Expo / React / Next.js developer brain,
trained on Dhruv's own repos plus external online and GitHub sources.

## Status — 2026-11-04 evening

Research is done. The v2 kit itself (senior rules, playbooks, skills,
pipeline) is NOT yet built — it is pending two decisions:

1. Any of the 8 training repos to exclude?
2. Do big architecture calls (new backend, payment provider, native
   module) come to Dhruv for approval first, or does the senior brain
   decide alone?

Production deploys stay with Dhruv in either case.

## Research in this repo

- `research/repo-patterns.md` — Dhruv's 8 repos (Rasoi prod, shubh-muhurat,
  DeedDesk v2, getresumescore, smart-habit-planner, midnight-countdown,
  GarbaPasses, Trivense). House style found: TypeScript, React 19,
  Context + AsyncStorage (no Zustand/Redux), RevenueCat on mobile /
  Razorpay on web (no Stripe), Tailwind web-only (no NativeWind),
  per-project navigation and SDK versions.
  - Correction: Rasoi prod is now Expo ~58 / RN 0.88 (merge 718ee558,
    2026-11-04 evening), not the Expo 54 recorded in the pre-merge snapshot.
- `research/external-patterns.md` — other online + GitHub sources:
  Expo SDK 58 / RN 0.88 New Architecture, RN performance, React 19 +
  Next.js 15/16, TypeScript/testing/QA gates, Supabase / RevenueCat /
  Razorpay / Sentry pitfalls, and 5 exemplary public repos — each marked
  Adopt / Adopt-with-caution / Do-not-adopt for Dhruv's stack.

## What v1 is

v1 remains the mid-level kit: Dhruv as senior/tech lead, the brain doing
the volume, asking before assuming, escalating after 3 failed attempts,
never shipping to production solo. v2 changes the brain's authority to
senior level; it does not change who ships to production.
