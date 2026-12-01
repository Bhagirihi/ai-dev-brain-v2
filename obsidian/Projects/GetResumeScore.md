---
title: GetResumeScore
tags: [ai-dev-brain, project, getresumescore, nextjs, firebase, razorpay]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/getresumescore, main, 2026-11-04)
---

# GetResumeScore

AI-powered ATS resume builder with Firebase auth, Razorpay payments, and Gemini/OpenAI resume kits.

## Stack / branch

- **Repo:** `Bhagirihi/getresumescore` (private in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Next ^15.3.4, React ^19.1.0, TypeScript ^5.8.3. App Router (`src/app/`, `src/components/`, `src/lib/`, `src/contexts/`, `middleware.ts`).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `next.config.ts` (`main`).

## Navigation / state / backend / payments

- **Navigation:** Next.js App Router.
- **State:** `src/contexts/` (React Context); no state library in deps.
- **Backend:** Firebase JS SDK `firebase` ^12.15.0 + `firebase-admin` ^14.2.0 (Firestore/Storage rules in repo) + Razorpay `razorpay` ^2.9.6 + OpenAI `openai` ^6.45.0. PDF: `pdf-parse`, `mammoth`, `jspdf`, `@napi-rs/canvas`. **No Supabase, no Stripe in deps.**
- **Styling:** Tailwind v4 + `lucide-react`, `clsx`.
- **Testing / gates:** `vitest` + Playwright ^1.61.1; `next lint`.

## Conventions — what the brain should default to for GetResumeScore

- Next **15**, not 16: do not paste Next 16 `"use cache"` / Cache Components code into this repo — it is wrong here, not merely unused.
- Payments are Razorpay, web only: order server-side, amounts in integer paise, signature verified server-side, fulfil on the webhook (raw body, idempotency by event ID). See [[Backend-and-Payments]].
- Firebase is JS SDK + Admin here — do not assume RNFB or Supabase.
- PDF/resume import touches server routes pinned as `serverExternalPackages` — see Gotchas.

## Gotchas

- **Committed payments-key file:** the repo root listing contains `rzp-key.csv`. A committed payments-key file must be **rotated/revoked, not just deleted** — deletion alone does not revoke a key already in git history. Its contents are never reproduced anywhere in this vault.
- `next.config.ts` pins several packages as `serverExternalPackages` (pdf-parse, canvas, firebase-admin, jwks-rsa, jose) — server-route changes that touch PDF/resume import must respect that list or the build breaks.
- See [[Gotchas]] for the full entries.

Related: [[House-Style]], [[Nextjs-React]], [[Backend-and-Payments]], [[Testing-and-QA]], [[Gotchas]].
