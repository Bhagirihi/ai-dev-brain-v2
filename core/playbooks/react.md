# Playbook — React.js (Vite + TypeScript)

## Stack defaults

- Vite + React + TypeScript strict. (If the project is Next.js, use nextjs.md instead.)
- State: Zustand for client state, TanStack Query for server state.
- Forms: react-hook-form + zod.
- Styling: Tailwind CSS. Component library only if the project already has one —
  don't introduce one mid-project.
- Testing: Vitest + React Testing Library. E2E: Playwright.

## Project structure

```
src/
├── app/ or pages/      ← routes (follow whatever the project already uses)
├── components/         ← shared UI
├── features/           ← feature folders: components, hooks, api colocated
├── lib/                ← api client, utils, constants
└── hooks/              ← shared hooks only
```

## Rules

1. **TypeScript strict, no `any`.** zod schemas at every API boundary.
2. **Colocate by feature.** A feature's components, hooks, and API calls live
   together in `features/<name>/`. Shared-only code goes in `components/`, `hooks/`, `lib/`.
3. **Server state ≠ client state.** Anything from an API goes through
   TanStack Query (caching, retries, invalidation free). Zustand is for UI
   state only (modals, wizards, selections).
4. **No prop drilling past 2 levels** — lift to a feature hook or context.
5. **Every data fetch handles:** loading, error (with retry), empty.
6. **Forms:** react-hook-form + zod schema, inline field errors, disable
   submit while submitting, handle server-side validation errors per field.
7. **Accessibility baseline:** semantic HTML, labels on inputs, buttons are
   `<button>`, focus visible, color contrast sane. It's cheap now, expensive later.
8. **Bundle awareness:** lazy-load routes (`React.lazy`), don't import all of
   lodash/date-fns — import the function. Check bundle size when adding a dep.
9. **Env config:** `import.meta.env`, validated once at startup (zod), fail
   fast with a clear message if required vars are missing.

## Sample: server state done right (rules 2–3)

```tsx
// features/classes/api.ts
import { z } from 'zod';
const ClassSchema = z.object({ id: z.string(), title: z.string(), seatsLeft: z.number() });
export type GymClass = z.infer<typeof ClassSchema>;

// features/classes/hooks.ts
import { useQuery } from '@tanstack/react-query';
export function useClasses(branchId: string) {
  return useQuery({
    queryKey: ['classes', branchId],
    queryFn: () => fetchJson(`/api/classes?branch=${branchId}`, z.array(ClassSchema)),
  });
}

// features/classes/ClassList.tsx — loading / error / empty, always
const { data, isLoading, isError, refetch } = useClasses(branchId);
if (isLoading) return <LoadingState />;
if (isError) return <ErrorState onRetry={() => refetch()} />;
if (!data?.length) return <EmptyState />;
return data.map((c) => <ClassRow key={c.id} cls={c} />);
```
