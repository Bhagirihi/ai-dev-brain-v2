# SOW.md — Phone input chunk

- **Source:** e2e task brief, 2026-10-12
- **Reviewed on:** 2026-10-12

## Goals

- Reusable phone input for the OTP login screen: Indian mobiles only.

## Features (must-have)

- [ ] Accept Indian 10-digit mobile numbers
- [ ] Validate as the user types
- [ ] Inline error for invalid input
- [ ] Format as 5+5 grouping while typing, `+91` shown as static prefix
- [ ] Match `brain/DESIGN-SYSTEM.md` (tokens, TextInput inventory, error style)

## Scope

- This chunk: input component + validation logic + tests. OTP send/verify API
  wiring is a separate chunk.

## Open questions

_(none — all answered 2026-10-12)_

## Answered during review

- 2026-10-12 — Q: "Format nicely" = what exactly? A: 5+5 grouping
  (98765 43210); `+91` rendered as a non-editable prefix adornment.
- 2026-10-12 — Q: Accept `+91`/spaces/dashes, or strict 10 digits? Landlines?
  A: Accept and normalize (`+91`, spaces, dashes, leading 0 stripped).
  Mobiles only — no landlines.
- 2026-10-12 — Q: Just the input, or OTP API wiring too? A: Input + validation
  only. API wiring is the next chunk.
