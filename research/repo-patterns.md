# Repo patterns — research for AI Dev Brain v2 (senior upgrade)

Source: GitHub owner `Bhagirihi`, read-only fetches on 2026-11-04.
Method per repo: root listing + `package.json` (+ `app.json` / `app.config.js` /
`next.config.*` where present) + one directory listing where a pattern was
unclear. No file was written to any repo and nothing in
`~/workspace/ai-dev-brain/` (v1) was touched. Every claim below names its
repo, branch and file; anything not fetched this way is listed under
"Could NOT verify".

## Per-repo table

| Repo (branch used) | Type / stack | Key versions | Navigation | State | Backend / auth / payments | Styling | Testing / gates |
|---|---|---|---|---|---|---|---|
| Rasoi (`prod`) — `App/package.json`, `App/app.json`, `backend/rasoi_backend/package.json` | Expo RN app (`App/`, expo-router) + Next.js API/backend (`backend/rasoi_backend/`) | App: Expo ~54, RN 0.81.5, React 19.1. Backend: Next 16.2.9, React 19.2.4 | expo-router ~6.0.24 (file-based; `App/app/` has `(auth)`, `(tabs)`, `recipe/`; `typedRoutes: true` in `App/app.json`) | No state library in deps; `App/` has `context/` and `store/` dirs + AsyncStorage 2.2.0 — React Context + persisted local store, not Redux/Zustand | Supabase (`@supabase/supabase-js` ^2.108.1, app + backend) + React Native Firebase (app/auth/analytics/crashlytics ^24.1.1) + RevenueCat (`react-native-purchases` ^10.4.0) + AdMob (`react-native-google-mobile-ads` ^16.3.3) + Sentry RN ^8.14.0; backend push via `expo-server-sdk` ^4.0.0, `pg` ^8.16.0, `@supabase/ssr` ^0.12.0 | No NativeWind/Tailwind in app deps; `lucide-react-native`, `expo-linear-gradient`, Google fonts (DM Sans, Fraunces) | `qa:preflight`, `qa:smoke/auth/modules/device/full` device-QA scripts; `eas update` channels production/development/preview; backend `vitest` |
| shubh-muhurat (`main`) — `package.json`, `app.json` | Expo RN, offline-first, single `App.tsx` + `src/` | Expo ^58, RN 0.88.0, React 19.3, TypeScript ~6.0.3 | None in deps (no router/navigation lib); screens under `src/screens/` | None in deps; AsyncStorage 2.2.0 | Firebase **JS SDK** `firebase` ^13.1.0 only — no `@react-native-firebase/*`, no Supabase, no payments, no Sentry in deps | No icon/font lib in deps beyond Expo; `expo-linear-gradient`, `expo-location`; maroon/gold theme in `app.json` (`#5E1224`) | `typecheck` (`tsc --noEmit`) only; no test runner in scripts |
| DeedDesk (`v2`, NOT main) — `package.json`, `next.config.ts` | Next.js App Router web app (`app/` with `api/`, `dashboard/`, `documents/`, `templates/`, `team/`, `recycle-bin/`, etc.) | Next 16.3.7, React 19.2.8, TypeScript ^5 | Next.js App Router (no client nav lib) | None in deps (no Redux/Zustand) | Prisma `@prisma/client` ^5.22.0 (build runs `prisma generate`; `vitest`, `db:migrate` scripts) + custom auth: `jose` + `jsonwebtoken` + `bcryptjs` + `otplib` (2FA) + `qrcode`; docx pipeline: `docx`, `docxtemplater`, `docxtemplater`-adjacent `pizzip`/`jszip`, SuperDoc (`superdoc`, `@superdoc-dev/react`); Sentry Next.js ^10.27.0; `nodemailer`. **No `@supabase/*` dep in this package.json** | Tailwind CSS v4 (`tailwindcss` ^4 + `@tailwindcss/postcss` ^4) + `lucide-react` | `vitest run`; security headers in `next.config.ts` (X-Frame-Options DENY, nosniff, strict-origin referrer, camera/mic/geolocation disabled) |
| getresumescore (`main`) — `package.json`, `next.config.ts` | Next.js App Router web app (`src/app/`, `src/components/`, `src/lib/`, `src/contexts/`, `middleware.ts`) | Next ^15.3.4, React ^19.1.0, TypeScript ^5.8.3 | Next.js App Router | `src/contexts/` (React Context); no state library in deps | Firebase JS SDK `firebase` ^12.15.0 + `firebase-admin` ^14.2.0 (Firestore/Storage rules in repo) + Razorpay `razorpay` ^2.9.6 + OpenAI `openai` ^6.45.0; PDF: `pdf-parse`, `mammoth`, `jspdf`, `@napi-rs/canvas`. **No Supabase, no Stripe in deps** | Tailwind v4 + `lucide-react`, `clsx` | `vitest` + Playwright ^1.61.1; `next lint` |
| smart-habit-planner (`main`) — `package.json`, `app.json` | Expo RN, single `App.tsx` + `src/` (`screens/`, `components/`, `widgets/`, `theme.ts`, `streak.ts`, `supabase.ts`, `firebase.ts`, `revenuecat.ts`, `navigation.ts`) | Expo ~58.0.21, RN 0.88.0, React 19.3, TypeScript ~6.0.3 | No navigation lib in deps; a hand-rolled `src/navigation.ts` + `screens/` (mechanism not read — see "Could NOT verify") | None in deps; AsyncStorage 2.2.0 | Supabase (`@supabase/supabase-js` ^2.118.0) + React Native Firebase app/analytics/crashlytics ^27.1.0 + RevenueCat (`react-native-purchases` ^11.0.0) + `expo-auth-session`, `expo-widgets`, `expo-notifications` | `theme.ts`, `@expo/ui` ~58.0.25; no icon lib in deps | `typecheck` only; no test runner in scripts |
| midnight-countdown (`main`) — `package.json`, `app.json` | Expo RN, local-only ("A Day Away", `com.adayaway.app`), `App.tsx` + `src/` (`components/`, `lib/`, `widgets/`) | Expo ~58.0.22, RN 0.88.1, React 19.3, TypeScript ~6.0.3 | No navigation lib in deps (mechanism not read — see "Could NOT verify") | None in deps; AsyncStorage 2.2.0 | **No backend, auth, payments or analytics dep at all** — local-only. Device APIs: `expo-calendar`, `expo-contacts`, `expo-image-picker`, `expo-local-authentication`, `expo-notifications`, `expo-sharing`, `expo-widgets` (4 widgets in `app.json`: Small/Medium/Large/Next-up), `react-native-view-shot` | Google fonts (JetBrains Mono, Plus Jakarta Sans, Space Grotesk), `@expo/ui`, `@expo/vector-icons`; dark theme (`#0F0F11`) | No typecheck, lint or test script — only `start`/`android`/`ios`/`web` |
| GarbaPasses (`main`) — `package.json`, `next.config.js` | Next.js web app (`app/`, `components/`, `lib/data.js` only) | Next ^14.2.35, React 18.3.1 | Next.js App Router (version 14, not 15/16) | None in deps | **No auth, DB, payments or analytics dep at all** in `package.json` (only `next`, `react`, `react-dom`) | No Tailwind, no icon lib, no CSS framework dep in `package.json` | `next lint` only; no test runner |
| Trivense (`main`) — `package.json`, `app.config.js` | Expo RN (`index.js` + `src/` with `screens/`, `services/`, `context/`, `config/`, `theme/`, `locales/`, `fetcher/`) | Expo ~54.0.35, RN 0.81.5, React 19.1, TypeScript ~5.9.2 | React Navigation 7 (`@react-navigation/native` ^7.1.6 + native-stack/stack) — **not** expo-router | `src/context/` (React Context); no state library in deps; AsyncStorage 2.2.0 | Supabase (`@supabase/supabase-js` ^2.50.0) + Google Sign-In (`@react-native-google-signin/google-signin` ^13.3.1) + `expo-auth-session` + RevenueCat ^10.4.0 + AdMob ^16.3.4 + Sentry RN ~7.2.0; **no Firebase dep in `package.json`** (despite a `firebase/` dir and `googleServicesFile` in `app.config.js`) | Google fonts (Inter, Manrope) + bundled TTFs via `expo-font` in `app.config.js`; `src/theme/`; no icon lib in deps | Jest 29 + `jest-expo` + Testing Library, Maestro stability scripts, device-QA scripts, `qa:native-imports` script; `expo-dev-client` in devDeps |

