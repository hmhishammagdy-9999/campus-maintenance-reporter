from datetime import datetime, timedelta

import pytest

import rules


@pytest.mark.parametrize("current,expected", [
    ("New", "Assigned"),
    ("Assigned", "In Progress"),
    ("In Progress", "Fixed"),
    ("Fixed", "Closed"),
    ("Closed", None),
])
def test_next_status_moves_one_step(current, expected):
    assert rules.next_status(current) == expected


def test_valid_report_has_no_errors():
    assert rules.validate_report("Broken light", "Electrical", "Main Building", "B204") == []


def test_invalid_report_collects_all_errors():
    errors = rules.validate_report("Hi", "Magic", "", "")
    assert len(errors) == 4


def test_assignment_only_for_new_tickets():
    with pytest.raises(rules.RuleError):
        rules.check_assignment("Assigned", "technician")


def test_assignment_only_to_technicians():
    with pytest.raises(rules.RuleError):
        rules.check_assignment("New", "reporter")


def test_assignment_of_new_ticket_to_technician_is_allowed():
    rules.check_assignment("New", "technician")


def test_status_cannot_skip_steps():
    with pytest.raises(rules.RuleError, match="cannot jump"):
        rules.check_status_change("Assigned", "Fixed", 3, 3, "technician")


def test_status_cannot_go_backwards():
    with pytest.raises(rules.RuleError):
        rules.check_status_change("Fixed", "In Progress", 3, 3, "technician")


def test_only_assigned_technician_can_change_status():
    with pytest.raises(rules.RuleError, match="assigned technician"):
        rules.check_status_change("Assigned", "In Progress", 3, 4, "technician")


def test_non_technician_cannot_change_status():
    with pytest.raises(rules.RuleError):
        rules.check_status_change("Assigned", "In Progress", 3, 3, "dispatcher")


def test_unknown_status_is_rejected():
    with pytest.raises(rules.RuleError, match="Unknown"):
        rules.check_status_change("Assigned", "Flying", 3, 3, "technician")


def test_valid_status_change_is_allowed():
    rules.check_status_change("Assigned", "In Progress", 3, 3, "technician")


def test_priority_weights_sort_urgent_first():
    ordered = sorted(rules.PRIORITIES, key=rules.priority_weight)
    assert ordered == ["Urgent", "Normal", "Low"]


def test_unknown_priority_is_rejected():
    with pytest.raises(rules.RuleError, match="valid priority"):
        rules.check_priority("Whenever")


def test_known_priorities_are_allowed():
    for priority in ("Low", "Normal", "Urgent"):
        rules.check_priority(priority)


NOW = datetime(2026, 1, 1, 12, 0, 0)


def make_ticket(priority="Urgent", status="New", technician_id=None, age_hours=3):
    created = NOW - timedelta(hours=age_hours)
    return {"priority": priority, "status": status, "technician_id": technician_id,
            "created_at": created.strftime("%Y-%m-%d %H:%M:%S")}


def test_urgent_unassigned_old_ticket_is_overdue():
    assert rules.is_overdue(make_ticket(), NOW) is True


def test_urgent_assigned_ticket_is_not_overdue():
    assert rules.is_overdue(make_ticket(status="Assigned", technician_id=3), NOW) is False


def test_urgent_fresh_ticket_is_not_overdue():
    assert rules.is_overdue(make_ticket(age_hours=0.5), NOW) is False


def test_normal_old_unassigned_ticket_is_not_overdue():
    assert rules.is_overdue(make_ticket(priority="Normal"), NOW) is False


def test_low_old_unassigned_ticket_is_not_overdue():
    assert rules.is_overdue(make_ticket(priority="Low"), NOW) is False


def test_valid_photo_has_no_errors():
    assert rules.validate_photo("fault.jpg", 1024) == []
    assert rules.validate_photo("fault.PNG", 1024) == []


def test_photo_with_wrong_type_is_rejected():
    assert rules.validate_photo("notes.txt", 1024) != []


def test_oversize_photo_is_rejected():
    assert rules.validate_photo("fault.png", rules.MAX_PHOTO_BYTES + 1) != []


def test_photo_at_exactly_max_size_is_allowed():
    assert rules.validate_photo("fault.png", rules.MAX_PHOTO_BYTES) == []


def test_title_with_exactly_5_characters_is_accepted():
    assert rules.validate_report("Light", "Electrical", "Main Building", "B204") == []


def test_title_with_4_characters_is_rejected():
    assert rules.validate_report("Ligh", "Electrical", "Main Building", "B204") == [
        "Title must be at least 5 characters."
    ]


def test_photo_jpeg_is_accepted():
    assert rules.validate_photo("fault.jpeg", 1024) == []
