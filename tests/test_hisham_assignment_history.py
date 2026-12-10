"""Hisham Magdy — US-09 / US-08 adapted to the team src/ layout.

Covers what the flat scaffold proved, now against src/webapp.py:
- assign records ticket_history and sets status Assigned
- priority change records ticket_history
- GET /technicians returns technicians
- GET /dispatcher board loads for dispatcher, 403 for others, Urgent first
"""
import sqlite3

from conftest import login


def _create(client):
    login(client, "mohamed_osama")
    client.post("/tickets/new", data={
        "title": "Broken light", "category": "Electrical",
        "building": "Main Building", "room": "B204",
        "description": "Flickers all day"}, follow_redirects=True)
    client.get("/logout")


def _history(app, ticket_id=1):
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM ticket_history WHERE ticket_id = ? ORDER BY id", (ticket_id,)
    ).fetchall()
    conn.close()
    return rows


def test_dispatcher_assigns_and_history_is_recorded(client, app):
    _create(client)
    login(client, "mahmoud")
    resp = client.post("/tickets/1/assign", data={"technician_id": 3},
                       follow_redirects=True)
    assert b"assigned to ahmed_ehab" in resp.data
    rows = _history(app)
    assert len(rows) == 1
    assert rows[0]["action"] == "Assigned"
    assert "ahmed_ehab" in rows[0]["note"]
    assert b"Assigned" in client.get("/tickets/1").data


def test_dispatcher_sets_priority_and_history_is_recorded(client, app):
    _create(client)
    login(client, "mahmoud")
    resp = client.post("/tickets/1/priority", data={"priority": "Urgent"},
                       follow_redirects=True)
    assert b"Priority set to Urgent" in resp.data
    rows = _history(app)
    assert len(rows) == 1
    assert rows[0]["action"] == "Priority changed"
    assert "Urgent" in rows[0]["note"]


def test_technicians_list(client):
    login(client, "mahmoud")
    data = client.get("/technicians").get_json()
    usernames = [t["username"] for t in data]
    assert "ahmed_ehab" in usernames
    assert "hisham" in usernames


def test_dispatcher_board_loads_and_urgent_first(client):
    _create(client)
    login(client, "mohamed_osama")
    client.post("/tickets/new", data={
        "title": "Urgent problem here", "category": "IT",
        "building": "Main Building", "room": "B205",
        "description": "No network"}, follow_redirects=True)
    client.get("/logout")
    login(client, "mahmoud")
    client.post("/tickets/2/priority", data={"priority": "Urgent"},
                follow_redirects=True)
    page = client.get("/dispatcher").data
    assert b"Dispatcher board" in page
    assert page.index(b"Urgent problem") < page.index(b"Broken light")


def test_non_dispatcher_cannot_open_dispatcher_board(client):
    _create(client)
    login(client, "mohamed_osama")
    assert client.post("/tickets/1/priority",
                       data={"priority": "Urgent"}).status_code == 403
    assert client.get("/dispatcher").status_code == 403
