import os
from datetime import datetime, timezone
from functools import wraps

from flask import (Flask, abort, flash, g, jsonify, redirect, render_template,
                   request, send_from_directory, session, url_for)
from werkzeug.utils import secure_filename

import db
import rules


def create_app(config=None):
    app = Flask(__name__)
    default_db = os.environ.get("DATABASE", os.path.join(os.getcwd(), "data", "app.db"))
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-secret-change-me"),
        DATABASE=default_db,
    )
    if config:
        app.config.update(config)
    db_dir = os.path.dirname(os.path.abspath(app.config["DATABASE"]))
    if "UPLOAD_FOLDER" not in app.config:
        app.config["UPLOAD_FOLDER"] = os.path.join(db_dir, "uploads")
    os.makedirs(db_dir, exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    app.teardown_appcontext(db.close_db)
    with app.app_context():
        db.init_db()

    @app.before_request
    def load_user():
        user_id = session.get("user_id")
        g.user = None
        if user_id is not None:
            g.user = db.get_db().execute(
                "SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                return redirect(url_for("login"))
            return view(*args, **kwargs)
        return wrapped

    def role_required(role):
        def decorator(view):
            @wraps(view)
            @login_required
            def wrapped(*args, **kwargs):
                if g.user["role"] != role:
                    abort(403)
                return view(*args, **kwargs)
            return wrapped
        return decorator

    def get_ticket_or_404(ticket_id):
        ticket = db.get_db().execute(
            """SELECT t.*, r.username AS reporter_name, tech.username AS technician_name
               FROM tickets t
               JOIN users r ON r.id = t.reporter_id
               LEFT JOIN users tech ON tech.id = t.technician_id
               WHERE t.id = ?""", (ticket_id,)).fetchone()
        if ticket is None:
            abort(404)
        return ticket

    def with_overdue(ticket):
        # created_at is stored by SQLite in UTC, so compare in UTC too.
        ticket = dict(ticket)
        ticket["overdue"] = rules.is_overdue(
            ticket, datetime.now(timezone.utc).replace(tzinfo=None))
        return ticket

    def record_history(database, ticket_id, actor_id, action, note):
        """Hisham — US-09/US-08: every assign and priority change is recorded."""
        database.execute(
            "INSERT INTO ticket_history (ticket_id, actor_id, action, note)"
            " VALUES (?, ?, ?, ?)", (ticket_id, actor_id, action, note))

    @app.route("/health")
    def health():
        return {"status": "ok"}

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            user = db.get_db().execute(
                "SELECT * FROM users WHERE username = ?",
                (request.form.get("username", "").strip(),)).fetchone()
            if user is None:
                flash("Unknown user.")
            else:
                session.clear()
                session["user_id"] = user["id"]
                return redirect(url_for("index"))
        users = db.get_db().execute("SELECT * FROM users ORDER BY id").fetchall()
        return render_template("login.html", users=users)

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            if not username:
                flash("Please choose a username.")
            else:
                database = db.get_db()
                existing = database.execute(
                    "SELECT * FROM users WHERE username = ?", (username,)).fetchone()
                if existing is not None:
                    flash("That username is already taken.")
                else:
                    cursor = database.execute(
                        "INSERT INTO users (username, role) VALUES (?, 'reporter')",
                        (username,))
                    database.commit()
                    session.clear()
                    session["user_id"] = cursor.lastrowid
                    flash(f"Welcome, {username}! Your reporter account is ready.")
                    return redirect(url_for("index"))
        return render_template("register.html")
        
    @app.route("/")
    @login_required
    def index():
        query = """SELECT t.*, tech.username AS technician_name
                   FROM tickets t LEFT JOIN users tech ON tech.id = t.technician_id"""
        if g.user["role"] == "reporter":
            rows = db.get_db().execute(
                query + " WHERE t.reporter_id = ?", (g.user["id"],)).fetchall()
        elif g.user["role"] == "technician":
            rows = db.get_db().execute(
                query + " WHERE t.technician_id = ?", (g.user["id"],)).fetchall()
        else:
            rows = db.get_db().execute(query).fetchall()
        tickets = [with_overdue(row) for row in rows]
        tickets.sort(key=lambda t: (rules.priority_weight(t["priority"]), -t["id"]))
        # CMR-13 (US-08): filter the list by status, e.g. /?status=Fixed.
        # An unknown status is ignored, so the full list is shown.
        status_filter = request.args.get("status", "").strip()
        if status_filter in rules.STATUSES:
            tickets = [t for t in tickets if t["status"] == status_filter]
        else:
            status_filter = ""
        return render_template("tickets.html", tickets=tickets,
                               statuses=rules.STATUSES,
                               status_filter=status_filter)

    @app.route("/technicians", methods=["GET"])
    @login_required
    def list_technicians():
        """Hisham — US-09: JSON list for the assign dropdown."""
        rows = db.get_db().execute(
            "SELECT id, username FROM users WHERE role = 'technician' ORDER BY username"
        ).fetchall()
        return jsonify([{"id": r["id"], "name": r["username"],
                         "username": r["username"]} for r in rows])

    @app.route("/dispatcher", methods=["GET"])
    @role_required("dispatcher")
    def dispatcher_board():
        """Hisham — US-09/US-08: Dispatcher board, Urgent first, then oldest first."""
        rows = db.get_db().execute(
            """SELECT t.*, r.username AS reporter_name,
                      tech.username AS technician_name
               FROM tickets t
               JOIN users r ON r.id = t.reporter_id
               LEFT JOIN users tech ON tech.id = t.technician_id"""
        ).fetchall()
        tickets = [with_overdue(row) for row in rows]
        # Urgent first, then oldest first (Hisham's scenario; index keeps newest first).
        tickets.sort(key=lambda t: (rules.priority_weight(t["priority"]), t["created_at"]))
        technicians = db.get_db().execute(
            "SELECT id, username FROM users WHERE role = 'technician' ORDER BY username"
        ).fetchall()
        return render_template("dispatcher.html", tickets=tickets,
                               technicians=technicians, priorities=rules.PRIORITIES)

    @app.route("/tickets/new", methods=["GET", "POST"])
    @role_required("reporter")
    def new_ticket():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            category = request.form.get("category", "")
            building = request.form.get("building", "").strip()
            room = request.form.get("room", "").strip()
            description = request.form.get("description", "").strip()
            photo = request.files.get("photo")
            has_photo = photo is not None and photo.filename != ""
            errors = rules.validate_report(title, category, building, room)
            photo_size = None
            if has_photo:
                photo.seek(0, os.SEEK_END)
                photo_size = photo.tell()
                photo.seek(0)
                errors += rules.validate_photo(photo.filename, photo_size)
            if errors:
                for error in errors:
                    flash(error)
                return render_template("new_ticket.html", categories=rules.CATEGORIES,
                                       priorities=rules.PRIORITIES,
                                       form=request.form), 400
            database = db.get_db()
            cursor = database.execute(
                "INSERT INTO tickets"
                " (title, description, category, building, room, reporter_id)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                (title, description, category, building, room, g.user["id"]))
            ticket_id = cursor.lastrowid
            if has_photo:
                filename = f"{ticket_id}_{secure_filename(photo.filename)}"
                photo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
                database.execute("UPDATE tickets SET photo = ? WHERE id = ?",
                                 (filename, ticket_id))
            database.commit()
            flash("Ticket created.")
            return redirect(url_for("ticket_detail", ticket_id=ticket_id))
        return render_template("new_ticket.html", categories=rules.CATEGORIES,
                               priorities=rules.PRIORITIES, form={})

    @app.route("/uploads/<path:filename>")
    @login_required
    def uploaded_photo(filename):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    @app.route("/tickets/<int:ticket_id>")
    @login_required
    def ticket_detail(ticket_id):
        ticket = get_ticket_or_404(ticket_id)
        role = g.user["role"]
        allowed = (role == "dispatcher"
                   or (role == "reporter" and ticket["reporter_id"] == g.user["id"])
                   or (role == "technician" and ticket["technician_id"] == g.user["id"]))
        if not allowed:
            abort(403)
        technicians = []
        if role == "dispatcher" and ticket["status"] == "New":
            technicians = db.get_db().execute(
                "SELECT * FROM users WHERE role = 'technician'").fetchall()
        history = db.get_db().execute(
            """SELECT h.*, u.username AS actor_name FROM ticket_history h
               LEFT JOIN users u ON u.id = h.actor_id
               WHERE h.ticket_id = ? ORDER BY h.created_at ASC, h.id ASC""",
            (ticket_id,)).fetchall()
        return render_template("ticket.html", ticket=with_overdue(ticket),
                               technicians=technicians, priorities=rules.PRIORITIES,
                               history=history,
                               next_status=rules.next_status(ticket["status"]))

    @app.route("/tickets/<int:ticket_id>/assign", methods=["POST"])
    @role_required("dispatcher")
    def assign(ticket_id):
        ticket = get_ticket_or_404(ticket_id)
        database = db.get_db()
        data = request.get_json(silent=True) or {}
        tech_id = data.get("technician_id") or request.form.get("technician_id", type=int)
        technician = None
        if tech_id is not None:
            technician = database.execute(
                "SELECT * FROM users WHERE id = ?", (tech_id,)).fetchone()
        try:
            if technician is None:
                raise rules.RuleError("Please choose a technician.")
            rules.check_assignment(ticket["status"], technician["role"])
        except rules.RuleError as error:
            if request.is_json or data:
                return jsonify({"error": str(error)}), 400
            flash(str(error))
        else:
            database.execute(
                "UPDATE tickets SET technician_id = ?, status = 'Assigned' WHERE id = ?",
                (technician["id"], ticket_id))
            record_history(database, ticket_id, g.user["id"], "Assigned",
                           f"Assigned to {technician['username']} (ID {technician['id']})")
            database.commit()
            if request.is_json or data:
                return jsonify({"ok": True, "ticket_id": ticket_id,
                                "technician_id": technician["id"], "status": "Assigned"})
            flash(f"Ticket assigned to {technician['username']}.")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))

    @app.route("/tickets/<int:ticket_id>/priority", methods=["POST"])
    @role_required("dispatcher")
    def set_priority(ticket_id):
        get_ticket_or_404(ticket_id)
        data = request.get_json(silent=True) or {}
        priority = data.get("priority") or request.form.get("priority", "")
        try:
            rules.check_priority(priority)
        except rules.RuleError as error:
            if request.is_json or data:
                return jsonify({"error": str(error)}), 400
            flash(str(error))
        else:
            database = db.get_db()
            database.execute("UPDATE tickets SET priority = ? WHERE id = ?",
                             (priority, ticket_id))
            record_history(database, ticket_id, g.user["id"], "Priority changed",
                           f"Priority set to {priority}")
            database.commit()
            if request.is_json or data:
                return jsonify({"ok": True, "ticket_id": ticket_id, "priority": priority})
            flash(f"Priority set to {priority}.")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))

    @app.route("/tickets/<int:ticket_id>/status", methods=["POST"])
    @role_required("technician")
    def change_status(ticket_id):
        ticket = get_ticket_or_404(ticket_id)
        new_status = request.form.get("status", "")
        try:
            rules.check_status_change(ticket["status"], new_status, ticket["technician_id"],
                                      g.user["id"], g.user["role"])
        except rules.RuleError as error:
            flash(str(error))
            if ticket["technician_id"] != g.user["id"]:
                return redirect(url_for("index"))
        else:
            database = db.get_db()
            database.execute("UPDATE tickets SET status = ? WHERE id = ?",
                             (new_status, ticket_id))
            database.commit()
            flash(f"Status changed to {new_status}.")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))

    return app
