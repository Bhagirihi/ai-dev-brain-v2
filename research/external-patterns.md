# External patterns — research for AI Dev Brain v2 (senior upgrade)

Companion file: `~/workspace/ai-dev-brain-v2/research/repo-patterns.md`
(Dhruv's own 8 repos, read first). This file fills the gaps those repos do
NOT cover. It is research only: nothing in `~/workspace/ai-dev-brain/` (v1)
was touched and nothing was written to any GitHub repo.

Date checked: 2026-11-04. Every entry gives source + URL + verdict.
Verdicts are for Dhruv's stack only:

- **Adopt** — encode in the v2 brain as a default rule.
- **Adopt-with-caution** — encode, but only under the stated condition.
- **Do-not-adopt** — do not copy into Dhruv's projects; the reason is given.

## Important snapshot note

`repo-patterns.md` records Rasoi `prod` as Expo ~54 / RN 0.81.5. Parent
context received during this sweep says a Rasoi SDK 58 port was merged on
the evening of 2026-11-04 (PR #7, merge 718ee558). That merge was NOT
re-verified against the live `prod` tree in this sweep, so do NOT encode
"Rasoi is SDK 58" in the v2 kit until `App/package.json` on `prod` is
re-fetched. The SDK-split rule in §1 below is exactly why: never copy a
version across repos, or across time, without re-reading `package.json`.

## Gap map — what Dhruv's repos do not teach

From `repo-patterns.md`: no surfaced `package.json` lists FlashList,
Reanimated, or MMKV; three repos have typecheck-only or no gates at all
(shubh-muhurat, smart-habit-planner, midnight-countdown); navigation,
auth, and SDK versions are per-project, not house-wide; and the v1
playbook's generic defaults (Zustand, Stripe, NativeWind, Next 16
everywhere, RNFB everywhere) are contradicted by the repos. External
sources below are therefore used for *technique and pitfalls*, never to
override a house default that repo evidence already settles.

---

## 1. Expo SDK 58 + React Native 0.88

### 1a. New Architecture is no longer optional

- Source: Expo SDK 58 summary (secondary) —
  https://medium.com/@onix_react/whats-new-in-expo-sdk-58-803fd0e57e34
- Senior rule: SDK 58 ships RN 0.88 / React 19.3; the New Architecture
  (Fabric + TurboModules) has been always-on since SDK 55 and cannot be
  disabled. RN 0.88 also moves events to the W3C `EventTarget` model and
  adds `ArrayBuffer` support in Java TurboModules (no base64/number-array
  encoding for binary data). Node 22.13+ / 24.3+ / 26+ is required for
  tooling. Deep imports from `react-native/Libraries/*` are type errors
  under the strict TypeScript API introduced in 0.87.
- **Adopt.** For a new native module, write it against Fabric /
  TurboModules (Expo Modules 2.0, plain annotated Swift/Kotlin classes,
  is in beta — see §1e). For existing SDK 54 repos, do NOT assume New
  Architecture behaviour matches SDK 58 until that repo's SDK is checked.

### 1b. EAS Update is JS-only; runtimeVersion is the compatibility gate

- Source: Expo docs, EAS Update introduction —
  https://docs.expo.dev/eas-update/introduction/
- Senior rule: EAS Update delivers JS, styling, and assets only. A native
  change — new/upgraded native module, config plugin, permission,
  entitlement, or native code — needs a new binary and a new runtime
  version. An update applies only when platform AND runtimeVersion match
  the installed build exactly. The classic failure is publishing JS that
  calls a native module that does not exist in the old binary, which
  crashes on launch. Prefer the `fingerprint` runtime-version policy
  over a hardcoded version that can drift from the binary; a rollback is
  a republish of the last known-good update.
- **Adopt.** With Dhruv-specific caution: Rasoi sets
  `updates.checkAutomatically: "NEVER"` while shubh-muhurat uses
  `ON_LOAD` (`repo-patterns.md`) — OTA behaviour is per-project, so the
  brain must read `app.json`/`eas.json` before telling Dhruv an update
  "should arrive", and must record the channel → branch → runtime map
  per project.

### 1c. Expo Go has a fixed native set; production apps use a dev build

- Source: Expo docs, development builds FAQ —
  https://docs.expo.dev/develop/development-builds/faq/
- Senior rule: Expo Go is a prebuilt playground app with a fixed set of
  native libraries. JS for a library outside that set still loads, then
  errors the instant it calls the missing native code — a runtime crash
  on first use, easily mistaken for an app bug. A development build
  (`expo-dev-client`) is the project's own debug binary with exactly its
  native modules, and is required for custom native code, config
  plugins, push-notification testing, app/universal links, and icon /
  name / splash changes.
- **Adopt.** This is already Dhruv's lived lesson (RNFB / Purchases /
  AdMob / Google Sign-In do not run in Expo Go; shubh-muhurat's JS-SDK
  switch exists for this reason). The brain must name the test target
  (dev build / EAS build, never Expo Go) whenever a feature touches a
  native module.

