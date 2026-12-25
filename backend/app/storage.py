from pathlib import Path
import os
import sqlite3

DATA_DIR = Path(os.getenv("ZANE_DATA_DIR", "data")).resolve()
DB_PATH = DATA_DIR / "zane.sqlite3"

def connect():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA journal_mode=WAL")
    return db

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT NOT NULL DEFAULT 'default',
            role TEXT NOT NULL CHECK(role IN ('user','assistant')),
            content TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
        db.execute("CREATE INDEX IF NOT EXISTS idx_messages_conversation ON messages(conversation_id, id)")

def add_message(role, content, conversation_id="default"):
    if role not in {"user", "assistant"}:
        raise ValueError("Invalid role")
    with connect() as db:
        db.execute("INSERT INTO messages(conversation_id,role,content) VALUES(?,?,?)",
                   (conversation_id, role, content))

def get_history(conversation_id="default", limit=30):
    with connect() as db:
        rows = db.execute("SELECT role,content,created_at FROM messages WHERE conversation_id=? ORDER BY id DESC LIMIT ?",
                          (conversation_id, max(1, min(limit, 100)))).fetchall()
    return [dict(row) for row in reversed(rows)]

def clear_history(conversation_id="default"):
    with connect() as db:
        db.execute("DELETE FROM messages WHERE conversation_id=?", (conversation_id,))
