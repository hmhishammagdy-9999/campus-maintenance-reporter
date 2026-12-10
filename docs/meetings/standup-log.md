# Stand-up Log — Campus Maintenance Reporter

The Scrum Master logs the team's short check-ins here (at least three per week during active sprints).

## Sprint 3

### 10 Dec 2026 — Sprint 3 kickoff (async, team chat)
- Sprint 3 started on Jira with goal: real-user validation and PO/SM role rotation.
- Tasks assigned: CMR-31 user test 1 (Mohamed), CMR-32 user test 2 (Hisham), CMR-33 user test 3 (Ashour), CMR-34 improvement from feedback (Mahmoud), CMR-35 role rotation (Ahmed), CMR-27 instructor/TA access (Mahmoud, waiting for their emails).
- Already shipped before this sprint: live site on PythonAnywhere and release v1.0 (Sprint 2).
- Blockers: instructor/TA email addresses still unknown.

## 2026-12-10 — Sprint 3 closeout / Sprint 4 kickoff
- Shipped: self-registration (PR #18, CMR-38) merged with green CI and deployed live; new users can register as Reporters.
- Sprint 3 closed; the unfinished validation work (CMR-27, CMR-31, CMR-32, CMR-33, CMR-34) was honestly reopened and moved into Sprint 4, which is now active (7 items, 10–24 Dec).
- Team asked to run the 3 real-user tests using self-registration and record feedback in feedback.md.
- Blocked: CMR-27 still needs Dr. Cherry Aly's and the TA's emails/usernames.

### 10 Dec 2026 — Role rotation recorded (Sprint 3, CMR-35)
- Effective Sprint 3: Ahmed Ehab — Scrum Master → Product Owner; Mahmoud Mohamed — Product Owner → Scrum Master.
- Recorded in `docs/meetings/role-rotation-sprint-3.md` (PR #15, merged 10 Dec 2026 06:08 EET by mahmoud1425; main CI green). CMR-35 moved to Done in Jira 10 Dec 2026 06:13 EET.
- As Product Owner, Ahmed accepted Sprint 2 items CMR-24, CMR-25, CMR-26, CMR-28, CMR-29 and CMR-30 from GitHub evidence; CMR-27 not accepted — still blocked on Dr Cherry Aly's and the TA's emails/usernames.
- Sprint 4 (Jira, verified 10 Dec 2026 07:05 EET, not started yet): CMR-31 and CMR-32 reopened as To Do for new user tests using self-registration; CMR-27 and CMR-34 In Progress; CMR-36 and CMR-37 To Do. CMR-33 stays Done — user #3 feedback is already in main (PR #16) — so it was not reopened.
- Shipped 10 Dec 2026: self-registration (PR #18, merged 06:52 EET, main CI green) — live at https://mahmoud1425.pythonanywhere.com/register; new accounts are created as Reporter with a username only, no password.