### 1d. Expo Router is versioned with the SDK; navigation stays per-project

- Source: SDK 58 summary, §1a above; Rasoi's typed-routes setup in
  `repo-patterns.md`.
- Senior rule: Expo Router versions track the SDK (58.x on SDK 58) and
  its core (including data loaders and native tabs) is stable in SDK 58.
  That does not make it the house choice: Trivense uses React Navigation
  7, and three Dhruv apps use no navigation library at all.
- **Adopt-with-caution.** Use Expo Router only where the project already
  uses it (Rasoi); never migrate a working React Navigation or
  hand-rolled navigation setup to Expo Router as a side effect of a
  feature.

### 1e. Widgets and config plugins: prebuild, never hand-edited native folders

- Source: SDK 58 summary, §1a above (expo-widgets gains an Android
  implementation running its own JS bundle on a dedicated Hermes
  runtime); Dhruv's own `plugins/withWidget.js` in shubh-muhurat and
  `expo-widgets` in smart-habit-planner / midnight-countdown
  (`repo-patterns.md`).
- Senior rule: Native configuration is declared in JS (config plugins)
  and generated with prebuild. Hand-editing `android/` or `ios/` is
  overwritten by the next prebuild. A widget is native surface + its own
  runtime, not a JS screen, so it needs a prebuild + device build to
  test — never Expo Go.
- **Adopt-with-caution.** Reuse the project's existing plugin and
  wording. Watch the known Dhruv gotcha: `in.shubhmuhurat.app` starts
  with `in.`, a Kotlin hard keyword, so hand-written Kotlin must use
  the backticked package form.

---

## 2. React Native performance

### 2a. Lists: FlatList discipline first, FlashList only for long/complex lists

- Source: React Native performance reference (secondary, citing
  reactnative.dev) —
  https://github.com/wrsilva/reis-mobile/blob/HEAD/skills/mobile-performance/references/react-native.md
- Senior rule: FlatList/SectionList are virtualized but still render
  through React. Stable `keyExtractor`, `React.memo` rows, stable
  callbacks (no inline object/function props in rows), and
  `getItemLayout` for fixed-height rows matter more than any library
  swap. Tune `windowSize`, `initialNumToRender`, and
  `maxToRenderPerBatch` as a first-paint vs blank-area trade-off. Never
  `.map` a long list inside a ScrollView. For very large or complex
  feeds, a recycling list (FlashList) beats mount/unmount.
- **Adopt** for the FlatList discipline. **Adopt-with-caution** for
  FlashList: introduce it per-list only when a measured list is slow,
  with an estimated item size; do not rewrite every FlatList in a repo
  that currently ships none (see §6, Shopify/flash-list).

### 2b. Animations on the UI thread, not in React state

- Source: performance reference, §2a above; 2026 performance summary —
  https://www.shipnative.dev/blog/react-native-performance-10-fixes-2026
- Senior rule: Per-frame state (gestures, text input, animation values)
  must not live in React state. Use `Animated` with
  `useNativeDriver: true` for simple animations, or Reanimated shared
  values / worklets (UI thread) for gesture-driven work. Reanimated 4
  requires the New Architecture; Reanimated 3 is no longer actively
  maintained (per the secondary sources — re-verify the major version
  against the target SDK before installing).
- **Adopt-with-caution.** Do not add Reanimated to a Dhruv app for a
  simple fade/slide that the native driver already handles, and never
  install a Reanimated major without checking SDK / New Architecture
  compatibility for that exact project.

### 2c. Startup and memory: measure on a release build on a real device

