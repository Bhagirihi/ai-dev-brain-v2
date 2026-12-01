---
title: Expo and React Native
tags: [ai-dev-brain, expo, react-native, sdk58]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §1; research/repo-patterns.md; v1 core/playbooks/react-native.md
---

# Expo and React Native

## Versions in Dhruv's repos

- **SDK 58 / RN 0.88 / React 19.3 / TS ~6.0.3:** [[Projects/Shubh-Muhurat]], [[Projects/Smart-Habit-Planner]], [[Projects/Midnight-Countdown]], and [[Projects/Rasoi]] after its SDK 58 merge (`718ee558`, 2026-11-04).
- **SDK 54 / RN 0.81.5 / React 19.1:** [[Projects/Trivense]] per the 2026-11-04 snapshot — re-read `package.json` before quoting it.
- Copy the target project's versions. Expo package tilde versions, Expo Router, and `expo-notifications` majors all move with the SDK.

Source: `research/repo-patterns.md` per-repo table; `research/external-patterns.md` §1.

## New Architecture — no longer optional

- The New Architecture (Fabric + TurboModules) has been always-on since SDK 55 and cannot be disabled.
- RN 0.88 moves events to the W3C `EventTarget` model and adds `ArrayBuffer` support in Java TurboModules (no base64 / number-array encoding for binary data).
- Node 22.13+ / 24.3+ / 26+ is required for tooling.
- Deep imports from `react-native/Libraries/*` are type errors under the strict TypeScript API introduced in 0.87.
- **Adopt.** For a new native module, write against Fabric / TurboModules (Expo Modules 2.0). For SDK 54 repos, do not assume New Architecture behaviour matches SDK 58 until that repo's SDK is checked.
- Source: `research/external-patterns.md` §1a (secondary summary of Expo SDK 58 — re-check against docs.expo.dev for load-bearing rules).

## Expo Go vs dev build — the lived lesson

- Expo Go is a prebuilt playground with a **fixed** native set. JS for a library outside that set loads, then crashes the instant it calls the missing native code — easily mistaken for an app bug.
- A development build (`expo-dev-client`) is the project's own debug binary with exactly its native modules, and is required for custom native code, config plugins, push-notification testing, app/universal links, and icon / name / splash changes.
- **Rule:** name the test target (dev build / EAS build, **never Expo Go**) whenever a feature touches a native module. In Dhruv's repos the modules that break Expo Go are RNFB, `react-native-google-mobile-ads`, `react-native-purchases`, Google Sign-In, and `lottie-react-native` (Rasoi).
- Shubh Muhurat is the partial exception — Firebase JS SDK only, which is why the JS-SDK switch removed the Expo Go crash — but its widget still needs prebuild, so "Expo Go-safe" still needs a per-feature check.
- Rasoi has Expo Go hardening in `expoGo.ts` (per `~/MEMORY.md`, 2026-11-04) — read that file in the Rasoi repo before changing Expo Go behaviour there; do not re-derive it from memory.
- Source: `research/external-patterns.md` §1c (Expo docs, development builds FAQ — https://docs.expo.dev/develop/development-builds/faq/); `research/repo-patterns.md` traps.

## EAS Update — JS only, runtimeVersion is the gate

- EAS Update delivers JS, styling, and assets only. A native change — new/upgraded native module, config plugin, permission, entitlement, native code — needs a new binary and a new runtime version.
- An update applies only when platform **and** `runtimeVersion` match the installed build exactly. The classic failure: publishing JS that calls a native module that does not exist in the old binary, which crashes on launch.
- Prefer the `fingerprint` runtime-version policy over a hardcoded version that can drift from the binary; a rollback is a republish of the last known-good update.
- OTA behaviour is per-project: Rasoi `updates.checkAutomatically: "NEVER"`, Shubh Muhurat `ON_LOAD`. Record the channel → branch → runtime map per project.
- Source: `research/external-patterns.md` §1b (Expo docs, EAS Update introduction — https://docs.expo.dev/eas-update/introduction/).

## Navigation — per-project

- Expo Router versions track the SDK (58.x on SDK 58). That does not make it the house choice: Trivense uses React Navigation 7; three Dhruv apps use no navigation library at all.
- **Adopt-with-caution.** Use Expo Router only where the project already uses it (Rasoi); never migrate a working setup as a side effect of a feature.
- Source: `research/external-patterns.md` §1d; `research/repo-patterns.md`.

## Widgets and config plugins

- Native configuration is declared in JS (config plugins) and generated with prebuild. Hand-editing `android/` or `ios/` is overwritten by the next prebuild.
- A widget is native surface + its own runtime, not a JS screen — it needs prebuild + a device build to test, never Expo Go.
- Watch the known gotcha: `in.shubhmuhurat.app` starts with `in.`, a Kotlin hard keyword — hand-written Kotlin must use the backticked package form (see [[Gotchas]]).
- Source: `research/external-patterns.md` §1e; `research/repo-patterns.md` (Shubh Muhurat, Smart Habit Planner, Midnight Countdown).

## V1 playbook rules that still stand

From v1 `core/playbooks/react-native.md`, with the house corrections in [[House-Style]] applied:

1. TypeScript strict, no `any`; zod schema at the API boundary, typed everywhere inside.
2. No business logic in components. A screen file over ~150 lines is a smell — extract.
3. One API client in `lib/api.ts` (base URL, auth headers, error mapping). Screens never call `fetch` directly.
4. Offline-first: every network call has loading, error, and empty states. No blank screens.
5. Permissions at point of use, with a rationale string; handle denial gracefully.
6. Performance: FlatList for lists, never `.map` a long list in a ScrollView; `React.memo` on heavy rows; images sized via `contentFit`; avoid inline object/function props in lists. See [[Performance-and-Native-Bridging]].
7. Platform splits only when behaviour truly differs; prefer `Platform.select` for small differences.
8. Secrets live in EAS secrets / env, never hardcoded; nothing sensitive in the JS bundle beyond what's unavoidable.
9. Every new screen: loading, error, empty — all three before calling it done.
10. Test what matters: hook logic and `lib/` functions get unit tests; critical flows get a Maestro flow. See [[Testing-and-QA]].

Related: [[House-Style]], [[Performance-and-Native-Bridging]], [[Testing-and-QA]], [[Projects/Rasoi]], [[Projects/Shubh-Muhurat]].
