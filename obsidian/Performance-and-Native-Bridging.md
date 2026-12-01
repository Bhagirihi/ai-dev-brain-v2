---
title: Performance and Native Bridging
tags: [ai-dev-brain, performance, native, turbomodules, reanimated]
type: guide
updated: 2026-12-01
source: research/external-patterns.md §1-2; v1 core/playbooks/react-native.md
---

# Performance and Native Bridging

## Lists — FlatList discipline first

- FlatList / SectionList are virtualized but still render through React. Stable `keyExtractor`, `React.memo` rows, stable callbacks (no inline object/function props in rows), and `getItemLayout` for fixed-height rows matter more than any library swap.
- Tune `windowSize`, `initialNumToRender`, and `maxToRenderPerBatch` as a first-paint vs blank-area trade-off. Never `.map` a long list inside a ScrollView.
- For very large or complex feeds, a recycling list (FlashList) beats mount/unmount.
- **Adopt** the FlatList discipline. **Adopt-with-caution** for FlashList: introduce it per-list only when a measured list is slow, with an estimated item size; do not rewrite every FlatList in a repo that currently ships none.
- **Not verified:** whether FlashList actually improves Dhruv's specific lists — no benchmarks were run on his apps.
- Source: `research/external-patterns.md` §2a, §6b (Shopify/flash-list).

## Animations — on the UI thread, not in React state

- Per-frame state (gestures, text input, animation values) must not live in React state.
- Use `Animated` with `useNativeDriver: true` for simple animations, or Reanimated shared values / worklets (UI thread) for gesture-driven work. Reanimated 4 requires the New Architecture; Reanimated 3 is no longer actively maintained (per the secondary sources — re-verify the major version against the target SDK before installing).
- **Adopt-with-caution.** Do not add Reanimated to a Dhruv app for a simple fade/slide that the native driver already handles, and never install a Reanimated major without checking SDK / New Architecture compatibility for that exact project. Dhruv's current apps do not list Reanimated, except Rasoi after its SDK 58 merge (see [[Projects/Rasoi]]) — adding it elsewhere is a new native dependency with a dev-build + OTA consequence.
- **Not verified:** whether Reanimated actually helps Dhruv's specific animations — no benchmarks were run.
- Source: `research/external-patterns.md` §2b, §6c (software-mansion/react-native-reanimated).

## Startup and memory — measure on a release build on a real device

- Hermes (default since RN 0.70) precompiles JS to bytecode, removing parse time at launch.
- Dev/Metro numbers are not shipped numbers — measure time-to-first-render on a release build, preferably a low-end Android device.
- Shrink pre-first-screen work: lazy-load screens and heavy modules, defer SDK initialisation, avoid large synchronous storage reads at startup, remove stray `console.log` in tight loops.
- TurboModules load lazily on first use, so an imported-but-unused module no longer costs startup the way the old bridge did.
- **Adopt.** This directly supports the house pipeline (EAS/dev builds, not Expo Go) and the thin-gate repos, which currently have no startup measurement at all.
- Source: `research/external-patterns.md` §2c.

## MMKV — faster, and still not the house default

- MMKV's speed is real (secondary sources claim ~30x vs AsyncStorage, synchronous reads), but it is a native module (dev build required, Expo Go breaks), and synchronous reads tempt code to block the JS thread at startup — the opposite of the startup rule above.
- **Do-not-adopt as a default.** House storage is AsyncStorage + Context in every mobile repo. Adopt MMKV only for a measured storage bottleneck, in one project, with a stated reason in `DECISIONS.md` — never as a blanket migration.
- **Not verified:** whether MMKV actually helps any Dhruv app — no benchmarks were run.
- Source: `research/external-patterns.md` §2d.

## Native bridging — TurboModules and config plugins

- New Architecture is always-on since SDK 55 (see [[Expo-React-Native]]). For a new native module, write against Fabric / TurboModules (Expo Modules 2.0, plain annotated Swift/Kotlin classes).
- RN 0.88 moves events to the W3C `EventTarget` model and adds `ArrayBuffer` support in Java TurboModules — no base64 / number-array encoding for binary data.
- Native configuration is declared in JS (config plugins) and generated with prebuild. Hand-editing `android/` or `ios/` is overwritten by the next prebuild. A widget needs prebuild + a device build, never Expo Go.
- **Kotlin gotcha:** `in.shubhmuhurat.app` starts with `in.`, a Kotlin hard keyword — hand-written Kotlin must use the backticked package form. See [[Gotchas]].
- **Expo Go check:** any new native module means the test target becomes a dev build / EAS build. Name that target in the chunk plan.
- Source: `research/external-patterns.md` §1a, §1e; `research/repo-patterns.md`.

## Senior performance habits

- Measure before optimising. A "slow list" claim needs a measured list; a "slow startup" claim needs a release-build timing on a device.
- The cheapest performance wins in Dhruv's repos are the FlatList discipline, lazy-loading heavy screens/modules, and deferring SDK initialisation — all without a new dependency.
- A new performance library (FlashList, Reanimated, MMKV) is a **package-picker decision**: record the need, the measured evidence, the version pinned, and the OTA/dev-build consequence in `DECISIONS.md`.

Related: [[Expo-React-Native]], [[Testing-and-QA]], [[Package-Registry]], [[Projects/Rasoi]], [[Projects/Trivense]].
