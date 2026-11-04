# CONVENTIONS.md

- Pure logic lives in `lib/`, tested with vitest. No business logic in components.
- zod schemas at every boundary (user input, API responses).
- TypeScript strict, no `any`.
- Components in `components/`, one file per component, props typed.
- Files: kebab-case for lib (`phone.ts`), PascalCase for components.
