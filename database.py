import sqlite3

DB_NAME = "event.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    """Create the events table if it doesn't exist."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                event_id   INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT NOT NULL,
                venue      TEXT NOT NULL,
                event_time TEXT NOT NULL,
                team_size  INTEGER NOT NULL CHECK (team_size > 0),
                fee        REAL NOT NULL CHECK (fee >= 0),
                capacity   INTEGER NOT NULL CHECK (capacity > 0),
                deadline   TEXT NOT NULL
            )
        """)


def add_event(name, venue, event_time, team_size, fee, capacity, deadline):
    """Insert a new event and return its unique ID."""
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO events
               (name, venue, event_time, team_size, fee, capacity, deadline)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (name, venue, event_time, team_size, fee, capacity, deadline),
        )
        return cur.lastrowid


def get_all_events():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM events ORDER BY event_id").fetchall()


def get_event(event_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM events WHERE event_id = ?", (event_id,)
        ).fetchone()


def update_event(event_id, name, venue, event_time, team_size, fee, capacity, deadline):
    with get_connection() as conn:
        cur = conn.execute(
            """UPDATE events
               SET name=?, venue=?, event_time=?, team_size=?,
                   fee=?, capacity=?, deadline=?
               WHERE event_id=?""",
            (name, venue, event_time, team_size, fee, capacity, deadline, event_id),
        )
        return cur.rowcount > 0


def delete_event(event_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM events WHERE event_id = ?", (event_id,))
        return cur.rowcount > 0