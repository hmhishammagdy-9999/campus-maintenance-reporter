# AI usage log
Record every time you use an AI assistant. Be honest and specific. You must be able to explain
anything you commit.

| Date | Member | What I asked | What I used / changed | Did I understand it? How I checked |
|---|---|---|---|---|
| | | | | |
| 2026-12-10 | Ahmed Ehab | Asked Muse to verify my stories CMR-14 (US-09) and CMR-23 (US-19) and add the missing test | Added test_dispatcher_sees_all_tickets in tests/test_app.py on branch feature/ahmed-ehab-dispatcher-sees-all; no app logic changed | Yes - ran pytest (57 passed), flake8 clean, behave 13 passed; checked is_overdue for 30 min / exactly 2h / 3h |
| 2026-12-10 | Ahmed Ehab | Asked Muse to add a Gherkin scenario for US-09 (CMR-14) in dispatcher_view.feature on branch feature/cmr-dispatcher-view | Added features/dispatcher_view.feature (2 scenarios) and a 'was reported by' step in features/steps/ticket_steps.py; no app logic changed | Yes - ran behave (15 scenarios passed), pytest (60 passed), flake8 clean |
