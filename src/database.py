"""
database.py — MySQL connection manager with context-manager support.
"""
import os
import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager


# ── Default config (override via environment variables) ─────────────────────
DB_CONFIG = {
    "host":     os.getenv("DB_HOST",     "localhost"),
    "port":     int(os.getenv("DB_PORT", 3306)),
    "user":     os.getenv("DB_USER",     "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME",     "student_result_db"),
    "autocommit": False,
}


class DatabaseManager:
    """Handles MySQL connection lifecycle."""

    def __init__(self, config: dict = None):
        self.config = config or DB_CONFIG
        self._connection = None

    # ── Public API ───────────────────────────────────────────────────────────

    def connect(self) -> bool:
        """Open database connection. Returns True on success."""
        try:
            self._connection = mysql.connector.connect(**self.config)
            return self._connection.is_connected()
        except Error as exc:
            print(f"\n  [DB ERROR] Could not connect: {exc}")
            return False

    def disconnect(self):
        """Close database connection if open."""
        if self._connection and self._connection.is_connected():
            self._connection.close()

    def is_connected(self) -> bool:
        return bool(self._connection and self._connection.is_connected())

    @contextmanager
    def get_cursor(self, dictionary: bool = True):
        """Yield a cursor; commit on success, rollback on exception."""
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")
        cursor = self._connection.cursor(dictionary=dictionary)
        try:
            yield cursor
            self._connection.commit()
        except Error:
            self._connection.rollback()
            raise
        finally:
            cursor.close()

    def execute_query(self, query: str, params: tuple = (), dictionary: bool = True) -> list:
        """Run a SELECT query and return all rows."""
        with self.get_cursor(dictionary=dictionary) as cur:
            cur.execute(query, params)
            return cur.fetchall()

    def execute_dml(self, query: str, params: tuple = ()) -> int:
        """Run INSERT/UPDATE/DELETE; return affected row count."""
        with self.get_cursor() as cur:
            cur.execute(query, params)
            return cur.rowcount

    # ── Context manager support ──────────────────────────────────────────────

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, *_):
        self.disconnect()
