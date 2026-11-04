# DECISIONS.md

### 2026-10-12 — Phone validation: custom lib vs libphonenumber-js

- **Context:** Need Indian mobile validation + 5+5 formatting. Registry has no
  phone pick.
- **Options considered:**
  - libphonenumber-js — the boring global standard; maintained, typed. Cost:
    new dep + bundle weight for a single-country need.
  - Custom `lib/phone.ts` (~25 lines: normalize, validate, format + zod schema)
    — zero new deps, every edge case for IN mobiles is enumerable.
- **Decision:** Custom. Requirement is India-only and fully enumerable;
  reuse-ladder rung 2 (stdlib) beats rung 4 here.
- **Consequences:** If international numbers are ever needed, replace with
  libphonenumber-js — recorded here so the swap is a decision, not a discovery.