- Source: performance reference, §2a above; performance summary, §2b above.
- Senior rule: Hermes (default since RN 0.70; Hermes v1 in recent
  releases) precompiles JS to bytecode, removing parse time at launch.
  Dev/Metro numbers are not shipped numbers — measure time-to-first-
  render on a release build, preferably a low-end Android device.
  Shrink pre-first-screen work: lazy-load screens and heavy modules,
  defer SDK initialisation, avoid large synchronous storage reads at
  startup, and remove stray `console.log` in tight loops. TurboModules
  load lazily on first use, so an imported-but-unused module no longer
  costs startup the way the old bridge did.
- **Adopt.** This directly supports Dhruv's house pipeline (EAS/dev
  builds, not Expo Go) and his thin-gate repos, which currently have no
  startup measurement at all.

### 2d. MMKV is faster — and still not the house default

- Source: performance summary, §2b above (claims ~30x vs AsyncStorage
  and synchronous reads).
- Senior rule: MMKV's speed is real, but it is a native module (dev
  build required, Expo Go breaks), and synchronous reads tempt code to
  block the JS thread at startup — the opposite of §2c if misused.
- **Do-not-adopt as a default.** Dhruv's house storage is AsyncStorage
  + Context in every mobile repo. Adopt MMKV only for a measured
  storage bottleneck, in one project, with a stated reason in
  `DECISIONS.md` — never as a blanket migration.

---

## 3. React 19 + Next.js 15/16

### 3a. Server Components by default; push 'use client' to the leaf

- Source: Next.js App Router skill (secondary, citing nextjs.org) —
  https://github.com/srikanthkakumanu/skills-catalog/blob/HEAD/skills/front-end/nextjs-app-router/SKILL.md
- Senior rule: Every component under `app/` is a Server Component unless
  it opts in with `'use client'`. The directive marks a module boundary:
  that file and everything it imports becomes client code, and props
  crossing the boundary must be serializable (no ordinary functions;
  Server Functions and JSX/children are the exceptions). Server
  Components send no JS to the browser and can read the database/files
  directly. Do not fetch in a client component with `useEffect` on mount
  what a Server Component can fetch.
- **Adopt** for Next.js App Router projects (DeedDesk, getresumescore,
  Rasoi backend). **Do-not-adopt** as a pattern for React Native — RSC
  does not apply there.

### 3b. Next.js 16 caching is opt-in and explicit — this is the breaking mental model

- Source: Next.js 16 overview —
  https://blog.nashtechglobal.com/next-js-16-whats-new-what-changed-and-why-it-matters/
  and Next.js 15/16 SaaS patterns —
  https://www.duskolicanin.com/blog/nextjs-15-app-router-saas-patterns-2026
- Senior rule: In Next.js 16, everything is dynamic by default. Caching
  is enabled only with Cache Components (`cacheComponents: true` in
  `next.config.ts`) plus `"use cache"` on a function/component, a
  `cacheLife` profile, and `cacheTag` for invalidation. Invalidation
  APIs differ in semantics: `revalidateTag(tag, profile)` is
  stale-while-revalidate; `updateTag(tag)` (Server Actions only) gives
  read-your-writes; `refresh()` (Server Actions only) refreshes
  uncached data. Since Next.js 15, `fetch` and GET Route Handlers are
  uncached by default. Never call `fetch` with implicit caching intent
  — state it every time.
- **Adopt-with-caution.** Applies to DeedDesk (Next 16.3.7) and the
  Rasoi backend (Next 16.2.9) only after checking whether
  `cacheComponents` is actually enabled in that project.
  **Do-not-adopt** for GarbaPasses (Next 14.2.35) or getresumescore
  (Next 15.3.4) — `"use cache"` code pasted into those versions is
  wrong, not merely unused.

### 3c. Server Actions: auth and validation inside every action; Route Handlers only for machines

- Source: App Router skill, §3a above; SaaS patterns, §3b above.
- Senior rule: A Server Function is a POST endpoint on the route where
  it is used, reachable by direct POST — not a private call. Re-check
  authentication and authorization inside every action, validate inputs
  with zod inside the action, and never trust client-supplied data.
  Use a Server Action for a form/button inside your own UI; use a Route
  Handler when a machine, another company, or a mobile client calls an
  endpoint that needs a stable HTTP contract (webhooks, third-party
  callbacks, streaming). Server Actions dispatch one at a time per
  client in current implementations — parallel reads belong in Server
  Components, not chained actions.
