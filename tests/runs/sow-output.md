# SOW.md — FitTrack Gym App (test run output)

- **Source:** Client WhatsApp brief, 2026-10-12
- **Reviewed on:** 2026-10-12

## Goals

- Let members of a 3-branch Ahmedabad gym chain view schedules, book classes, and get reminders
- Let trainers mark attendance
- Give the business an admin view over branches, classes, and bookings

## Users

- **Members:** login (OTP proposed), view class schedule, book classes, receive reminders, get PDF receipts
- **Trainers:** mark attendance [ASSUMED: attendance of members in their classes]
- **Admin:** [OPEN — role undefined, see questions]

## Features

### Must-have
- [ ] OTP login (members, trainers)
- [ ] Class schedule view (per branch)
- [ ] Class booking with slot availability
- [ ] Pre-class reminders (push)
- [ ] Trainer attendance marking
- [ ] English + Gujarati UI

### Nice-to-have
- [ ] Admin panel [ASSUMED nice-to-have until defined — could be must-have]
- [ ] PDF membership receipts

## Platforms & integrations

- Platforms: iOS + Android [ASSUMED — "mobile app", both stores]
- Third-party: SMS provider for OTP [OPEN — who provides/pays?], payment processor [OPEN]
- Data: hosted by us; client owns member data

## Non-functional requirements

- Auth / roles: members, trainers, admin (roles TBD)
- Languages: English + Gujarati (Gujarati PDF rendering fidelity TBD)
- Offline: [BLOCKER — brief demands "fully offline" AND "real-time availability"; mutually exclusive]
- Deadline: 6 weeks for full scope — at risk, phasing proposed

## Open questions

- [OPEN] Offline vs real-time: is late-synced booking (possible double-booking) acceptable, or must booking always be live? **BLOCKER**
- [OPEN] Who processes membership payments — in-app (UPI/cards) or counter-only with app issuing receipts?
- [OPEN] What must the admin panel do?
- [OPEN] OTP SMS provider + who pays per message?
- [OPEN] If 6 weeks can't fit everything, cut order: admin panel, PDF receipts, or Gujarati first?

## Gaps & contradictions flagged

1. **BLOCKER:** "fully offline" vs "real-time availability" — cannot both hold. Booking needs a defined conflict policy.
2. Admin panel requested with zero definition of admin capabilities.
3. PDF receipts: no fidelity bar; Gujarati rendering requirement unstated (matters for tech choice).
4. OTP login: no SMS provider, no cost owner.
5. "Membership payments": no payment flow defined at all.
6. Push reminders: no permission-denied fallback strategy.
7. 6-week timeline vs scope (booking + OTP + admin + PDFs + 2 languages + offline) — propose MVP split.

## Answered during review

_(none yet — questions sent 2026-10-12)_
