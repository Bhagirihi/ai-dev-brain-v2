# DESIGN-SYSTEM.md — the project's visual contract

> This is how UI stays consistent from chunk 1 to chunk 50. Every screen the
> brain builds must be describable with what's in this file. If a screen needs
> something not listed here, add it here first (with a DECISIONS.md entry),
> then build the screen. Never the other way around.

## Design tokens

_(single source of truth — no hardcoded values in components)_

- **Colors:** primary / background / surface / text / muted / danger / success
  _(hex values; light + dark if the app has both)_
- **Typography:** scale with names, e.g. `display / h1 / h2 / body / caption`
  + font family (verify non-Latin scripts render, e.g. Gujarati)
- **Spacing:** scale, e.g. 4 / 8 / 12 / 16 / 24 / 32 — no magic numbers
- **Radius:** e.g. sm 6 / md 12 / lg 20
- **Where tokens live:** _(e.g. `tailwind.config` / `lib/theme.ts` — one place)_

## Component inventory

_(every shared component, one row. Before building a new one, check this
table — reuse-ladder skill. A new component gets a row here the day it's born.)_

| Component | Path | Use for |
|---|---|---|
| Button | | primary/secondary/destructive actions |
| TextInput | | |
| Card | | |
| EmptyState | | lists with no data |
| ErrorState | | failed loads, with retry |
| LoadingState | | skeletons/spinners |

## Screen patterns

- **Standard screen:** _(e.g. header → scrollable content → sticky footer action)_
- **List screen:** _(e.g. search bar → FlatList/rows → EmptyState when zero)_
- **Form screen:** _(e.g. sections → inline field errors → disabled submit while saving)_
- **State triple:** every data screen ships loading, error (with retry), and
  empty states — all three, matching the components above.

## Rules

1. No hardcoded colors, font sizes, or spacing numbers in components — tokens only.
2. Reuse inventory components before creating new ones. A new component needs
   a real reason (recorded in DECISIONS.md), not a preference.
3. Copy tone lives here too: _(e.g. "Confirm" not "OK", dates DD-MM-YYYY, ₹)_
4. Screenshots of reference screens: _(link/attach — the visual anchor)_