- **Adopt.** This matches the v1 Next.js playbook and strengthens it
  with the "every action is an untrusted boundary" rule, which matters
  for DeedDesk's custom JWT/2FA and Rasoi's backend.

### 3d. Metadata / SEO is free on web, irrelevant on mobile

- Source: App Router skill, §3a above (generateMetadata, loading /
  error boundaries per route segment).
- Senior rule: Every web route gets metadata (title at minimum),
  `loading.tsx` / `error.tsx` per route group, and `not-found.tsx`
  where it matters. No white screens, no raw stack traces to users.
- **Adopt** for web only. **Do-not-adopt** as a mobile checklist item.

---

## 4. TypeScript strict, testing, CI/QA gates

### 4a. Strict is the floor; noUncheckedIndexedAccess and exactOptionalPropertyTypes are the senior layer

- Source: TypeScript best-practices skill (secondary, citing the
  official handbook / TSConfig reference) —
  https://github.com/penalverbj/claudeskills/blob/HEAD/typescript-best-practices/SKILL.md
- Senior rule: `"strict": true` is non-negotiable. Add
  `noUncheckedIndexedAccess` (index access returns `T | undefined`,
  so out-of-bounds access cannot silently type as present) and
  `exactOptionalPropertyTypes` (`prop?: T` means the key is absent, not
  `undefined`). Prefer `unknown` over `any` for unsafe boundary data,
  discriminated unions over loose optional fields, and `satisfies`
  where inference must be preserved.
- **Adopt** for new code and new projects. **Adopt-with-caution** for
  existing repos: flipping these flags on a production branch in one PR
  will surface a large error list (and GarbaPasses is plain JS, not TS
  at all). Migrate incrementally, file by file, with typecheck green at
  each step.

### 4b. Testing pyramid: unit + component on device-independent logic, Maestro for real flows

- Source: Maestro reference (secondary, citing docs.maestro.dev and
  docs.expo.dev EAS Workflows) —
  https://github.com/lukedj78/dev-flow/blob/HEAD/rn-write-tests/references/maestro.md
  and Expo ecosystem reference —
  https://github.com/cmdr-chara/chara-toolkit/blob/HEAD/skills/expo-react-native-builder/references/expo-react-native-ecosystem-2026-07-17.md
- Senior rule: Jest + React Native Testing Library for hook/lib logic
  and user-observable component behaviour (not implementation details).
  Maestro (YAML, black-box, no app instrumentation, drives the real
  binary on a real device/simulator, maps React Native `testID` to its
  `id` selector) for critical user journeys: login → core action →
  logout, plus one unhappy path. E2E is slower and higher-maintenance
  than unit tests, so reserve it for important flows. For web:
  Vitest (unit) + Playwright (real browsers, screenshots) for the same
  critical flows.
- **Adopt.** Maestro fits Dhruv's house (Trivense and Rasoi already
  have Maestro/device-QA scripts; the thin-gate repos have none, which
  is the gap to close). Text selectors in Maestro are brittle — they
  break on copy edits and on a second locale — so prefer `testID`.

### 4c. Detox is powerful, but verify before adopting for Expo SDK 58

- Source: ecosystem reference, §4b above.
- Senior rule: Detox is gray-box (deep synchronisation/control) and
  historically the React Native E2E standard, but its Expo support is
  community-driven, and the secondary source only verifies Detox
  compatibility up to RN 0.77–0.84, with EAS Workflows' Maestro job
  type marked alpha in Expo's docs at that check.
- **Adopt-with-caution.** Do not add a second E2E stack to a project
  that already has Maestro flows. If Detox is ever proposed, the brain
  must first verify current Detox compatibility against the project's
  exact RN version (0.88) and New Architecture status — this sweep did
  NOT verify it (see "Could NOT verify").

### 4d. QA gates: five gates, release build, real device — no overrides

- Source: v1 pipeline (typecheck, lint, unit/integration, production
  build, E2E smoke) + performance reference, §2c above (release build
  on a physical device, not Metro dev).
- Senior rule: A chunk is done only when typecheck, lint, unit tests,
  production build, and E2E smoke on the chunk's happy + one unhappy
  path are all green. A red gate is fixed or escalated, never
  overridden. For mobile, the build under test is a release/dev build
  on a device; for web, `next build` clean (prerender warnings are bugs,
  not noise). Sentry release health (crash-free rate) is a release
  gate, not a post-launch curiosity — see §5d.
