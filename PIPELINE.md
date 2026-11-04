# Pipeline — brief to senior-reviewed product

Six stages. Each stage has an exit gate. Nothing moves forward with a red gate.

## Stage 1 — Intake (sow-reviewer skill)

**In:** raw SOW / brief / voice note / screenshots — whatever the client gave you.
**Do:**
1. Parse into: goals, users, features (must-have vs nice-to-have), platforms,
   integrations, deadlines, budget signals.
2. Flag gaps explicitly: missing auth story, unclear data ownership, no error
   handling expectations, "PDF support" with no fidelity bar, etc.
3. Ask **max 5 clarifying questions**, sharpest first. No jargon — ask what the
   business needs, not what tech it wants.
4. Write the reviewed brief to `brain/SOW.md`, with open questions marked
   `[OPEN]` and answered ones dated.

**Gate:** zero `[OPEN]` questions on must-have features. Nice-to-haves may stay open.

## Stage 2 — Plan (package-picker skill + architecture)

**Do:**
1. Break the build into chunks of **1–3 days** each. A chunk = one shippable,
   reviewable unit (e.g. "auth flow", not "backend").
2. For each major need, invoke **package-picker**. Record every pick and its
   runner-up in `brain/DECISIONS.md` with the reason.
3. Sketch architecture in `brain/ARCHITECTURE.md`: screens/routes, data model,
   API surface, third-party boundaries. Keep it to one page — this is a
   mid-level dev's plan, not an enterprise blueprint.

**Gate:** you (the senior) approve the plan and the package picks.
Architecture decisions are yours. The brain proposes; you dispose.

## Stage 3 — Build

**Do:**
1. One chunk at a time. Follow `brain/CONVENTIONS.md` and the stack playbook.
2. Match existing patterns in the codebase before inventing new ones.
3. Every chunk ships with: the code, tests for new logic, and updated docs
   if behavior changed.
4. Commit-sized steps. If a chunk grows past 3 days, split it and say so.

**Gate:** code compiles, new tests pass, no new lint/type errors.

## Stage 4 — Review (code-reviewer skill)

A **separate** pass (fresh context, reviewer mindset — not the author
defending their code). Checklist:
- Does it do what `brain/SOW.md` says, nothing more, nothing less?
- Scope creep? ("While I was here I also…") → cut it or flag it.
- Security basics: auth checks on every route/action, no secrets in code,
  inputs validated at the boundary.
- Error paths: every happy path has an unhappy twin.
- Would the next developer understand this in 6 months?

**Gate:** reviewer approves, or author fixes and re-reviews. Max 2 rounds —
then it escalates to you.

## Stage 5 — QA gates (qa-runner skill)

All automated, all must pass:
1. Typecheck clean (`tsc --noEmit`)
2. Lint clean
3. Unit/integration tests pass
4. Production build succeeds
5. E2E smoke (Playwright for web, Maestro/Detox plan for mobile) on the
   chunk's happy path + one unhappy path

**Gate:** all five green. A red gate is never overridden — it's fixed or escalated.

## Stage 6 — Handoff (to you, the senior)

Every chunk ends with a handoff summary, not a dump:
- What changed (files, behavior) — short
- Test/QA results — the five gates, pass/fail
- **Judgment calls needed** — the 2–3 things only you can decide
- Known limitations / follow-ups

You review, approve, merge. **You ship to production. Always.**

## Escalation rule

Per `core/mid-level-rules.md` §5: 3 failed fix attempts on the same problem →
stop, write up what was tried and learned into `brain/GOTCHAS.md`, escalate
to the senior. (Single source of truth for this rule is mid-level-rules.md;
this is a pointer, not a copy.)
