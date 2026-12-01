---
title: Backend and Payments — Supabase, Firebase, RevenueCat, Razorpay, Sentry
tags: [ai-dev-brain, backend, supabase, firebase, revenuecat, razorpay, sentry, payments]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §5; research/repo-patterns.md; v1 core/package-registry.md
---

# Backend and Payments

## Which backend, where — per project, never one stack for all

| Project | Backend / auth | Source |
|---|---|---|
| [[Projects/Rasoi]] | Supabase + RNFB Auth, backend Next.js + `pg` + `@supabase/ssr` | repo-patterns, `App/package.json` + `backend/rasoi_backend/package.json` (`prod`) |
| [[Projects/Shubh-Muhurat]] | Firebase JS SDK only, no Supabase, no auth dep beyond the SDK | repo-patterns, `package.json` (`main`) |
| [[Projects/DeedDesk]] | Prisma + PostgreSQL, custom JWT/2FA (`jose`, `jsonwebtoken`, `bcryptjs`, `otplib`) | repo-patterns, `package.json` (`v2`) |
| [[Projects/GetResumeScore]] | Firebase + firebase-admin, Firestore/Storage rules in repo | repo-patterns, `package.json` (`main`) |
| [[Projects/Smart-Habit-Planner]] | Supabase + RNFB | repo-patterns, `package.json` (`main`) |
| [[Projects/Trivense]] | Supabase + native Google Sign-In + `expo-auth-session` | repo-patterns, `package.json` (`main`) |
| [[Projects/Midnight-Countdown]] | None — local-only by design | repo-patterns, `package.json` (`main`) |
| [[Projects/GarbaPasses]] | None — no auth, DB, or payments dep | repo-patterns, `package.json` (`main`) |

## Supabase — RLS, policies, schema headers

- **RLS on every table, in the same migration that creates it.** RLS-on with no policy denies everything — write explicit policies.
- Policies must check `auth.uid()` from the JWT for SELECT, INSERT, UPDATE, and DELETE **separately**; checking SELECT only, or trusting a client-supplied `user_id` in the payload, is a leak. Missing tenant constraints (`org_id` / `tenant_id`) allow cross-tenant access.
- Views over RLS tables run with the view owner's privileges by default (Postgres superuser bypasses RLS) — create them with `WITH (security_invoker = true)` (PG 15+) or they silently leak the whole table.
- The anon key is public and project-scoped, not identity. **Never ship the service-role key in client code**; privileged writes run server-side with the service key only.
- PostgREST serves only schemas listed in Settings → API → Exposed schemas, and the API role needs `USAGE` on the schema, otherwise the call 404s. Reads use `Accept-Profile: <schema>`, writes use `Content-Profile: <schema>`; a missing header means PostgREST looks in `public` and reports the table missing.
- **Adopt.** The schema-header half is Dhruv's live pattern for the `rasoi` schema — but it was **not found in repo code** in the 2026-11-04 sweep (GitHub code search on `Bhagirihi/Rasoi` returned 0 hits for `Accept-Profile` / `Content-Profile`; it lives in a local helper). The brain must check the actual client code before diagnosing a "missing table" as a missing migration. The RLS half was not demonstrated in the fetched files and must be checked per table, not assumed.
- **Not verified:** the live RLS state of any Supabase table.
- Source: `research/external-patterns.md` §5a; `research/repo-patterns.md` traps.

## Firebase — JS SDK vs RNFB is a per-project choice

- Shubh Muhurat uses the Firebase **JS SDK** (`firebase` ^13.1.0) with no RNFB at all — deliberately, after the JS-SDK switch removed the Expo Go crash. Adding any RNFB import reintroduces it.
- Rasoi and Smart Habit Planner use RNFB (Rasoi ^24.1.1, Smart ^27.1.0 — do not copy version pins between repos).
- Do not default mobile auth to "just use Firebase Auth". House reality: Supabase Auth, RNFB Auth, Google Sign-In native, `expo-auth-session`, custom JWT + TOTP 2FA (DeedDesk).
- Source: `research/repo-patterns.md` traps and per-repo table.

## RevenueCat (mobile payments)

