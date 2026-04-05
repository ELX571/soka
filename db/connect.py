import os
import sqlite3
from pathlib import Path

import psycopg2


class DBManager:
    def __init__(
        self,
        host=None,
        user=None,
        password=None,
        database=None,
        port=5432,
    ):
        self.engine = os.getenv("DB_ENGINE", "sqlite").lower()

        if self.engine == "postgres":
            self.conn = psycopg2.connect(
                host=host or os.getenv("DB_HOST", "localhost"),
                user=user or os.getenv("DB_USER", "postgres"),
                password=password or os.getenv("DB_PASSWORD", "postgres"),
                database=database or os.getenv("DB_NAME", "lesson_db"),
                port=os.getenv("DB_PORT", port),
            )
        else:
            db_name = database or os.getenv("DB_NAME", "lesson_db.sqlite3")
            db_path = Path(os.getenv("DB_PATH", Path(__file__).resolve().parent / db_name))
            db_path.parent.mkdir(parents=True, exist_ok=True)
            self.conn = sqlite3.connect(db_path)

        self.cur = self.conn.cursor()

    def __enter__(self):
        return self.cur

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.conn.rollback()
            self.cur.close()
            self.conn.close()
            return False

        self.conn.commit()
        self.cur.close()
        self.conn.close()
