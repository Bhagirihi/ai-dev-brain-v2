---
title: Package Registry — Vetted Picks, House-Corrected
tags: [ai-dev-brain, packages, registry]
type: guide
updated: 2026-12-01
source: v1 core/package-registry.md (2026-10-12, re-verify picks older than 6 months); research/repo-patterns.md (house corrections); research/external-patterns.md
---

# Package Registry — Vetted Picks, House-Corrected

The package-picker skill chooses from this list first. A package not on this list needs a written reason in `brain/DECISIONS.md` before install. "Vetted" = used in real projects, maintained, TypeScript-friendly. The picker pins the **exact installed version** in `DECISIONS.md` at pick time; this note names the package, not the version — and version pins are per-project (do not copy a major version across repos).

> **House corrections:** several v1 rows are superseded by Dhruv's repos. Those rows are kept below, struck through in effect, with the house pick beside them — so a session that only reads the v1 registry doesn't silently pick the wrong default.

## Cross-stack

| Need | House pick | V1 said | Notes |
|---|---|---|---|
| Forms + validation | react-hook-form + zod | same | zod schema shared client/server |
| Client state | **React Context + AsyncStorage** | ~~zustand~~ (runner-up jotai) | No repo in the sweep uses Zustand/Redux |
| Server state (client-side) | @tanstack/react-query | same (swr runner-up) | Caching + invalidation |
| Dates | date-fns (import per-fn) | same (dayjs runner-up) | Never import all of date-fns |
| Analytics | **RNFB Analytics (mobile) / Firebase JS SDK (Shubh Muhurat) / none** | ~~PostHog~~ | PostHog appears in no Dhruv repo |
| Crash reporting | Sentry | same | Both mobile + web; see [[Backend-and-Payments]] for source maps / sampling |

## React Native (Expo)

| Need | Pick | Notes |
|---|---|---|
| Navigation | **Per-project: expo-router (Rasoi) / React Navigation 7 (Trivense) / none** | V1 said expo-router everywhere — superseded |
| Storage (simple) | expo-secure-store (secrets), AsyncStorage (prefs) | SecureStore keys: no `:` — see [[Gotchas]] (Rasoi `::` → `.` fix) |
| Push notifications | expo-notifications | Server push via `expo-server-sdk` in Rasoi backend |
| OTA updates | expo-updates / EAS Update | JS only, never native changes; runtimeVersion is the gate |
| E2E testing | Maestro | Flows in YAML, runs on device; prefer `testID` selectors |
| Unit testing | jest + @testing-library/react-native | — |
| Charts | react-native-gifted-charts | Check maintenance before use |
| PDF viewing | expo-file-system + share | Generation usually server-side |
| Lists (long/complex) | **FlashList — measured lists only** | Adopt-with-caution; FlatList discipline first |
| Animations (gesture-driven) | **Reanimated — measured need only** | Adopt-with-caution; native driver handles simple cases |
| Fast storage | **MMKV — measured bottleneck only** | Do-not-adopt as a default; native module, breaks Expo Go |

## React / Next.js web

| Need | Pick | Notes |
|---|---|---|
| Auth | **Project's existing auth** (Supabase Auth / custom JWT+2FA / Firebase) | V1 said Auth.js / Supabase Auth — never roll your own still stands |
| Database | Prisma or Drizzle + PostgreSQL | Follow the project's existing choice (DeedDesk: Prisma) |
| Backend-as-a-service | Supabase | Auth + DB + storage in one |
| E2E testing | Playwright | Real browsers, screenshots |
| Unit testing | vitest + @testing-library/react | — |
| i18n | next-intl (Next.js), i18next (plain React) | Gujarati/Hindi: verify font rendering |
| .docx generation | docx (npm) | Real Word files, not HTML renamed |
| PDF generation | Gotenberg (self-hosted service) | Best fidelity for non-Latin scripts |
| Email | Resend | — |
| File uploads | Project storage (Supabase Storage / S3) | Validate type + size server-side |

## Auth, OTP and payments

Iron rule: OTP sending and payment capture happen **server-side**. The client triggers, never executes.

| Need | Pick | Notes |
|---|---|---|
| Phone OTP (Expo / RN) | Supabase Auth phone sign-in | Firebase Phone Auth as alternative |
| Phone OTP (web) | Supabase Auth / Auth.js | — |
| SMS provider (India) | MSG91 | Twilio Verify as global alternative |
| Payments (India, web) | Razorpay | UPI + cards; verify webhook signature server-side; see [[Backend-and-Payments]] |
| Payments (mobile) | **RevenueCat** | `react-native-purchases`; entitlements, not product IDs |
| Payments (global) | ~~Stripe~~ | **Do-not-adopt as a default** — Stripe is in none of the 8 repos |
| Expo auth (email/social) | Supabase Auth | Auth.js is web-only — don't force it into Expo |

## Rules for picking

1. **Boring wins.** A maintained package with 3 years of history beats a shiny new one. Check: last release date, open issue count, TypeScript types.
2. **One job per package.** If a package does five things and you need one, keep looking.
3. **Bundle cost counts** (web): check size before adding.
4. **Native modules (Expo):** prefer Expo-first-party; third-party native modules mean dev-client builds and eject-adjacent pain — flag it in `DECISIONS.md`, and name the dev build / EAS build as the test target.
5. **Record the pick:** package, version, why this one, what was rejected and why.
6. **Re-verify:** the v1 registry was last checked 2026-10-12 — re-verify any pick older than 6 months. "Vetted" goes stale.

Related: [[Skills]] (package-picker), [[Backend-and-Payments]], [[House-Style]], [[Performance-and-Native-Bridging]].
