# AI usage log
Record every time you use an AI assistant. Be honest and specific. You must be able to explain
anything you commit.

| Date | Member | What I asked | What I used / changed | Did I understand it? How I checked |
|---|---|---|---|---|
| | | | | |
| 2026-12-10 | Ahmed Ehab | Asked Muse to verify my stories CMR-14 (US-09) and CMR-23 (US-19) and add the missing test | Added test_dispatcher_sees_all_tickets in tests/test_app.py on branch feature/ahmed-ehab-dispatcher-sees-all; no app logic changed | Yes - ran pytest (57 passed), flake8 clean, behave 13 passed; checked is_overdue for 30 min / exactly 2h / 3h |
| 2026-12-10 | Ahmed Ehab | Asked Muse to add a Gherkin scenario for US-09 (CMR-14) in dispatcher_view.feature on branch feature/cmr-dispatcher-view | Added features/dispatcher_view.feature (2 scenarios) and a 'was reported by' step in features/steps/ticket_steps.py; no app logic changed | Yes - ran behave (15 scenarios passed), pytest (60 passed), flake8 clean |
| 2026-12-10 | Ahmed Ehab | Asked Muse to write the Sprint 1 planning summary in docs/meetings/sprint-1-planning.md | Wrote docs/meetings/sprint-1-planning.md on branch feature/ahmed-ehab-sprint-1-planning using only the meeting date (1 Dec 2026) and attendees (all members) Ahmed gave, plus the Sprint 1 story list verified from Jira on 10 Dec 2026; sprint goal quoted only as far as Jira shows it, decisions left TBD, nothing invented | Yes - checked the date is Tuesday 1 Dec 2026 and the 18-story / 47-point list against the Jira backlog page |

| 2026-12-10 | Ahmed Ehab | Asked Muse to do his Sprint 2 tasks CMR-26 (Sprint 1 review + retrospective) and CMR-28 (user testing kit) | Wrote docs/meetings/sprint-1-review.md (review from verified Jira/GitHub facts: 18/18 Done, 47 points, PRs #1-#10 merged, CI green; retro Start/Stop/Continue left TBD for the team meeting), expanded docs/project/feedback.md into a session template, and added docs/project/user-testing-scenario.md (5 tasks on the live PythonAnywhere site); no user opinions invented | Yes - checked Sprint 2 in Jira (CMR-26 and CMR-28 assigned to Ahmed), verified the live site loads with username-only login, and re-checked the Sprint 1 totals (18 stories, 47/47 points) |
