import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    role TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    category TEXT NOT NULL,
    building TEXT NOT NULL,
    room TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'Normal',
    photo TEXT,
    status TEXT NOT NULL DEFAULT 'New',
    reporter_id INTEGER NOT NULL REFERENCES users(id),
    technician_id INTEGER REFERENCES users(id),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS ticket_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL REFERENCES tickets(id),
    actor_id INTEGER REFERENCES users(id),
    action TEXT NOT NULL,
    note TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

# Test data only: no real people.
SEED_USERS = [
    ("mohamed_osama", "reporter"),
    ("mahmoud_ashour", "reporter"),
    ("ahmed_ehab", "technician"),
    ("hisham", "technician"),
    ("mahmoud", "dispatcher"),
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(error=None):
    database = g.pop("db", None)
    if database is not None:
        database.close()


def init_db():
    database = get_db()
    database.executescript(SCHEMA)
    if database.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        database.executemany("INSERT INTO users (username, role) VALUES (?, ?)", SEED_USERS)
    database.commit()