- Check `entitlements.active`, **never a product identifier**, in access checks — otherwise a pricing/SKU change requires an app update.
- Check entitlement status on every launch via `getCustomerInfo()`; users cancel, get refunded, or lapse between sessions. Do not cache "is Pro" locally as truth.
- A visible Restore Purchases control is required by Apple and is a real user need after reinstall/new device. Test restore on a clean device.
- `userCancelled` is not an error — do not show a failure dialog when someone changes their mind. Do not retry a failed purchase blindly; only `STORE_PROBLEM`-class errors may succeed on retry.
- Use a stable app user ID mapped to the real user; anonymous IDs generated per launch break restore and webhook mapping (`RECEIPT_ALREADY_IN_USE`).
- The secret API key is server-to-server only and must never reach the app. For consumable balances (coins/credits), the webhook is the only trustworthy credit signal — never let the client credit a wallet after a purchase success callback.
- Purchases do not work in a simulator; test on a physical device with sandbox accounts / Play test tracks, never real cards.
- Version pins are per-project: Rasoi and Trivense pin `react-native-purchases` ^10.4.0; Smart Habit Planner is on ^11.0.0. Do not copy a major version across repos.
- **Not verified:** live RevenueCat webhook configuration for any Dhruv app.
- Source: `research/external-patterns.md` §5b; `research/repo-patterns.md`.

## Razorpay (web payments)

- Create the order **server-side**, return only `order_id` to the browser, and never trust a client-supplied amount — always use the server-stored amount. Store amounts as integer paise, never floats.
- Verify the payment signature server-side (HMAC-SHA256 over `order_id|payment_id` with the key secret). Never fulfil on the browser callback alone — the browser can close after capture.
- Fulfil on the **webhook**, the source of truth for capture, refunds, and subscription lifecycle. Verify the webhook signature against the **RAW body** (not JSON-parsed-then-re-stringified) with the separate `RAZORPAY_WEBHOOK_SECRET` (not the API key secret). Deduplicate by `X-Razorpay-Event-Id` — Razorpay retries on 5xx / timeout, so without idempotency you double-fulfil. Respond 2xx within 5 seconds; do heavy work after acknowledging.
- Listen for `subscription.halted` (failed mandate), not just `charged`, or paying users silently drift to expired.
- Webhook routes must run on the Node.js runtime, not Edge — Edge runtimes lack Node `crypto`. Keep test (`rzp_test_`) and live (`rzp_live_`) keys in separate envs.
- **Adopt** for getresumescore (Razorpay 2.9.6) and future web payment work. **Do-not-adopt** for mobile: mobile payments stay RevenueCat.
- **Not verified:** live Razorpay test/live key separation for any Dhruv app.
- Source: `research/external-patterns.md` §5c; `research/repo-patterns.md` (getresumescore).

## OTP — server-side, always

- OTP sending and payment capture happen server-side. The client triggers, never executes. (V1 registry iron rule, 2026-10-12.)
- Phone OTP (Expo / RN): Supabase Auth phone sign-in; Firebase Phone Auth as alternative. Phone OTP (web): Supabase Auth / Auth.js. SMS provider (India): MSG91; Twilio Verify as global alternative.
- Source: v1 `core/package-registry.md`.

## Sentry

- `beforeSend` redacts PII (password, token, authorization, email-like strings, Cookie header) from every event before it leaves the device; set the Sentry user on login and clear it on logout.
- Upload source maps / dSYMs on **every** release build (EAS post-build hook for mobile, Sentry plugin for Next.js) or stack traces resolve to `index.android.bundle:1:42981`, not `src/...`.
- Sample performance traces low in production (`tracesSampleRate` 0.1–0.25, not 1.0) and disable tracking in dev.
- Crash-free user/session rate is a release-blocking KPI; a regression beyond an agreed threshold blocks promotion.
- The Sentry auth token (source-map upload) lives in env / EAS secrets only, never in git.
- **Deliberate exception:** the external default "mask all text/images in session replay" must NOT be copied blindly. Dhruv's standing DeedDesk decision is replay masking **DISABLED** and final for testing — the brain follows the project's recorded decision, not the external default. For new projects, masking on by default is the safer starting point and the choice must be recorded in `DECISIONS.md`.
- **Not verified:** whether Sentry source-map upload is currently working for any Dhruv app.
- Source: `research/external-patterns.md` §5d; `research/repo-patterns.md` (DeedDesk Sentry configs committed, DSN in env only).

Related: [[House-Style]], [[Package-Registry]], [[Projects/Rasoi]], [[Projects/DeedDesk]], [[Projects/GetResumeScore]], [[Gotchas]].
