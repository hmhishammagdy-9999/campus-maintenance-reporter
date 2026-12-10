def test_register_creates_reporter_and_logs_in(client):
    response = client.post("/register", data={"username": "new_student"},
                           follow_redirects=True)
    assert response.status_code == 200
    assert b"new_student (reporter)" in response.data


def test_register_duplicate_username_rejected(client):
    client.post("/register", data={"username": "taken_name"})
    client.get("/logout")
    response = client.post("/register", data={"username": "taken_name"},
                           follow_redirects=True)
    assert b"already taken" in response.data


def test_register_existing_seed_username_rejected(client):
    response = client.post("/register", data={"username": "mahmoud"},
                           follow_redirects=True)
    assert b"already taken" in response.data


def test_registered_reporter_can_report_and_see_own_ticket(client):
    client.post("/register", data={"username": "fresh_reporter"})
    response = client.post("/tickets/new", data={
        "title": "Dorm light broken", "category": "Electrical",
        "building": "Dorm A", "room": "12",
        "description": "The ceiling light does not work."},
        follow_redirects=True)
    assert b"Dorm light broken" in response.data
