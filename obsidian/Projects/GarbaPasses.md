---
title: GarbaPasses (EntryPass)
tags: [ai-dev-brain, project, garbapasses, entrypass, nextjs]
type: project
updated: 2026-12-01
source: research/repo-patterns.md (Bhagirihi/GarbaPasses, main, 2026-11-04)
---

# GarbaPasses (EntryPass)

Garba pass exchange: buyers who need passes and sellers who have passes connect directly on WhatsApp. Minimal on purpose.

## Stack / branch

- **Repo:** `Bhagirihi/GarbaPasses` (private in the 2026-11-04 sweep), branch **`main`**.
- **Stack:** Next ^14.2.35, React 18.3.1, plain JavaScript (`jsconfig.json`). App (`app/`, `components/`, `lib/data.js` only).
- Source: `research/repo-patterns.md` per-repo table, `package.json` + `next.config.js` (`main`).

## Navigation / state / backend / payments

- **Navigation:** Next.js App Router (version 14, not 15/16).
- **State:** none in deps.
- **Backend:** **none at all** in `package.json` (only `next`, `react`, `react-dom`) — no auth, DB, payments, or analytics dep.
- **Styling:** no Tailwind, no icon lib, no CSS framework dep in `package.json`.
- **Testing / gates:** `next lint` only; no test runner.

## Conventions — what the brain should default to for GarbaPasses

- **Minimal on purpose.** Any "add auth / payments / DB" proposal is a **new stack decision**, not an extension of an existing one. It needs Dhruv's approval first (see [[Senior-Charter]] — big calls).
- Next **14** / React **18**: do not paste Next 15/16 patterns (`"use cache"`, Cache Components) or React 19 APIs into this repo.
- `lib/data.js` is the only lib file; there is no API layer in the listing. Do not describe an API layer, a WhatsApp fee flow, or a payment flow as verified — the repo description mentions a ₹29 WhatsApp connect fee, but `package.json` has no payment, auth, or DB dependency, and the flow was **not verified** in the sweep.
- TypeScript strictness rules do not apply here — this repo is plain JS. Migrating it to TS is a separate decision, not a side effect.

## Gotchas

- The description-vs-deps gap (above) is the trap: read `package.json` before repeating the repo description.
- See [[Gotchas]] for the full entries.

Related: [[House-Style]], [[Nextjs-React]], [[Testing-and-QA]], [[Gotchas]].
