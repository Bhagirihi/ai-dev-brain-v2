---
title: Skills — The Six Skills of the Brain
tags: [ai-dev-brain, skills, moc]
type: moc
updated: 2026-12-01
source: v1 skills/*/SKILL.md (2026-10-12); v1 PIPELINE.md
---

# Skills — The Six Skills of the Brain

The brain works through six skills, in pipeline order. Each skill is a full instruction file in the kit — this note is the map, not the skill itself.

> **Where the skills live:** the skill files are at the **repo root**, outside this vault, at `../skills/<name>/SKILL.md` (relative to this vault: `../skills/...`). Obsidian cannot follow those relative links as vault notes, so they are given below as plain relative Markdown links — click them in GitHub / your editor, not in Obsidian. The vault links between its own notes with `[[Wikilinks]]`; the skills are linked from here by path, plainly.

- [sow-reviewer](../skills/sow-reviewer/SKILL.md)
- [package-picker](../skills/package-picker/SKILL.md)
- [reuse-ladder](../skills/reuse-ladder/SKILL.md)
- [code-reviewer](../skills/code-reviewer/SKILL.md)
- [qa-runner](../skills/qa-runner/SKILL.md)
- [debugger](../skills/debugger/SKILL.md)

## 1. sow-reviewer — brief in, gaps + questions out

- **When:** at the start of every project, when Dhruv pastes a brief, SOW, or client voice note.
- **Does:** parses the brief into goals, users, features (must-have vs nice-to-have, guesses marked `[ASSUMED]`), platforms, integrations, data ownership, and non-functional requirements; hunts for gaps and contradictions (PDF with no fidelity bar, editing promised AND "no changes after upload", auth mentioned nowhere, "admin panel" with no definition, no error-handling/backup/audit expectations, timelines with no milestones).
- **Asks:** max 5 clarifying questions, sharpest first, in plain business language — what the business needs, not what tech it wants. Never asks anything already answered in the brief.
- **Writes:** `brain/SOW.md` — reviewed brief, `[OPEN]` questions, answers as they come in.
- **Exit gate:** zero `[OPEN]` questions on must-have features before planning. Contradictions are blockers — never silently pick one side. If must-haves clearly exceed the deadline, propose an MVP phase split.
- Source: v1 `skills/sow-reviewer/SKILL.md`.

## 2. package-picker — need in, vetted package out

- **When:** during planning, whenever a chunk needs a new dependency.
- **Does:** states the need precisely first ("generate .docx server-side from templates, must preserve Gujarati text"), checks [[Package-Registry]] first, verifies the pick is alive (last release, TypeScript types, no critical CVEs, bundle/native cost, Expo compatibility, and — critically — that it satisfies the *specific* need, not just the category).
- **Records:** need, options considered, decision, version pinned, consequences — in `brain/DECISIONS.md`. Never installs without recording. No drive-by `npm install`.
- **Exit gate:** package chosen, verified alive, decision recorded. If verification fails on all candidates, escalate — don't ship an unmaintained dependency.
- Source: v1 `skills/package-picker/SKILL.md`; [[Package-Registry]].

## 3. reuse-ladder — reuse before rewriting

- **When:** before every build chunk, and inside code-reviewer when a chunk reinvents something that already exists.
- **The ladder (climb in order, stop at the first rung that works):** 1. Repo (grep the codebase — an existing Button beats a new one) → 2. Stdlib / platform → 3. Installed dependency → 4. New dependency (only via package-picker) → 5. New code, last resort, smallest diff.
- **Rules:** comprehension before laziness; UI components always start at rung 1 (check `brain/DESIGN-SYSTEM.md` inventory — a second Button/DatePicker/Modal in one project is a bug); record rejections in `DECISIONS.md` if you climb past rung 3.
- Source: v1 `skills/reuse-ladder/SKILL.md` (inspired by ponytail — the reuse-ladder idea, not bundled).

## 4. code-reviewer — second pair of eyes

- **When:** after every build chunk, before QA gates. **Never review your own code in the same session — use a fresh context** (Claude Code subagent with only the diff + SOW + conventions + playbook; Cursor fresh chat; or ask Muse to spawn a fresh reviewer). A same-chat "review" is marked `[WEAK GATE]` and Dhruv reviews harder.
- **Checklist:** fidelity to `brain/SOW.md` (nothing more, nothing less — scope creep gets cut or escalated); patterns per `CONVENTIONS.md`; security baseline (auth on every route/action, inputs validated, no secrets, errors don't leak internals); unhappy paths for every happy path; strict types, no `any`, zod at boundaries; tests that actually assert behaviour; readability in 6 months; UI consistency (design tokens, inventory reuse, loading/error/empty triple, spacing/typography scale).
- **Verdict:** APPROVED, FIXES NEEDED (max 2 rounds), or ESCALATE. Unsure = `[JUDGMENT CALL]` for Dhruv.
- Source: v1 `skills/code-reviewer/SKILL.md`.

## 5. qa-runner — the five gates, executed

- **When:** after code-reviewer approves a chunk, and on demand before any handoff.
- **Does:** runs `bash <KIT_PATH>/tools/qa-gates.sh` from the project root. Its exit code is the verdict; paste the full output verbatim into the handoff. A gate is green only if the script says so.
- **Gates:** typecheck → lint → unit/integration tests → production build → E2E smoke. See [[Testing-and-QA]] for the full gate table and the SKIP-is-not-PASS rule.
- **On FAIL:** fix (max 3 attempts), re-run. A red gate is never overridden.
- Source: v1 `skills/qa-runner/SKILL.md`; [[Testing-and-QA]].

## 6. debugger — reproduce → isolate → fix → regression-test

- **When:** any bug, failing test, or red QA gate that isn't obvious.
- **The loop:** reproduce reliably (exact steps or script) → isolate (bisect, smallest code that still breaks, read the full error) → hypothesize one at a time, smallest change that tests it → verify the fix (reproduction now passes, neighbours unbroken) → regression-test (a test that fails without the fix and passes with it) → record in `brain/GOTCHAS.md`.
- **Rules:** one hypothesis at a time; no fix by coincidence ("it works now but I'm not sure why" = not fixed); 3 failed attempts → stop and escalate; check the boring causes first (env vars, stale cache/build, wrong branch, version drift); never "fix" by deleting a test or loosening an assertion.
- Source: v1 `skills/debugger/SKILL.md`.

## Pipeline order

sow-reviewer → package-picker (+ reuse-ladder before building) → build → code-reviewer → qa-runner → handoff, with debugger on call at any red gate. See v1 `PIPELINE.md` and [[Senior-Charter]].

Related: [[Testing-and-QA]], [[Package-Registry]], [[Gotchas]], [[Home]].
