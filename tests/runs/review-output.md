# Test run — code-reviewer output (fixture: login-chunk.tsx)

**Verdict: FIXES NEEDED**

## Findings

1. **`any` on navigation prop (line 7)** — violates playbook rule 1
   (TypeScript strict, no `any`). Type the nav prop with the stack's
   navigation types.
2. **`any` on API response `data` (lines 16, 26)** — violates playbook rule 1
   and mid-level rule §4. Define a zod schema for the OTP endpoints at the
   boundary; type everything inside.
3. **`fetch` called directly in the component (lines 13, 23)** — violates
   playbook rule 3 (one api client in `lib/api.ts`; screens never call fetch).
   Move to `features/auth/api.ts`.
4. **Hardcoded API URL (lines 13, 23)** — violates playbook rule 8
   (env config, validated at startup). Base URL belongs in env.
5. **No loading state** — violates playbook rule 9 (every screen: loading,
   error, empty). Tapping "Send OTP" gives zero feedback on slow networks.
6. **No error state** — violates checklist "unhappy paths". If the request
   fails, the user sees nothing and can't retry. Silent failure.
7. **No `res.ok` check before `res.json()` (lines 16, 26)** — a 500 HTML error
   page will throw at `.json()` and crash the flow. Check status first.
8. **Scope creep: `rememberMe` (lines 10, 44)** — not in SOW.md. Cut it or
   escalate as a proposed addition. (Checklist: fidelity — nothing more.)
9. **No tests for new logic** — checklist requires tests for new behavior;
   OTP step-machine logic is testable pure logic. Add them.
10. **[Minor] No input validation on phone number** — mid-level rule §6
    (validate at the boundary). A 3-digit "phone" currently fires an SMS.

## Rounds

Round 1 of max 2. Fix the above and re-submit for re-review.
