---
name: debugger
description: Systematic debugging: reproduce → isolate → hypothesize → fix → regression-test. No random edits, no "try restarting," no fixing by coincidence. Ties into the 3-attempt escalation rule.
---

# Skill: debugger

**When to use:** Any bug, failing test, or red QA gate that isn't obvious.

## The loop

1. **Reproduce reliably.** Write the exact steps (or script/test) that trigger
   it. If you can't reproduce it, you can't claim to fix it — say so and
   escalate with what you tried.
2. **Isolate.** Bisect: comment out halves, toggle flags, check the last
   green commit. Narrow to the smallest code that still breaks. Read the
   actual error — full stack trace, not the first line.
3. **Hypothesize (one at a time).** State the theory *before* touching code:
   "I believe X because Y." Then make the *smallest* change that tests it.
4. **Verify the fix.** The reproduction from step 1 now passes. Then run the
   surrounding tests — the fix must not break neighbors.
5. **Regression-test.** Add a test that fails without the fix and passes with
   it. A bug fixed without a regression test will return.
6. **Record.** `brain/GOTCHAS.md` entry: what broke, why, the rule that
   prevents it next time. Today's bug is tomorrow's checklist item.

## Rules

- **One hypothesis at a time.** Changing three things and seeing green tells
  you nothing about which change mattered.
- **No fix by coincidence.** "It works now but I'm not sure why" = not fixed.
  Keep isolating until the mechanism is understood.
- **Attempt counting (mid-level rule §5):** 3 failed fix attempts on the same
  problem → stop, write up what was tried and learned, escalate to the senior.
  Debugging past attempt 3 without new information is spiraling, not working.
- **Check the boring causes first:** env vars, stale cache/build, wrong branch,
  version drift between local and CI. Seniors check these first because
  experience says they're guilty often.
- **Never "fix" by deleting the test** or loosening an assertion. That's not
  debugging, that's hiding.
