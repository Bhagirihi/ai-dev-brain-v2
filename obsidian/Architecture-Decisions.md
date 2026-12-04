---
title: Architecture Decisions
tags: [ai-dev-brain, architecture, adr]
type: adr
updated: 2026-12-04
source: real code in Bhagirihi/Rasoi (prod, head 4f8bda5f, 2026-12-03); Bhagirihi/DeedDesk (v2, head b24f507b, 2026-11-30) for context
---

# Architecture Decisions

Decision records grounded in real choices in Dhruv's codebases — options, trade-offs, and the decision actually taken, with the files that prove it. One ADR per real choice; no ADR without a file citation.

## ADR-001: Rasoi state — React Context + AsyncStorage, no state library

- **Status:** Accepted (in production, `prod` head `4f8bda5f`, 2026-12-03). **Date decided:** by construction, before the 2026-11-04 sweep; re-confirmed 2026-12-04.
- **Context:** Rasoi is Dhruv's flagship recipe app (`App/` Expo SDK 58, RN 0.88, React 19.3) plus a Next.js backend in the same repo. It has user auth, saved recipes, a pantry, a meal plan, a grocery list, a cooking streak, a paywall (Rasoi Plus), and ads — state that is mostly per-screen or per-user, fetched from Supabase, and persisted locally for offline use.
- **Options considered:**
  1. **React Context + AsyncStorage (chosen).** Evidence: `App/package.json` on `prod` has **no state library in deps** (no Redux, Zustand, Jotai, or MobX); `App/` has `context/` and `store/` directories and `AsyncStorage 2.2.0`. The same pattern holds across the house — Trivense (`src/context/`, no state lib), Shubh Muhurat (AsyncStorage only), DeedDesk (no state lib in deps).
  2. **Zustand.** Small, less boilerplate than Redux, good for cross-screen shared state (pantry, plan). Would have been the lightest external option.
  3. **Redux Toolkit.** The most structured option; predictable, good devtools, but the heaviest boilerplate and the most to teach a future maintainer.
  4. **Jotai / Recoil-style atoms.** Fine-grained, but another mental model and another dependency for a team of one.
- **Trade-offs:**
  - Context + AsyncStorage: zero new dependencies, zero learning curve, works in Expo Go, survives app restarts via persistence, and matches every other repo in the house — one pattern to remember. Cost: Context re-renders every consumer on every value change (a real perf risk on long recipe lists — the 3 Dec performance note in MEMORY says the lag is compute, not design, and the fix is precomputing the pantry-match sort, not a new state library); no time-travel debugging; async persistence has to be wired by hand (chunked SecureStore keys — see the `::` → `.` fix in [[Projects/Rasoi]]).
  - Zustand: would fix the re-render granularity cheaply, but adds a dependency and a second state pattern to a codebase whose convention is already Context everywhere; migration cost for no user-facing gain right now.
  - Redux Toolkit: overkill for a single-developer app whose state is mostly server-fetched and locally persisted; the boilerplate would slow every feature.
- **Decision:** Keep Context + AsyncStorage. Do not introduce Zustand/Redux into Rasoi (or any house repo) as a side effect of a feature. If a measured perf problem is traced to Context re-renders (profiled on a release build, not guessed), the escalation is: first memoise / split contexts / precompute derived data (the pantry-match sort); only then propose Zustand for the single hot store, with Dhruv's approval — per [[Senior-Charter]], a new library is a big call.
- **Consequences:** The brain must read `App/context/` and `App/store/` before proposing state changes; never import a state library into Rasoi without the ADR process above. The same rule applies house-wide: Trivense, Shubh Muhurat, and DeedDesk all use the same pattern, so a state-library proposal in one repo is a house decision, not a local one.
- **Related:** [[House-Style]] (Context + AsyncStorage, no Zustand/Redux), [[Projects/Rasoi]], [[Performance-and-Native-Bridging]].

## How to add a new ADR

1. Pick a real choice in a real codebase — not a hypothetical. Read the files first.
2. Record: context, the options actually available (with the files that rule each one in or out), trade-offs with a named cost, the decision, and the consequences for future work.
3. If the decision was made by Dhruv, say so and date it. If the brain is proposing it, mark it **Proposed** and send it to Dhruv — per [[Senior-Charter]], architecture is not a unilateral call.
4. Log the ADR in [[Accuracy-Log]] with its status.

## Candidate ADRs (not yet written — need the file reading first)

- Shubh Muhurat: offline Drik panchang engine vs a server-side panchang API (files: `src/panchang/panchang.ts`, `src/panchang/astronomy.ts`).
- DeedDesk: custom JWT + 2FA (`lib/server/auth.ts`, `lib/server/twofa.ts`, `lib/server/config.ts`) vs a hosted auth provider — note MEMORY 2026-10-26 records Dhruv's direction to drop Prisma for Supabase-only, not executed.
- Rasoi: Supabase `rasoi`-schema header pattern (`Accept-Profile` / `Content-Profile`) vs the default `public` schema — the pattern lives in a local helper, not in repo code; verify the client code first.
- Trivense: React Navigation 7 vs expo-router (files: `package.json`, `app.config.js`).
