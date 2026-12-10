# Sprint 1 Review + Retrospective — 10 December 2026

- **Sprint:** 10–17 December 2026 (dates as shown in Jira)
- **Sprint goal (Jira, text truncated in the board view):** "Deliver the verified MVP end to end: every MVP story has Gherkin coverage and an owner PR merged wit…"
- **Written by:** Ahmed Ehab Mokram (Scrum Master), from Jira and GitHub records verified on 10 December 2026.

## Review

### Result

- **Planned:** 18 stories, 47 story points.
- **Completed:** 18 of 18 stories Done, 47 of 47 points.
- **Velocity:** 47 points.
- **Accepted:** all 18 stories (every story is Done in Jira).
- **Rejected / carried over:** none. The Backlog is empty — every story is in Sprint 1 and Done.
- **Pull requests:** PRs #1 to #10 are all merged; no open PRs. CI on `main` is green (check `test`: success, head `3b592d1`).

### Stories completed (all Done)

| Owner | Stories |
|---|---|
| Mahmoud Mohamed | CMR-5 (US-01, 2), CMR-8 (US-04, 2), CMR-10 (US-05, 3), CMR-12 (US-07, 2), CMR-21 (US-15, 3) |
| Mohamed Osama | CMR-6 (US-02, 3), CMR-7 (US-03, 2), CMR-9 (US-17, 3) |
| Mahmoud Ashour | CMR-11 (US-06, 2), CMR-19 (US-13, 2), CMR-20 (US-14, 3), CMR-22 (US-16, 2) |
| Ahmed Ehab | CMR-14 (US-09, 2), CMR-23 (US-19, 5) |
| Hisham Magdy | CMR-15 (US-10, 3), CMR-16 (US-11, 3), CMR-17 (US-12, 2), CMR-18 (US-18, 3) |

### Pull requests merged in Sprint 1

- PR #1 — Mahmoud Ashour, CMR-13 status filter.
- PR #2 — Ahmed Ehab, dispatcher-sees-all test for CMR-14 (US-09).
- PR #3 — Mohamed Osama, boundary tests.
- PR #4 — Mahmoud Mohamed, access-control Gherkin (CMR-5, CMR-8, CMR-10, CMR-12). Approved by Ahmed.
- PR #5 — Hisham Magdy, dispatcher assignment history (US-09 / US-08).
- PR #6 — Ahmed Ehab, dispatcher-view Gherkin for US-09 (CMR-14).
- PR #7 — Mahmoud Mohamed, technician-view Gherkin (CMR-11, CMR-19).
- PR #8 — Mahmoud Mohamed, assignment-rule Gherkin (CMR-17, CMR-18).
- PR #9 — Mahmoud Ashour, Render deployment plan. Approved by Ahmed.
- PR #10 — Ahmed Ehab, Sprint 1 planning summary (1 Dec 2026).

### Deployment

- The app is live on PythonAnywhere: https://mahmoud1425.pythonanywhere.com (verified 10 December 2026 — login page loads, username-only login with the five demo users).
- The team decided to deploy on PythonAnywhere instead of Render, so the Render deployment plan from PR #9 is outdated and will be replaced in Sprint 2 (CMR-25).

## Retrospective

### What went well (observed facts)

- Every planned story finished: 18/18 Done, 47/47 points, nothing carried over.
- Every PR was reviewed by a teammate (no self-merges) and CI was green on `main` at the end of the sprint.
- The board was kept up to date: both of Ahmed's stories (CMR-14, CMR-23) and Hisham's four stories (CMR-15 to CMR-18) were moved to Done when finished.

### What went wrong (observed facts)

- CI failed on PR #2 twice over indentation (test written with 6 spaces instead of 4, then over-corrected to 2 spaces) before the correct 4-space fix.
- CI failed on PR #6 over one trailing-whitespace line (`W291` in `ticket_steps.py`).
- The Render deployment plan (PR #9) was merged and then replaced the same day by the decision to use PythonAnywhere — the doc became outdated immediately.
- The sprint goal text is truncated in the Jira board view, so the full goal wording is not on record.

### Start / Stop / Continue

TBD — to be agreed by the team in the retrospective meeting, not written here in advance.

### Action items

TBD — to be agreed by the team in the retrospective meeting, with an owner per item.

### What did user feedback change?

Nothing yet — 0 of 3 real users so far. The three real-user sessions are planned for Sprint 3 (run by Mohamed Osama, Hisham Magdy and Mahmoud Ashour), recorded in `docs/project/feedback.md`.
