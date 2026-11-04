# Package Registry — vetted picks per need

The package-picker skill chooses from this list first. A package not on this
list needs a written reason in `brain/DECISIONS.md` before install.
"Vetted" = used in real projects, maintained, TypeScript-friendly.

**Last checked: 2026-10-12. Re-verify any pick older than 6 months —
"vetted" goes stale.** The package-picker skill pins the exact installed
version in `brain/DECISIONS.md` at pick time; this file names the package,
not the version.

## Cross-stack

| Need | Pick | Runner-up | Notes |
|---|---|---|---|
| Forms + validation | react-hook-form + zod | Formik (legacy only) | zod schema shared client/server |
| Client state | zustand | jotai | tiny, no boilerplate |
| Server state (client-side) | @tanstack/react-query | swr | caching + invalidation |
| Dates | date-fns (import per-fn) | dayjs | never import all of date-fns |
| Analytics | PostHog | — | self-hostable |
| Crash reporting | Sentry | — | both mobile + web |

## React Native (Expo)

| Need | Pick | Notes |
|---|---|---|
| Navigation | expo-router | file-based, deep linking free |
| Storage (simple) | expo-secure-store (secrets), AsyncStorage (prefs) | secure-store for tokens |
| Push notifications | expo-notifications | — |
| OTA updates | expo-updates / EAS Update | JS only, never native changes |
| E2E testing | Maestro | flows in YAML, runs on device |
| Unit testing | jest + @testing-library/react-native | — |
| Charts | react-native-gifted-charts | check maintenance before use |
| PDF viewing | expo-file-system + share | generation usually server-side |

## React / Next.js web

| Need | Pick | Notes |
|---|---|---|
| Auth | Auth.js / Supabase Auth | never roll your own |
| Database | Prisma or Drizzle + PostgreSQL | follow the project's existing choice |
| Backend-as-a-service | Supabase | auth + DB + storage in one |
| E2E testing | Playwright | real browsers, screenshots |
| Unit testing | vitest + @testing-library/react | — |
| i18n | next-intl (Next.js), i18next (plain React) | Gujarati/Hindi: verify font rendering |
| .docx generation | docx (npm) | real Word files, not HTML renamed |
| PDF generation | Gotenberg (self-hosted service) | best fidelity for non-Latin scripts |
| Email | Resend | — |
| File uploads | project storage (Supabase Storage / S3) | validate type + size server-side |

## Auth, OTP & payments (added 2026-10-12)

The fixtures exercise OTP login, payments, and Expo auth — the registry now
covers them. Iron rule for all rows below: OTP sending and payment capture
happen server-side. The client triggers, never executes.

| Need | Pick | Notes |
|---|---|---|
| Phone OTP (Expo / RN) | Supabase Auth phone sign-in | OTP via backend; Firebase Phone Auth as alt |
| Phone OTP (web) | Supabase Auth / Auth.js | — |
| SMS provider (India) | MSG91 | India-popular pricing; Twilio Verify as global alt |
| Payments (India) | Razorpay | UPI + cards; verify webhook signature server-side |
| Payments (global) | Stripe | — |
| Expo auth (email/social) | Supabase Auth | Auth.js is web-only — don't force it into Expo |

## Rules for picking

1. **Boring wins.** A maintained package with 3 years of history beats a
   shiny new one. Check: last release date, open issue count, TypeScript types.
2. **One job per package.** If a package does five things and you need one,
   keep looking.
3. **Bundle cost counts** (web): check bundlephobia-style size before adding.
4. **Native modules (Expo):** prefer Expo-first-party; third-party native
   modules mean dev-client builds and eject-adjacent pain — flag it in DECISIONS.md.
5. **Record the pick**: package, version, why this one, what was rejected and why.
