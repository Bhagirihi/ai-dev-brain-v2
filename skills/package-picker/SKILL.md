---
name: package-picker
description: Picks a vetted package for a stated need (auth, forms, PDF, i18n…) from core/package-registry.md, verifies it's alive and fits the project's stack, and records the decision in brain/DECISIONS.md.
---

# Skill: package-picker

**When to use:** During planning, whenever a chunk needs a new dependency.

## Instructions

1. **Read first:** `core/package-registry.md`, `brain/DECISIONS.md` (check what's
   already picked — consistency beats novelty), the stack playbook.
2. **State the need precisely** before naming a package: "need: generate .docx
   files server-side from templates, must preserve Gujarati text."
3. **Check the registry first.** If a pick exists for this need + stack, use it —
   but still verify before installing:
   - Last release within ~6 months (or a damn good reason it doesn't need one)
   - TypeScript types available
   - No open critical CVEs / maintainer-abandonment smell
   - Bundle cost acceptable (web) / Expo compatibility (mobile — first-party
     Expo packages win; third-party native modules get flagged)
   - **Satisfies the specific need, not just the category.** "Generates PDFs"
     is not "renders Gujarati correctly" — check docs, issues, and changelog
     for the actual requirement. A category match with an unproven specific
     is a rejection, not a pick.
4. **If nothing in the registry fits:** research 2–3 candidates, compare on
   maintenance, API fit, bundle/native cost, and license. Pick one, and write
   the reason it's worth going off-registry.
5. **Record in `brain/DECISIONS.md`:** need, options considered (one-line
   tradeoff each), decision, version pinned, consequences.
6. **Never install without recording.** No drive-by `npm install`.

## Exit gate

Package chosen, verified alive, decision recorded. If verification fails on all
candidates, escalate to the senior — don't ship an unmaintained dependency.
