import sqlite3
from datetime import datetime

DB = "tickets.db"

def _conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            priority TEXT,
            assigned_team TEXT,
            description TEXT,
            status TEXT,
            created_at TEXT,
            approved_at TEXT
        )
    """)
    return conn

def create_pending(title, priority, assigned_team, description) -> int:
    with _conn() as c:
        cur = c.execute(
            "INSERT INTO tickets (title, priority, assigned_team, description, status, created_at) "
            "VALUES (?, ?, ?, ?, 'pending_approval', ?)",
            (title, priority, assigned_team, description, datetime.now().isoformat(timespec="seconds")),
        )
        return cur.lastrowid

def set_status(ticket_id: int, status: str) -> None:
    approved = datetime.now().isoformat(timespec="seconds") if status == "approved" else None
    with _conn() as c:
        c.execute("UPDATE tickets SET status = ?, approved_at = ? WHERE id = ?", (status, approved, ticket_id))

def list_tickets() -> list[dict]:
    with _conn() as c:
        return [dict(r) for r in c.execute("SELECT * FROM tickets ORDER BY id DESC")]