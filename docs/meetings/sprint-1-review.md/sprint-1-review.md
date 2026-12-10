# Sprint 1 Review & Retrospective — Campus Maintenance Reporter

**Sprint:** CMR Sprint 1, 10–17 Dec 2026 (completed early on 10 Dec 2026)
**Goal:** Deliver the verified MVP end to end: every MVP story has Gherkin coverage and an owner PR merged with green CI.

## Review — what was delivered
- All 18 MVP stories Done (47/47 story points); US-08 (filter by status) also delivered.
- 10 pull requests merged; every team member has commits on main; GitHub Actions CI green (flake8, pytest with coverage gate, behave).
- Working product: login by role, report a problem with photo (JPG/PNG up to 5MB), dispatcher assignment and priority (Urgent first), OVERDUE flag for urgent tickets unassigned over 2 hours, technician status flow (New → Assigned → In Progress → Fixed → Closed), role-based access protection.
- Deployment moved to Sprint 2 (live on PythonAnywhere).

## Retrospective
- Went well: the whole MVP scope finished on the first day; CI caught errors early; everyone contributed.
- To improve: one PR (PR #5) was merged without a recorded review — from now on every PR needs at least one approval before merging.
- Action items for Sprint 2: deployment documentation, v1.0 release, real-user testing kit, demo plan, instructor/TA access.
