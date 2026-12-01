---
title: Next.js and React
tags: [ai-dev-brain, nextjs, react, server-components]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §3; research/repo-patterns.md; v1 core/playbooks/nextjs.md + react.md
---

# Next.js and React

## Versions in Dhruv's repos — do not assume Next 16

- **Next 16.3.7 / React 19.2.8:** [[Projects/DeedDesk]] (`v2` branch).
- **Next 16.2.9 / React 19.2.4:** Rasoi backend (`backend/rasoi_backend/`).
- **Next 15.3.4 / React 19.1:** [[Projects/GetResumeScore]].
- **Next 14.2.35 / React 18.3.1, plain JS:** [[Projects/GarbaPasses]] — no Tailwind, no backend deps.
- A v1-style "Next.js 16 standards" playbook applied blindly would mis-scaffold GarbaPasses and getresumescore. Read the target project's `package.json` first.
- Source: `research/repo-patterns.md` per-repo table; `research/external-patterns.md` §3.

## Server Components by default

- Every component under `app/` is a Server Component unless it opts in with `'use client'`. That directive marks a module boundary: that file and everything it imports becomes client code, and props crossing the boundary must be serializable (no ordinary functions; Server Functions and JSX/children are the exceptions).
- Server Components send no JS to the browser and can read the database/files directly. Do not fetch in a client component with `useEffect` on mount what a Server Component can fetch.
- Push `'use client'` to the leaf — a client island, not a client page.
- **Adopt** for App Router projects (DeedDesk, getresumescore, Rasoi backend). **Do-not-adopt** as a pattern for React Native — RSC does not apply there.
- Source: `research/external-patterns.md` §3a (secondary, citing nextjs.org).

## Next.js 16 caching is opt-in and explicit

- In Next.js 16, everything is dynamic by default. Caching is enabled only with Cache Components (`cacheComponents: true` in `next.config.ts`) plus `"use cache"` on a function/component, a `cacheLife` profile, and `cacheTag` for invalidation.
- Invalidation semantics differ: `revalidateTag(tag, profile)` is stale-while-revalidate; `updateTag(tag)` (Server Actions only) gives read-your-writes; `refresh()` (Server Actions only) refreshes uncached data. Since Next.js 15, `fetch` and GET Route Handlers are uncached by default. Never call `fetch` with implicit caching intent — state it every time.
- **Adopt-with-caution.** Applies to DeedDesk (Next 16.3.7) and the Rasoi backend (Next 16.2.9) only after checking whether `cacheComponents` is actually enabled in that project. **Do-not-adopt** for GarbaPasses (Next 14) or getresumescore (Next 15) — `"use cache"` code pasted into those versions is wrong, not merely unused.
- **Not verified:** whether Cache Components is enabled in DeedDesk v2 or the Rasoi backend — no `next.config.ts` cache flag was fetched in the 2026-11-04 sweep. Check before encoding it as fact.
- Source: `research/external-patterns.md` §3b.

## Server Actions and Route Handlers

- A Server Function is a POST endpoint on the route where it is used, reachable by direct POST — not a private call. Re-check authentication and authorization **inside every action**, validate inputs with zod **inside the action**, and never trust client-supplied data.
- Use a Server Action for a form/button inside your own UI; use a Route Handler when a machine, another company, or a mobile client calls an endpoint that needs a stable HTTP contract (webhooks, third-party callbacks, streaming).
- Server Actions dispatch one at a time per client in current implementations — parallel reads belong in Server Components, not chained actions.
- **Adopt.** This matches the v1 Next.js playbook and strengthens it with the "every action is an untrusted boundary" rule — it matters for DeedDesk's custom JWT/2FA and Rasoi's backend.
- Source: `research/external-patterns.md` §3c; v1 `core/playbooks/nextjs.md` rules 3–5.

## V1 Next.js playbook rules that still stand

From v1 `core/playbooks/nextjs.md`:

1. Server first. Default to Server Components (see above).
2. Never fetch in client components what a Server Component can fetch.
3. Server Actions: zod validation **inside** the action, auth **inside** the action, typed results.
4. Route Handlers are for webhooks/external callbacks, not for CRUD your own UI could do via Server Actions.
5. Auth checks are server-side. Middleware for route protection, action-level checks for data access. Never rely on hiding a link in the UI.
6. Caching: understand `fetch` caching, `revalidatePath`/`revalidateTag` after mutations — and, for Next 16, the opt-in model above. Stale-data bugs come from guessing here; read the docs for the exact Next version in use.
7. Metadata: every route gets `metadata` (title at minimum). It's free SEO.
8. Env: validate with zod at startup; server-only secrets never carry a `NEXT_PUBLIC_` prefix. If it's public, assume the whole internet sees it.
9. Error UX: `error.tsx` and `loading.tsx` per route group, `not-found.tsx` where it matters. No white screens, no raw stack traces to users.
10. Production build is a QA gate (`next build` clean) — build warnings about prerendering are bugs, not noise.

## Metadata / SEO

- Every web route gets metadata (title at minimum), `loading.tsx` / `error.tsx` per route group, `not-found.tsx` where it matters.
- **Adopt** for web only. **Do-not-adopt** as a mobile checklist item.
- Source: `research/external-patterns.md` §3d.

## Plain React (Vite) — v1 playbook

From v1 `core/playbooks/react.md` (use only if a project is plain React, not Next.js):

- Vite + React + TypeScript strict. Colocate by feature in `features/<name>/`.
- Server state ≠ client state: API data goes through TanStack Query; house state for UI-only state is Context (see [[House-Style]] — v1's Zustand default is superseded for Dhruv's repos).
- No prop drilling past 2 levels — lift to a feature hook or context.
- Every data fetch handles loading, error (with retry), empty.
- Forms: react-hook-form + zod, inline field errors, disable submit while submitting, handle server validation errors per field.
- Accessibility baseline: semantic HTML, labels, real `<button>`, visible focus, sane contrast.
- Bundle awareness: lazy-load routes, import per-function from date-fns/lodash, check bundle size when adding a dep.
- Env: `import.meta.env`, validated once at startup (zod), fail fast if required vars are missing.

Related: [[Backend-and-Payments]], [[Testing-and-QA]], [[House-Style]], [[Projects/DeedDesk]], [[Projects/GetResumeScore]], [[Projects/GarbaPasses]].
