# Playbook — React Native (Expo + TypeScript)

## Stack defaults

- Expo SDK (managed workflow), TypeScript strict, Expo Router for navigation.
- State: Zustand for client state, TanStack Query for server state.
- Forms: react-hook-form + zod (validate with zodResolver).
- Styling: NativeWind (Tailwind) for new screens; StyleSheet where it exists already.
- Crash reporting: Sentry. Analytics: PostHog.
- OTA updates: EAS Update. Never ship a native change via OTA — OTA is JS only.
- E2E: Maestro for critical flows. Unit: Jest + React Native Testing Library.

## Project structure

```
app/                ← Expo Router screens (file-based routing)
components/         ← shared UI (Button, Input, Card… one file per component)
features/           ← feature folders (auth/, orders/, profile/) with their own
                      components, hooks, api files — colocate by feature
lib/                ← api client, storage, formatting, constants
hooks/              ← shared hooks only; feature hooks live in features/
assets/             ← images, fonts
```

## Rules

1. **TypeScript strict, no `any`.** Unknown data from APIs gets a zod schema
   at the boundary, then typed everywhere inside.
2. **No business logic in components.** Components render; hooks and `lib/`
   decide. A screen file over ~150 lines is a smell — extract.
3. **API layer:** one client in `lib/api.ts` (base URL, auth headers, error
   mapping). Screens never call `fetch` directly.
4. **Offline-first thinking:** every network call has a loading, error, and
   empty state. No blank screens, ever.
5. **Permissions:** request at point of use with a rationale string, handle
   denial gracefully. Never assume a permission is granted.
6. **Performance:** FlatList for lists (never `.map` a long list in a
   ScrollView), `React.memo` on heavy rows, images sized via `contentFit`,
   avoid inline object/function props in lists.
7. **Platform splits:** `*.ios.tsx` / `*.android.tsx` only when behavior truly
   differs. Prefer `Platform.select` for small differences.
8. **Secrets:** nothing sensitive in the JS bundle beyond what's unavoidable;
   API keys live in EAS secrets / env, never hardcoded.
9. **Every new screen:** loading state, error state, empty state — all three,
   before calling it done.
10. **Test what matters:** hook logic and lib functions get unit tests;
    critical user flows (login → core action → logout) get a Maestro flow.

## Sample: the api client (rules 1–3 in one place)

```ts
// lib/api.ts
import { z } from 'zod';

const baseUrl = process.env.EXPO_PUBLIC_API_URL; // validated at startup
if (!baseUrl) throw new Error('EXPO_PUBLIC_API_URL is not set');

async function request<T>(path: string, schema: z.ZodType<T>, init?: RequestInit): Promise<T> {
  const res = await fetch(`${baseUrl}${path}`, {
    ...init,
    headers: { 'Content-Type': 'application/json', ...init?.headers },
  });
  if (!res.ok) throw new ApiError(res.status, await res.text());
  return schema.parse(await res.json()); // zod at the boundary, typed inside
}

// features/auth/api.ts — screens import from here, never fetch directly
const SendOtpResponse = z.object({ success: z.boolean() });
export const sendOtp = (phone: string) =>
  request('/auth/send-otp', SendOtpResponse, { method: 'POST', body: JSON.stringify({ phone }) });
```
