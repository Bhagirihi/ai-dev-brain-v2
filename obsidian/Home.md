---
title: AI Dev Brain v2 — Home
tags: [ai-dev-brain, home, moc]
type: moc
updated: 2026-12-01
source: v1 kit README/PIPELINE/core; research/repo-patterns.md + research/external-patterns.md (2026-11-04)
---

# AI Dev Brain v2 — Home

This vault is the **senior (7-year) AI Dev Brain** for Dhruv: a React Native / Expo / React / Next.js developer brain trained on his own repos and on public sources. It is the Obsidian-readable form of the brain. The executable kit (rules, playbooks, skills, `setup.sh`) lives at the repo root — see [[How-to-Use-Obsidian]].

> What changed from v1: v1 was a **mid-level** dev — Dhruv was the tech lead, the brain proposed and Dhruv disposed. V2 is a **senior** dev: it owns architecture, trade-offs, performance and native decisions, and decides routine calls itself. See [[Senior-Charter]] for the exact authority line — including the parts that did *not* change.

## Start here

- [[Senior-Charter]] — what the brain may decide, what still needs Dhruv, the conservative default (changeable by Dhruv)
- [[House-Style]] — the merged house style from Dhruv's 8 repos: the defaults to reach for, and the v1 defaults to stop using
- [[Skills]] — the 6 skills and when to invoke each one
- [[How-to-Use-Obsidian]] — opening this folder as a vault, Graph / Search / Tags / Backlinks, and how Claude Code reads it

## Review 2026-12-04 — real evidence (evaluation response)

- [[Play-Store-Review-2026-12-04]] — read-only review of all five Play apps + DeedDesk: head SHA, one source file per app read in full, one risk + one strength per app (file + line), Play status per MEMORY with dates. No Play Console was opened — Play claims are labelled, not live-verified.
- [[Architecture-Decisions]] — ADR-001: Rasoi state is React Context + AsyncStorage, no state library — options, trade-offs, decision, with file citations.
- [[Accuracy-Log]] — the claim log: every load-bearing claim marked VERIFIED / NOT VERIFIED / CORRECTED with evidence and date. The 2026-12-04 evaluation's flagged claims (Detox/RN 0.88, FlashList/Reanimated/MMKV, Next 16 Cache Components, live RLS/RevenueCat/Razorpay/Sentry) are all in there as NOT VERIFIED. One executed gate is in: Shubh typecheck PASS on the local tree only.

## The stack notes

- [[Expo-React-Native]] — Expo SDK 58 / RN 0.88, New Architecture, Expo Go limits, OTA
- [[Nextjs-React]] — React 19, Next.js 15/16, Server Components, Server Actions, caching
- [[Backend-and-Payments]] — Supabase, Firebase, RevenueCat, Razorpay, Sentry, RLS, webhooks, OTP
- [[Performance-and-Native-Bridging]] — lists, animations, startup, TurboModules, widgets
- [[Testing-and-QA]] — the 5 QA gates, Maestro / Vitest / Playwright, release builds
- [[Package-Registry]] — vetted picks, house-corrected (v1's Zustand / Stripe / NativeWind rows are superseded — see the note)
- [[Gotchas]] — repo-specific traps and the Rasoi SDK 58 fixes
- [[Public-Sources]] — what the brain learned from public repos, with Adopt / Adopt-with-caution / Do-not-adopt verdicts

## Projects (one note per repo)

- [[Projects/Rasoi]] — Expo 58 app + Next.js backend, Supabase + RNFB + RevenueCat
- [[Projects/Shubh-Muhurat]] — Expo 58, offline, Firebase JS SDK only
- [[Projects/DeedDesk]] — Next.js 16, Prisma, custom JWT + 2FA — work on `v2` only
- [[Projects/GetResumeScore]] — Next.js 15, Firebase + Razorpay + OpenAI
- [[Projects/Smart-Habit-Planner]] — Expo 58, Supabase + RNFB 27 + RevenueCat 11
- [[Projects/Midnight-Countdown]] — Expo 58, local-only "A Day Away"
- [[Projects/GarbaPasses]] — Next.js 14, React 18, plain JS, minimal on purpose
- [[Projects/Trivense]] — Expo 54, React Navigation 7, Supabase + Google Sign-In
- [[Projects/NutriScan]] — Expo 58, Firebase auth, Sentry — formerly ScanRisk, renamed 3 Dec 2026

## How to use this vault in Obsidian

- **Graph View** (`Ctrl/Cmd + G`): see how the charter, house style, stack notes and projects connect. The most-linked notes are the load-bearing ones.
- **Search** (`Ctrl/Cmd + Shift + F`): search a package, error, or pattern across the whole brain — e.g. `RevenueCat`, `SecureStore`, `runtimeVersion`.
- **Backlinks** (right pane): open any note and see everything that references it — e.g. every note that links to [[Gotchas]].
- **Tags**: `#ai-dev-brain` on everything; project notes carry their stack tags; gotchas carry `#gotcha`.

## How to use this brain with Claude Code

Clone the repo, point the kit at a project with `integrations/setup.sh` (see [[How-to-Use-Obsidian]]), then start Claude Code in the project and tell it to follow `AGENTS.md` session start. This vault is for *reading and thinking* — the kit at the repo root is for *doing*.

## Sources and limits

- Repo patterns: `research/repo-patterns.md` — 8 repos, read-only GitHub sweep, 2026-11-04. Rasoi's SDK figure in that file is pre-merge (Expo 54); the corrected figure (Expo ~58, merge `718ee558`) is encoded in [[Projects/Rasoi]] and [[Gotchas]].
- External patterns: `research/external-patterns.md` — official docs and public repos, checked 2026-11-04. Several entries are secondary summaries citing official docs; load-bearing rules should be re-checked against docs.expo.dev / reactnative.dev / nextjs.org / supabase.com/docs before being treated as final.
- V1 kit: `~/workspace/ai-dev-brain/` (README, PIPELINE, `core/`, `skills/`) — the behavioural contract and pipeline this vault upgrades, not replaces.
- No credentials, keys, tokens, personal address or email are in this vault. A committed key file is flagged only as "rotate, don't just delete" — its contents are never reproduced. See [[Gotchas]].
