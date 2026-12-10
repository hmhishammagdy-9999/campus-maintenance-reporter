# Campus Maintenance Reporter

Students and staff report broken facilities (lights, taps, furniture, IT) with a building,
room, category, description and an optional photo. The facilities dispatcher sets a priority
and assigns each ticket to **one** technician, and the technician moves it to Closed.
Team 14 · Agile Software Engineering (SET 312). Test data only.

**Live demo:** https://mahmoud1425.pythonanywhere.com
## Self-registration
New visitors can create their own Reporter account — no admin needed:
open the live site, follow "Create a reporter account" on the login page (or go to /register), pick a username, and you are logged in immediately. Usernames must be unique; new accounts always get the Reporter role.

## Roles
| Role | Can do |
|---|---|
| Reporter | Create tickets (with an optional JPG/PNG photo, max 5MB), see only their own tickets |
| Dispatcher | See all tickets, set the priority (Low / Normal / Urgent), assign a New ticket to a technician |
| Technician | See assigned tickets, move them forward one step at a time |

Ticket lists are sorted by priority: Urgent first, then Normal, then Low (newest first
within the same priority).

## Key rules (see `src/rules.py`)
1. A ticket has exactly one technician and its status moves one step only:
   `New -> Assigned -> In Progress -> Fixed -> Closed`. Only the assigned technician can
   change it — so a ticket can never be closed before the technician marks it Fixed.
2. An **Urgent** ticket that is still unassigned more than **2 hours** after it was
   reported is flagged **OVERDUE** (highlighted in red in the ticket list).

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd src && flask --app "webapp:create_app" run        # open http://127.0.0.1:5000
```
Test users (pick from the login page) — the seed users are Team 14's own members:

| Username | Person | Role |
|---|---|---|
| `mahmoud` | Mahmoud Mohamed | Dispatcher |
| `ahmed_ehab` | Ahmed Ehab Makram | Technician |
| `hisham` | Hisham Magdy | Technician |
| `mohamed_osama` | Mohamed Osama | Reporter |
| `mahmoud_ashour` | Mahmoud Ashour | Reporter |

## Run with Docker
```bash
docker build -t campus-maintenance .
docker run -p 8000:8000 campus-maintenance           # open http://localhost:8000
```

## Test
```bash
flake8 src tests features                            # linter
pytest --cov=src --cov-fail-under=80                 # unit + app tests (TDD)
behave                                               # Gherkin scenarios (BDD)
```

## Deploy (PythonAnywhere, free)
The app is live at https://mahmoud1425.pythonanywhere.com — see
`docs/project/deployment-plan.md` for the setup and redeploy steps.

## Structure
`src/` app code · `tests/` unit tests · `features/` Gherkin + steps ·
`.github/workflows/ci.yml` CI · `docs/project/` agile documents.
Uploaded photos are stored under `data/uploads/` (local only, not committed).
