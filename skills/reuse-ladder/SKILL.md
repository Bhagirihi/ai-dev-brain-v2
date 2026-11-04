---
name: reuse-ladder
description: Before writing any new code, climb the reuse ladder: repo → stdlib → installed dependency → new dependency → only then new code. Guarantees the smallest correct diff and is the primary enforcement arm of UI consistency (reuse the Button; don't invent one).
---

# Skill: reuse-ladder

**When to use:** Before every build chunk, and inside code-reviewer when a chunk
reinvents something that already exists.
**Credit:** Inspired by [ponytail](https://github.com/DietrichGebert/ponytail)
(Dietrich Gebert, MIT) — the "laziest senior dev" ruleset. This skill adapts
its reuse-ladder idea to this kit's workflow; ponytail itself is not bundled.

## The ladder (climb in order, stop at the first rung that works)

1. **Repo:** does it already exist here? `grep` the codebase — components,
   hooks, utils, patterns. An existing Button beats a new one even if the
   existing one needs a small prop added.
2. **Stdlib / platform:** does the language or framework already do this?
   (Array methods, CSS, Expo APIs, Next.js conventions…)
3. **Installed dependency:** is a package already in `package.json` that
   covers it? Read its docs — you may own a feature you never knew about.
4. **New dependency:** only via the package-picker skill, with a DECISIONS.md
   entry. New deps are the most expensive rung — they cost every future
   install, audit, and upgrade.
5. **New code:** the last resort. Then write the smallest diff that solves
   the problem — no abstractions for a single call site, no "while I'm here"
   refactors, no speculative flexibility ("we might need…").

## Rules

- **Comprehension before laziness:** understand the problem fully before
  reaching for the laziest solution. A wrong small diff is worse than a
  right bigger one.
- **One rung at a time:** don't jump from "repo doesn't have it" to writing
  new code — check stdlib and installed deps first. Most reinvention happens
  at rungs 2–3.
- **UI components always start at rung 1:** check `brain/DESIGN-SYSTEM.md`'s
  inventory first. A second Button/DatePicker/Modal in one project is a bug.
- **Record rejections:** if you climb past rung 3, one line in DECISIONS.md
  saying what existed and why it didn't fit. Future you will ask.
- **In review:** if code-reviewer finds a reinvented wheel, the fix is "use
  the existing one" — not "make the new one nicer."
