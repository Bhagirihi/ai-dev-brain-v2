# Playbook — Next.js 16 (App Router + TypeScript)

## Stack defaults

- Next.js 16, App Router, TypeScript strict.
- Data: Server Components fetch on the server by default; TanStack Query only
  for genuinely interactive client-side data.
- Mutations: Server Actions (with zod validation inside the action).
- Auth: Auth.js or Supabase Auth — whichever the project uses; never roll your own.
- DB: PostgreSQL via Prisma or Drizzle (project's existing choice wins).
- Styling: Tailwind CSS.
- Testing: Vitest (unit), Playwright (e2e).

## Project structure

```
app/
├── (marketing)/        ← public pages
├── (app)/              ← authenticated area
├── api/                ← Route Handlers (only where Server Actions don't fit:
│                         webhooks, streaming, third-party callbacks)
├── actions/            ← Server Actions, one file per domain
components/             ← shared UI
features/               ← feature folders colocated
lib/                    ← db client, auth helpers, utils
```

## Rules

1. **Server first.** Default to Server Components. Add `"use client"` only when
   you need interactivity, and push it as deep as possible (a client island,
   not a client page).
2. **Never fetch in client components what a Server Component can fetch.**
   No `useEffect` data fetching on mount — that's what RSC is for.
3. **Server Actions:** validate inputs with zod **inside** the action, check
   auth **inside** the action, return typed results. Every action is an
   untrusted boundary — the client can call it with anything.
4. **Route Handlers** are for webhooks/external callbacks, not for CRUD your
   own UI could do via Server Actions.
5. **Auth checks are server-side.** Middleware for route protection, action-level
   checks for data access. Never rely on hiding a link in the UI.
6. **Caching:** understand `fetch` caching, `revalidatePath`/`revalidateTag`
   after mutations. Stale-data bugs come from guessing here — read the docs
   for the exact Next version in use.
7. **Metadata:** every route gets `metadata` (title at minimum). It's free SEO.
8. **Env:** validate with zod at startup; server-only secrets never carry a
   `NEXT_PUBLIC_` prefix. If it's public, assume the whole internet sees it.
9. **Error UX:** `error.tsx` and `loading.tsx` per route group, `not-found.tsx`
   where it matters. No white screens, no raw stack traces to users.
10. **Production build is a QA gate** (`next build` clean) — build warnings
    about prerendering are bugs, not noise.

## Sample: a Server Action done right (rules 3 + 5)

```ts
// app/actions/book-class.ts
'use server';
import { z } from 'zod';
import { requireUser } from '@/lib/auth';   // throws if not logged in
import { db } from '@/lib/db';
import { revalidatePath } from 'next/cache';

const BookClassInput = z.object({ classId: z.string().uuid() });

export async function bookClass(raw: unknown) {
  const user = await requireUser();                    // auth INSIDE the action
  const { classId } = BookClassInput.parse(raw);       // zod INSIDE the action
  const booking = await db.booking.create({            // never trust the client
    data: { classId, userId: user.id },
  });
  revalidatePath('/classes');                          // stale data is a bug
  return { ok: true as const, bookingId: booking.id };
}
```
