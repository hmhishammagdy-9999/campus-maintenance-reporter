# Sprint 3 — Review & Retrospective

**Sprint:** CMR Sprint 3 (10 Dec 2026, closed early so the remaining validation work could be reorganized into Sprint 4)
**Goal:** Real-user validation: 3 real users test the live site, honest feedback in feedback.md, at least one improvement shipped, and the PO/SM role rotation.

## Completed
- **CMR-38 — Self-registration** (Story, 3 pts): a new visitor can create a Reporter account at /register and is logged in immediately; taken usernames are rejected. Shipped in PR #18 with green CI (lint, unit tests, Gherkin) and deployed to https://mahmoud1425.pythonanywhere.com, verified live with a test Reporter account.
- **CMR-35 — Role rotation:** Mahmoud Mohamed is now Scrum Master and Ahmed Ehab is Product Owner; the stand-up log was started (PR #14).

## Carried over to Sprint 4 (honest status)
- CMR-27 — Add Dr. Cherry Aly and the TA to GitHub and Jira: blocked, waiting for their emails/usernames.
- CMR-31 / CMR-32 / CMR-33 — The three real-user tests: not yet run; the testers can now self-register on the live site, which removes the account-setup friction.
- CMR-34 — Apply at least one improvement from the feedback: starts as soon as the first feedback lands.

## Retrospective
- Went well: the registration feature went from idea to live in one morning, with CI catching two defects before merge — the pipeline protected main both times.
- To improve: Jira statuses must only move when the underlying work is really done; the board was corrected the same day so it matches reality.
- Action: the whole team runs the user tests in Sprint 4 and records feedback in feedback.md through pull requests.
