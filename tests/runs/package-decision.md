# Test run — package-picker output (DECISIONS.md entry)

### 2026-10-12 — PDF receipt generation (Expo app, Gujarati names)

- **Context:** Membership receipts must render Gujarati member names correctly
  and print professionally. ~200/month. Node.js + PostgreSQL backend exists.
- **Need stated precisely:** server-generatable PDF from receipt data with
  full non-Latin script fidelity; delivered to the Expo app for view/share/print.
- **Options considered:**
  - Gotenberg (self-hosted) — Chromium-based HTML→PDF; non-Latin fidelity is a
    font-installation problem, solvable with Noto Sans Gujarati in a custom
    image. Maintained, versioned API. **Pick.**
  - expo-print (client-side) — uses OS native print; Gujarati rendering varies
    by device, no font control, no server audit trail. Rejected: fidelity risk
    on the exact requirement.
  - react-native-pdf-lib style native libs — third-party native modules =
    dev-client builds + maintenance risk for 200 receipts/month. Rejected.
- **Decision:** Gotenberg self-hosted (custom image with Noto Sans Gujarati),
  receipt HTML rendered server-side, PDF stored and served via existing backend;
  Expo app views/shares via expo-file-system + share.
- **Version:** pin Gotenberg 8.x in infra docs.
- **Consequences:** adds one service to deploy/monitor; receipt template changes
  are backend deploys, not app releases (actually an advantage). Gujarati
  fidelity must be verified with a printed proof before sign-off — added as
  qa-runner gate-5 evidence for the receipts chunk.
