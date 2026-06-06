import sqlite3

from flask import current_app, g


def get_db():
    """Return a request-scoped SQLite connection (created once per request)."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the users table if it doesn't exist."""
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
        """
    )
    db.commit()


def init_app(app):
    """Register DB lifecycle hooks and ensure the schema exists."""
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()
