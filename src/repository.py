"""Bounded SQLite storage, isolated to one in-memory session by default."""
import sqlite3
from datetime import datetime
from threading import RLock

from .models import Memory

MAX_MEMORIES = 500


class CapacityError(ValueError):
    """The memory store has reached its configured limit."""


class MemoryRepository:
    def __init__(self) -> None:
        self._lock = RLock()
        self._db = sqlite3.connect(":memory:", check_same_thread=False)
        self._db.row_factory = sqlite3.Row
        with self._db:
            self._db.execute("""
                CREATE TABLE memories (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    category TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)

    def add(self, title: str, content: str, category: str, created_at: datetime) -> Memory:
        with self._lock, self._db:
            count = self._db.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
            if count >= MAX_MEMORIES:
                raise CapacityError(f"Store capacity reached ({MAX_MEMORIES} memories).")
            cursor = self._db.execute(
                "INSERT INTO memories(title, content, category, created_at) VALUES (?, ?, ?, ?)",
                (title, content, category, created_at.isoformat()),
            )
            return Memory(cursor.lastrowid, title, content, category, created_at)

    def all(self) -> list[Memory]:
        with self._lock:
            rows = self._db.execute(
                "SELECT id, title, content, category, created_at FROM memories ORDER BY created_at DESC, id DESC"
            ).fetchall()
        return [
            Memory(row["id"], row["title"], row["content"], row["category"],
                   datetime.fromisoformat(row["created_at"]))
            for row in rows
        ]

    def delete(self, memory_id: int) -> bool:
        with self._lock, self._db:
            return self._db.execute("DELETE FROM memories WHERE id = ?", (memory_id,)).rowcount == 1

    def clear(self) -> None:
        with self._lock, self._db:
            self._db.execute("DELETE FROM memories")

    def count(self) -> int:
        with self._lock:
            return int(self._db.execute("SELECT COUNT(*) FROM memories").fetchone()[0])