- **Adopt.** This is the single biggest upgrade for shubh-muhurat,
  smart-habit-planner, midnight-countdown, and GarbaPasses, which
  currently have typecheck-only, lint-only, or no gates.

---

## 5. Supabase, RevenueCat, Razorpay, Sentry — senior pitfalls

### 5a. Supabase: RLS on every table, policies per operation, JWT not payload

- Source: Supabase security reference —
  https://github.com/zenneyy/zen-ai/blob/HEAD/zen/skills/technologies/supabase.md
  and schema-routing reference —
  https://github.com/onegtmlab/signal-gtm-engine/blob/HEAD/docs/supabase.md
- Senior rule:
  - Enable RLS on every table in the same migration that creates it.
    RLS-on with no policy denies everything — write explicit policies.
  - Policies must check `auth.uid()` from the JWT for SELECT, INSERT,
    UPDATE, and DELETE separately; checking SELECT only, or trusting a
    client-supplied `user_id` in the payload, is a leak. Missing
    tenant constraints (`org_id`/`tenant_id`) allow cross-tenant access.
  - Views over RLS tables run with the view owner's privileges by
    default (postgres superuser bypasses RLS) — create them with
    `WITH (security_invoker = true)` (PG 15+) or they silently leak the
    whole table to anyone who can query the view.
  - The anon key is public and project-scoped, not identity. Never ship
    the service-role key in client code; privileged writes run
    server-side with the service key only.
  - PostgREST serves only schemas listed in Settings → API → Exposed
    schemas, and the API role needs `USAGE` on the schema, otherwise the
    call 404s. Reads use `Accept-Profile: <schema>`, writes use
    `Content-Profile: <schema>`; a missing header means PostgREST looks
    in `public` and reports the table missing.
- **Adopt.** The schema-header half is already Dhruv's live pattern
  for the `rasoi` schema (per parent memory, via a local helper, not
  found in repo code in `repo-patterns.md` — so the brain must check
  the actual client code before diagnosing a "missing table"). The RLS
  half is the part his repos do not demonstrate in the fetched files
  and must be checked per table, not assumed.

### 5b. RevenueCat: entitlements, not product IDs; restore is required; server is truth for balances

- Source: RevenueCat setup reference —
  https://github.com/igorishchenko/ai-project-bootstrap/blob/HEAD/technologies/revenuecat/setup.md
  and mobile monetisation reference —
  https://github.com/tmhsdigital/mobile-app-developer-tools/blob/HEAD/skills/mobile-monetization/SKILL.md
- Senior rule:
  - Check `entitlements.active`, never a product identifier, in access
    checks — otherwise a pricing/SKU change requires an app update.
  - Check entitlement status on every launch via `getCustomerInfo()`;
    users cancel, get refunded, or lapse between sessions. Do not cache
    "is Pro" locally as truth.
  - A visible Restore Purchases control is required by Apple and is a
    real user need after reinstall/new device. Test restore on a clean
    device, as a reviewer will.
  - `userCancelled` is not an error — do not show a failure dialog when
    someone changes their mind. Do not retry a failed purchase
    blindly; only `STORE_PROBLEM`-class errors may succeed on retry.
  - Use a stable app user ID mapped to the real user; anonymous IDs
    generated per launch break restore and webhook mapping
    (`RECEIPT_ALREADY_IN_USE`).
  - The secret API key is server-to-server only and must never reach
    the app. For consumable balances (coins/credits), the webhook is
    the only trustworthy credit signal — never let the client credit a
    wallet after a purchase success callback.
  - Purchases do not work in a simulator; test on a physical device
    with sandbox accounts / Play test tracks, never real cards.
- **Adopt.** Directly relevant to Rasoi's live Restore failure history
  and to smart-habit-planner / Trivense (Purchases 10.4 vs 11.0 — do not
  copy version pins between repos).

### 5c. Razorpay: order server-side, amounts in paise, webhook is truth, raw body, idempotency

- Source: Razorpay integration reference —
  https://github.com/maheshawasare/claude-skills-pro/blob/HEAD/skills/razorpay-integration/SKILL.md
  and Razorpay debug reference —
  https://github.com/Venkat-RJ/razorpay-integration-plugin/blob/HEAD/skills/debug/SKILL.md
