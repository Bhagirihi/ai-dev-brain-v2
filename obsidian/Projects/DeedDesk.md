---
title: DeedDesk
tags: [ai-dev-brain, project, deeddesk, nextjs, prisma]
type: project
updated: 2026-12-04
source: research/repo-patterns.md (Bhagirihi/DeedDesk, v2, 2026-11-04); read-only review 2026-12-04 (GitHub v2 head b24f507b)
---

# DeedDesk

Secure web app for lawyers and builders to prepare property deeds: upload a base Word deed, mark buyer fields, lock the template, generate filled `.docx` and PDF documents for one buyer or 50 at once. Bank-grade login with 2FA, full audit trail, Gujarati support.

## Stack / branch

- **Repo:** `Bhagirihi/DeedDesk` (private in the 2026-11-04 sweep), branch **`v2` — NOT `main`**. `main` is behind and is not the deployed branch; it was deliberately not fetched in the sweep and must not be quoted as the deployed state.
- **Stack:** Next 16.3.7, React 19.2.8, TypeScript ^5. App Router (`app/` with `api/`, `dashboard/`, `documents/`, `templates/`, `team/`, `recycle-bin/`, etc.).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `next.config.ts` (`v2`).

## Navigation / state / backend / payments

- **Navigation:** Next.js App Router (no client nav lib).
- **State:** none in deps (no Redux/Zustand).
- **Backend:** Prisma `@prisma/client` ^5.22.0 (build runs `prisma generate`; `vitest`, `db:migrate` scripts) + custom auth: `jose` + `jsonwebtoken` + `bcryptjs` + `otplib` (2FA) + `qrcode`. Docx pipeline: `docx`, `docxtemplater`, `pizzip`/`jszip`, SuperDoc (`superdoc`, `@superdoc-dev/react`). Sentry Next.js ^10.27.0; `nodemailer`. **No `@supabase/*` dep in this `package.json`.**
- **Styling:** Tailwind CSS v4 (`tailwindcss` ^4 + `@tailwindcss/postcss` ^4) + `lucide-react`.
- **Testing / gates:** `vitest run`; security headers in `next.config.ts` (X-Frame-Options DENY, nosniff, strict-origin referrer, camera/mic/geolocation disabled).

## Conventions — what the brain should default to for DeedDesk

- **Work on `v2` only.**
- Build = `prisma generate && next build` — a plain `next build` without generate is not the house build.
- Server Actions: auth + zod validation inside every action; auth checks are server-side. See [[Nextjs-React]].
- Next 16 caching is opt-in (`cacheComponents` + `"use cache"`) — whether it is enabled in DeedDesk v2 was **not verified** in the sweep; check `next.config.ts` before encoding it as fact.

## Gotchas

- Sentry configs are committed (`sentry.*.config.ts`, `instrumentation*.ts`) but the DSN lives in env, not in the repo.
- HSTS is deliberately left to nginx (comment in `next.config.ts`) — don't "fix" it in Next config.
- Replay masking is **DISABLED** and final for DeedDesk — follow the recorded decision, not the external masked-replay default.
- See [[Gotchas]] for the full entries.

## Review 2026-12-04 (read-only, GitHub `v2` — NOT Play Store)