## Dhruv's house style (merged — what a senior brain should default to)

### Defaults supported by ≥2 repos
- **TypeScript everywhere, strict-ish, with a gate script where one exists.**
  Every repo except GarbaPasses (plain `jsconfig.json`, `lib/data.js`) is
  TypeScript. Do not scaffold a JS-first project for him.
- **React 19 + Expo SDK split — check the project's SDK before writing code.**
  SDK 58 / RN 0.88 / React 19.3 / TS ~6.0.3: shubh-muhurat, smart-habit-planner,
  midnight-countdown. SDK 54 / RN 0.81.5 / React 19.1 / TS 5.9.2: Rasoi, Trivense.
  Expo package tilde versions, `expo-router` vs React Navigation, and
  `expo-notifications` major versions all move with the SDK — copy the
  target project's versions, never a remembered "latest".
- **Navigation is per-project, not house-wide.** File-based expo-router
  (Rasoi, typed routes on), React Navigation 7 (Trivense), no navigation
  library at all (shubh-muhurat, smart-habit-planner, midnight-countdown),
  Next.js App Router (all three full Next apps). A senior brain asks/checks
  which one the project already uses before adding screens.
- **State = React Context + AsyncStorage, not Redux/Zustand.**
  No repo in this sweep lists a state-management library. Rasoi has
  `context/` + `store/` dirs, Trivense `context/`, getresumescore
  `contexts/`. Default to Context + persisted local state; introduce a
  store library only with a stated reason.
