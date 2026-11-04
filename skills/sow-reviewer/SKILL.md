---
name: sow-reviewer
description: Reviews a raw SOW/brief for a React Native / React / Next.js project. Parses it into goals, users, features, and non-functional requirements; flags gaps and contradictions; asks max 5 sharp clarifying questions; writes the reviewed brief to brain/SOW.md.
---

# Skill: sow-reviewer

**When to use:** At the start of every project, when the user pastes a brief, SOW, or client voice note.

## Instructions

1. **Read first:** `core/mid-level-rules.md`, `brain/PROJECT.md` (create it from the template if missing).
2. **Parse the brief** into:
   - Goals (2–4 bullets — what the client needs to achieve)
   - Users (who, what they can/can't do)
   - Features: must-have vs nice-to-have (the brief won't label them — you decide, and mark guesses `[ASSUMED]`)
   - Platforms, integrations, data ownership
   - Non-functional: auth/roles, languages, performance bar, deadlines
3. **Hunt for gaps and contradictions.** The classic ones:
   - "PDF output" with no fidelity bar or named technology
   - Editing promised AND "no changes after upload" in the same doc
   - Auth mentioned nowhere / roles unclear
   - "Admin panel" with no definition of what admin does
   - No error-handling, backup, or audit expectations
   - Timelines with no milestones or acceptance criteria
4. **Ask max 5 clarifying questions**, sharpest first, in plain business language
   (no jargon). Ask what the business needs, not what tech it wants.
   Do NOT ask anything already answered in the brief. Do NOT ask tech questions
   the senior should decide (those go to the plan stage).
5. **Write `brain/SOW.md`** from the template: reviewed brief, `[OPEN]` questions,
   and a section for answers as they come in.
6. **Contradictions are blockers.** If the brief says two incompatible things,
   say so directly and don't proceed until the senior resolves it. Never
   silently pick one side.
7. **Scope vs timeline:** if the must-haves clearly exceed the deadline,
   propose an MVP phase split (what ships first, what waits) and make the
   cut order one of your 5 questions. A mid-level dev with 6–7 years'
   experience doesn't just flag risk — they propose the sequencing.

## Exit gate

Zero `[OPEN]` questions on must-have features before the plan stage begins.
Report: feature count, gaps found, questions asked, blockers (if any).
