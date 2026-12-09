"""Business rules (the KEY RULES live here, kept free of Flask so they are easy to unit-test).

KEY RULES:
1. A ticket has exactly one technician, and its status can only move one step
   forward: New -> Assigned -> In Progress -> Fixed -> Closed. Only the assigned
   technician may change the status after assignment. (So a ticket can never be
   closed before the technician marks it Fixed.)
2. An Urgent ticket that is still unassigned (status New) more than 2 hours after
   it was reported is OVERDUE.
"""

from datetime import datetime, timedelta, timezone

STATUSES = ("New", "Assigned", "In Progress", "Fixed", "Closed")
CATEGORIES = ("Electrical", "Plumbing", "Furniture", "IT", "Other")
PRIORITIES = ("Low", "Normal", "Urgent")
PRIORITY_WEIGHTS = {"Urgent": 0, "Normal": 1, "Low": 2}
OVERDUE_AFTER = timedelta(hours=2)
MAX_PHOTO_BYTES = 5 * 1024 * 1024
PHOTO_EXTENSIONS = (".jpg", ".jpeg", ".png")


class RuleError(Exception):
    """Raised when a business rule is broken. The message is shown to the user."""


def validate_report(title, category, building, room):
    """Return a list of error messages (empty list = valid)."""
    errors = []
    if len((title or "").strip()) < 5:
        errors.append("Title must be at least 5 characters.")
    if category not in CATEGORIES:
        errors.append("Please choose a valid category.")
    if len((building or "").strip()) < 2:
        errors.append("Building is required.")
    if len((room or "").strip()) < 1:
        errors.append("Room is required.")
    return errors


def validate_photo(filename, size_bytes):
    """Return a list of error messages for an uploaded photo (empty list = valid)."""
    errors = []
    if not (filename or "").lower().endswith(PHOTO_EXTENSIONS):
        errors.append("Photo must be a JPG or PNG image.")
    if size_bytes is not None and size_bytes > MAX_PHOTO_BYTES:
        errors.append("Photo must be at most 5MB.")
    return errors


def priority_weight(priority):
    """Sort weight of a priority: Urgent first, then Normal, then Low."""
    return PRIORITY_WEIGHTS.get(priority, PRIORITY_WEIGHTS["Normal"])


def check_priority(priority):
    if priority not in PRIORITIES:
        raise RuleError("Please choose a valid priority.")


def next_status(current):
    """The only status a ticket may move to from `current` (None if Closed)."""
    index = STATUSES.index(current)
    if index == len(STATUSES) - 1:
        return None
    return STATUSES[index + 1]


def check_assignment(ticket_status, technician_role):
    if ticket_status != "New":
        raise RuleError("Only New tickets can be assigned. A ticket has one technician.")
    if technician_role != "technician":
        raise RuleError("A ticket can only be assigned to a technician.")


def check_status_change(current, new, assigned_technician_id, user_id, user_role):
    if user_role != "technician" or assigned_technician_id != user_id:
        raise RuleError("Only the assigned technician can change the status.")
    if new not in STATUSES:
        raise RuleError("Unknown status.")
    if new != next_status(current):
        raise RuleError(f"Status cannot jump from {current} to {new}.")


def _field(ticket, name):
    try:
        return ticket[name]
    except (TypeError, KeyError, IndexError):
        return getattr(ticket, name, None)


def _as_datetime(value):
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value).strip().replace("Z", ""))


def is_overdue(ticket, now=None):
    """True if an Urgent ticket is still unassigned more than 2 hours after creation."""
    if _field(ticket, "priority") != "Urgent":
        return False
    if _field(ticket, "status") != "New" or _field(ticket, "technician_id") is not None:
        return False
    created_at = _field(ticket, "created_at")
    if created_at is None:
        return False
    if now is None:
        now = datetime.now(timezone.utc).replace(tzinfo=None)
    if getattr(now, "tzinfo", None) is not None:
        now = now.replace(tzinfo=None)
    return now - _as_datetime(created_at) > OVERDUE_AFTER
