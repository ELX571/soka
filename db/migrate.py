import os
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from db.connect import DBManager


def run_migration():
    migration_path = Path(__file__).parent / "migrations" / "001_create_posting_table.sql"
    engine = os.getenv("DB_ENGINE", "sqlite").lower()

    with open(migration_path, "r", encoding="utf-8") as file:
        sql = file.read()

    with DBManager() as cur:
        if engine == "postgres":
            cur.execute(sql)
        else:
            cur.executescript(sql)

    print("Migration muvaffaqiyatli bajarildi.")


if __name__ == "__main__":
    run_migration()
