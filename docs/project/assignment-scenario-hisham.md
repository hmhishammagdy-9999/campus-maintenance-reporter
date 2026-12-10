# Sprint 0 — Assignment Scenario (src/ version)
## Hisham Magdy — US-09 + US-08

This is the src/ adaptation of the flat scaffold scenario. It matches the team repo at `mahmoud1425/campus-maintenance-reporter` (main, `src/` layout), not the flat `app.py` scaffold Hisham first ran locally.

## 1. Actors — team repo seed users

| Username | Person | Role |
|---|---|---|
| `mahmoud` | Mahmoud Mohamed | dispatcher |
| `ahmed_ehab` | Ahmed Ehab Makram | technician |
| `hisham` | Hisham Magdy | technician (implements the dispatcher feature) |
| `mohamed_osama` | Mohamed Osama | reporter |
| `mahmoud_ashour` | Mahmoud Ashour | reporter |

Login is by username only, no password (test data). To test the dispatcher flow, log in as `mahmoud`.

## 2. Flow

```
Reporter (mohamed_osama) creates a ticket
  → status = New, priority = Normal, technician = none
Dispatcher (mahmoud) opens /dispatcher
  → board shows all tickets: Urgent first, then oldest first
Dispatcher picks a technician
  → POST /tickets/<id>/assign { technician_id }
  → status = New → Assigned
  → ticket_history row: "Assigned to <username> (ID <id>)"
Dispatcher sets priority
  → POST /tickets/<id>/priority { priority: "Urgent" }
  → ticket_history row: "Priority set to Urgent"
  → board re-sorts, ticket moves to the top
```

Statuses: `New → Assigned → In Progress → Fixed → Closed`
Priorities: `Low / Normal / Urgent` (default `Normal`)

## 3. Rules

1. Only a dispatcher can assign. Others get 403.
2. A technician is required. No `technician_id` → "Please choose a technician."
3. Only New tickets can be assigned. Assigning an Assigned ticket → "Only New tickets can be assigned."
4. The assigned user must be a technician. Otherwise → "A ticket can only be assigned to a technician."
5. Assignment is recorded in `ticket_history` (new in this adaptation — the team repo did not have it before).
6. Only a dispatcher can set priority. Others get 403.
7. Priority must be Low / Normal / Urgent. Otherwise → "Please choose a valid priority."
8. Urgent sorts first on `/dispatcher` (oldest first within the same priority). On `/` the team repo keeps newest first within the same priority.
9. Ticket not found → 404.

## 4. API contract — src/ files

- `GET /technicians` — login required, returns JSON: `[{"id": 3, "name": "ahmed_ehab", "username": "ahmed_ehab"}, ...]`
- `POST /tickets/<id>/assign` — dispatcher only, form or JSON `technician_id`. Form → redirect to ticket detail with flash. JSON → `{"ok": true, "ticket_id": 1, "technician_id": 3, "status": "Assigned"}`
- `POST /tickets/<id>/priority` — dispatcher only, form or JSON `priority`. Form → redirect with flash. JSON → `{"ok": true, "ticket_id": 1, "priority": "Urgent"}`
- `GET /dispatcher` — dispatcher only, renders `src/templates/dispatcher.html`

Files changed for this adaptation:
- `src/db.py` — added `ticket_history` table
- `src/webapp.py` — `record_history()`, history in assign/priority, `GET /technicians`, `GET /dispatcher`, history passed to ticket detail
- `src/templates/dispatcher.html` — new board with inline Assign / Set priority forms
- `src/templates/ticket.html` — History section
- `tests/test_hisham_assignment_history.py` — 5 new tests

## 5. Gherkin — already in the team repo, now with history

See `features/assign_ticket.feature` and `features/priority_overdue.feature`. The new tests in `tests/test_hisham_assignment_history.py` cover the history requirement that the features did not check before.

## 6. How to run (src/ layout)

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
cd src && flask --app "webapp:create_app" run
# open http://127.0.0.1:5000, log in as mahmoud
pytest
behave
```

## 7. Demo script (minutes 1–6)

1. Log in as `mahmoud`. Open `/dispatcher`. Show a New ticket, priority Normal.
2. Pick `ahmed_ehab`, click Assign. Show status Assigned and History: "Assigned to ahmed_ehab".
3. Pick `Urgent`, click Save. Show priority Urgent, row highlighted, ticket on top, History: "Priority set to Urgent".
4. Say: only a dispatcher can do this, and every step is recorded in History.