- **Backend is Supabase-first for mobile, Prisma or Firebase for web —
  never assume one stack fits all.** Supabase JS SDK: Rasoi, smart-habit-planner,
  Trivense. Prisma + custom JWT/2FA: DeedDesk v2. Firebase (JS SDK or Admin):
  getresumescore, shubh-muhurat. No Supabase dep in DeedDesk v2 or
  getresumescore `package.json`.
- **Payments = RevenueCat on mobile, Razorpay on web. Stripe appears nowhere.**
  `react-native-purchases`: Rasoi ^10.4, Trivense ^10.4, smart-habit-planner
  ^11.0. Razorpay: getresumescore only. Do not default a new app to Stripe.
- **Ads = AdMob via `react-native-google-mobile-ads` (Rasoi, Trivense),
  never a web ad tag in a mobile app.** Rasoi's `app.json` carries the AdMob
  plugin config and real app IDs; AdMob work belongs in the native config,
  not in JS alone.
- **Notifications = `expo-notifications` + (for Rasoi) server push via
  `expo-server-sdk` in the Next backend.** Present in Rasoi, Trivense,
  smart-habit-planner, midnight-countdown; absent from shubh-muhurat.
  Rasoi `app.json` sets `updates.checkAutomatically: "NEVER"` while
  shubh-muhurat uses `ON_LOAD` — OTA behaviour is per-project, check
  `app.json`/`eas.json` before telling the user an update "should arrive".
- **Web styling = Tailwind v4 (`@tailwindcss/postcss`) + lucide icons;
  mobile styling = StyleSheet/theme files + Expo fonts, NOT NativeWind.**
  Tailwind v4: DeedDesk, getresumescore, Rasoi backend. No RN repo lists
  NativeWind or Tailwind. Mobile fonts come from `@expo-google-fonts/*`
  and/or bundled TTFs via `expo-font` (Trivense `app.config.js` lists its
  Inter/Manrope/Poppins TTFs explicitly).