- **Head:** `b24f507b1f66d2a21e412a714ab25dd655b6141d`, 2026-11-30T17:07:56Z — "Scroll fixes: guard cancels on scrollbar drag (scroll-event), editor column flex-stretches to remove white band below auto-save, scrollRestoration manual (no stale restore on refresh)". Priors: `6ce27abf` (2026-11-30, Khun 255 .doc/autosave fixes), `51ff18ec` + `128b9b4a` (2026-11-28, migration 6 duplicate-upload warning). No commits after 2026-11-30 on `v2` as of this check. Local clone `~/workspace/deeddesk-v2` is partial/stale (only `app/`, `components/`, `lib/`, `public/`; no `prisma/`, no `lib/server/`, no `.git`) — all findings below are from GitHub ref `v2`.
- **Stack at head:** Next.js 16.3.7, React 19.2.8, Prisma 5.22.0 (`@prisma/client` + `prisma` ^5.22.0), PostgreSQL, Tailwind CSS 4, TypeScript 5, Vitest 2.1.9. Auth/docs: `jsonwebtoken` 9.0.3 + `jose` 6.2.12, `bcryptjs` 3.0.3, `otplib` 13.5.0 (TOTP 2FA), `zod` 3.25.76, `nodemailer` 10.0.13. Editor: SuperDoc 2.19.0 / `@superdoc-dev/react` 1.16.2, `docx` 9.8.1, `docxtemplater` 3.71.0, `jszip`/`pizzip`. Sentry `@sentry/nextjs` 10.27.0. Scripts: `dev`, `build` (`prisma generate && next build`), `start`, `test` (vitest run), `db:migrate` (`prisma migrate deploy`). `prisma/seed.ts` exists but **no seed npm script** references it. **Dockerfile present** (302 bytes): `node:22-bookworm-slim`, `npm install`, `prisma generate`, `npm run build`, `CMD ["sh", "-c", "npx prisma migrate deploy && npm start"]`, EXPOSE 3000 — container deploy is possible, but MEMORY records Vercel as the live path.
- **Risk — auto-seeded LAWYER account with a hard-coded, publicly visible demo password, enabled by default (security):** `lib/server/db.ts:153` — a password hash is computed inside `seedDemoUser()` (`db.ts:147`), which creates a LAWYER-role account. It runs automatically on the first `getRepo()` call whenever seeding is on — `db.ts:177` and `db.ts:181` (`if (config.seedDemo) await seedDemoUser(repo)...`). And seeding defaults **on**: `lib/server/config.ts:48` — `seedDemo: (process.env.SEED_DEMO ?? "true") === "true"`. So any deployment without `SEED_DEMO=false` in Vercel exposes a known-credential LAWYER login, and the demo template/buyers respawn on cold start. (The demo password itself is described here, never quoted.) This matches MEMORY exactly: demo template respawned after the 2026-10-28 wipe because SEED_DEMO was still unset, and the 2026-11-30 wipe (27 templates + 25 documents deleted) carries the same caveat. The same hard-coded password also appears in `prisma/seed.ts`, but that file has no npm script — `db.ts` is the live path.
- **Strength — purpose-scoped JWTs cannot be reused as sessions, `lib/server/auth.ts:106`:** `if (payload.purpose) throw new ApiError("Not authenticated", 401); // 2fa/share tokens are not sessions`. Same file layers the rest well: cookie mutations require the `x-csrf: 1` header (auth.ts:109–110), session cookie is HttpOnly + SameSite=Lax + 30-min Max-Age, Secure in production (auth.ts:54–59), and `lib/server/config.ts:14–18` refuses to boot in production without a real JWT secret (≥16 chars, not the dev default). Schema-side, every tenant row carries `organizationId` with `@@index([organizationId])` (`prisma/schema.prisma`, all models).
- **Migrations:** `0_init`, `1_security_hardening`, `2_sow_phase1_gaps`, `3_field_groups`, `4_recycle_bin`, `5_developers_projects`, `6_template_file_hash` — **migrations 5 and 6 exist in the repo**; whether they are applied to live Supabase is not verified (see below).
- **Status — per MEMORY, not re-verified live:** SOW v4 finalised 2026-09-30 (250h @ ₹850/hr = ₹2,12,500). 2026-10-26: his direction — drop Prisma, use Supabase only — **not executed**, remains open. 2026-10-27: 2FA exemption hardcoded for one test account only; LAWYER-only admin-set-password route confirmed LIVE 08:55 IST; migration 4 (recycle bin) flagged urgent. 2026-10-28: Mydastavej rebrand; Supabase wipe EXECUTED + verified (org + 2 users + AuditEvent kept); demo template respawned — SEED_DEMO still not set; rotate the pasted secret key + update `SUPABASE_SERVICE_ROLE_KEY` in Vercel — still pending per MEMORY. 2026-11-25: Sentry set up, pushed to v2; `NEXT_PUBLIC_SENTRY_DSN` set in Vercel (Production + Preview) + production redeployed (commit ec9bd5c, Ready 18:39 IST) — Sentry LIVE. Still needs: `SENTRY_AUTH_TOKEN` for source-map upload; dashboard confirmation an event landed — not done. Activity logging (`lib/server/activity.ts`, wired into 45 files, PII-safe: ids/counts/outcomes only). 2026-11-27: `/templates/new` blank-draft bug fixed (`c22c08c0`), live-verified PASS 17:22 IST. 2026-11-28: open items — apply migrations 5 + 6 in Supabase SQL editor (Templates list 500s until migration 6 lands); DEED DEMO v2 rebuild awaiting his yes. 2026-11-30: Khun 255 video fixes QA PASS (`6ce27abf`); QA cleanup deleted vendor age (68) and PAN without restoring — re-entry offered, still open; Zankhi 295 Clean restore retry failed before starting (detail page hangs on "Loading template…"); whether the draft still exists was still to be checked. Scroll bug fixed + pushed 22:37 IST (`b24f507b`), live re-QA ALL PASS. Open, awaiting his go-ahead: wheel scrolls snap back 7–8 times when a text selection is present in the editor; fields don't stick to the sidebar list on reload after "Save Word file". 2026-11-30, 6:30–6:38 PM IST: test-agent data wipe DONE — all 27 templates + 25 documents deleted, Recycle Bin 0, Team (2 members) + 3 Buyers untouched. Caveat: SEED_DEMO still defaults true, so the demo template/buyers respawn on next cold start.
- **Deployment — per MEMORY 2026-11-25, not re-verified live:** Vercel is the deploy target (production redeploy commit ec9bd5c, Ready 18:39 IST, Sentry LIVE). No live deployment was verified in this review (read-only repo review only; no Vercel or live-site check). A Dockerfile exists in the repo but there is no evidence in MEMORY that the live path uses it. Whether the current head (`b24f507b`, 2026-11-30) is deployed live is unknown from this review.
- **NOT VERIFIED (2026-12-04 review):** `npm test` / `npm run build` / `tsc` status at head — nothing installed or built; live deployment state (which commit Vercel serves, site health, current URL); migration state in live Supabase (whether migrations 5 and 6 are applied — they exist in the repo; MEMORY 2026-11-28 says they were still pending); `SEED_DEMO` value in Vercel; whether the seeded demo LAWYER account currently exists live; exact file/line of the 2FA test-account exemption (MEMORY 2026-10-27 records it; GitHub code search returned 0 results with `incomplete_results: true`, and `lib/server/twofa.ts` contains no exemption — likely in a login route not opened); Sentry — `SENTRY_AUTH_TOKEN` set, source maps uploading, any event landed in the dashboard; Zankhi 295 Clean draft existence; text-selection scroll snap-back fix; fields-stick-to-sidebar issue; live QA of head `b24f507b` beyond MEMORY's 2026-11-30 re-QA note.

Related: [[House-Style]], [[Nextjs-React]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]], [[Play-Store-Review-2026-12-04]], [[Accuracy-Log]], [[Architecture-Decisions]].
