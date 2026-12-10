import io
import sqlite3

from conftest import login

PNG_BYTES = b"\x89PNG\r\n\x1a\n" + b"0" * 64


def create_ticket(client, title="Broken light", category="Electrical",
                  building="Main Building", room="B204"):
    return client.post("/tickets/new", data={
        "title": title, "category": category, "building": building, "room": room,
        "description": "Flickers all day"}, follow_redirects=True)


def create_ticket_with_photo(client, filename="fault.png", content=PNG_BYTES):
    return client.post("/tickets/new", data={
        "title": "Broken light", "category": "Electrical", "building": "Main Building",
        "room": "B204", "description": "Flickers all day",
        "photo": (io.BytesIO(content), filename)}, content_type="multipart/form-data",
        follow_redirects=True)


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_login_required(client):
    response = client.get("/")
    assert response.status_code == 302 and "/login" in response.headers["Location"]


def test_unknown_user_cannot_log_in(client):
    response = login(client, "nobody")
    assert b"Unknown user" in response.data


def test_logout(client):
    login(client, "mohamed_osama")
    client.get("/logout")
    assert client.get("/").status_code == 302


def test_reporter_creates_ticket(client):
    login(client, "mohamed_osama")
    response = create_ticket(client)
    assert b"Ticket created." in response.data
    assert b"Broken light" in client.get("/").data
    assert b"Main Building" in response.data and b"B204" in response.data


def test_invalid_ticket_is_rejected(client):
    login(client, "mohamed_osama")
    response = create_ticket(client, title="Hi")
    assert response.status_code == 400
    assert b"at least 5 characters" in response.data


def test_ticket_without_building_is_rejected(client):
    login(client, "mohamed_osama")
    response = create_ticket(client, building="")
    assert response.status_code == 400
    assert b"Building is required" in response.data


def test_only_reporter_can_create_ticket(client):
    login(client, "mahmoud")
    assert client.get("/tickets/new").status_code == 403


def test_new_ticket_form_loads(client):
    login(client, "mohamed_osama")
    assert client.get("/tickets/new").status_code == 200


def test_reporter_cannot_see_other_reporters_ticket(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud_ashour")
    assert client.get("/tickets/1").status_code == 403
    assert b"Broken light" not in client.get("/").data


def test_dispatcher_sees_all_tickets(client):
      # CMR-14 (US-09): dispatcher sees every reporter's tickets.
      login(client, "mohamed_osama")
      create_ticket(client, title="Broken light here")
      client.get("/logout")
      login(client, "mahmoud_ashour")
      create_ticket(client, title="Leaking tap here")
      client.get("/logout")
      login(client, "mahmoud")
      page = client.get("/").data
      assert b"Broken light here" in page
      assert b"Leaking tap here" in page
      assert client.get("/tickets/1").status_code == 200
      assert client.get("/tickets/2").status_code == 200
  
def test_missing_ticket_is_404(client):
    login(client, "mahmoud")
    assert client.get("/tickets/999").status_code == 404


def test_valid_photo_is_accepted_and_shown(client, app):
    login(client, "mohamed_osama")
    response = create_ticket_with_photo(client)
    assert b"Ticket created." in response.data
    assert b"/uploads/1_fault.png" in response.data
    assert client.get("/uploads/1_fault.png").status_code == 200


def test_photo_without_photo_is_fine(client):
    login(client, "mohamed_osama")
    assert b"Ticket created." in create_ticket(client).data


def test_text_file_photo_is_rejected(client):
    login(client, "mohamed_osama")
    response = create_ticket_with_photo(client, filename="notes.txt", content=b"hello")
    assert response.status_code == 400
    assert b"JPG or PNG" in response.data


def assign(client, technician_id):
    return client.post("/tickets/1/assign", data={"technician_id": technician_id},
                       follow_redirects=True)


def test_dispatcher_assigns_ticket(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    assert b"Assign to" in client.get("/tickets/1").data
    response = assign(client, 3)
    assert b"assigned to ahmed_ehab" in response.data
    assert b"Assigned" in response.data


def test_ticket_cannot_be_assigned_twice(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    assign(client, 3)
    response = assign(client, 4)
    assert b"Only New tickets can be assigned" in response.data


def test_cannot_assign_to_non_technician(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    assert b"only be assigned to a technician" in assign(client, 1).data


def test_assign_without_choice(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    response = client.post("/tickets/1/assign", data={}, follow_redirects=True)
    assert b"choose a technician" in response.data


def test_dispatcher_sets_priority(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    response = client.post("/tickets/1/priority", data={"priority": "Urgent"},
                           follow_redirects=True)
    assert b"Priority set to Urgent" in response.data


def test_invalid_priority_is_rejected(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    response = client.post("/tickets/1/priority", data={"priority": "Whenever"},
                           follow_redirects=True)
    assert b"valid priority" in response.data


def test_reporter_cannot_set_priority(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    assert client.post("/tickets/1/priority", data={"priority": "Urgent"}).status_code == 403


def test_tickets_sorted_by_priority(client):
    login(client, "mohamed_osama")
    create_ticket(client, title="Normal problem here")
    create_ticket(client, title="Urgent problem here")
    client.get("/logout")
    login(client, "mahmoud")
    client.post("/tickets/2/priority", data={"priority": "Urgent"}, follow_redirects=True)
    page = client.get("/").data
    assert page.index(b"Urgent problem") < page.index(b"Normal problem")


def age_ticket(app, ticket_id, hours):
    connection = sqlite3.connect(app.config["DATABASE"])
    connection.execute(
        "UPDATE tickets SET created_at = datetime('now', ?) WHERE id = ?",
        (f"-{hours} hours", ticket_id))
    connection.commit()
    connection.close()


def test_overdue_badge_for_old_unassigned_urgent_ticket(client, app):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    client.post("/tickets/1/priority", data={"priority": "Urgent"}, follow_redirects=True)
    age_ticket(app, 1, 3)
    page = client.get("/").data
    assert b"OVERDUE" in page
    assert b"OVERDUE" in client.get("/tickets/1").data


def test_fresh_urgent_ticket_is_not_overdue(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    client.post("/tickets/1/priority", data={"priority": "Urgent"}, follow_redirects=True)
    assert b"OVERDUE" not in client.get("/").data


def prepare_assigned(client):
    login(client, "mohamed_osama")
    create_ticket(client)
    client.get("/logout")
    login(client, "mahmoud")
    assign(client, 3)
    client.get("/logout")


def set_status(client, status):
    return client.post("/tickets/1/status", data={"status": status}, follow_redirects=True)


def test_technician_walks_ticket_to_closed(client):
    prepare_assigned(client)
    login(client, "ahmed_ehab")
    assert b"Move to" in client.get("/tickets/1").data
    for status in ("In Progress", "Fixed", "Closed"):
        assert f"Status changed to {status}".encode() in set_status(client, status).data
    assert b"Move to" not in client.get("/tickets/1").data


def test_technician_cannot_skip_status(client):
    prepare_assigned(client)
    login(client, "ahmed_ehab")
    assert b"cannot jump" in set_status(client, "Fixed").data


def test_other_technician_cannot_change_status(client):
    prepare_assigned(client)
    login(client, "hisham")
    assert b"assigned technician" in set_status(client, "In Progress").data
    assert client.get("/tickets/1").status_code == 403
    login(client, "ahmed_ehab")
    assert b"Assigned" in client.get("/tickets/1").data


def test_technician_sees_only_own_tickets(client):
    prepare_assigned(client)
    login(client, "hisham")
    assert b"Broken light" not in client.get("/").data
