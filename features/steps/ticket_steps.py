from datetime import datetime, timedelta, timezone

from behave import given, then, when


def user_id(context, username):
    import db
    with context.app.app_context():
        return db.get_db().execute(
            "SELECT id FROM users WHERE username = ?", (username,)).fetchone()["id"]


def insert_ticket(context, title, status="New", technician=None, priority="Normal",
                  age_hours=0, reporter="mohamed_osama"):
    import db
    reporter = user_id(context, reporter)
    technician_id = user_id(context, technician) if technician else None
    created_at = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(hours=age_hours)
    with context.app.app_context():
        database = db.get_db()
        cursor = database.execute(
            "INSERT INTO tickets"
            " (title, category, building, room, priority, status, reporter_id,"
            " technician_id, created_at)"
            " VALUES (?, 'Electrical', 'Main Building', 'B204', ?, ?, ?, ?, ?)",
            (title, priority, status, reporter, technician_id,
             created_at.strftime("%Y-%m-%d %H:%M:%S")))
        database.commit()
        context.tickets[title] = cursor.lastrowid


def ticket_row(context, title):
    import db
    with context.app.app_context():
        return db.get_db().execute(
            "SELECT t.status, t.priority, u.username AS technician FROM tickets t"
            " LEFT JOIN users u ON u.id = t.technician_id WHERE t.id = ?",
            (context.tickets[title],)).fetchone()


@given('I am logged in as "{username}"')
def step_login(context, username):
    context.client.post("/login", data={"username": username})


@given('a new ticket "{title}" exists')
def step_new_ticket(context, title):
    insert_ticket(context, title)


@given('a ticket "{title}" was reported by "{username}"')
def step_ticket_reported_by(context, title, username):
    insert_ticket(context, title, reporter=username)


@given('an urgent ticket "{title}" was reported {hours:d} hours ago')
def step_urgent_ticket(context, title, hours):
    insert_ticket(context, title, priority="Urgent", age_hours=hours)


@given('a ticket "{title}" is assigned to "{technician}" with status "{status}"')
def step_assigned_ticket(context, title, technician, status):
    insert_ticket(context, title, status=status, technician=technician)


@when('I report a ticket titled "{title}" in category "{category}"'
      ' in building "{building}" room "{room}"')
def step_report(context, title, category, building, room):
    context.response = context.client.post("/tickets/new", data={
        "title": title, "category": category, "building": building, "room": room,
        "description": ""}, follow_redirects=True)


@when('I report a ticket titled "{title}" in category "{category}" without a building')
def step_report_no_building(context, title, category):
    context.response = context.client.post("/tickets/new", data={
        "title": title, "category": category, "building": "", "room": "B204",
        "description": ""}, follow_redirects=True)


@when('I report a ticket titled "{title}" in category "{category}" without a room')
def step_report_no_room(context, title, category):
    context.response = context.client.post("/tickets/new", data={
        "title": title, "category": category, "building": "Main Building", "room": "",
        "description": ""}, follow_redirects=True)


@when('I assign ticket "{title}" to "{technician}"')
def step_assign(context, title, technician):
    context.response = context.client.post(
        f"/tickets/{context.tickets[title]}/assign",
        data={"technician_id": user_id(context, technician)}, follow_redirects=True)


@when('I change ticket "{title}" to status "{status}"')
def step_change(context, title, status):
    context.response = context.client.post(
        f"/tickets/{context.tickets[title]}/status",
        data={"status": status}, follow_redirects=True)


@when('I set ticket "{title}" priority to "{priority}"')
def step_priority(context, title, priority):
    context.response = context.client.post(
        f"/tickets/{context.tickets[title]}/priority",
        data={"priority": priority}, follow_redirects=True)


@when('I open the ticket list')
def step_open_list(context):
    context.response = context.client.get("/")


@when('I filter the ticket list by status "{status}"')
def step_filter_list(context, status):
    context.response = context.client.get(f"/?status={status}")


@then('the filtered list shows "{title}"')
def step_filtered_list(context, title):
    assert title in context.response.get_data(as_text=True)


@then('I see the message "{message}"')
def step_message(context, message):
    assert message in context.response.get_data(as_text=True)


@then('ticket "{title}" has status "{status}"')
def step_status(context, title, status):
    assert ticket_row(context, title)["status"] == status


@then('ticket "{title}" has priority "{priority}"')
def step_priority_check(context, title, priority):
    assert ticket_row(context, title)["priority"] == priority


@then('ticket "{title}" is assigned to "{technician}"')
def step_technician(context, title, technician):
    assert ticket_row(context, title)["technician"] == technician


@then('my ticket list shows "{title}"')
def step_list(context, title):
    page = context.client.get("/").get_data(as_text=True)
    assert title in page


@then('the ticket list does not show "{text}"')
def step_list_without(context, text):
    assert text not in context.response.get_data(as_text=True)


@when('I open ticket "{title}"')
def step_open_ticket(context, title):
    context.response = context.client.get(f"/tickets/{context.tickets[title]}")


@then('I am blocked with status {code:d}')
def step_blocked(context, code):
    assert context.response.status_code == code


@then('the ticket list shows "{first}" before "{second}"')
def step_list_order(context, first, second):
    page = context.client.get("/").get_data(as_text=True)
    assert page.index(first) < page.index(second)


@when('I register a new reporter account "{username}"')
def step_register(context, username):
    context.response = context.client.post(
        "/register", data={"username": username}, follow_redirects=True)
