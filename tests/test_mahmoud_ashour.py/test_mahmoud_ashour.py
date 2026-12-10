"""Tests for Mahmoud Ashour's stories.

CMR-19 (US-13): technician sees only his assigned tickets.
CMR-20 (US-14): technician moves his ticket one step forward.
CMR-22 (US-16): technician cannot skip a status step.
CMR-11 (US-06): reporter sees the assigned technician.
CMR-13 (US-08): reporter filters his tickets by status.
"""

from conftest import login


def create_ticket(client, title):
    return client.post(
        "/tickets/new",
        data={
            "title": title,
            "category": "Electrical",
            "building": "Main Building",
            "room": "B204",
            "description": "Needs fixing",
        },
        follow_redirects=True,
    )


def assign(client, ticket_id, technician_id):
    return client.post(
        f"/tickets/{ticket_id}/assign",
        data={"technician_id": technician_id},
        follow_redirects=True,
    )


def two_tickets_assigned(client):
    """Create two tickets and assign them to two technicians."""
    login(client, "mohamed_osama")
    create_ticket(client, "Broken light")
    create_ticket(client, "Leaking tap")
    client.get("/logout")
    login(client, "mahmoud")
    assign(client, 1, 3)
    assign(client, 2, 4)
    client.get("/logout")


def test_technician_sees_only_his_assigned_tickets(client):
    two_tickets_assigned(client)
    login(client, "ahmed_ehab")
    page = client.get("/").data
    assert b"Broken light" in page
    assert b"Leaking tap" not in page


def test_technician_moves_his_ticket_one_step_forward(client):
    two_tickets_assigned(client)
    login(client, "ahmed_ehab")
    response = client.post(
        "/tickets/1/status",
        data={"status": "In Progress"},
        follow_redirects=True,
    )
    assert b"Status changed to In Progress" in response.data


def test_technician_cannot_skip_a_step(client):
    two_tickets_assigned(client)
    login(client, "ahmed_ehab")
    response = client.post(
        "/tickets/1/status",
        data={"status": "Fixed"},
        follow_redirects=True,
    )
    assert b"cannot jump" in response.data


def test_other_technician_cannot_change_status(client):
    two_tickets_assigned(client)
    login(client, "hisham")
    response = client.post(
        "/tickets/1/status",
        data={"status": "In Progress"},
        follow_redirects=True,
    )
    assert b"assigned technician" in response.data


def test_reporter_sees_assigned_technician(client):
    two_tickets_assigned(client)
    login(client, "mohamed_osama")
    page = client.get("/").data
    assert b"ahmed_ehab" in page
    detail = client.get("/tickets/1").data
    assert b"ahmed_ehab" in detail


def test_reporter_filters_his_tickets_by_status(client):
    two_tickets_assigned(client)
    login(client, "mohamed_osama")
    assigned = client.get("/?status=Assigned").data
    assert b"Broken light" in assigned
    assert b"Leaking tap" in assigned
    new = client.get("/?status=New").data
    assert b"Broken light" not in new
    assert b"Leaking tap" not in new
    in_progress = client.get("/?status=In+Progress").data
    assert b"Broken light" not in in_progress


def test_unknown_status_filter_shows_all_tickets(client):
    two_tickets_assigned(client)
    login(client, "mohamed_osama")
    page = client.get("/?status=Flying").data
    assert b"Broken light" in page
    assert b"Leaking tap" in page
