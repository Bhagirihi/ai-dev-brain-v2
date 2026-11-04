# DESIGN-SYSTEM.md

## Tokens

- Colors: primary `#1D4ED8`, background `#FFFFFF`, surface `#F3F4F6`,
  text `#111827`, muted `#6B7280`, danger `#DC2626`, success `#16A34A`
- Typography: `body` 16, `caption` 13
- Spacing: 4 / 8 / 12 / 16 / 24 / 32
- Radius: sm 6 / md 12

## Component inventory

| Component | Path | Use for |
|---|---|---|
| TextInput | `components/TextInput.tsx` | labeled inputs with error slot |
| PhoneInput | `components/PhoneInput.tsx` | Indian mobile input, +91 prefix, 5+5 grouping, inline validation |

## Rules

- No hardcoded colors/sizes in components — tokens only (import from `lib/theme.ts`).
- Inline field errors below the input, danger color, caption size.
- Copy tone: "Confirm" not "OK"; dates DD-MM-YYYY; ₹.