- Senior rule:
  - Create the order server-side, return only `order_id` to the
    browser, and never trust a client-supplied amount — always use the
    server-stored amount. Store amounts as integer paise, never floats.
  - Verify the payment signature server-side (HMAC-SHA256 over
    `order_id|payment_id` with the key secret). Never fulfil on the
    browser callback alone — the browser can close after capture.
  - Fulfil on the webhook, which is the source of truth for capture,
    refunds, and subscription lifecycle. Verify the webhook signature
    against the RAW body (not JSON-parsed-then-re-stringified) with the
    separate `RAZORPAY_WEBHOOK_SECRET` (not the API key secret).
    Deduplicate by `X-Razorpay-Event-Id` — Razorpay retries on 5xx /
    timeout, so without idempotency you double-fulfil. Respond 2xx
    within 5 seconds; do heavy work after acknowledging.
  - Listen for `subscription.halted` (failed mandate), not just
    `charged`, or paying users silently drift to expired.
  - Webhook routes must run on the Node.js runtime, not Edge — Edge
    runtimes lack Node `crypto` (use Web Crypto there, or better, keep
    webhooks on Node). Keep test (`rzp_test_`) and live (`rzp_live_`)
    keys in separate envs.
- **Adopt** for getresumescore (Razorpay 2.9.6) and any future web
  payment work. **Do-not-adopt** for mobile: mobile payments stay
  RevenueCat (§5b), not Razorpay checkout in an app.

### 5d. Sentry: scrub before it leaves the device, sample low in prod, upload source maps

- Source: Expo observability reference —
  https://github.com/spulido99/claude-toolkit/blob/HEAD/plugins/dev-patterns/skills/expo-react-native/references/08-observability.md
  and a shipped Sentry setup —
  https://github.com/ethanmckanna/plotlist/blob/HEAD/docs/sentry.md
- Senior rule:
  - `beforeSend` redacts PII (password, token, authorization, email-like
    strings, Cookie header) from every event before it leaves the
    device; set the Sentry user on login and clear it on logout so
    events do not cross-contaminate between users.
  - Upload source maps / dSYMs on every release build (EAS post-build
    hook for mobile, Sentry plugin for Next.js) or stack traces resolve
    to `index.android.bundle:1:42981`, not `src/...`.
  - Sample performance traces low in production (`tracesSampleRate`
    0.1–0.25, not 1.0) and disable tracking in dev so dev events do not
    burn quota or pollute release health.
  - Crash-free user/session rate is a release-blocking KPI; a
    regression beyond an agreed threshold blocks promotion.
  - The Sentry auth token (source-map upload) lives in env / EAS
    secrets only, never in git.
- **Adopt-with-caution.** One deliberate exception: the Plotlist-style
  "mask all text/images in session replay" default must NOT be copied
  blindly. Dhruv's standing DeedDesk decision is replay masking
  DISABLED and final for testing (per parent memory) — the brain must
  follow the project's recorded decision, not the external default.
  For new projects, masking on by default is the safer starting point
  and the choice must be recorded in `DECISIONS.md`.

---

## 6. Exemplary public repos — what to copy, what NOT to copy

All five were verified via the GitHub connector on 2026-11-04
(README / package.json / search record read; no code copied here).

### 6a. expo/expo — https://github.com/expo/expo

- What it is: the Expo monorepo itself (SDK, CLI, EAS tooling, config
  plugins). README points to docs.expo.dev as the source of truth.
- Copy: the config-plugin + prebuild model (§1e), SDK-versioned
  packages (every Expo package shares the SDK major), and the
  channel/branch/runtime discipline (§1b).
- Do NOT copy: monorepo scale and internal tooling. Dhruv's apps are
  single apps, not a framework; do not scaffold a monorepo to "be like
  Expo".

### 6b. Shopify/flash-list — https://github.com/Shopify/flash-list

- What it is: `@shopify/flash-list` 2.3.3, "a more performant FlatList
  replacement" (recycling list), MIT, with Jest + typecheck + Expo and
  React Native fixtures and Detox-style E2E fixtures in its repo.
- Copy: the recycling-list technique for long/complex feeds, and the
  discipline of shipping a library with typecheck + tests + fixtures
  (§2a, §4d).