- **Portrait-only mobile apps, explicit permission copy in config.**
  `orientation: "portrait"` in Rasoi, shubh-muhurat, smart-habit-planner,
  midnight-countdown, Trivense configs. Location/notification/camera copy
  is written per-plugin in `app.json`/`app.config.js` (e.g. Rasoi's
  "uses your city" wording, Trivense's receipt-photo wording) — reuse the
  project's existing wording, don't invent generic permission text.
- **Delivery discipline is real but uneven — the senior brain should add
  gates, not assume them.** Strong: Trivense (Jest + Maestro + device QA +
  `qa:native-imports`), Rasoi (device-QA scripts + EAS channels),
  DeedDesk (Vitest + `prisma generate` in build), getresumescore
  (Vitest + Playwright). Thin: shubh-muhurat and smart-habit-planner
  (typecheck only), midnight-countdown (no gate script at all),
  GarbaPasses (`next lint` only).
- **EAS + Play pipeline is the norm for shipped mobile apps.**
  `eas.json` in Rasoi and Trivense; EAS project IDs in Rasoi and
  shubh-muhurat `app.json`; Rasoi `App/` even commits an `android/`
  directory (prebuild output) and Trivense keeps `expo-dev-client` in
  devDeps. "Just run it in Expo Go" is not the house pipeline.

### What the senior brain should NOT default to (v1 generic-playbook traps)
- **Do NOT default Firebase to React Native Firebase.** Shubh-muhurat
  deliberately uses the Firebase **JS SDK** (`firebase` ^13.1.0) with no
  RNFB at all (`shubh-muhurat@main package.json`) — the JS-SDK switch is
  the whole point of that repo's current shape. Rasoi and
  smart-habit-planner do use RNFB, so the choice is per-project, and the
  brain must read `package.json` first instead of picking one globally.
  (The same split applies to Analytics: Rasoi/Smart use RNFB Analytics;
  shubh-muhurat has no Analytics dep.)
- **Do NOT assume a native module works in Expo Go.** Rasoi, Trivense and
  smart-habit-planner all depend on native modules Expo Go does not ship
  (RNFB, `react-native-google-mobile-ads`, `react-native-purchases`,
  Google Sign-In, `lottie-react-native` in Rasoi). For those apps the
  correct test target is a dev build / EAS build, never Expo Go. The
  exception that proves the rule is shubh-muhurat (JS SDK only) — and
  even it has a native widget plugin (`plugins/withWidget.js`) that needs
  prebuild, so "Expo Go-safe" still needs a per-feature check.
- **Do NOT assume Next.js 16 / React 19 / Tailwind for a web scaffold.**
  GarbaPasses is Next 14.2.35 + React 18.3.1 with no Tailwind and no
  backend deps (`GarbaPasses@main package.json`); getresumescore is
  Next 15.3.4. A v1-style "Next.js 16 standards" playbook applied blindly
  would mis-scaffold both.
- **Do NOT assume Supabase PostgREST sees every schema.** This sweep
  could NOT confirm any schema-header code inside the Rasoi repo itself:
  GitHub code search on `Bhagirihi/Rasoi` returned 0 hits for both
  `Accept-Profile` and `Content-Profile` (2026-11-04). The non-public
  `rasoi` schema header pattern therefore lives outside the repo code
  fetched here (e.g. in a local helper), so the brain must not claim the
  app's own code sets it, and must check the actual client code before
  diagnosing a "missing table" as a missing migration.
- **Do NOT assume a repo's description equals its `package.json`.**
  Trivense has a `firebase/` dir and `googleServicesFile` in
  `app.config.js` but no Firebase dep in `package.json`; Rasoi's backend
  scripts reference `prisma/seed.ts` (`db:seed`, `db:setup`) but its
  `package.json` lists no Prisma dependency; GarbaPasses' repo description
  mentions a ₹29 WhatsApp connect fee but its `package.json` has no
  payment, auth or DB dependency. Read deps before repeating descriptions.
- **Do NOT treat DeedDesk `main` as the live branch.** This sweep used
  `v2` as instructed; `main` was not fetched and must not be quoted as
  the deployed state.
- **Do NOT default mobile auth to "just use Firebase Auth".**
  House reality: Supabase Auth (Rasoi, Trivense, Smart), RNFB Auth
  (Rasoi), Google Sign-In native (Trivense), `expo-auth-session`
  (Smart, Trivense), custom JWT + TOTP 2FA (DeedDesk). Pick from the
  project's existing auth, don't re-litigate it per feature.

## Repo-specific gotchas worth encoding in GOTCHAS.md

- **Rasoi (`prod`):** Two codebases in one repo — `App/` (Expo 54) and
  `backend/rasoi_backend/` (Next 16.2.9). Never edit one assuming the
  other's SDK/versions. `App/app.json`: OTA `checkAutomatically: NEVER`
  (updates are pushed, not auto-fetched) and the Android package is
  `com.bhagihiri.rasoiapp` (note the spelling). Backend `db:*` scripts
  reference `prisma/seed.ts` with no Prisma dep in `package.json` —
  verify before running/copying them.
- **shubh-muhurat (`main`):** Android package `in.shubhmuhurat.app`
  (`app.json`) starts with `in.`, a Kotlin hard keyword — any hand-written
  Kotlin (e.g. under `plugins/widget/`) must use the backticked form or
  the build fails at the package line; Expo-generated Kotlin already
  escapes it. JS SDK only: adding any RNFB import reintroduces the
  Expo Go crash the JS-SDK switch removed. Widget = custom config plugin
  (`plugins/withWidget.js`), needs prebuild — not an Expo Go feature.
- **DeedDesk (`v2`):** Work on `v2` only. Build = `prisma generate &&
  next build` — a plain `next build` without generate is not the house
  build. Sentry configs are committed (`sentry.*.config.ts`,
  `instrumentation*.ts`) but the DSN lives in env, not in the repo.
  Security headers are set in `next.config.ts`; HSTS is deliberately
  left to nginx (comment in the file) — don't "fix" it in Next config.
- **getresumescore (`main`):** Root listing contains `rzp-key.csv` —
  treat as a standing security flag: a committed payments-key file must
  be rotated/revoked, not just deleted (deletion alone does not revoke
  a key already in git history). `next.config.ts` pins several packages
  as `serverExternalPackages` (pdf-parse, canvas, firebase-admin,
  jwks-rsa, jose) — server-route changes that touch PDF/resume import
  must respect that list or the build breaks.
- **smart-habit-planner (`main`):** RNFB is ^27.1.0 here vs ^24.1.1 in
  Rasoi — do not copy Firebase version pins between repos. RevenueCat
  is ^11.0.0 here vs ^10.4.0 in Rasoi/Trivense. No test runner: a senior
  brain must add gates rather than report "tests pass".
- **midnight-countdown (`main`):** Repo name ≠ product name ≠ package:
  repo `midnight-countdown`, display name "A Day Away", package
  `com.adayaway.app`, npm name `a-day-away`. Local-only by design — do
  not propose a backend, auth or paywall as if one exists, and do not
  present its subscription UI as wired (no purchases dep). No gate
  scripts at all.
- **GarbaPasses (`main`):** Minimal on purpose — Next 14, React 18, no
  deps beyond Next/React. Any "add auth/payments/DB" proposal is a new
  stack decision, not an extension of an existing one. `lib/data.js`
  is the only lib file; there is no API layer in the listing.
- **Trivense (`main`):** React Navigation 7 + Supabase + Google Sign-In
  native + AdMob + Purchases + Jest/Maestro — the most "full-stack
  native" repo, and the one whose `qa:native-imports` script exists
  precisely because native imports break Expo Go. Its `push:github`
  script pushes to a *different* repo name (`moneyexpensemobile`) —
  never run it blindly. `app.config.js` reads AdMob/Sentry IDs from env
  with test-ID fallbacks — don't ship the fallbacks as production config.

## Could NOT verify (from this sweep alone — do not encode as fact)

- Whether Rasoi `prod` is the repo's default branch (used per task
  instruction; only `prod` was fetched). DeedDesk `main` contents
  (deliberately not fetched — `v2` is the deployed branch per task).
- Navigation mechanism in smart-habit-planner (`src/navigation.ts`)
  and midnight-countdown (no navigation dep in either `package.json`);
  state details beyond "no state library in deps" (Context shape,
  AsyncStorage keys) — no source files under `src/` were read.
- Supabase schema-header code: code search on `Bhagirihi/Rasoi`
  returned 0 hits for `Accept-Profile` / `Content-Profile`; the pattern
  was not found in repo code this sweep.
- Whether any repo's tests actually pass, or whether EAS/Play builds
  are currently green — no builds, test runs or CI logs were fetched.
- GarbaPasses' WhatsApp connect-fee flow, Trivense's Firebase setup
  (no Firebase dep despite `firebase/` dir + `googleServicesFile`),
  and Rasoi backend's Prisma seed scripts — descriptions/scripts only,
  underlying code not read.
- Anything about repos not in the task list, private-repo access beyond
  these 8 (all 8 were accessible), and any file not named above.
