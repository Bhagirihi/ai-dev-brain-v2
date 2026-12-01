---
title: DeedDesk
tags: [ai-dev-brain, project, deeddesk, nextjs, prisma]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/DeedDesk, v2, 2026-11-04)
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

Related: [[House-Style]], [[Nextjs-React]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