- Do NOT copy: replacing every FlatList. Dhruv's repos ship FlatList
  (where they list at all) and no FlashList; a swap is a measured,
  per-list decision, and FlashList needs an estimated item size to
  work well — a detail that is easy to skip and hard to debug later.

### 6c. software-mansion/react-native-reanimated — https://github.com/software-mansion/react-native-reanimated

- What it is: the Reanimated monorepo (worklets, UI-thread animations,
  Fabric example apps, docs packages). Root `package.json` is a Yarn
  workspaces monorepo, not a single app.
- Copy: the worklet model — animation logic that runs on the UI thread
  and does not touch JS per frame (§2b).
- Do NOT copy: the monorepo layout, or Reanimated itself, for simple
  animations. Version must be matched to the target SDK / New
  Architecture; Dhruv's current apps do not list it, so adding it is a
  new native dependency with a dev-build + OTA consequence (§1b–§1c).

### 6d. RevenueCat/react-native-purchases — https://github.com/RevenueCat/react-native-purchases

- What it is: `react-native-purchases` 11.0.0, "React Native in-app
  purchases and subscriptions made easy" (iOS, Android, web), 1,220
  stars, updated 2026-11-04, with Jest + typecheck scripts and Expo
  example / Maestro test app workspaces in the repo.
- Copy: the entitlement-based API shape (§5b) and the example-app
  pattern — a separate test app for purchase flows, so production
  entitlements are never tested against by hand.
- Do NOT copy: version 11.0.0 into Rasoi/Trivense, which pin 10.4.0.
  Purchases major versions are not interchangeable; smart-habit-planner
  is the only Dhruv repo already on 11.0.0. Also do not copy its
  `stripe` topic tag into Dhruv's stack — his house payments are
  RevenueCat (mobile) / Razorpay (web), not Stripe.

### 6e. supabase/supabase-js — https://github.com/supabase/supabase-js

- What it is: the isomorphic Supabase JS client (PostgREST, Auth,
  Realtime, Storage, RPC, Edge Functions), TypeScript, 4,610 stars,
  updated 2026-11-04. The old `postgrest-js` / `auth-js` repos now live
  inside this monorepo as packages.
- Copy: the client as the single typed boundary to PostgREST/Auth, and
  the habit of putting schema headers (`Accept-Profile` /
  `Content-Profile`) on the client layer, not scattered through
  screens (§5a).
- Do NOT copy: the assumption that the client alone is security. The
  JS client cannot enforce RLS, tenant isolation, or service-key
  secrecy — those live in Postgres policies and server-side code
  (§5a). Also do not import the whole client where a typed, narrow
  wrapper in `lib/` would do.

---

## Could NOT verify (from this sweep alone — do not encode as fact)

- Detox compatibility with React Native 0.88 / New Architecture for
  Expo apps. The secondary source only verifies Detox up to RN
  0.77–0.84; EAS Workflows' Maestro job type was marked alpha at that
  check. Re-verify both before making either a required CI gate.
- Whether FlashList, Reanimated, or MMKV actually improve Dhruv's
  specific lists/animations/startup on his devices. No benchmarks were
  run; the performance numbers in §2 are from the cited secondary
  sources, not measurements on Rasoi, Trivense, or any Dhruv app.
- Whether Next.js 16 Cache Components (`cacheComponents: true`,
  `"use cache"`) is enabled, or works, in DeedDesk v2 or the Rasoi
  backend. No `next.config.ts` cache flag was fetched for either in
  this sweep.
- The live RLS state of any Supabase table (Rasoi or otherwise), the
  live RevenueCat webhook configuration, the live Razorpay
  test/live key separation, and whether Sentry source-map upload is
  currently working for any Dhruv app. All §5 rules are therefore
  "check this in the project" rules, not statements about live state.
- Whether Rasoi `prod` is now on Expo SDK 58 (see snapshot note at the
  top). Re-fetch `App/package.json` on `prod` before encoding any
  Rasoi SDK version in the v2 kit.
- Anything about repos not listed in §6, any paywalled source (none
  was hit — several §1–§5 sources are secondary skill summaries that
  cite official docs, not the official docs pages themselves; where a
  rule is load-bearing, re-check it against docs.expo.dev /
  reactnative.dev / nextjs.org / supabase.com/docs before shipping
  the v2 kit), and any file not named above.
