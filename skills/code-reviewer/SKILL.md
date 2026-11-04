---
name: code-reviewer
description: Second pair of eyes on a finished chunk. Fresh-context review against brain/SOW.md, the stack playbook, and the security baseline. Approves, requests fixes (max 2 rounds), or escalates.
---

# Skill: code-reviewer

**When to use:** After every build chunk, before QA gates. Never review your own
code in the same session — use a fresh context.

## How to get fresh context (mechanism, not intent)

"Fresh context" is a mechanism, not a vibe. Use the one for your host:

- **Claude Code:** spawn a subagent (Task tool) with ONLY these inputs: the
  chunk's diff, `brain/SOW.md`, `brain/CONVENTIONS.md`, the stack playbook,
  `brain/DESIGN-SYSTEM.md` (if UI). No access to the author's transcript.
- **Cursor:** open a fresh Composer/chat, attach the same files, paste this skill.
- **Muse:** tell me "spawn a fresh reviewer for this chunk" — the review runs
  in a clean subagent.

The reviewer must be able to fail the chunk without social pressure from the
author's reasoning. If a clean context is unavailable, say so: a same-chat
"review" is marked `[WEAK GATE]` in the handoff and the senior reviews harder.

## Instructions

1. **Read first (fresh eyes):** `brain/SOW.md`, `brain/CONVENTIONS.md`, the stack
   playbook, `core/mid-level-rules.md` §6 (security baseline). Do NOT read the
   author's implementation notes first — review the code as it is.
2. **Checklist — answer each explicitly:**
   - [ ] **Fidelity:** does it do what SOW.md says — nothing more, nothing less?
     Flag scope creep ("while I was here I also…") → cut or escalate.
   - [ ] **Patterns:** does it follow CONVENTIONS.md and the existing codebase?
     New patterns need a reason, not a habit.
   - [ ] **Security:** auth checks on every route/action; inputs validated at
     the boundary; no secrets in code; errors don't leak internals.
   - [ ] **Unhappy paths:** every happy path has an error/loading/empty twin.
   - [ ] **Types:** strict, no `any`, zod at API boundaries.
   - [ ] **Tests:** new logic has tests; tests actually assert behavior
     (not `expect(true).toBe(true)` theater).
   - [ ] **Readability:** would a new dev understand this in 6 months?
     Confusing code gets a comment or a rewrite, not a pass.
   - [ ] **UI consistency** (`brain/DESIGN-SYSTEM.md` — for any chunk touching UI):
     - Uses design tokens — no hardcoded hex colors, font sizes, or magic
       spacing numbers in components.
     - Reuses inventory components before creating new ones (see reuse-ladder).
       Any new component is added to the inventory the same chunk.
     - Loading / error (with retry) / empty states match the project's
       established patterns — the state triple is non-negotiable.
     - Spacing and typography follow the scale; the screen looks like it
       belongs with its siblings. When in doubt, open two sibling screens
       side by side and compare.
3. **Verdict — one of three:**
   - **APPROVED** — list what was checked, briefly.
   - **FIXES NEEDED** — file-by-file, specific, with the rule each violates.
     Max 2 review rounds; after that, escalate to the senior.
   - **ESCALATE** — architecture smell, security doubt, or SOW ambiguity
     the chunk exposed. Write it up for the senior; don't redesign solo.
4. **Be strict, be kind.** The point is catching bugs before the senior's time,
   not winning arguments. If unsure whether something is a real issue, say so
   and mark it `[JUDGMENT CALL]` for the senior.

## Exit gate

APPROVED → chunk proceeds to qa-runner. Anything else → author fixes or senior decides.
